#!/usr/bin/env python3
"""聚合各品牌规则，生成 dist/ 产物。

本项目定位：在上游规则基础上补充上游未收录的域名，不复制上游内容。
构建只读取 rules/<brand>/，不访问网络。

用法：
    python scripts/build.py            # 生成 dist/
    python scripts/build.py --check    # 只校验，不写文件
    python scripts/build.py --strict   # 有警告也视为失败（CI 使用）
    python scripts/build.py --stamp    # 额外在产物头部写入生成时间

默认不写时间戳，保证同样的输入产出完全相同的文件，CI 才能校验 dist/ 是否同步。

退出码：0 正常，1 校验错误，2 环境问题。
"""

from __future__ import annotations

import argparse
import datetime as _dt
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RULES_DIR = ROOT / "rules"
DIST_DIR = ROOT / "dist"
SOURCES_FILE = ROOT / "sources" / "upstream.json"

REQUIRED_META_FIELDS = ("id", "name", "title")
DOMAIN_RE = re.compile(r"^\|\|[A-Za-z0-9._\-*]+\^$")
REGEX_RE = re.compile(r"^/.*/$")


def _now() -> str:
    return _dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")


def discover_brands() -> list[Path]:
    if not RULES_DIR.is_dir():
        return []
    return sorted(
        p for p in RULES_DIR.iterdir() if p.is_dir() and (p / "rules.txt").is_file()
    )


