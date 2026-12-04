# more_devices — 国产安卓设备去广告规则补充包

针对国产安卓设备（小米 / vivo 等）的 [AdGuard Home](https://adguard.com/zh_cn/adguard-home/overview.html) 规则集。

## 定位：上游的补充层

开源社区已有 HaGeZi 等成熟的上游规则，本项目**不重复造轮子**。按上游的完整程度分两种策略：

- **增量补充**（小米、vivo、通用）：上游漏掉的域名，本仓库补上——小米 11 条、vivo 19 条、通用 1 条；
- **整包收录**（OPPO / realme / 一加）：上游已经很完整，本仓库直接整包引用并标注出处，共 535 条。

实测对比（2025-12）：增量部分的具体规则中，仅 3 条已被上游收录，其余为独有增量。

详细对照见 [dist/UPSTREAM.md](dist/UPSTREAM.md)。

## 推荐用法：两层订阅

```
第一层  上游通用规则（覆盖面广）
   ↓
第二层  本仓库补充规则（补齐上游漏掉的）
```

在 AdGuard Home → 过滤器 → DNS 黑名单 中，**同时添加**上游和本项目的订阅地址即可，重复规则 AdGuard Home 会自动去重。

### 第二层：本项目订阅地址

| 用途 | 订阅地址 |
| --- | --- |
| 全部品牌合集（推荐） | `https://raw.githubusercontent.com/yanli-nyan/more_devices/main/dist/rules.txt` |
| 仅小米 | `https://raw.githubusercontent.com/yanli-nyan/more_devices/main/dist/xiaomi.txt` |
| 仅 vivo | `https://raw.githubusercontent.com/yanli-nyan/more_devices/main/dist/vivo.txt` |
| 仅 OPPO / realme / 一加 | `https://raw.githubusercontent.com/yanli-nyan/more_devices/main/dist/oppo.txt` |
| 仅通用/平台 | `https://raw.githubusercontent.com/yanli-nyan/more_devices/main/dist/qualcomm.txt` |

### 第一层：推荐上游

按品牌选择，完整清单见 [sources/upstream.json](sources/upstream.json)：

| 品牌 | 推荐上游 |
| --- | --- |
| 小米 | HaGeZi's Xiaomi Tracker Blocker |
| vivo | HaGeZi's Vivo Tracker Blocker |
| OPPO / realme / 一加 | 无需订阅（本仓库已整包收录） |
| 通用 | HaGeZi's Normal Blocklist（体积较大，按需启用） |
| 国内广告 | AWAvenue Ads Rule |

> 上游多为 GPL-3.0。增量部分不复制上游内容，不受其许可证约束；
> `rules/oppo/` 为整包收录，已在文件头标注出处与许可证，使用前请知悉。

## 目录结构

```
more_devices/
├── rules/                  规则源文件（按品牌分目录，唯一需要编辑的地方）
│   ├── xiaomi/             小米 / Redmi / POCO（MIUI、HyperOS、米家）
│   ├── vivo/               vivo / iQOO（OriginOS）
│   ├── oppo/               OPPO / realme / 一加（ColorOS、HeyTap）
│   └── qualcomm/           通用与芯片平台
├── sources/upstream.json   推荐上游清单（构建只读取用于生成说明，不下载规则）
├── templates/brand/        新增品牌的模板
├── scripts/build.py        聚合与校验脚本
├── dist/                   构建产物（订阅地址用这里的文件）
├── .github/                Issue / PR 模板与 CI
├── CONTRIBUTING.md         贡献指南
└── README.md
```

每个品牌目录固定包含 `rules.txt`（规则）、`meta.json`（元数据，含与上游的关系 `basis` / `upstream`）、`README.md`（品牌说明）。

## 本地构建

```bash
python scripts/build.py          # 生成 dist/
python scripts/build.py --check  # 只校验，不改文件（CI 使用）
```

无需第三方依赖，Python 3.8+ 即可。构建过程不联网。

## 常见副作用

部分规则会屏蔽系统关键服务，按需取舍：

- `connectivitycheck.vivo.com.cn`：Wi-Fi 可能提示「无法访问互联网」；
- `find.api.micloud.xiaomi.net`：影响「查找设备」；
- `vcode-api.vivo.com.cn`：可能影响短信验证码登录；
- `api.mijia.tech` / `core.api.mijia.tech`：米家 App 无法控制设备；
- `heytap` 系列（OPPO）：可能无法登录 OPPO 账号、云备份失败。

各品牌详细说明见对应目录下的 README。

## 贡献

见 [CONTRIBUTING.md](CONTRIBUTING.md)。**最欢迎的贡献就是「上游漏了、你补上了」的域名。**

## 许可证

本项目的增量规则采用 MIT。

`rules/oppo/` 整包收录自 HaGeZi's OPPO & Realme Tracker Blocklist（GPL-3.0），
该部分内容的版权归 HaGeZi 所有，已在文件头标注出处，未作修改性再分发。