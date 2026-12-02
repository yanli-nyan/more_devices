# rules/ 目录约定

每个品牌（或平台）一个子目录，目录名使用英文小写短名。

```
rules/
├── xiaomi/      小米 / Redmi / POCO（MIUI、HyperOS、米家）
├── vivo/        vivo / iQOO（OriginOS）
└── qualcomm/    通用与芯片平台（高通等）
```

## 子目录结构

每个品牌目录下按需放置：

| 文件 | 必填 | 说明 |
| --- | --- | --- |
| `rules.txt` | 是 | AdGuard Home 规则（Adblock 语法） |
| `meta.json` | 是 | 品牌元数据，构建脚本据此生成产物 |
| `README.md` | 否 | 品牌专属说明、设备列表、已知坑 |

## 新增品牌

1. 复制 `templates/brand/` 到 `rules/<brand>/`；
2. 修改 `meta.json` 中的 `name`、`title`、`description`、`maintainers`；
3. 在 `rules.txt` 里按分节追加规则；
4. 运行 `python scripts/build.py` 生成本地产物；
5. 运行 `python scripts/build.py --check` 自检。

## 规则写法

- 一行一条，端锚定域名用 `||domain.com^`；
- 需要正则时使用 `/regex/` 语法（如 `/stsdk\.vivo\.com\.cn$/`）；
- 注释用 `!` 开头，分节标题建议 `! ---- 小节名 ----`；
- 不要重复添加 `||` 与 `^` 之间的协议、路径或端口；
- 提交前运行 AGLint 检查（见 `CONTRIBUTING.md`）。
