# rules/ 目录约定

每个品牌（或平台）一个子目录，目录名使用英文小写短名。

```
rules/
├── xiaomi/      小米 / Redmi / POCO（MIUI、HyperOS、米家）
├── vivo/        vivo / iQOO（OriginOS）
└── qualcomm/    通用与芯片平台（高通等）
```

## 子目录结构

| 文件 | 必填 | 说明 |
| --- | --- | --- |
| `rules.txt` | 是 | AdGuard Home 规则（Adblock 语法） |
| `meta.json` | 是 | 品牌元数据，构建脚本据此生成产物 |
| `README.md` | 是 | 品牌专属说明与副作用 |

## meta.json 字段

| 字段 | 必填 | 说明 |
| --- | --- | --- |
| `id` | 是 | 与目录名一致的小写英文标识 |
| `name` | 是 | 英文名 |
| `title` | 是 | 合集中的显示标题 |
| `description` | 是 | 一句话覆盖范围 |
| `basis` | 是 | 与上游的关系：基于哪个上游、补充了什么 |
| `upstream` | 否 | 推荐叠加的上游 `id`，引用 `sources/upstream.json` |
| `order` | 否 | 合集排序，默认 100，通用类建议 90 |
| `os` | 否 | 涉及的系统版本 |
| `tags` | 否 | 检索标签 |
| `maintainers` | 否 | GitHub 用户名列表，需要时再填 |

## 新增品牌

1. 复制 `templates/brand/` 到 `rules/<brand>/`；
2. 修改 `meta.json`（`id` 必须与目录名一致，`basis` 写清与上游关系）；
3. 在 `rules.txt` 里按分节追加规则；
4. 运行 `python scripts/build.py`；
5. 运行 `python scripts/build.py --check` 自检。

## 规则写法

- 一行一条，端锚定域名用 `||domain.com^`；
- 需要正则时使用 `/regex/` 语法（如 `/stsdk\.vivo\.com\.cn$/`）；
- 注释用 `!` 开头，分节标题建议 `! ---- 小节名 ----`；
- **优先补上游没有的域名**，上游已收录的不要重复添加。
