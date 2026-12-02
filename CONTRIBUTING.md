# 贡献指南

感谢参与。本项目按品牌分目录维护规则，**一条规则只放在一个品牌目录里**。

## 我能贡献什么

| 类型 | 去哪里改 |
| --- | --- |
| 某个品牌漏了广告域名 | `rules/<brand>/rules.txt` |
| 某条规则造成了误伤 | 在该行上方加 `!` 注释掉，并说明原因 |
| 新增一个品牌 | 复制 `templates/brand/` 到 `rules/<brand>/`，见下文 |
| 补充品牌说明 | `rules/<brand>/README.md` |
| 新增上游参考源 | `sources/upstream.json` |

## 新增品牌

1. 复制模板：

   ```bash
   cp -r templates/brand rules/<brand-id>
   ```

2. 修改 `meta.json`：`id` 必须与目录名一致，`name`/`title`/`description` 必填，`order` 决定合集里的排列顺序（手机品牌建议 10、20、30…，通用类用 90）。
3. 在 `rules.txt` 里按分节追加规则。
4. 补一个 `README.md`，写清屏蔽后会影响哪些功能。
5. 运行 `python scripts/build.py`，确认 `dist/` 产物正确。
6. 提交时一并提交 `rules/<brand-id>/` 和 `dist/` 的变更。

## 规则写法

- 一行一条，端锚定域名用 `||domain.com^`；
- 需要正则时用 `/regex/`（如 `/stsdk\.vivo\.com\.cn$/`）；
- 注释用 `!` 开头，分节标题统一为 `! ---- 小节名 ----`；
- 不要重复添加，构建脚本会去重并提示；
- 屏蔽会影响正常功能的域名时，必须在品牌 README 里注明。

## 本地自检

```bash
python scripts/build.py --check   # 结构校验 + 产物一致性
```

提交前请确保该命令以 0 退出。若本地装有 [AGLint](https://github.com/AdguardTeam/AGLint)，也请一并跑通。

## 分支与提交

- 分支命名：`fix/<issue-number>-<description>`、`feat/<brand>-<description>`
- Commit 规范：
  - `Fix #<issue-number> <domain>`
  - `Feat: add <brand> rules`
  - `Upd #<issue-number> <comment>`

## Pull Request

- 一个 PR 只解决一个 Issue；
- 使用 PR 模板，勾选自检项；
- 涉及规则增删时，在描述里说明影响范围与可能的副作用；
- CI 必须通过。

## Issue

提交 Issue 时请说明：品牌与机型、系统版本、域名、复现方式、期望行为。
