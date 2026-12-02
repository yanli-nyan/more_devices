# 贡献指南

感谢参与。本项目是**上游规则的增量补充包**，最有价值的贡献是：

> 「上游规则漏掉了这个域名，我补上了。」

## 我能贡献什么

| 类型 | 去哪里改 |
| --- | --- |
| 上游漏掉的广告/统计域名 | `rules/<brand>/rules.txt` |
| 某条规则造成了误伤 | 在该行上方加 `!` 注释掉，并说明原因 |
| 新增一个品牌 | 复制 `templates/brand/` 到 `rules/<brand>/`，见下文 |
| 补充品牌说明 | `rules/<brand>/README.md` |
| 新增推荐上游 | `sources/upstream.json` |

提交前请**先确认上游是否已收录**：若 HaGeZi 等上游已有该域名，本项目无需重复添加。

## 新增品牌

1. 复制模板：

   ```bash
   cp -r templates/brand rules/<brand-id>
   ```

2. 修改 `meta.json`：
   - `id` 必须与目录名一致；
   - `name` / `title` / `description` 必填；
   - `basis` 说明与上游的关系（基于哪个上游、补充了什么）；
   - `upstream` 填 `sources/upstream.json` 里的 `id` 列表；
   - `order` 决定合集顺序（手机品牌 10、20、30…，通用类 90）。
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
python scripts/build.py --check   # 结构校验
python scripts/build.py           # 重新生成 dist/
```

提交前请确保第一条以 0 退出，且重新生成后 `dist/` 无残留改动。若本地装有 [AGLint](https://github.com/AdguardTeam/AGLint)，也请一并跑通。

## 归属与许可证

- 提交上游已收录的规则**不会被合入**（会建议改用上游）；
- 你的贡献以 MIT 协议授权，与仓库一致；
- 不要从其他 GPL 列表大量整段复制，避免许可证污染。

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
