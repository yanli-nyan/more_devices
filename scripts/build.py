#!/usr/bin/env python3
"""聚合各品牌规则并生成 dist/ 产物。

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


def load_meta(brand_dir: Path, errors: list[str], notes: list[str]) -> dict:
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
        errors.append(
            f"{brand_dir.name}/meta.json: id '{meta['id']}' 与目录名不一致"
        )
    if not meta.get("maintainers"):
        notes.append(f"{brand_dir.name}/meta.json: maintainers 为空，建议补充维护者")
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
                f"{brand_dir.name}/rules.txt:{idx}: 不是合法的 \"||domain^\" 或 /regex/ -> {line}"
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


def render_combined(brands: list[tuple[dict, list[str]]], stamp: str | None) -> str:
    head = [
        "! Title: more_devices - 国产安卓设备去广告规则（合集）",
        "! Description: 按品牌分目录维护，由 scripts/build.py 自动聚合生成，请勿直接编辑。",
        "! Homepage: https://github.com/yanli-nyan/more_devices",
    ]
    if stamp:
        head.append(f"! Generated: {stamp}")
    head += ["! Expires: 1 day", "!"]
    body: list[str] = []
    for meta, rules in brands:
        body.append("!" + "=" * 60)
        body.append(f"! {meta['title']} ({meta['id']})")
        if meta.get("description"):
            body.append(f"! {meta['description']}")
        body.append("!" + "=" * 60)
        part = collapse_blank(rules)
        # rules.txt 自身通常以 "!" 起始，去掉以免与分隔线连成两行
        if part and part[0] == "!":
            part = part[1:]
        body.extend(part)
        body.append("")
    return "\n".join(head + body).rstrip() + "\n"


def render_single(meta: dict, rules: list[str], stamp: str | None) -> str:
    head = [
        f"! Title: more_devices - {meta['title']}",
        f"! Description: {meta.get('description', '')}".rstrip(),
        "! Homepage: https://github.com/yanli-nyan/more_devices",
    ]
    if stamp:
        head.append(f"! Generated: {stamp}")
    head.append("! Expires: 1 day")
    body = collapse_blank(rules)
    # rules.txt 通常以 "!" 开头，避免与头部产生连续两行相同注释
    if body and body[0] == "!":
        head.append("!")
        body = body[1:]
    else:
        head.append("!")
        head.append("")
    return "\n".join(head + body).rstrip() + "\n"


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

    parsed: list[tuple[dict, list[str]]] = []
    for brand_dir in brands:
        meta = load_meta(brand_dir, errors, notes)
        rules = parse_rules(brand_dir, errors, warnings)
        parsed.append((meta, rules))

    # order 小的排前面：手机品牌建议 10/20/30…，通用或平台类建议 90
    parsed.sort(key=lambda item: (item[0].get("order", 100), item[0]["id"]))

    for meta, rules in parsed:
        print(f"  {meta['id']:<12} {len(rules):>4} 行")

    stamp = _now() if args.stamp else None
    if not args.check:
        DIST_DIR.mkdir(parents=True, exist_ok=True)
        (DIST_DIR / "rules.txt").write_text(
            render_combined(parsed, stamp), encoding="utf-8", newline="\n"
        )
        for meta, rules in parsed:
            (DIST_DIR / f"{meta['id']}.txt").write_text(
                render_single(meta, rules, stamp), encoding="utf-8", newline="\n"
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
