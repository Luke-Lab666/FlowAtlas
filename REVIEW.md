# 第一阶段核对记录

基线为 [60febd8](https://github.com/Luke-Lab666/FlowAtlas/tree/60febd8)。下表按原始规则计数，新增的 12 个主机单独统计。每项依据可在 [SOURCES.md](SOURCES.md) 按域名查找。

| 组别 | 工作范围 | 待查基数 | 原位补证 | 调整 | 仍需补证 |
| --- | --- | ---: | ---: | ---: | ---: |
| A | AI 与开发工具 | 68 | 66 | 0 | 2 |
| B | Apple 与 Google | 57 | 48 | 1 | 8 |
| C | 微软与办公 | 58 | 53 | 1 | 4 |
| D | 音视频 | 69 | 54 | 2 | 13 |
| E | 社交通讯 | 58 | 56 | 1 | 1 |
| F | 游戏与知识平台 | 48 | 43 | 0 | 5 |
| 合计 | 六组 | 358 | 320 | 5 | 33 |

## 原规则调整

| 原域名 | 处理 | 依据 |
| --- | --- | --- |
| `bsky.video` | 移出 | [客户端使用 video.bsky.app，已由 bsky.app 覆盖。app.bsky.video 是接口命名空间。](https://web-cdn.bsky.app/static/_expo/static/js/web/index-831c0ad41933a40f70b07bf9a2fe7cb3.js) |
| `calendar.googleapis.com` | 替换 | [使用官方发现文档主机 calendar-json.googleapis.com。共享 API 主机不整域归类。](https://calendar-json.googleapis.com/$discovery/rest?version=v3) |
| `1drv.com` | 收窄 | [按 OneDrive 官方清单收窄到 *.files.1drv.com。](https://learn.microsoft.com/en-us/sharepoint/required-urls-and-ports) |
| `abema.io` | 收窄 | [只保留已观察到的上传主机 upload.abema.io，另补两条业务接口。](https://abema.tv/assets/compat/de85a66f1d6676b3.6143.js) |
| `disney-plus.net` | 移至共享文件 | [Hulu 官方页面亦引用此域。移至 Media/DisneyShared.list。](https://help.hulu.com/) |

## 新增主机

补齐 Steam 结算和 Fastly 静态资源、ABEMA 接口、哔哩哔哩国际版资源及 Copilot 跳转目标。

| 文件 | 主机 |
| --- | --- |
| [Game/SteamCommunity](Surge/Game/SteamCommunity.list) | `avatars.fastly.steamstatic.com`、`clan.fastly.steamstatic.com`、`community.fastly.steamstatic.com` |
| [Game/SteamShared](Surge/Game/SteamShared.list) | `cdn.fastly.steamstatic.com`、`shared.fastly.steamstatic.com`、`video.fastly.steamstatic.com` |
| [Game/SteamStore](Surge/Game/SteamStore.list) | `checkout.steampowered.com` |
| [Media/Abema](Surge/Media/Abema.list) | `api.p-c3-e.abema-tv.com`、`image.p-c2-x.abema-tv.com` |
| [Media/Bilibili](Surge/Media/Bilibili.list) | `p.bstarstatic.com`、`pic.bstarstatic.com` |
| [Microsoft/Copilot](Surge/Microsoft/Copilot.list) | `copilot.com` |

## 后续复核

第一阶段的 33 条记录中，b23.tv 的应用关联文件、www.jetbrains.net 和 tidalhifi.com 的跳转补充了三条依据。已改为精确主机匹配，详见[第三阶段复核](SOURCES.md#第三阶段复核)。上表保留第一阶段结束时的统计。

第三阶段两处 DNS 都未返回地址的四个精确主机中，Apple 仍列出两条 Swift Playgrounds 主机，OpenAI 仍列出 desktop.chat.openai.com，accounts.google.cn 继续待补证。单次 DNS 失败不能确认主机停用。

第五阶段逐条复核了余下 30 条。13 条已补充依据，其中 2 条收窄到精确主机。另有 2 条移出，保留历史记录。详见[第五阶段复核](docs/audits/AUDIT.md)。

[第九阶段复核](docs/audits/AUDIT-9.md)核对了剩余 15 条，其中 3 条保留原匹配并补证，3 条收窄到具体主机，当时余下 9 条。

第十阶段在[哔哩哔哩下载中心](https://app.bilibili.com/)的响应头中找到 bilivideo.cn 的明确声明。保留后缀，另有 8 条仍待核实。[复核范围](docs/audits/AUDIT-10.md)

## 待补证

第十一阶段再次核对后，原先待补证的 8 条已从主库移出，保留[逐条记录与原文件链接](docs/audits/AUDIT-11.md#移出主库的规则)。当前主库没有待补证项。是否能解析和是否有业务依据分开记录。
