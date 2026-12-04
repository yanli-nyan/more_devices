# OPPO / realme / 一加

覆盖 ColorOS 系统服务、HeyTap 云服务（OPPO 账号、云同步、应用商店）与 OPPO 系应用的广告统计域名。

## 与上游的关系

本目录是 [HaGeZi's OPPO & Realme Tracker Blocklist](https://adguardteam.github.io/HostlistsRegistry/assets/filter_66.txt)
的**整包收录**，不是本项目自写规则。

- 上游版本：`1.0.0.42`（2026-12-04）
- 收录条数：535 条
- 上游更新后可整体替换本目录 `rules.txt` 的规则段，保留文件头的说明即可

> 其它品牌目录是「上游漏了什么我们就补什么」的增量模式；
> 本目录因为上游已经很完整，改为整包引用并标注出处，避免重复劳动。

## 域名分布

| 域族 | 条数 | 说明 |
| --- | --- | --- |
| `heytapmobile.com` | 225 | HeyTap 移动端服务（账号、云同步、推送） |
| `heytapdl.com` | 105 | HeyTap 下载与分发 |
| `allawnos.com` | 82 | ColorOS 系统后端 |
| `heytapmobi.com` | 47 | HeyTap 云端接口 |
| `coloros.com` | 24 | ColorOS 配置与统计 |
| `oppomobile.com` | 10 | OPPO 移动端 |
| `realmemobile.com` | 3 | realme 移动端 |
| 其他 | 39 | 应用商店、一加及第三方统计 |

## 说明

- `heytap` 系列同时承载 OPPO 账号登录与云同步，屏蔽后可能出现「无法登录 OPPO 账号」「云备份失败」；
- `storedl*.nearme.com.cn` 为应用商店下载节点，屏蔽后无法从官方商店下载应用；
- 如需保留账号功能，可按域名族注释掉对应分节。

## 反馈

发现问题请开 [Issue](https://github.com/yanli-nyan/more_devices/issues/new/choose)。
