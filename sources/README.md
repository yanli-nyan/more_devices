# sources/ 上游参考源

本项目定位是**上游的增量补充**，本目录记录推荐叠加的上游规则源。

## 重要：构建不会下载或合并这些规则

`scripts/build.py` 读取 `upstream.json` **仅用于生成 `dist/UPSTREAM.md` 说明文档**，
不会抓取上游内容，也不会把上游规则写进产物。这样做是为了：

- 不复制 GPL-3.0 内容，避免许可证传染；
- 产物体积可控，避免与上游大量重复；
- 任何进入 `dist/` 的规则都必须经过人工审核与 PR 流程。

## 字段说明

| 字段 | 说明 |
| --- | --- |
| `id` | 唯一标识，被 `rules/<brand>/meta.json` 的 `upstream` 字段引用 |
| `name` | 人类可读名称 |
| `url` | 规则直链，AdGuard Home 可直接订阅 |
| `license` | 上游许可证，**必填**，缺失会导致构建报错 |
| `brands` | 该源主要覆盖的品牌 |
| `note` | 为什么推荐、覆盖率如何 |

## 新增上游源

1. 在 `upstream.json` 里加一条，`license` 必填；
2. 在需要关联的品牌 `meta.json` 的 `upstream` 数组里加上该 `id`；
3. 运行 `python scripts/build.py` 重新生成 `dist/UPSTREAM.md`。
