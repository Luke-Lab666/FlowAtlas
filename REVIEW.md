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

## 待补证

以下规则仍在对应文件中，保持原有匹配。所列链接是已经检查过的资料，不足以确认目标主机。无法从一个首页或一次请求推断域名已停用。后续可依据新的官方说明或经授权的实际请求复核。

| 组别 | 规则文件 | 待查规则 | 查阅资料 | 尚缺依据 |
| --- | --- | --- | --- | --- |
| A | [Developer/Gitee](Surge/Developer/Gitee.list) | `DOMAIN-SUFFIX,gitee.io` | [gitee.com](https://gitee.com) | 需核对 Pages 业务当前的自定义站点与托管后缀。 |
| A | [Developer/JetBrains](Surge/Developer/JetBrains.list) | `DOMAIN-SUFFIX,jetbrains.net` | [www.jetbrains.com](https://www.jetbrains.com) | 尚无材料说明该后缀下的产品范围。 |
| B | [Apple/AppleMaps](Surge/Apple/AppleMaps.list) | `DOMAIN,gsp-ssl.ls.apple.com` | [maps.apple.com](https://maps.apple.com) | 地图网页未列出这两个位置服务主机，需区分地图和系统定位。 |
| B | [Apple/AppleMaps](Surge/Apple/AppleMaps.list) | `DOMAIN,gspe35-ssl.ls.apple.com` | [maps.apple.com](https://maps.apple.com) | 地图网页未列出这两个位置服务主机，需区分地图和系统定位。 |
| B | [Apple/AppleMusic](Surge/Apple/AppleMusic.list) | `DOMAIN,audio-ssl.itunes.apple.com` | [music.apple.com](https://music.apple.com) | Apple 列出了共享的 iTunes 域，未确认这个音频主机当前的业务范围。 |
| B | [Apple/iCloud](Surge/Apple/iCloud.list) | `DOMAIN-SUFFIX,icloud.net` | [www.icloud.com](https://www.icloud.com/) | iCloud 企业网络清单未列出该后缀，不能仅凭名称判断。 |
| B | [Google/Accounts](Surge/Google/Accounts.list) | `DOMAIN,accounts.google.cn` | [developers.google.com](https://developers.google.com/identity/protocols/oauth2/web-server) | 身份文档没有确认该地区主机。 |
| B | [Google/Drive](Surge/Google/Drive.list) | `DOMAIN,drive.googleapis.com` | [www.googleapis.com](https://www.googleapis.com/discovery/v1/apis/drive/v3/rest) | 控制台使用同名服务标识，但 Drive v3 发现文档指向共享的 www.googleapis.com。 |
| B | [Google/Search](Surge/Google/Search.list) | `DOMAIN,suggestqueries.google.com` | [support.google.com](https://support.google.com/websearch/answer/7368877?hl=en) | 自动补全文档未指定此主机，且可能跨产品使用。 |
| B | [Google/Translate](Surge/Google/Translate.list) | `DOMAIN,translate.googleusercontent.com` | [docs.cloud.google.com](https://docs.cloud.google.com/translate/docs/reference/rest) | 翻译 API 文档未确认此内容主机。 |
| C | [Productivity/BaiduPan](Surge/Productivity/BaiduPan.list) | `DOMAIN,d.pcs.baidu.com` | [yun.baidu.com](https://yun.baidu.com) | 网盘主页未确认这个下载主机。 |
| C | [Productivity/Figma](Surge/Productivity/Figma.list) | `DOMAIN-SUFFIX,figmausercontent.com` | [apps.apple.com](https://apps.apple.com/us/app/figma/id1152747299) | 应用商店中的官网链接不足以确认用户内容域。 |
| C | [Productivity/Slack](Surge/Productivity/Slack.list) | `DOMAIN-SUFFIX,slack-imgs.com` | [docs.slack.dev](https://docs.slack.dev/reference/objects/file-object/) | 文件文档未明确图片代理后缀。 |
| C | [Productivity/Zoom](Surge/Productivity/Zoom.list) | `DOMAIN-SUFFIX,zoomcdn.net` | [support.zoom.com](https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0060548) | 官方防火墙说明中的同名地址清单文件并不能证明域名归属。 |
| D | [Media/Bilibili](Surge/Media/Bilibili.list) | `DOMAIN-SUFFIX,b23.tv` | [openhome.bilibili.com](https://openhome.bilibili.com/) | 短链根路径没有显示有效目标，需带有效内容标识的官方分享链接。 |
| D | [Media/Bilibili](Surge/Media/Bilibili.list) | `DOMAIN-SUFFIX,bilivideo.cn` | [www.bilibili.tv](https://www.bilibili.tv) | 已找到静态资源域，尚缺这两个视频分发后缀的播放证据。 |
| D | [Media/Bilibili](Surge/Media/Bilibili.list) | `DOMAIN-SUFFIX,bilivideo.com` | [www.bilibili.tv](https://www.bilibili.tv) | 已找到静态资源域，尚缺这两个视频分发后缀的播放证据。 |
| D | [Media/Douyin](Surge/Media/Douyin.list) | `DOMAIN-SUFFIX,douyincdn.com` | [open.douyin.com](https://open.douyin.com/) | 开放平台未确认这两个媒体后缀，需要实际播放记录或官方资料。 |
| D | [Media/Douyin](Surge/Media/Douyin.list) | `DOMAIN-SUFFIX,douyinvod.com` | [open.douyin.com](https://open.douyin.com/) | 开放平台未确认这两个媒体后缀，需要实际播放记录或官方资料。 |
| D | [Media/Hulu](Surge/Media/Hulu.list) | `DOMAIN-SUFFIX,huluim.com` | [help.hulu.com](https://help.hulu.com/) | 帮助页引用共享资源，未确认此图片后缀。 |
| D | [Media/Netflix](Surge/Media/Netflix.list) | `DOMAIN-SUFFIX,nflximg.com` | [www.netflix.com](https://www.netflix.com) | 页面引用的其他资源后缀不足以证明这两个后缀，需核对播放及图片请求。 |
| D | [Media/Netflix](Surge/Media/Netflix.list) | `DOMAIN-SUFFIX,nflxvideo.net` | [www.netflix.com](https://www.netflix.com) | 页面引用的其他资源后缀不足以证明这两个后缀，需核对播放及图片请求。 |
| D | [Media/QQMusic](Surge/Media/QQMusic.list) | `DOMAIN-SUFFIX,qqmusic.qq.com` | [y.qq.com](https://y.qq.com/portal/player.html) | QQ 音乐播放器网页未确认此后缀。 |
| D | [Media/Tidal](Surge/Media/Tidal.list) | `DOMAIN-SUFFIX,tidalhifi.com` | [listen.tidal.com](https://listen.tidal.com/) | 未确认旧品牌后缀是否仍承载当前服务。 |
| D | [Media/Twitch](Surge/Media/Twitch.list) | `DOMAIN-SUFFIX,twitchcdn.net` | [www.twitch.tv](https://www.twitch.tv) | 已核对其他流媒体及资源域，未找到该后缀的直接材料。 |
| D | [Media/YouTube](Surge/Media/YouTube.list) | `DOMAIN-SUFFIX,googlevideo.com` | [support.google.com](https://support.google.com/a/answer/6214622?hl=en) | 管理员清单只覆盖部分入口，视频播放和头像请求需要进一步核对。 |
| D | [Media/YouTube](Surge/Media/YouTube.list) | `DOMAIN,yt3.ggpht.com` | [support.google.com](https://support.google.com/a/answer/6214622?hl=en) | 管理员清单只覆盖部分入口，视频播放和头像请求需要进一步核对。 |
| E | [Social/Discord](Surge/Social/Discord.list) | `DOMAIN-SUFFIX,discordcdn.com` | [docs.discord.com](https://docs.discord.com/developers/reference) | 官方文档列出 cdn.discordapp.com，未确认另一个独立后缀。 |
| F | [Game/Blizzard](Surge/Game/Blizzard.list) | `DOMAIN-SUFFIX,blzstatic.com` | [www.blizzard.com](https://www.blizzard.com) | 暴雪首页使用多种资源域，未确认这一后缀仍在使用。 |
| F | [Game/SteamCommunity](Surge/Game/SteamCommunity.list) | `DOMAIN,avatars.steamstatic.com` | [steamcommunity.com](https://steamcommunity.com) | 已见带 fastly 的主机，不能据此推定无 fastly 的旧名称仍在用。 |
| F | [Game/SteamCommunity](Surge/Game/SteamCommunity.list) | `DOMAIN,community.steamstatic.com` | [steamcommunity.com](https://steamcommunity.com) | 已见带 fastly 的主机，不能据此推定无 fastly 的旧名称仍在用。 |
| F | [Game/SteamShared](Surge/Game/SteamShared.list) | `DOMAIN,steamcdn-a.akamaihd.net` | [help.steampowered.com](https://help.steampowered.com/en/faqs/view/2EA8-4D75-DA21-31EB) | 官方材料提及共享 CDN，不能推断具体主机的现行用途。 |
| F | [Game/SteamStore](Surge/Game/SteamStore.list) | `DOMAIN,store.steamstatic.com` | [store.steampowered.com](https://store.steampowered.com) | 商店已见 store.fastly.steamstatic.com，未找到旧主机的独立依据。 |
