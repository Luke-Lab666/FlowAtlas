# FlowAtlas

独立整理、零第三方规则导入的 **Surge 分流规则库**。所有域名与服务 IP 均按服务商官方文档、公开 CIDR 清单或实测 HTTPS 响应逐条核对留档；地区 IP 由 APNIC 官方分配报告生成。不含广告过滤、策略名称或连接建议。

[在线浏览与检索（Pages）](https://luke-lab666.github.io/FlowAtlas/) · [发布与下载](https://github.com/Luke-Lab666/FlowAtlas/releases) · [聚合规则目录](BUNDLES.md) · [第十三阶段核验](docs/audits/AUDIT-13.md) · [变更记录](CHANGELOG.md)

## 怎么选与怎么用

1. **按场景直接引用（推荐）**：打开 [在线检索站](https://luke-lab666.github.io/FlowAtlas/) 或 [聚合规则目录](BUNDLES.md)，直接用 **8～12 条** `DOMAIN-SET` / `RULE-SET` 搭完日常分流；纯域名聚合包优先用 `DOMAIN-SET`，含官方服务 IP 的聚合包用 `RULE-SET`。规则文件同时提供 **Pages 镜像（默认）**（`https://luke-lab666.github.io/FlowAtlas/lists/...`）与 **GitHub Raw（备选）**（`https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/...`），均由仓库规则文件自动构建。
2. **一键导入 Surge 模块或复制规则**：在 [GitHub Pages](https://luke-lab666.github.io/FlowAtlas/) 按分类或关键词搜索，一键导入自动生成的 `.sgmodule` 模块（启用时将 `policy` 改为你自己的策略组名），或复制单条规则、整份规则与引用行。
3. **固定版本或离线使用**：GitHub Raw 订阅可将链接中的 `/main/` 替换为发布标签（例如 `/v1.1.0/`）；离线使用可在 [Releases](https://github.com/Luke-Lab666/FlowAtlas/releases) 下载对应 ZIP 并用 `SHA256SUMS` 校验。

## 目录导航

| 路径 | 用途 | 适用场景 |
| --- | --- | --- |
| [Bundles/](Bundles/) · [目录](BUNDLES.md) | 生态全家桶与策略组聚合包（`RuleSet/` 与 `DomainSet/`） | 日常主力订阅，覆盖全部主库服务且自动去重 |
| [Surge/](Surge/) · [目录](CATALOG.md) | 按 23 类服务划分的原子规则（含 `no-resolve` 官方服务 IP） | 需要精确挑选单个服务时引用 |
| [Exact/](Exact/) · [目录](EXACT.md) | 严格单主机版（仅 `DOMAIN`，自动派生） | 不希望通配后缀误伤同域其他业务时使用 |
| [Specific/](Specific/) · [目录](SPECIFIC.md) | 业务细分主机（登录、下载、推流、API 等，仅 `DOMAIN`） | 置于主库/聚合包之前，为单一子功能单独指派策略 |
| [Regions/](Regions/) · [说明](Regions/README.md) | APNIC 8 地区 IPv4 / IPv6 与合并版 `CC.list` | 放在域名规则之后，按登记地区做直连或分流兜底 |
| [Modules/](Modules/) | 自动编译的 Surge `.sgmodule` 一键导入模块（随 Pages 同步发布） | 在线一键导入或扫码导入 Surge，启用时将 `policy` 改为你的策略组名 |
| [site/](site/) · [tools/](tools/) | GitHub Pages 前端源码与全标准库校验/构建/抓包回放脚本 | 本地校验、刷新索引、构建 Pages 与回放 Surge 日志 |
| 核验与溯源文档 | [SOURCES.md](SOURCES.md)、[REVIEW.md](REVIEW.md)、[MAINTENANCE.md](MAINTENANCE.md)、[CHANGELOG.md](CHANGELOG.md) 及 [docs/audits/](docs/audits/) 历史核验归档、[LICENSE](LICENSE) | 查阅每条规则的第一方出处、过时/未解析标注与历史审计 |

## 订阅目录

| 目录 | 匹配范围 |
| --- | --- |
| [聚合版](BUNDLES.md) | 生态全家桶与策略组聚合，同时提供 `RULE-SET` 与纯域名 `DOMAIN-SET` |
| [主库](CATALOG.md) | 按服务划分，包含精确域名、域名后缀与第一方官方服务 IP（`no-resolve`） |
| [精确版](EXACT.md) | 按服务汇总明确列出的主机，仅含 `DOMAIN` |
| [细分版](SPECIFIC.md) | 单独列出登录、下载等具体业务主机，仅含 `DOMAIN` |
| [地区 IP](CATALOG.md#apnic) | 按 APNIC 登记地区提供 IPv4、IPv6 及 v4+v6 合并网段 |

目录中的「原文」链接指向 main 分支的纯文本文件。带规则类型的文件适用于 Surge 的 `RULE-SET`；`Bundles/DomainSet/` 下的纯域名文件适用于 Surge 原生 `DOMAIN-SET`，二者不可混用。如需固定快照，可将链接中的 `/main/` 替换为发布标签（例如 `/v1.1.0/`）。主库、聚合版、精确版和细分版的匹配范围有重叠。

## 聚合规则包

[聚合规则目录与原文链接](BUNDLES.md)由 [tools/bundles.json](tools/bundles.json) 从主库已补证规则自动编译，自动去重、吸收冗余主机并稳定排序。聚合包共 32 份 `RULE-SET`、29 份纯域名 `DOMAIN-SET`。

- **生态全家桶**：[OpenAI](Bundles/RuleSet/OpenAI.list)（合入 ChatGPT + Auth + API + 官网）、[Claude](Bundles/RuleSet/Claude.list)、[Gemini](Bundles/RuleSet/Gemini.list)、[Apple](Bundles/RuleSet/Apple.list)、[Google](Bundles/RuleSet/Google.list)、[Microsoft](Bundles/RuleSet/Microsoft.list)、[GitHub](Bundles/RuleSet/GitHub.list)、[Steam](Bundles/RuleSet/Steam.list)、[Telegram](Bundles/RuleSet/Telegram.list)、[Disney](Bundles/RuleSet/Disney.list)、[Hulu](Bundles/RuleSet/Hulu.list)、[YouTube](Bundles/RuleSet/YouTube.list)、[WeChat](Bundles/RuleSet/WeChat.list)、[Alibaba](Bundles/RuleSet/Alibaba.list)。
- **策略组聚合**：[AI-Global](Bundles/RuleSet/AI-Global.list)、[AI-CN](Bundles/RuleSet/AI-CN.list)、[Streaming-Global](Bundles/RuleSet/Streaming-Global.list)、[Streaming-CN](Bundles/RuleSet/Streaming-CN.list)、[Social-Global](Bundles/RuleSet/Social-Global.list)、[Developer](Bundles/RuleSet/Developer.list)、[Game-Global](Bundles/RuleSet/Game-Global.list)、[Game-CN](Bundles/RuleSet/Game-CN.list)、[Cloud-Global](Bundles/RuleSet/Cloud-Global.list)、[Productivity-Global](Bundles/RuleSet/Productivity-Global.list)、[Knowledge](Bundles/RuleSet/Knowledge.list)、[Finance-Global](Bundles/RuleSet/Finance-Global.list)、[Shopping-Global](Bundles/RuleSet/Shopping-Global.list)、[SpeedTest](Bundles/RuleSet/SpeedTest.list)、[Life-Global](Bundles/RuleSet/Life-Global.list)、[China-Direct](Bundles/RuleSet/China-Direct.list)、[Network-DNS](Bundles/RuleSet/Network-DNS.list)（主库全部 683 份服务文件实现 100% 聚合覆盖）。

### 互斥组合与日常推荐顺序（10 条以内）

> **避免重复叠加（减少规则集遍历与内存占用）**：
> - 订阅了 **`China-Direct`** 后，**不要再叠加 `Streaming-CN`、`AI-CN`、`Game-CN`**（`China-Direct` 已完整包含三者）。
> - 订阅了 **`AI-Global`** 后，**无需再叠加 `OpenAI`、`Claude`、`Gemini`**（仅当你希望为其中某一家单独指定不同策略组时，将该生态包放在 `AI-Global` 之前）。
> - 订阅了 **`Social-Global`** 后，**无需再叠加 `Telegram`**（前者已包含折叠后的 Telegram 官方 IP 段与域名）。
> - **地区 IP 兜底**：一键导入的 `Modules/Regions/APNIC/*.sgmodule`（含 `CN*.sgmodule`）因模块规则排在主配置之前，已**默认附带 `no-resolve`** 以免提前触发本地 DNS；若要对未命中域名做国内 IP 兜底直连，请将不带 `no-resolve` 的 `CN.list` 写在主配置 `[Rule]` 末尾。

以下 **10 条日常主力组合** 按优先级与命中热度排序，**默认使用 Pages 镜像**（`https://luke-lab666.github.io/FlowAtlas/lists/...`），如需切换 **GitHub Raw（备选）**，只需把前缀 `https://luke-lab666.github.io/FlowAtlas/lists/` 替换为 `https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/`；策略名请按你的配置自行替换：

```ini
[Rule]
# 1. 需要单独指定策略的细分规则放最前（可选，按需增减）
RULE-SET,https://luke-lab666.github.io/FlowAtlas/lists/Specific/Apple/SystemRecovery.list,DIRECT

# 2. 高频海外纯域名聚合包（DOMAIN-SET；以下与下方 China-Direct 互斥无重叠）
DOMAIN-SET,https://luke-lab666.github.io/FlowAtlas/lists/Bundles/DomainSet/AI-Global.list,PROXY_AI
DOMAIN-SET,https://luke-lab666.github.io/FlowAtlas/lists/Bundles/DomainSet/Streaming-Global.list,PROXY_MEDIA
DOMAIN-SET,https://luke-lab666.github.io/FlowAtlas/lists/Bundles/DomainSet/Developer.list,PROXY
DOMAIN-SET,https://luke-lab666.github.io/FlowAtlas/lists/Bundles/DomainSet/Game-Global.list,PROXY_GAME

# 3. 含第一方官方服务 IP 的聚合包用 RULE-SET（文件内 IP 行已附带 no-resolve 且相邻网段已折叠）
RULE-SET,https://luke-lab666.github.io/FlowAtlas/lists/Bundles/RuleSet/Social-Global.list,PROXY

# 4. 跨区生态（按自身网络习惯选 DIRECT 或代理策略组）
DOMAIN-SET,https://luke-lab666.github.io/FlowAtlas/lists/Bundles/DomainSet/Apple.list,DIRECT
DOMAIN-SET,https://luke-lab666.github.io/FlowAtlas/lists/Bundles/DomainSet/Microsoft.list,DIRECT

# 5. 国内直连总包（已含 Streaming-CN / AI-CN / Game-CN，请勿重复叠加）
DOMAIN-SET,https://luke-lab666.github.io/FlowAtlas/lists/Bundles/DomainSet/China-Direct.list,DIRECT

# 6. 地区 IP 放主配置 [Rule] 末尾：国内兜底直连可省 no-resolve；境外地区加 no-resolve
RULE-SET,https://luke-lab666.github.io/FlowAtlas/lists/Regions/APNIC/CN.list,DIRECT

# GitHub Raw 备选前缀示例：
# DOMAIN-SET,https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/AI-Global.list,PROXY_AI
```

## 域名规则

**683 份文件 · 2472 条规则**　[主库原文链接](CATALOG.md) · [第十三阶段核验](docs/audits/AUDIT-13.md) · [域名依据](SOURCES.md) · [完整仓库 ZIP](https://github.com/Luke-Lab666/FlowAtlas/archive/refs/heads/main.zip)

| 分类 | 文件 | 规则 | 示例 |
| --- | ---: | ---: | --- |
| [AI](Surge/AI) | 72 | 245 | [ChatGPT](Surge/AI/ChatGPT.list)、[Claude](Surge/AI/Claude.list)、[GitHub Copilot](Surge/AI/GitHubCopilot.list) |
| [Apple](Surge/Apple) | 35 | 120 | [Apple Intelligence](Surge/Apple/AppleIntelligence.list)、[Siri](Surge/Apple/Siri.list)、[系统更新](Surge/Apple/SoftwareUpdate.list) |
| [Google](Surge/Google) | 24 | 81 | [Drive](Surge/Google/Drive.list)、[Meet](Surge/Google/Meet.list)、[FCM](Surge/Google/FCM.list) |
| [Microsoft](Surge/Microsoft) | 22 | 100 | [OneDrive](Surge/Microsoft/OneDrive.list)、[Teams](Surge/Microsoft/Teams.list)、[SharePoint](Surge/Microsoft/SharePoint.list) |
| [流媒体](Surge/Media) | 68 | 215 | [YouTube](Surge/Media/YouTube.list)、[Netflix](Surge/Media/Netflix.list) |
| [音乐与音频](Surge/Music) | 20 | 76 | [酷狗](Surge/Music/Kugou.list)、[喜马拉雅](Surge/Music/Ximalaya.list)、[Bandcamp](Surge/Music/Bandcamp.list) |
| [社交](Surge/Social) | 27 | 106 | [Discord](Surge/Social/Discord.list)、[Telegram](Surge/Social/Telegram.list) |
| [开发](Surge/Developer) | 23 | 206 | [GitHub](Surge/Developer/GitHub.list)、[Docker](Surge/Developer/Docker.list) |
| [游戏](Surge/Game) | 51 | 142 | [Steam 商店](Surge/Game/SteamStore.list)、[Steam 社区](Surge/Game/SteamCommunity.list) |
| [办公](Surge/Productivity) | 12 | 34 | [Notion](Surge/Productivity/Notion.list)、[Slack](Surge/Productivity/Slack.list) |
| [知识与教育](Surge/Knowledge) | 8 | 11 | [Wikipedia](Surge/Knowledge/Wikipedia.list)、[arXiv](Surge/Knowledge/Arxiv.list) |
| [国内服务](Surge/China) | 28 | 98 | [Baidu](Surge/China/Baidu.list)、[ChinaRail](Surge/China/ChinaRail.list)、[AMap](Surge/China/AMap.list) |
| [金融与支付](Surge/Finance) | 26 | 106 | [Alipay](Surge/Finance/Alipay.list)、[WeChatPay](Surge/Finance/WeChatPay.list)、[Stripe](Surge/Finance/Stripe.list) |
| [购物](Surge/Shopping) | 24 | 126 | [Taobao](Surge/Shopping/Taobao.list)、[JD](Surge/Shopping/JD.list)、[Amazon](Surge/Shopping/Amazon.list) |
| [云计算](Surge/Cloud) | 22 | 100 | [Aliyun](Surge/Cloud/Aliyun.list)、[AWS](Surge/Cloud/AWS.list)、[Cloudflare](Surge/Cloud/Cloudflare.list) |
| [网络测速](Surge/SpeedTest) | 12 | 36 | [Ookla](Surge/SpeedTest/Ookla.list)、[Cloudflare](Surge/SpeedTest/Cloudflare.list)、[Fast](Surge/SpeedTest/Fast.list) |
| [DNS 与时间服务](Surge/Network) | 11 | 51 | [AliDNS](Surge/Network/AliDNS.list)、[Google Time](Surge/Network/GoogleTime.list)、[NTP Pool](Surge/Network/NTPPool.list) |
| [公共交通与用车](Surge/Transit) | 49 | 150 | [港铁](Surge/Transit/MTR.list)、[JR 东日本](Surge/Transit/JREast.list)、[优步](Surge/Transit/Uber.list) |
| [航空与航班](Surge/Airlines) | 35 | 113 | [中国国航](Surge/Airlines/AirChina.list)、[东方航空](Surge/Airlines/ChinaEastern.list)、[国泰航空](Surge/Airlines/Cathay.list) |
| [旅行与住宿](Surge/Travel) | 24 | 109 | [去哪儿](Surge/Travel/Qunar.list)、[飞猪](Surge/Travel/Fliggy.list)、[Booking.com](Surge/Travel/Booking.list) |
| [餐饮与外卖](Surge/Food) | 25 | 69 | [盒马](Surge/Food/Hema.list)、[Uber Eats](Surge/Food/UberEats.list)、[DoorDash](Surge/Food/DoorDash.list) |
| [快递与物流](Surge/Logistics) | 29 | 85 | [中通快递](Surge/Logistics/ZTO.list)、[京东物流](Surge/Logistics/JDL.list)、[DHL](Surge/Logistics/DHL.list) |
| [政务与公共服务](Surge/PublicService) | 36 | 93 | [国家政务服务平台](Surge/PublicService/GovernmentServices.list)、[国家税务总局](Surge/PublicService/TaxCN.list)、[香港天文台](Surge/PublicService/HKO.list) |

部分生活服务已经收录在国内服务分类，保留原有路径。可按业务查找 [铁路 12306](Surge/China/ChinaRail.list)、[滴滴](Surge/China/DiDi.list)、[携程](Surge/China/Ctrip.list)、[美团](Surge/China/Meituan.list)、[大众点评](Surge/China/Dianping.list)、[饿了么](Surge/China/Eleme.list)、[顺丰](Surge/China/SFExpress.list) 和 [菜鸟](Surge/China/Cainiao.list)。[生活服务细分目录](SPECIFIC.md#life)另列订票、酒店、外卖和物流查询等主机。

原有音乐文件保留在原路径，包含 [Apple Music](Surge/Apple/AppleMusic.list)、[QQ 音乐](Surge/Media/QQMusic.list)、[网易云音乐](Surge/Media/NetEaseMusic.list)、[Spotify](Surge/Media/Spotify.list)、[SoundCloud](Surge/Media/SoundCloud.list)、[Tidal](Surge/Media/Tidal.list) 和 [Deezer](Surge/Media/Deezer.list)。

## 精确主机规则

[精确版目录与原文链接](EXACT.md)按服务列出已核对的具体主机。精确版共 682 份文件、2749 个主机，只含 `DOMAIN`，与主库分开统计。每份文件合并该服务的已补证精确规则、细分主机和[补充主机](tools/exact_hosts.csv)，并按字典序稳定排序。

例如 [Notion 精确版](Exact/Productivity/Notion.list)包含 www.notion.so 和 api.notion.com，未列出的 notion.site 站点不会命中。[Steam 下载](Surge/Game/SteamDownload.list)使用动态节点，仅保留主库后缀版。[第十阶段复核](docs/audits/AUDIT-10.md)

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

| 地区代码 | IPv4 网段 | IPv6 网段 | 合并版（v4+v6） |
| --- | ---: | ---: | ---: |
| CN | [5,497](Regions/APNIC/CN-IPv4.list) | [2,016](Regions/APNIC/CN-IPv6.list) | [7,513](Regions/APNIC/CN.list) |
| HK | [2,513](Regions/APNIC/HK-IPv4.list) | [719](Regions/APNIC/HK-IPv6.list) | [3,232](Regions/APNIC/HK.list) |
| MO | [30](Regions/APNIC/MO-IPv4.list) | [11](Regions/APNIC/MO-IPv6.list) | [41](Regions/APNIC/MO.list) |
| TW | [731](Regions/APNIC/TW-IPv4.list) | [312](Regions/APNIC/TW-IPv6.list) | [1,043](Regions/APNIC/TW.list) |
| JP | [3,149](Regions/APNIC/JP-IPv4.list) | [647](Regions/APNIC/JP-IPv6.list) | [3,796](Regions/APNIC/JP.list) |
| KR | [992](Regions/APNIC/KR-IPv4.list) | [137](Regions/APNIC/KR-IPv6.list) | [1,129](Regions/APNIC/KR.list) |
| SG | [1,642](Regions/APNIC/SG-IPv4.list) | [443](Regions/APNIC/SG-IPv6.list) | [2,085](Regions/APNIC/SG.list) |
| AU | [5,591](Regions/APNIC/AU-IPv4.list) | [1,656](Regions/APNIC/AU-IPv6.list) | [7,247](Regions/APNIC/AU.list) |
| 合计 | 20,145 | 5,941 | 26,086 |
<!-- /regions -->

分协议文件仅包含 `IP-CIDR` 或 `IP-CIDR6`，合并版（如 `CN.list`）按先 v4 后 v6 合并。文件内不硬编码 `no-resolve`，请在 Surge `RULE-SET` 行尾按场景控制是否跳过本地 DNS 解析。[来源与生成说明](Regions/README.md) · [数据清单](Regions/APNIC/manifest.json)

## 匹配范围

- `Surge/` 主库以实战可用为导向，覆盖官网入口、已核验的裸域跳转、厂商专属静态资源后缀与第一方官方服务 IP（如 [Telegram](Surge/Social/Telegram.list) 与四大公共 DNS，文件内均附带 `no-resolve`）。严格单主机需求请使用 [精确版](EXACT.md)。
- 新增生活服务规则按具体主机匹配。例如京东物流 api.jdl.com 和京东购物 www.jd.com 分列。政务服务只收录列出的站点，不会匹配整个 gov.cn 后缀。Uber 和 Uber Eats 等服务可能共用账号主机，无法通过域名区分同一主机上的订单和支付操作。
- 测速文件覆盖已核对的入口和接口，动态分配的测速节点可能不在其中（例如 Fast.com 的实际测速数据流经 Netflix OCA）。
- 微信支付文件收录 pay.wechatpay.cn 和 gtimg.wechatpay.cn。pay.weixin.qq.com 仍由微信后缀覆盖，另列[微信支付入口](Specific/Social/WeChatPay.list)。金融文件只按主机名分类，不能识别交易内容。
- `DOMAIN` 只匹配指定主机。`DOMAIN-SUFFIX` 匹配指定域名本身及其所有层级的子域。
- 每份原子文件覆盖该服务的一组规则；登录、共享资源和第三方依赖可能分属其他文件，建议日常优先订阅[聚合版](BUNDLES.md)。
- 例如，ChatGPT 客户端入口、OpenAI 身份认证和 API 分列在 [ChatGPT](Surge/AI/ChatGPT.list)、[OpenAI-Auth](Surge/AI/OpenAI-Auth.list) 和 [OpenAI-API](Surge/AI/OpenAI-API.list)，完整组合见 [OpenAI 聚合包](Bundles/RuleSet/OpenAI.list)。
- Hulu 也使用 `disney-plus.net`，该规则已从 DisneyPlus 移入 [DisneyShared](Surge/Media/DisneyShared.list)，完整播放聚合见 [Disney](Bundles/RuleSet/Disney.list) 与 [Hulu](Bundles/RuleSet/Hulu.list)。其他范围变动详见[调整记录](REVIEW.md#原规则调整)。

## 来源与验证

首版依据模型已有知识整理，后续按服务商官方资料逐条核对。未导入或转换第三方分流规则库。主库当前 2472 条规则有[来源记录](SOURCES.md)，包括官方文档、官方 CIDR 清单、服务入口、HTTPS 跳转实测、页面引用、资源对照及公开 DNS 别名。[待补证记录](REVIEW.md#待补证)保留历次复核结论。来源能说明主机与服务有关，不能证明后缀下所有子域都属于同一业务。[v1.0.0 已通过 Surge 官方解析器语法检查](docs/audits/AUDIT-12.md)，第十三阶段实测与聚合扩展见[核验记录](docs/audits/AUDIT-13.md)，尚未在 Surge 真机逐项验证。

[第十一阶段](docs/audits/AUDIT-11.md)移出了 8 条缺少业务依据的规则。4 个有官方依据的主机仍未取得地址，保留在主库和精确版。旧版本改动见[变更记录](CHANGELOG.md)。

在仓库根目录运行 `python3 tools/check.py` 可离线检查格式、重复项、父域与 IP 重叠，以及来源索引与规则文件的一致性。使用 `python3 tools/surge_trace.py <你的 Surge 导出日志>` 可在本地离线回放真实请求日志，定位漏网域名和同应用策略分裂。

[维护、打包与验证](MAINTENANCE.md) · [变更记录](CHANGELOG.md)
