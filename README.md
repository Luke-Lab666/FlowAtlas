# FlowAtlas

Surge 分流规则库，包含按服务划分的域名规则和独立的[地区 IP 规则](#地区-ip-规则)。不含广告过滤、策略名称或连接建议。

[发布与下载](https://github.com/Luke-Lab666/FlowAtlas/releases) · [v1.0.0 核验记录](AUDIT-12.md) · [变更记录](CHANGELOG.md)

## 订阅目录

| 目录 | 匹配范围 |
| --- | --- |
| [主库](CATALOG.md) | 按服务划分，包含精确域名和域名后缀 |
| [精确版](EXACT.md) | 按服务汇总明确列出的主机 |
| [细分版](SPECIFIC.md) | 单独列出登录、下载等具体业务主机 |
| [地区 IP](CATALOG.md#apnic) | 按 APNIC 登记地区分别列出 IPv4、IPv6 网段 |

目录中的「原文」链接指向 main 分支的纯文本文件，适用于 Surge 的 `RULE-SET`。文件中保留规则类型，不能按 `DOMAIN-SET` 读取。主库、精确版和细分版的匹配范围有重叠。

## 域名规则

**682 份文件 · 2067 条规则**　[主库原文链接](CATALOG.md) · [全库复核](AUDIT-11.md) · [域名依据](SOURCES.md) · [完整仓库 ZIP](https://github.com/Luke-Lab666/FlowAtlas/archive/refs/heads/main.zip)

| 分类 | 文件 | 规则 | 示例 |
| --- | ---: | ---: | --- |
| [AI](Surge/AI) | 72 | 194 | [ChatGPT](Surge/AI/ChatGPT.list)、[Claude](Surge/AI/Claude.list)、[GitHub Copilot](Surge/AI/GitHubCopilot.list) |
| [Apple](Surge/Apple) | 35 | 119 | [Apple Intelligence](Surge/Apple/AppleIntelligence.list)、[Siri](Surge/Apple/Siri.list)、[系统更新](Surge/Apple/SoftwareUpdate.list) |
| [Google](Surge/Google) | 24 | 77 | [Drive](Surge/Google/Drive.list)、[Meet](Surge/Google/Meet.list)、[FCM](Surge/Google/FCM.list) |
| [Microsoft](Surge/Microsoft) | 22 | 99 | [OneDrive](Surge/Microsoft/OneDrive.list)、[Teams](Surge/Microsoft/Teams.list)、[SharePoint](Surge/Microsoft/SharePoint.list) |
| [流媒体](Surge/Media) | 68 | 179 | [YouTube](Surge/Media/YouTube.list)、[Netflix](Surge/Media/Netflix.list) |
| [音乐与音频](Surge/Music) | 20 | 57 | [酷狗](Surge/Music/Kugou.list)、[喜马拉雅](Surge/Music/Ximalaya.list)、[Bandcamp](Surge/Music/Bandcamp.list) |
| [社交](Surge/Social) | 27 | 84 | [Discord](Surge/Social/Discord.list)、[Telegram](Surge/Social/Telegram.list) |
| [开发](Surge/Developer) | 23 | 204 | [GitHub](Surge/Developer/GitHub.list)、[Docker](Surge/Developer/Docker.list) |
| [游戏](Surge/Game) | 51 | 119 | [Steam 商店](Surge/Game/SteamStore.list)、[Steam 社区](Surge/Game/SteamCommunity.list) |
| [办公](Surge/Productivity) | 12 | 30 | [Notion](Surge/Productivity/Notion.list)、[Slack](Surge/Productivity/Slack.list) |
| [知识与教育](Surge/Knowledge) | 8 | 11 | [Wikipedia](Surge/Knowledge/Wikipedia.list)、[arXiv](Surge/Knowledge/Arxiv.list) |
| [国内服务](Surge/China) | 27 | 80 | [Baidu](Surge/China/Baidu.list)、[ChinaRail](Surge/China/ChinaRail.list)、[AMap](Surge/China/AMap.list) |
| [金融与支付](Surge/Finance) | 26 | 87 | [Alipay](Surge/Finance/Alipay.list)、[WeChatPay](Surge/Finance/WeChatPay.list)、[Stripe](Surge/Finance/Stripe.list) |
| [购物](Surge/Shopping) | 24 | 93 | [Taobao](Surge/Shopping/Taobao.list)、[JD](Surge/Shopping/JD.list)、[Amazon](Surge/Shopping/Amazon.list) |
| [云计算](Surge/Cloud) | 22 | 81 | [Aliyun](Surge/Cloud/Aliyun.list)、[AWS](Surge/Cloud/AWS.list)、[Cloudflare](Surge/Cloud/Cloudflare.list) |
| [网络测速](Surge/SpeedTest) | 12 | 32 | [Ookla](Surge/SpeedTest/Ookla.list)、[Cloudflare](Surge/SpeedTest/Cloudflare.list)、[Fast](Surge/SpeedTest/Fast.list) |
| [DNS 与时间服务](Surge/Network) | 11 | 32 | [AliDNS](Surge/Network/AliDNS.list)、[Google Time](Surge/Network/GoogleTime.list)、[NTP Pool](Surge/Network/NTPPool.list) |
| [公共交通与用车](Surge/Transit) | 49 | 123 | [港铁](Surge/Transit/MTR.list)、[JR 东日本](Surge/Transit/JREast.list)、[优步](Surge/Transit/Uber.list) |
| [航空与航班](Surge/Airlines) | 35 | 92 | [中国国航](Surge/Airlines/AirChina.list)、[东方航空](Surge/Airlines/ChinaEastern.list)、[国泰航空](Surge/Airlines/Cathay.list) |
| [旅行与住宿](Surge/Travel) | 24 | 84 | [去哪儿](Surge/Travel/Qunar.list)、[飞猪](Surge/Travel/Fliggy.list)、[Booking.com](Surge/Travel/Booking.list) |
| [餐饮与外卖](Surge/Food) | 25 | 47 | [盒马](Surge/Food/Hema.list)、[Uber Eats](Surge/Food/UberEats.list)、[DoorDash](Surge/Food/DoorDash.list) |
| [快递与物流](Surge/Logistics) | 29 | 68 | [中通快递](Surge/Logistics/ZTO.list)、[京东物流](Surge/Logistics/JDL.list)、[DHL](Surge/Logistics/DHL.list) |
| [政务与公共服务](Surge/PublicService) | 36 | 75 | [国家政务服务平台](Surge/PublicService/GovernmentServices.list)、[国家税务总局](Surge/PublicService/TaxCN.list)、[香港天文台](Surge/PublicService/HKO.list) |

部分生活服务已经收录在国内服务分类，保留原有路径。可按业务查找 [铁路 12306](Surge/China/ChinaRail.list)、[滴滴](Surge/China/DiDi.list)、[携程](Surge/China/Ctrip.list)、[美团](Surge/China/Meituan.list)、[大众点评](Surge/China/Dianping.list)、[饿了么](Surge/China/Eleme.list)、[顺丰](Surge/China/SFExpress.list) 和 [菜鸟](Surge/China/Cainiao.list)。[生活服务细分目录](SPECIFIC.md#life)另列订票、酒店、外卖和物流查询等主机。

原有音乐文件保留在原路径，包含 [Apple Music](Surge/Apple/AppleMusic.list)、[QQ 音乐](Surge/Media/QQMusic.list)、[网易云音乐](Surge/Media/NetEaseMusic.list)、[Spotify](Surge/Media/Spotify.list)、[SoundCloud](Surge/Media/SoundCloud.list)、[Tidal](Surge/Media/Tidal.list) 和 [Deezer](Surge/Media/Deezer.list)。

## 精确主机规则

[精确版目录与原文链接](EXACT.md)按服务列出已核对的具体主机。精确版共 681 份文件、2359 个主机，只含 `DOMAIN`，与主库分开统计。每份文件合并该服务的已补证精确规则、细分主机和[补充主机](tools/exact_hosts.csv)。

例如 [Notion 精确版](Exact/Productivity/Notion.list)包含 www.notion.so 和 api.notion.com，未列出的 notion.site 站点不会命中。[Steam 下载](Surge/Game/SteamDownload.list)使用动态节点，仅保留主库后缀版。[第十阶段复核](AUDIT-10.md)

## 可选细分规则

[服务细分目录](SPECIFIC.md)列出可单独匹配的主机，包括 [Spotify 登录](Specific/Music/SpotifyAuth.list)、[Xbox 多人会话](Specific/Game/XboxSessions.list)、[英雄联盟下载](Specific/Game/LeagueDownload.list)、[Twitch 播放列表](Specific/Media/TwitchPlayback.list) 和 [DeepSeek API](Specific/AI/DeepSeekAPI.list)。细分目录共 355 份文件、505 条精确规则，独立打包，不计入主库总数。

| 服务 | 细分文件 | 精确规则 | 示例 |
| --- | ---: | ---: | --- |
| [游戏](SPECIFIC.md#游戏) | 50 | 58 | [Steam 安装包](Specific/Game/SteamInstaller.list)、[PS5 更新](Specific/Game/PS5Update.list)、[Roblox 语音接口](Specific/Game/RobloxVoice.list) |
| [流媒体](SPECIFIC.md#流媒体) | 57 | 66 | [哔哩哔哩播放授权](Specific/Media/BilibiliDRM.list)、[虎牙 HLS](Specific/Media/HuyaHLS.list)、[YouTube 直播推流](Specific/Media/YouTubeUpload.list) |
| [开发](SPECIFIC.md#developer) | 10 | 61 | [GitHub API](Specific/Developer/GitHubAPI.list)、[发布附件](Specific/Developer/GitHubReleases.list)、[工作流调度](Specific/Developer/GitHubActionsControl.list) |
| [社交通讯](SPECIFIC.md#social) | 39 | 52 | [Signal 通话转发](Specific/Social/SignalSFU.list)、[Discord 事件网关](Specific/Social/DiscordGateway.list)、[Telegram 机器人](Specific/Social/TelegramBots.list) |
| [AI](SPECIFIC.md#ai) | 57 | 65 | [OpenAI API](Specific/AI/OpenAIAPI.list)、[Claude 控制台](Specific/AI/ClaudeConsole.list)、[硅基流动国内接口](Specific/AI/SiliconFlowAPI.list) |
| [音乐与音频](SPECIFIC.md#音乐与音频) | 8 | 18 | [Spotify 登录](Specific/Music/SpotifyAuth.list)、[SoundCloud 播放器](Specific/Music/SoundCloudPlayer.list) |
| [生活服务](SPECIFIC.md#life) | 48 | 54 | [携程酒店](Specific/Life/CtripHotels.list)、[美团外卖](Specific/Life/MeituanDelivery.list)、[日本邮便查件](Specific/Life/JapanPostTracking.list) |
| [Apple](SPECIFIC.md#apple) | 29 | 43 | [更新下载](Specific/Apple/UpdateDownload.list)、[系统恢复](Specific/Apple/SystemRecovery.list)、[推送接口](Specific/Apple/APNsProduction.list) |
| [Google](SPECIFIC.md#google) | 30 | 44 | [Drive 下载](Specific/Google/DriveDownload.list)、[Drive 导出](Specific/Google/DriveExport.list)、[消息长连接](Specific/Google/FCMDelivery.list) |
| [Microsoft](SPECIFIC.md#microsoft) | 27 | 44 | [设备登录](Specific/Microsoft/DeviceSignIn.list)、[密码重置](Specific/Microsoft/PasswordReset.list)、[Edge 更新分发](Specific/Microsoft/EdgeDelivery.list) |

部分主机承载多种业务。通话、对局和直播中动态分配的服务器可能不在表内。同一主机下的不同请求路径也无法用域名规则区分。

Surge 按顺序匹配。若原文件排在对应细分文件之前，原文件的精确规则或后缀会先命中。例如，Drive 下载和导出主机都在 Drive 原文件中。细分文件仅提取各自的主机，原订阅范围不变。

## 地区 IP 规则

<!-- regions -->
数据来自 [APNIC 分配报告 20261220](https://ftp.apnic.net/stats/apnic/delegated-apnic-20261220)。代码表示登记分配地区，不能据此确定服务器位置。仅统计 APNIC 这份报告所列地址。

| 地区代码 | IPv4 网段 | IPv6 网段 |
| --- | ---: | ---: |
| CN | [5,497](Regions/APNIC/CN-IPv4.list) | [2,016](Regions/APNIC/CN-IPv6.list) |
| HK | [2,513](Regions/APNIC/HK-IPv4.list) | [719](Regions/APNIC/HK-IPv6.list) |
| MO | [30](Regions/APNIC/MO-IPv4.list) | [11](Regions/APNIC/MO-IPv6.list) |
| TW | [731](Regions/APNIC/TW-IPv4.list) | [312](Regions/APNIC/TW-IPv6.list) |
| JP | [3,149](Regions/APNIC/JP-IPv4.list) | [647](Regions/APNIC/JP-IPv6.list) |
| KR | [992](Regions/APNIC/KR-IPv4.list) | [137](Regions/APNIC/KR-IPv6.list) |
| SG | [1,642](Regions/APNIC/SG-IPv4.list) | [443](Regions/APNIC/SG-IPv6.list) |
| AU | [5,591](Regions/APNIC/AU-IPv4.list) | [1,656](Regions/APNIC/AU-IPv6.list) |
| 合计 | 20,145 | 5,941 |
<!-- /regions -->

每个文件仅包含 `IP-CIDR` 或 `IP-CIDR6`。地区间不合并，不包含域名规则。[来源与生成说明](Regions/README.md) · [数据清单](Regions/APNIC/manifest.json)

## 匹配范围

- 新增生活服务规则按具体主机匹配。例如京东物流 api.jdl.com 和京东购物 www.jd.com 分列。政务服务只收录列出的站点，不会匹配整个 gov.cn 后缀。Uber 和 Uber Eats 等服务可能共用账号主机，无法通过域名区分同一主机上的订单和支付操作。
- DNS 和时间服务文件只匹配可见的主机名。直接使用 IP 地址的请求可能无法命中。游戏会话、启动器、下载和播放器入口只覆盖列出的主机，无法据此识别所有对局、动态下载节点或音视频流。
- 国内服务、金融与支付、购物、云计算和网络测速按精确主机匹配。比如 www.amazon.com 属于购物，aws.amazon.com 属于云计算。测速文件覆盖已核对的入口和接口，动态分配的测速节点可能不在其中。
- 微信支付文件收录 pay.wechatpay.cn 和 gtimg.wechatpay.cn。pay.weixin.qq.com 仍由微信后缀覆盖，另列[微信支付入口](Specific/Social/WeChatPay.list)。金融文件只按主机名分类，不能识别交易内容。
- `DOMAIN` 只匹配指定主机。`DOMAIN-SUFFIX` 匹配指定域名本身及其所有层级的子域。
- 每份文件覆盖该服务的一组域名。登录、共享资源和第三方依赖可能分属其他文件或未收录。共用同一主机的不同 URL 路径无法用这两种规则区分。
- 例如，ChatGPT 客户端入口、OpenAI 身份认证和 API 分列在 [ChatGPT](Surge/AI/ChatGPT.list)、[OpenAI-Auth](Surge/AI/OpenAI-Auth.list) 和 [OpenAI-API](Surge/AI/OpenAI-API.list)。
- Hulu 也使用 `disney-plus.net`，该规则已从 DisneyPlus 移入 [DisneyShared](Surge/Media/DisneyShared.list)。其他范围变动详见[调整记录](REVIEW.md#原规则调整)。

## 来源与验证

首版依据模型已有知识整理，后续按服务商官方资料逐条核对。未导入或转换第三方分流规则库。主库当前 2067 条规则有[来源记录](SOURCES.md)，包括官方文档、服务入口、页面引用、跳转、资源对照及公开 DNS 别名。[待补证记录](REVIEW.md#待补证)保留历次复核结论。来源能说明主机与服务有关，不能证明后缀下所有子域都属于同一业务。[v1.0.0 已通过 Surge 官方解析器语法检查](AUDIT-12.md)，尚未在 Surge 真机验证。

[第十一阶段](AUDIT-11.md)移出了 8 条缺少业务依据的规则。4 个有官方依据的主机仍未取得地址，保留在主库和精确版。旧版本改动见[变更记录](CHANGELOG.md)。

在仓库根目录运行 `python3 tools/check.py` 可离线检查格式、重复项、父域覆盖，以及来源索引、待补证清单与规则文件的一致性。检查不访问网络，无法判断域名是否仍在使用。

[维护、打包与验证](MAINTENANCE.md) · [变更记录](CHANGELOG.md)
