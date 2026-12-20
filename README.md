# FlowAtlas

独立整理、零第三方规则导入的 **Surge 分流规则库**。所有域名与服务 IP 均按服务商官方文档、公开 CIDR 清单或实测 HTTPS / DoH 响应逐条核对留档；地区 IP 由 APNIC 官方分配报告自动生成。不含广告过滤、预设策略名或连接建议。

[在线检索与复制（Pages）](https://luke-lab666.github.io/FlowAtlas/) · [Releases 下载](https://github.com/Luke-Lab666/FlowAtlas/releases) · [聚合目录](BUNDLES.md) · [主库目录](CATALOG.md) · [来源依据](SOURCES.md) · [维护与校验](MAINTENANCE.md) · [变更记录](CHANGELOG.md)

---

## 规则体系一览

所有派生视图与在线检索页均以仓库规则文件为唯一数据源自动构建，禁止手工维护副本。

| 视图 | 目录与索引 | Surge 格式 | 定位与适用场景 |
| --- | --- | --- | --- |
| **聚合包** | [Bundles/](Bundles/) · [BUNDLES.md](BUNDLES.md) | `DOMAIN-SET` / `RULE-SET` | 按生态全家桶或业务场景合并去重、折叠相邻 IP；日常订阅首选 |
| **主库服务** | [Surge/](Surge/) · [CATALOG.md](CATALOG.md) | `RULE-SET` | 按 23 类业务划分原子规则，含精确主机、后缀与带 `no-resolve` 的官方服务 IP |
| **精确主机版** | [Exact/](Exact/) · [EXACT.md](EXACT.md) | `RULE-SET` | 仅含 `DOMAIN`（严格单主机，自动派生），避免后缀波及同域租户或子业务 |
| **可选细分版** | [Specific/](Specific/) · [SPECIFIC.md](SPECIFIC.md) | `RULE-SET` | 单独提取登录、下载、推流、API 等具体业务主机（仅 `DOMAIN`） |
| **地区 IP** | [Regions/](Regions/) · [说明](Regions/README.md) | `RULE-SET` | APNIC 8 地区分协议（v4/v6）及合并单文件 `CC.list`，按登记地区划分 |

---

## 快速使用

1. **检索与获取地址**：打开 [FlowAtlas 在线目录](https://luke-lab666.github.io/FlowAtlas/) 可跨全部视图搜索服务名、域名、网段或单个 IP 地址，一键复制对应格式的订阅 URL。
2. **区分规则格式（不可混用）**：
   - `Bundles/DomainSet/*.list` 为纯域名格式（`host` / `.suffix`），仅用于 Surge `DOMAIN-SET`。
   - 其余全部 `.list` 文件（含规则类型前缀或官方服务 IP）仅用于 Surge `RULE-SET`。
3. **版本固定与离线校验**：Pages 镜像与 GitHub Raw 随 `main` 自动更新。如需固定快照，将 Raw URL 中的 `/main/` 替换为发布标签（例如 `/v1.1.2/`），或从 [Releases](https://github.com/Luke-Lab666/FlowAtlas/releases) 下载压缩包并校验 `SHA256SUMS`。
4. **顺序与交集**：同一请求命中多个规则文件时，Surge 按 `[Rule]` 顺序取首个匹配。细分版需排在对应主库/聚合包之前；地区 IP 建议放 `[Rule]` 末尾按需附加 `no-resolve`。聚合包重叠关系见 [聚合包交集](BUNDLES.md#聚合包交集)。

```ini
[Rule]
# 1. 纯域名聚合包使用 DOMAIN-SET（独立纯域名文件，更省内存）
DOMAIN-SET,https://luke-lab666.github.io/FlowAtlas/lists/Bundles/DomainSet/OpenAI.list,<你的策略>

# 2. 含官方服务 IP 的聚合包或主库原子文件使用 RULE-SET（文件内 IP 已自带 no-resolve）
RULE-SET,https://luke-lab666.github.io/FlowAtlas/lists/Bundles/RuleSet/Apple.list,<你的策略>
RULE-SET,https://luke-lab666.github.io/FlowAtlas/lists/Bundles/RuleSet/Telegram.list,<你的策略>

# 3. 地区 IP 规则按需在行尾附加 no-resolve（仅反映 APNIC 登记地区）
RULE-SET,https://luke-lab666.github.io/FlowAtlas/lists/Regions/APNIC/CN.list,<你的策略>,no-resolve
```

---

## 聚合规则包

由 [tools/bundles.json](tools/bundles.json) 从已补证主库自动编译，自动去重、吸收冗余主机并折叠相邻 IP 网段。聚合包共 32 份 `RULE-SET`、28 份纯域名 `DOMAIN-SET`（100% 覆盖全部主库服务），完整清单与共同来源交集见 [BUNDLES.md](BUNDLES.md)。

| 分组 | 聚合包（点击查看 `RULE-SET`，纯域名包同时提供同名 `DOMAIN-SET`） |
| --- | --- |
| **生态全家桶（14）** | [OpenAI](Bundles/RuleSet/OpenAI.list) · [Claude](Bundles/RuleSet/Claude.list) · [Gemini](Bundles/RuleSet/Gemini.list) · [Apple](Bundles/RuleSet/Apple.list)（含 IP） · [Google](Bundles/RuleSet/Google.list) · [Microsoft](Bundles/RuleSet/Microsoft.list) · [GitHub](Bundles/RuleSet/GitHub.list) · [Steam](Bundles/RuleSet/Steam.list) · [Telegram](Bundles/RuleSet/Telegram.list)（含 IP） · [Disney](Bundles/RuleSet/Disney.list) · [Hulu](Bundles/RuleSet/Hulu.list) · [YouTube](Bundles/RuleSet/YouTube.list) · [WeChat](Bundles/RuleSet/WeChat.list) · [Alibaba](Bundles/RuleSet/Alibaba.list) |
| **业务聚合 · 海外与通用（14）** | [AI](Bundles/RuleSet/AI.list) · [AI-Global](Bundles/RuleSet/AI-Global.list) · [Streaming-Global](Bundles/RuleSet/Streaming-Global.list) · [Social-Global](Bundles/RuleSet/Social-Global.list)（含 IP） · [Developer](Bundles/RuleSet/Developer.list) · [Game-Global](Bundles/RuleSet/Game-Global.list) · [Cloud-Global](Bundles/RuleSet/Cloud-Global.list) · [Productivity-Global](Bundles/RuleSet/Productivity-Global.list) · [Knowledge](Bundles/RuleSet/Knowledge.list) · [Finance-Global](Bundles/RuleSet/Finance-Global.list) · [Shopping-Global](Bundles/RuleSet/Shopping-Global.list) · [SpeedTest](Bundles/RuleSet/SpeedTest.list) · [Life-Global](Bundles/RuleSet/Life-Global.list) · [Network-DNS](Bundles/RuleSet/Network-DNS.list)（含 IP） |
| **业务聚合 · 国内（4）** | [China-Direct](Bundles/RuleSet/China-Direct.list)（汇总国内服务，沿用历史文件名，不指定策略） · [AI-CN](Bundles/RuleSet/AI-CN.list) · [Streaming-CN](Bundles/RuleSet/Streaming-CN.list) · [Game-CN](Bundles/RuleSet/Game-CN.list) |

> `Apple`、`Telegram`、`Social-Global`、`Network-DNS` 包含第一方官方服务 IP，仅提供 `RULE-SET`；其余 28 份纯域名聚合包同时提供独立的 `Bundles/DomainSet/*.list`。

---

## 主库服务分类

**773 份文件 · 3814 条规则**　[主库原文链接](CATALOG.md) · [来源依据](SOURCES.md) · [第十三阶段核验](docs/audits/AUDIT-13.md) · [完整仓库 ZIP](https://github.com/Luke-Lab666/FlowAtlas/archive/refs/heads/main.zip)

| 分类 | 文件 | 规则 | 代表服务 |
| --- | ---: | ---: | --- |
| [AI](Surge/AI) | 90 | 334 | [ChatGPT](Surge/AI/ChatGPT.list)、[Claude](Surge/AI/Claude.list)、[GitHub Copilot](Surge/AI/GitHubCopilot.list) |
| [Apple](Surge/Apple) | 39 | 164 | [Apple Intelligence](Surge/Apple/AppleIntelligence.list)、[App Store](Surge/Apple/AppStore.list)、[Push (APNs)](Surge/Apple/Push.list) |
| [Google](Surge/Google) | 30 | 293 | [Drive](Surge/Google/Drive.list)、[Meet](Surge/Google/Meet.list)、[FCM](Surge/Google/FCM.list) |
| [Microsoft](Surge/Microsoft) | 29 | 179 | [OneDrive](Surge/Microsoft/OneDrive.list)、[Teams](Surge/Microsoft/Teams.list)、[SharePoint](Surge/Microsoft/SharePoint.list) |
| [流媒体](Surge/Media) | 68 | 307 | [YouTube](Surge/Media/YouTube.list)、[Netflix](Surge/Media/Netflix.list)、[Disney+](Surge/Media/DisneyPlus.list) |
| [音乐与音频](Surge/Music) | 20 | 96 | [酷狗](Surge/Music/Kugou.list)、[喜马拉雅](Surge/Music/Ximalaya.list)、[Bandcamp](Surge/Music/Bandcamp.list) |
| [社交](Surge/Social) | 27 | 134 | [Discord](Surge/Social/Discord.list)、[Telegram](Surge/Social/Telegram.list)、[WeChat](Surge/Social/WeChat.list) |
| [开发](Surge/Developer) | 48 | 295 | [GitHub](Surge/Developer/GitHub.list)、[Docker](Surge/Developer/Docker.list)、[PyPI](Surge/Developer/PyPI.list) |
| [游戏](Surge/Game) | 54 | 174 | [Steam 商店](Surge/Game/SteamStore.list)、[HoYoverse](Surge/Game/HoYoverse.list)、[米哈游国服](Surge/Game/MiHoYo.list) |
| [办公](Surge/Productivity) | 22 | 59 | [Notion](Surge/Productivity/Notion.list)、[Slack](Surge/Productivity/Slack.list)、[Figma](Surge/Productivity/Figma.list) |
| [知识与教育](Surge/Knowledge) | 8 | 18 | [Wikipedia](Surge/Knowledge/Wikipedia.list)、[arXiv](Surge/Knowledge/Arxiv.list)、[Coursera](Surge/Knowledge/Coursera.list) |
| [国内服务](Surge/China) | 38 | 241 | [Baidu](Surge/China/Baidu.list)、[铁路 12306](Surge/China/ChinaRail.list)、[高德地图](Surge/China/AMap.list) |
| [金融与支付](Surge/Finance) | 27 | 138 | [Alipay](Surge/Finance/Alipay.list)、[WeChatPay](Surge/Finance/WeChatPay.list)、[Stripe](Surge/Finance/Stripe.list) |
| [购物](Surge/Shopping) | 24 | 178 | [Taobao](Surge/Shopping/Taobao.list)、[JD](Surge/Shopping/JD.list)、[Amazon](Surge/Shopping/Amazon.list) |
| [云计算](Surge/Cloud) | 22 | 364 | [Aliyun](Surge/Cloud/Aliyun.list)、[AWS](Surge/Cloud/AWS.list)、[Cloudflare](Surge/Cloud/Cloudflare.list) |
| [网络测速](Surge/SpeedTest) | 12 | 41 | [Ookla](Surge/SpeedTest/Ookla.list)、[Cloudflare](Surge/SpeedTest/Cloudflare.list)、[Fast](Surge/SpeedTest/Fast.list) |
| [DNS 与时间服务](Surge/Network) | 13 | 71 | [AliDNS](Surge/Network/AliDNS.list)、[Cloudflare DNS](Surge/Network/CloudflareDNS.list)、[Google DNS](Surge/Network/GoogleDNS.list) |
| [公共交通与用车](Surge/Transit) | 50 | 170 | [港铁](Surge/Transit/MTR.list)、[货拉拉](Surge/Transit/Huolala.list)、[Uber](Surge/Transit/Uber.list) |
| [航空与航班](Surge/Airlines) | 35 | 129 | [中国国航](Surge/Airlines/AirChina.list)、[东方航空](Surge/Airlines/ChinaEastern.list)、[国泰航空](Surge/Airlines/Cathay.list) |
| [旅行与住宿](Surge/Travel) | 27 | 132 | [去哪儿](Surge/Travel/Qunar.list)、[飞猪](Surge/Travel/Fliggy.list)、[Booking.com](Surge/Travel/Booking.list) |
| [餐饮与外卖](Surge/Food) | 25 | 77 | [盒马](Surge/Food/Hema.list)、[Uber Eats](Surge/Food/UberEats.list)、[DoorDash](Surge/Food/DoorDash.list) |
| [快递与物流](Surge/Logistics) | 29 | 107 | [中通快递](Surge/Logistics/ZTO.list)、[京东物流](Surge/Logistics/JDL.list)、[DHL](Surge/Logistics/DHL.list) |
| [政务与公共服务](Surge/PublicService) | 36 | 113 | [国家政务服务平台](Surge/PublicService/GovernmentServices.list)、[国家税务总局](Surge/PublicService/TaxCN.list)、[香港天文台](Surge/PublicService/HKO.list) |

<details>
<summary>保留历史路径的服务索引（生活服务与音乐）</summary>

- **国内生活服务（保留在 `Surge/China/`）**：[铁路 12306](Surge/China/ChinaRail.list)、[滴滴](Surge/China/DiDi.list)、[携程](Surge/China/Ctrip.list)、[美团](Surge/China/Meituan.list)、[大众点评](Surge/China/Dianping.list)、[饿了么](Surge/China/Eleme.list)、[顺丰](Surge/China/SFExpress.list)、[菜鸟](Surge/China/Cainiao.list)。
- **音乐服务（保留在 `Apple/` 与 `Media/`）**：[Apple Music](Surge/Apple/AppleMusic.list)、[QQ 音乐](Surge/Media/QQMusic.list)、[网易云音乐](Surge/Media/NetEaseMusic.list)、[Spotify](Surge/Media/Spotify.list)、[SoundCloud](Surge/Media/SoundCloud.list)、[Tidal](Surge/Media/Tidal.list)、[Deezer](Surge/Media/Deezer.list)。

</details>

---

## 精确主机版与可选细分版

- **精确主机版（[EXACT.md](EXACT.md)）**：精确版共 772 份文件、4718 个主机，仅使用 `DOMAIN`（与主库分开统计）。合并各服务已补证精确规则、细分主机和 [补充主机表](tools/exact_hosts.csv)，未列出的子域或托管租户不会命中（[Steam 下载](Surge/Game/SteamDownload.list)为动态节点，仅保留主库后缀版；详见 [第十阶段复核](docs/audits/AUDIT-10.md)）。
- **可选细分版（[SPECIFIC.md](SPECIFIC.md)）**：细分目录共 410 份文件、825 条精确规则，独立提取自已补证主库的单一业务主机（如登录、下载、推流、API），独立打包且不计入主库总数。使用时需排在对应原文件之前。

<details>
<summary>展开 10 类可选细分目录统计</summary>

| 服务 | 细分文件 | 精确规则 | 示例 |
| --- | ---: | ---: | --- |
| [游戏](SPECIFIC.md#游戏) | 53 | 62 | [Steam 安装包](Specific/Game/SteamInstaller.list)、[PS5 更新](Specific/Game/PS5Update.list)、[Roblox 语音接口](Specific/Game/RobloxVoice.list) |
| [流媒体](SPECIFIC.md#流媒体) | 60 | 70 | [哔哩哔哩播放授权](Specific/Media/BilibiliDRM.list)、[虎牙 HLS](Specific/Media/HuyaHLS.list)、[YouTube 直播推流](Specific/Media/YouTubeUpload.list) |
| [开发](SPECIFIC.md#developer) | 22 | 75 | [GitHub API](Specific/Developer/GitHubAPI.list)、[发布附件](Specific/Developer/GitHubReleases.list)、[工作流调度](Specific/Developer/GitHubActionsControl.list) |
| [社交通讯](SPECIFIC.md#social) | 40 | 54 | [Signal 通话转发](Specific/Social/SignalSFU.list)、[Discord 事件网关](Specific/Social/DiscordGateway.list)、[Telegram 机器人](Specific/Social/TelegramBots.list) |
| [AI](SPECIFIC.md#ai) | 60 | 72 | [OpenAI API](Specific/AI/OpenAIAPI.list)、[Claude 控制台](Specific/AI/ClaudeConsole.list)、[硅基流动国内接口](Specific/AI/SiliconFlowAPI.list) |
| [音乐与音频](SPECIFIC.md#音乐与音频) | 10 | 23 | [Spotify 登录](Specific/Music/SpotifyAuth.list)、[SoundCloud 播放器](Specific/Music/SoundCloudPlayer.list) |
| [云服务](SPECIFIC.md#cloud) | 6 | 195 | [AWS 对象存储](Specific/Cloud/AWSS3.list)、[阿里云对象存储](Specific/Cloud/AliyunOSS.list) |
| [生活服务](SPECIFIC.md#life) | 52 | 60 | [携程酒店](Specific/Life/CtripHotels.list)、[美团外卖](Specific/Life/MeituanDelivery.list)、[日本邮便查件](Specific/Life/JapanPostTracking.list) |
| [Apple](SPECIFIC.md#apple) | 32 | 48 | [更新下载](Specific/Apple/UpdateDownload.list)、[系统恢复](Specific/Apple/SystemRecovery.list)、[推送接口](Specific/Apple/APNsProduction.list) |
| [Google](SPECIFIC.md#google) | 42 | 99 | [Drive 下载](Specific/Google/DriveDownload.list)、[Drive 导出](Specific/Google/DriveExport.list)、[消息长连接](Specific/Google/FCMDelivery.list) |
| [Microsoft](SPECIFIC.md#microsoft) | 33 | 67 | [设备登录](Specific/Microsoft/DeviceSignIn.list)、[密码重置](Specific/Microsoft/PasswordReset.list)、[Edge 更新分发](Specific/Microsoft/EdgeDelivery.list) |

</details>

---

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

分协议文件仅含 `IP-CIDR` 或 `IP-CIDR6`，合并版按先 v4 后 v6 合并；文件内不硬编码 `no-resolve`，请在 Surge 引用行尾按需控制。详见 [生成说明](Regions/README.md) 与 [数据清单](Regions/APNIC/manifest.json)。

---

## 匹配边界与来源校验

- **匹配规则**：`DOMAIN` 仅匹配精确主机；`DOMAIN-SUFFIX` 匹配根域及全部层级子域。`hf.space`、`bitbucket.io`、`notion.site`、`oraclecloud.com`、`atlassian.net` 等后缀会覆盖客户与租户自建站点，严格需求请改用 [精确版](EXACT.md)。
- **官方服务 IP**：主库中的 [Apple Push (APNs)](Surge/Apple/Push.list)、[Telegram](Surge/Social/Telegram.list) 与四大公共 DNS（[AliDNS](Surge/Network/AliDNS.list)、[Cloudflare](Surge/Network/CloudflareDNS.list)、[Google](Surge/Network/GoogleDNS.list)、[Quad9](Surge/Network/Quad9.list)）均含第一方官方 IP 网段且统一自带 `no-resolve`。
- **生态拆分说明**：多业务共享域独立归档（例如 `disney-plus.net` 归入 [DisneyShared](Surge/Media/DisneyShared.list)，由 [Disney](Bundles/RuleSet/Disney.list) 与 [Hulu](Bundles/RuleSet/Hulu.list) 共同引用；ChatGPT / Auth / API 合并于 [OpenAI](Bundles/RuleSet/OpenAI.list)）。国内/海外双域服务已拆分为独立文件，避免误入 `*-Global` 聚合包。
- **零第三方溯源**：主库当前 3814 条规则有[来源记录](SOURCES.md)（0 条待补证），历次调整与历史审计归档见 [REVIEW.md](REVIEW.md) 与 [docs/audits/](docs/audits/)。[v1.0.0 起已通过 Surge 官方解析器语法检查](docs/audits/AUDIT-12.md)，本轮复查有 13 个既有精确主机在核对环境中未取得公网地址，详见[全库复查记录](docs/audits/AUDIT-14.md)和[逐服务对照表](docs/audits/AUDIT-14-services.csv)。

### 本地工具（仅依赖 Python 标准库）

```sh
python3 tools/check.py                       # 离线校验格式、重复项、父域/IP 重叠与来源一致性
python3 tools/audit.py                       # 全视图边界与归属审计
python3 tools/build.py --refresh             # 从主库重新编译聚合包、精确版并刷新全部索引
python3 tools/surge_trace.py <导出日志路径>    # 本地离线回放 Surge 请求日志，定位漏网域名与同应用分裂
```

---

[来源索引](SOURCES.md) · [复核记录](REVIEW.md) · [维护与打包](MAINTENANCE.md) · [历史核验归档](docs/audits/) · [变更记录](CHANGELOG.md) · [MIT License](LICENSE)
