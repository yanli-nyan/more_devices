# 小米 / Redmi / POCO

覆盖 MIUI / HyperOS 的系统统计、配置下发、小爱同学与米家域名。

## 与上游的关系

推荐同时订阅 [HaGeZi's Xiaomi Tracker Blocker](https://adguardteam.github.io/HostlistsRegistry/assets/filter_60.txt)，
本目录只补充其未收录的 **11 条**（实测对比：本地 11 条中仅 3 条已被上游覆盖）。

## 说明

- 米家（`api.mijia.tech`、`core.api.mijia.tech`）为智能家居控制入口，屏蔽后米家 App 将无法控制设备；
- `find.api.micloud.xiaomi.net` 影响「查找设备」功能；
- `hyperos.developer.xiaomi.com` 仅影响开发者相关上报。

## 反馈

发现问题请开 [Issue](https://github.com/yanli-nyan/more_devices/issues/new/choose)。
