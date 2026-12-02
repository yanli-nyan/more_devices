# vivo / iQOO

覆盖 OriginOS / Funtouch OS 的网络连通性检测、系统升级、应用商店、云服务与浏览器域名。

## 与上游的关系

推荐同时订阅 [HaGeZi's Vivo Tracker Blocker](https://adguardteam.github.io/HostlistsRegistry/assets/filter_65.txt)。
该上游覆盖率有限，本目录的 **19 条**几乎没有重叠，是纯增量补充。

## 说明

- `connectivitycheck.vivo.com.cn` 为 Captive Portal 检测，屏蔽后 Wi-Fi 可能提示「已连接但无法访问互联网」；
- `sysupgrade.vivo.com.cn`、`upgrade-cfg.vivo.com.cn` 屏蔽后不再收到系统 OTA 推送；
- `vcode-api` / `vcode-od` 影响短信验证码登录，如遇登录异常请临时放行。

## 反馈

发现问题请开 [Issue](https://github.com/yanli-nyan/more_devices/issues/new/choose)。