def load_sources(errors: list[str]) -> dict[str, dict]:
    """读取上游清单，返回 id -> source 映射。缺失不致命。"""
    if not SOURCES_FILE.is_file():
        return {}
    try:
        data = json.loads(SOURCES_FILE.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append(f"sources/upstream.json: JSON 解析失败 - {exc}")
        return {}
    sources: dict[str, dict] = {}
    for item in data.get("sources", []):
        sid = item.get("id")
        if not sid:
            errors.append("sources/upstream.json: 存在缺少 id 的条目")
            continue
        if not item.get("license"):
            errors.append(f"sources/upstream.json: {sid} 缺少 license 字段")
        sources[sid] = item
    return sources


def load_meta(brand_dir: Path, errors: list[str], notes: list[str],
              sources: dict[str, dict]) -> dict:
    meta_path = brand_dir / "meta.json"
    if not meta_path.is_file():
        errors.append(f"{brand_dir.name}: 缺少 meta.json")
        return {"id": brand_dir.name, "name": brand_dir.name, "title": brand_dir.name}
    try:
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append(f"{brand_dir.name}/meta.json: JSON 解析失败 - {exc}")
        return {"id": brand_dir.name, "name": brand_dir.name, "title": brand_dir.name}

    for field in REQUIRED_META_FIELDS:
        if not meta.get(field):
            errors.append(f"{brand_dir.name}/meta.json: 缺少字段 {field}")
    if meta.get("id") and meta["id"] != brand_dir.name:
        errors.append(f"{brand_dir.name}/meta.json: id '{meta['id']}' 与目录名不一致")
    for uid in meta.get("upstream") or []:
        if uid not in sources:
            errors.append(
                f"{brand_dir.name}/meta.json: upstream 引用了不存在的源 '{uid}'"
            )
    if not meta.get("basis"):
        notes.append(f"{brand_dir.name}/meta.json: 缺少 basis，建议说明与上游的关系")
    return meta


def parse_rules(brand_dir: Path, errors: list[str], warnings: list[str]) -> list[str]:
    rules_path = brand_dir / "rules.txt"
    text = rules_path.read_text(encoding="utf-8-sig")
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")

    kept: list[str] = []
    seen: dict[str, int] = {}

    for idx, raw in enumerate(lines, start=1):
        line = raw.strip()
        if not line or line.startswith("!"):
            kept.append(line)
            continue
        if line.startswith("#"):
            errors.append(f"{brand_dir.name}/rules.txt:{idx}: 注释请使用 '!' 而不是 '#'")
            continue
        if not (DOMAIN_RE.match(line) or REGEX_RE.match(line)):
            warnings.append(
                f'{brand_dir.name}/rules.txt:{idx}: 不是合法的 "||domain^" 或 /regex/ -> {line}'
            )
        if line in seen:
            warnings.append(
                f"{brand_dir.name}/rules.txt:{idx}: 重复规则（首次出现于第 {seen[line]} 行）-> {line}"
            )
            continue
        seen[line] = idx
        kept.append(line)

    return kept


def collapse_blank(lines: list[str]) -> list[str]:
    out: list[str] = []
    for line in lines:
        if not line and (not out or not out[-1]):
            continue
        out.append(line)
    while out and not out[-1]:
        out.pop()
    return out


def count_rules(rules: list[str]) -> int:
    return sum(1 for line in rules if line and not line.startswith("!"))


def render_combined(brands: list[tuple[dict, list[str]]], stamp: str | None) -> str:
    head = [
        "! Title: more_devices - 国产安卓设备去广告规则（上游补充包）",
        "! Description: 补充上游未收录的域名，建议与上游规则同时订阅。",
        "! Homepage: https://github.com/yanli-nyan/more_devices",
    ]
    if stamp:
        head.append(f"! Generated: {stamp}")
    head += ["! Expires: 1 day", "!"]

    body: list[str] = []
    for meta, rules in brands:
        body.append("!" + "=" * 60)
        kind = "整包收录" if meta.get("vendored") else "补充"
        body.append(f"! {meta['title']} ({meta['id']}) - {kind} {count_rules(rules)} 条")
        if meta.get("basis"):
            body.append(f"! {meta['basis']}")
        body.append("!" + "=" * 60)
        part = collapse_blank(rules)
        # rules.txt 自身通常以 "!" 起始，去掉以免与分隔线连成两行
        if part and part[0] == "!":
            part = part[1:]
        body.extend(part)
        body.append("")
    return "\n".join(head + body).rstrip() + "\n"


def render_single(meta: dict, rules: list[str], stamp: str | None,
                  sources: dict[str, dict]) -> str:
    head = [
        f"! Title: more_devices - {meta['title']}（上游补充包）",
        f"! Description: {meta.get('description', '')}".rstrip(),
        "! Homepage: https://github.com/yanli-nyan/more_devices",
    ]
    if stamp:
        head.append(f"! Generated: {stamp}")
    if meta.get("basis"):
        head.append(f"! Basis: {meta['basis']}")
    if meta.get("vendored"):
        head.append("! Note: 本文件为上游规则整包收录，非本项目自写内容。")
    for uid in meta.get("upstream") or []:
        src = sources.get(uid)
        if src:
            head.append(f"! Recommended upstream: {src.get('name', uid)}")
            head.append(f"!   {src.get('url', '')}")
    head.append("! Expires: 1 day")

    body = collapse_blank(rules)
    head.append("!")
    if body and body[0] == "!":
        body = body[1:]
    else:
        head.append("")
    return "\n".join(head + body).rstrip() + "\n"


def render_upstream_doc(brands: list[tuple[dict, list[str]]],
                        sources: dict[str, dict]) -> str:
    lines = [
        "# 上游规则叠加说明",
        "",
        "各品牌目录分两种模式：",
        "",
        "- **增量补充**（xiaomi、vivo、qualcomm）：只收录上游漏掉的域名，需与上游**同时订阅**；",
        "- **整包收录**（oppo）：上游已经很完整，直接整包引用并标注出处，**无需**重复订阅上游。",
        "",
    ]
    for meta, rules in brands:
        lines.append(f"## {meta['title']}（{meta['id']}）")
        lines.append("")
        if meta.get("basis"):
            lines.append(meta["basis"])
            lines.append("")
        ups = meta.get("upstream") or []
        if ups:
            lines.append("| 推荐上游 | 地址 | 许可证 |")
            lines.append("| --- | --- | --- |")
            for uid in ups:
                src = sources.get(uid)
                if src:
                    lines.append(
                        f"| {src.get('name', uid)} | {src.get('url', '')} | "
                        f"{src.get('license', '')} |"
                    )
                else:
                    lines.append(f"| {uid}（清单中未找到） | - | - |")
            lines.append("")
        if meta.get("vendored"):
            lines.append(f"本目录为上游**整包收录**：{count_rules(rules)} 条，无需重复订阅上游。")
        else:
            lines.append(f"本仓库补充规则：**{count_rules(rules)} 条**")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="聚合品牌规则并生成 dist/ 产物")
    parser.add_argument("--check", action="store_true", help="只校验，不写文件")
    parser.add_argument("--strict", action="store_true", help="警告也视为失败")
    parser.add_argument(
        "--stamp",
        action="store_true",
        help="在产物头部写入生成时间（默认不写，保证构建可重现）",
    )
    args = parser.parse_args()

    errors: list[str] = []
    warnings: list[str] = []
    notes: list[str] = []

    brands = discover_brands()
    if not brands:
        print(f"未在 {RULES_DIR} 下找到任何品牌目录（需包含 rules.txt）", file=sys.stderr)
        return 2

    sources = load_sources(errors)

    parsed: list[tuple[dict, list[str]]] = []
    for brand_dir in brands:
        meta = load_meta(brand_dir, errors, notes, sources)
        rules = parse_rules(brand_dir, errors, warnings)
        parsed.append((meta, rules))

    # order 小的排前面：手机品牌建议 10/20/30…，通用或平台类建议 90
    parsed.sort(key=lambda item: (item[0].get("order", 100), item[0]["id"]))

    for meta, rules in parsed:
        print(f"  {meta['id']:<12} {count_rules(rules):>4} 条")

    stamp = _now() if args.stamp else None
    if not args.check:
        DIST_DIR.mkdir(parents=True, exist_ok=True)
        (DIST_DIR / "rules.txt").write_text(
            render_combined(parsed, stamp), encoding="utf-8", newline="\n"
        )
        for meta, rules in parsed:
            (DIST_DIR / f"{meta['id']}.txt").write_text(
                render_single(meta, rules, stamp, sources),
                encoding="utf-8", newline="\n",
            )
        (DIST_DIR / "UPSTREAM.md").write_text(
            render_upstream_doc(parsed, sources), encoding="utf-8", newline="\n"
        )
        print(f"\n已写入 {DIST_DIR}")

    for n in notes:
        print(f"NOTE  {n}")
    for w in warnings:
        print(f"WARN  {w}")
    for e in errors:
        print(f"ERROR {e}", file=sys.stderr)

    if errors or (args.strict and warnings):
        print(
            f"\n校验失败：{len(errors)} 个错误，{len(warnings)} 个警告",
            file=sys.stderr,
        )
        return 1

    print(f"\n校验通过：{len(parsed)} 个品牌，{len(warnings)} 个警告，{len(notes)} 个提示")
    return 0


if __name__ == "__main__":
    sys.exit(main())
