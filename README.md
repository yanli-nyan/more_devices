# more_devices — 国产安卓设备去广告规则

针对国产安卓设备（小米 / vivo 等）系统级广告与统计上报的 [AdGuard Home](https://adguard.com/zh_cn/adguard-home/overview.html) 规则集。

规则按品牌分目录维护，一条规则只属于一个品牌，方便定位、审视与提交。

## 目录结构

```
more_devices/
├── rules/                  规则源文件（按品牌分目录，唯一需要编辑的地方）
│   ├── xiaomi/             小米 / Redmi / POCO（MIUI、HyperOS、米家）
│   ├── vivo/               vivo / iQOO（OriginOS）
│   └── qualcomm/           通用与芯片平台
├── sources/                上游参考源清单（不参与构建，仅作对照）
├── templates/brand/        新增品牌的模板
├── scripts/build.py        聚合与校验脚本
├── dist/                   构建产物（订阅地址用这里的文件）
├── .github/                Issue / PR 模板与 CI
├── CONTRIBUTING.md         贡献指南
└── README.md
```

每个品牌目录固定包含 `rules.txt`（规则）与 `meta.json`（元数据），可选 `README.md`（品牌说明）。
详见 [rules/README.md](rules/README.md)。

## 使用

AdGuard Home → 过滤器 → DNS 黑名单 → 添加自定义列表，订阅下列任一地址：

| 用途 | 订阅地址 |
| --- | --- |
| 全部品牌合集（推荐） | `https://raw.githubusercontent.com/yanli-nyan/more_devices/main/dist/rules.txt` |
| 仅小米 | `https://raw.githubusercontent.com/yanli-nyan/more_devices/main/dist/xiaomi.txt` |
| 仅 vivo | `https://raw.githubusercontent.com/yanli-nyan/more_devices/main/dist/vivo.txt` |
| 仅通用/平台 | `https://raw.githubusercontent.com/yanli-nyan/more_devices/main/dist/qualcomm.txt` |

> `dist/` 由 `scripts/build.py` 生成，**请勿直接修改**。改动请提交到 `rules/`。

## 本地构建

```bash
python scripts/build.py          # 生成 dist/
python scripts/build.py --check  # 只校验，不改文件（CI 使用）
```

无需第三方依赖，Python 3.8+ 即可。

## 常见副作用

部分规则会屏蔽系统关键服务，按需取舍：

- `connectivitycheck.vivo.com.cn`：Wi-Fi 可能提示「无法访问互联网」；
- `find.api.micloud.xiaomi.net`：影响「查找设备」；
- `vcode-api.vivo.com.cn`：可能影响短信验证码登录；
- `api.mijia.tech` / `core.api.mijia.tech`：米家 App 无法控制设备。

各品牌的详细说明见对应目录下的 README。

## 贡献

见 [CONTRIBUTING.md](CONTRIBUTING.md)。新增品牌请复制 `templates/brand/`。

## 许可证

待补充。
