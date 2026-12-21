# FlowAtlas

独立整理、零第三方规则导入的 **Surge 分流规则库**。所有域名与服务 IP 均按服务商官方文档、公开 CIDR 清单或实测 HTTPS / DoH 响应逐条核对留档；地区 IP 由 APNIC 官方分配报告自动生成。订阅文件不内置策略名。配置生成器中的策略是可修改的示例。

[在线检索与复制（Pages）](https://luke-lab666.github.io/FlowAtlas/) · [Releases 下载](https://github.com/Luke-Lab666/FlowAtlas/releases) · [聚合目录](BUNDLES.md) · [主库目录](CATALOG.md) · [来源依据](SOURCES.md) · [维护与校验](MAINTENANCE.md) · [变更记录](CHANGELOG.md)

---

## 规则体系一览

所有派生视图与在线检索页均以仓库规则文件为唯一数据源自动构建，禁止手工维护副本。

| 视图 | 目录与索引 | Surge 格式 | 定位与适用场景 |
| --- | --- | --- | --- |
| **聚合包** | [Bundles/](Bundles/) · [BUNDLES.md](BUNDLES.md) | `DOMAIN-SET` / `RULE-SET` | 按生态全家桶或业务场景合并去重、折叠相邻 IP；日常订阅首选 |
| **主库服务** | [Surge/](Surge/) · [CATALOG.md](CATALOG.md) | `RULE-SET` | 按 23 类业务收录各应用与网站的完整第一方域名及带 `no-resolve` 的官方服务 IP |
| **业务细分** | [Specific/](Specific/) · [SPECIFIC.md](SPECIFIC.md) | `RULE-SET` | 按需拆出下载、API、登录、推送、音视频与云端接口等功能模块，便于给子功能单独配策略 |
| **地区 IP** | [Regions/](Regions/) · [说明](Regions/README.md) | `RULE-SET` | APNIC 8 地区分协议（v4/v6）及合并单文件 `CC.list`，按登记地区划分 |

---

## 快速使用

[选包与导出](https://luke-lab666.github.io/FlowAtlas/#planner) · [迁移规则](https://luke-lab666.github.io/FlowAtlas/#migrate) · [流量回放](https://luke-lab666.github.io/FlowAtlas/#trace) · [版本差异](https://luke-lab666.github.io/FlowAtlas/#versions)

**第一次配置**　从组合示例起步，填写自己的策略名。把 DNS、推送和需要独立分流的服务放在大范围包前面。点击「窄范围优先」后复核实际目标，必要时撤销排序。

**已有配置**　先在迁移页粘贴 [Rule] 正文。工具只替换可识别的 FlowAtlas 地址，不请求私人订阅，不移除未知行。预览后点「用结果回放」并导入本机的请求样本。对同一组规则还可以选择旧目录，单独对照版本变化。未知前置规则可能影响策略时，结果显示「无法确定」。请勿粘贴密钥、节点或完整配置。

**查看变化**　打开版本差异，查看相对旧快照的新增、修改和移除文件。需要锁定部署范围时在生成器中选择完整提交 SHA。两套目录的行数不代表实际请求命中比例，建议结合回放结果决定是否迁移。

**[打开 Surge 配置生成器](https://luke-lab666.github.io/FlowAtlas/#planner)** · 选择服务，填写本机已有的策略名，输入域名或目标 IP 检查先匹配哪一条。可复制完整规则行、下载片段，或在本机粘贴旧规则正文比较覆盖。试算只覆盖已选条目，无法模拟 SNI、HTTP Host、进程、模块和 DNS 查询。不要粘贴含密钥或节点的完整配置。

- **统一出口**　直接订阅完整版。需要让 Gemini 和 YouTube 走不同策略时，把它们放在 Google 之前，避免 Google 的共享根后缀先命中。
- **精细分流**　Apple、Google、Microsoft、GitHub、Developer 可用下表的 `-Scoped` 版本。这些文件保留主库原有的精确域名和后缀，省略额外的根后缀扩展。精细版的规则行可能更多，覆盖范围反而更小。通常与完整版二选一。
- **Apple 下载与服务分开**　把 TestFlight、AppleNews、Podcasts 与 Apple-CDN 放在 AppStore、AppleCore、AppleMusic 和 Apple 聚合包之前。Apple-CDN 仅覆盖三组静态资源，避免接管账户认证和系统更新。完整示例见生成器的「Apple 服务」。
- **稳定订阅**　Pages 和 Raw main 随仓库更新，也可在生成器中选择固定提交。导出不附加 [Rule] 标题与 FINAL，粘贴到现有规则区时保留自己的个人例外和兜底。审计方法见[回放与验证记录](docs/audits/AUDIT-18.md)。

1. **检索与获取地址**：打开 [FlowAtlas 在线目录](https://luke-lab666.github.io/FlowAtlas/) 可跨全部视图搜索服务名、域名、网段或单个 IP 地址，一键复制对应格式的订阅 URL。
2. **区分规则格式（不可混用）**：
   - `Bundles/DomainSet/*.list` 为纯域名格式（`host` / `.suffix`），仅用于 Surge `DOMAIN-SET`。
   - 其余全部 `.list` 文件（含规则类型前缀或官方服务 IP）仅用于 Surge `RULE-SET`。
3. **版本固定与离线校验**：Pages 镜像与 GitHub Raw 随 `main` 自动更新。如需固定快照，将 Raw URL 中的 `/main/` 替换为完整提交 SHA 或已存在的发布标签，或从 [Releases](https://github.com/Luke-Lab666/FlowAtlas/releases) 下载压缩包并校验 `SHA256SUMS`。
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

由 [tools/bundles.json](tools/bundles.json) 及独立官方 IP 源自动编译，自动去重、吸收冗余主机并折叠相邻 IP 网段。聚合包共 42 份 `RULE-SET`、33 份纯域名 `DOMAIN-SET`（100% 覆盖全部主库服务），完整清单与实际匹配交集见 [BUNDLES.md](BUNDLES.md)。

| 分组 | 聚合包（点击查看 `RULE-SET`，纯域名包同时提供同名 `DOMAIN-SET`） |
| --- | --- |
| **生态全家桶（14）** | [OpenAI](Bundles/RuleSet/OpenAI.list) · [Claude](Bundles/RuleSet/Claude.list) · [Gemini](Bundles/RuleSet/Gemini.list) · [Apple](Bundles/RuleSet/Apple.list)（含 IP） · [Google](Bundles/RuleSet/Google.list) · [Microsoft](Bundles/RuleSet/Microsoft.list) · [GitHub](Bundles/RuleSet/GitHub.list) · [Steam](Bundles/RuleSet/Steam.list) · [Telegram](Bundles/RuleSet/Telegram.list)（含 IP） · [Disney](Bundles/RuleSet/Disney.list) · [Hulu](Bundles/RuleSet/Hulu.list) · [YouTube](Bundles/RuleSet/YouTube.list) · [WeChat](Bundles/RuleSet/WeChat.list) · [Alibaba](Bundles/RuleSet/Alibaba.list) |
| **独立服务 IP（4）** | [APNs-IP](Bundles/RuleSet/APNs-IP.list) · [Telegram-IP](Bundles/RuleSet/Telegram-IP.list) · [Google-IP](Bundles/RuleSet/Google-IP.list) · [ChatGPT-Voice-IP](Bundles/RuleSet/ChatGPT-Voice-IP.list) |
| **精细范围与共享资源（6）** | [Apple-CDN](Bundles/RuleSet/Apple-CDN.list) · [Apple-Scoped](Bundles/RuleSet/Apple-Scoped.list) · [Google-Scoped](Bundles/RuleSet/Google-Scoped.list) · [Microsoft-Scoped](Bundles/RuleSet/Microsoft-Scoped.list) · [GitHub-Scoped](Bundles/RuleSet/GitHub-Scoped.list) · [Developer-Scoped](Bundles/RuleSet/Developer-Scoped.list) |
| **业务聚合 · 海外与通用（14）** | [AI](Bundles/RuleSet/AI.list) · [AI-Global](Bundles/RuleSet/AI-Global.list) · [Streaming-Global](Bundles/RuleSet/Streaming-Global.list) · [Social-Global](Bundles/RuleSet/Social-Global.list)（含 IP） · [Developer](Bundles/RuleSet/Developer.list) · [Game-Global](Bundles/RuleSet/Game-Global.list) · [Cloud-Global](Bundles/RuleSet/Cloud-Global.list) · [Productivity-Global](Bundles/RuleSet/Productivity-Global.list) · [Knowledge](Bundles/RuleSet/Knowledge.list) · [Finance-Global](Bundles/RuleSet/Finance-Global.list) · [Shopping-Global](Bundles/RuleSet/Shopping-Global.list) · [SpeedTest](Bundles/RuleSet/SpeedTest.list) · [Life-Global](Bundles/RuleSet/Life-Global.list) · [Network-DNS](Bundles/RuleSet/Network-DNS.list)（含 IP） |
| **业务聚合 · 国内（4）** | [China-Direct](Bundles/RuleSet/China-Direct.list)（汇总国内服务，沿用历史文件名，不指定策略） · [AI-CN](Bundles/RuleSet/AI-CN.list) · [Streaming-CN](Bundles/RuleSet/Streaming-CN.list) · [Game-CN](Bundles/RuleSet/Game-CN.list) |

> 四个独立服务 IP 包与 `Apple`、`Apple-Scoped`、`Telegram`、`Social-Global`、`Network-DNS` 含官方服务 IP，仅提供 `RULE-SET`。其他聚合包同时提供独立的 `Bundles/DomainSet/*.list`。

---

### 独立 IP 怎么用

已有 Apple 或 Telegram 完整包的用户通常无需重复订阅对应的 IP 包。Google-IP 不会自动加入 Google。若启用，请把 DNS 服务放在它前面，否则地址可能优先命中 Google。ChatGPT-Voice-IP 仅判断目的地址，无法单独判断端口、应用或业务。所有独立 IP 规则均带 no-resolve，应用在地址直连请求或之前已得到 IP 的场景。

```ini
RULE-SET,https://luke-lab666.github.io/FlowAtlas/lists/Bundles/RuleSet/Network-DNS.list,<DNS策略>
RULE-SET,https://luke-lab666.github.io/FlowAtlas/lists/Bundles/RuleSet/APNs-IP.list,<推送策略>,no-resolve
RULE-SET,https://luke-lab666.github.io/FlowAtlas/lists/Bundles/RuleSet/Telegram-IP.list,<Telegram策略>,no-resolve
RULE-SET,https://luke-lab666.github.io/FlowAtlas/lists/Bundles/RuleSet/ChatGPT-Voice-IP.list,<语音策略>,no-resolve
RULE-SET,https://luke-lab666.github.io/FlowAtlas/lists/Bundles/RuleSet/Google-IP.list,<Google策略>,no-resolve
```

## 主库服务分类

**726 份文件 · 4251 条规则**　[主库原文链接](CATALOG.md) · [来源依据](SOURCES.md) · [第十四阶段全库复查](docs/audits/AUDIT-14.md) · [完整仓库 ZIP](https://github.com/Luke-Lab666/FlowAtlas/archive/refs/heads/main.zip)

| 分类 | 文件 | 规则 | 代表服务 |
| --- | ---: | ---: | --- |
| [AI](Surge/AI) | 90 | 210 | [ChatGPT](Surge/AI/ChatGPT.list)、[Claude](Surge/AI/Claude.list)、[GitHub Copilot](Surge/AI/GitHubCopilot.list) |
| [Apple](Surge/Apple) | 14 | 221 | [Apple Intelligence](Surge/Apple/AppleIntelligence.list)、[App Store](Surge/Apple/AppStore.list)、[Push (APNs)](Surge/Apple/Push.list) |
| [Google](Surge/Google) | 22 | 558 | [Drive](Surge/Google/Drive.list)、[Meet](Surge/Google/Meet.list)、[FCM](Surge/Google/FCM.list) |
| [Microsoft](Surge/Microsoft) | 18 | 206 | [OneDrive](Surge/Microsoft/OneDrive.list)、[Teams](Surge/Microsoft/Teams.list)、[SharePoint](Surge/Microsoft/SharePoint.list) |
| [流媒体](Surge/Media) | 69 | 417 | [YouTube](Surge/Media/YouTube.list)、[Netflix](Surge/Media/Netflix.list)、[Disney+](Surge/Media/DisneyPlus.list) |
| [音乐与音频](Surge/Music) | 20 | 51 | [酷狗](Surge/Music/Kugou.list)、[喜马拉雅](Surge/Music/Ximalaya.list)、[Bandcamp](Surge/Music/Bandcamp.list) |
| [社交](Surge/Social) | 27 | 244 | [Discord](Surge/Social/Discord.list)、[Telegram](Surge/Social/Telegram.list)、[WeChat](Surge/Social/WeChat.list) |
| [开发](Surge/Developer) | 48 | 346 | [GitHub](Surge/Developer/GitHub.list)、[Docker](Surge/Developer/Docker.list)、[PyPI](Surge/Developer/PyPI.list) |
| [游戏](Surge/Game) | 51 | 278 | [Steam 商店](Surge/Game/SteamStore.list)、[HoYoverse](Surge/Game/HoYoverse.list)、[米哈游国服](Surge/Game/MiHoYo.list) |
| [办公](Surge/Productivity) | 22 | 146 | [Notion](Surge/Productivity/Notion.list)、[Slack](Surge/Productivity/Slack.list)、[Figma](Surge/Productivity/Figma.list) |
| [知识与教育](Surge/Knowledge) | 8 | 25 | [Wikipedia](Surge/Knowledge/Wikipedia.list)、[arXiv](Surge/Knowledge/Arxiv.list)、[Coursera](Surge/Knowledge/Coursera.list) |
| [国内服务](Surge/China) | 38 | 326 | [Baidu](Surge/China/Baidu.list)、[铁路 12306](Surge/China/ChinaRail.list)、[高德地图](Surge/China/AMap.list) |
| [金融与支付](Surge/Finance) | 27 | 119 | [Alipay](Surge/Finance/Alipay.list)、[WeChatPay](Surge/Finance/WeChatPay.list)、[Stripe](Surge/Finance/Stripe.list) |
| [购物](Surge/Shopping) | 24 | 183 | [Taobao](Surge/Shopping/Taobao.list)、[JD](Surge/Shopping/JD.list)、[Amazon](Surge/Shopping/Amazon.list) |
| [云计算](Surge/Cloud) | 22 | 363 | [Aliyun](Surge/Cloud/Aliyun.list)、[AWS](Surge/Cloud/AWS.list)、[Cloudflare](Surge/Cloud/Cloudflare.list) |
| [网络测速](Surge/SpeedTest) | 12 | 19 | [Ookla](Surge/SpeedTest/Ookla.list)、[Cloudflare](Surge/SpeedTest/Cloudflare.list)、[Fast](Surge/SpeedTest/Fast.list) |
| [DNS 与时间服务](Surge/Network) | 13 | 79 | [AliDNS](Surge/Network/AliDNS.list)、[Cloudflare DNS](Surge/Network/CloudflareDNS.list)、[Google DNS](Surge/Network/GoogleDNS.list) |
| [公共交通与用车](Surge/Transit) | 50 | 100 | [港铁](Surge/Transit/MTR.list)、[货拉拉](Surge/Transit/Huolala.list)、[Uber](Surge/Transit/Uber.list) |
| [航空与航班](Surge/Airlines) | 35 | 55 | [中国国航](Surge/Airlines/AirChina.list)、[东方航空](Surge/Airlines/ChinaEastern.list)、[国泰航空](Surge/Airlines/Cathay.list) |
| [旅行与住宿](Surge/Travel) | 27 | 115 | [去哪儿](Surge/Travel/Qunar.list)、[飞猪](Surge/Travel/Fliggy.list)、[Booking.com](Surge/Travel/Booking.list) |
| [餐饮与外卖](Surge/Food) | 25 | 72 | [盒马](Surge/Food/Hema.list)、[Uber Eats](Surge/Food/UberEats.list)、[DoorDash](Surge/Food/DoorDash.list) |
| [快递与物流](Surge/Logistics) | 28 | 54 | [中通快递](Surge/Logistics/ZTO.list)、[京东物流](Surge/Logistics/JDL.list)、[DHL](Surge/Logistics/DHL.list) |
| [政务与公共服务](Surge/PublicService) | 36 | 64 | [国家政务服务平台](Surge/PublicService/GovernmentServices.list)、[国家税务总局](Surge/PublicService/TaxCN.list)、[香港天文台](Surge/PublicService/HKO.list) |

<details>
<summary>保留历史路径的服务索引（生活服务与音乐）</summary>

- **国内生活服务（保留在 `Surge/China/`）**：[铁路 12306](Surge/China/ChinaRail.list)、[滴滴](Surge/China/DiDi.list)、[携程](Surge/China/Ctrip.list)、[美团](Surge/China/Meituan.list)、[大众点评](Surge/China/Dianping.list)、[饿了么](Surge/China/Eleme.list)、[顺丰](Surge/China/SFExpress.list)、[菜鸟](Surge/China/Cainiao.list)。
- **音乐服务（保留在 `Apple/` 与 `Media/`）**：[Apple Music](Surge/Apple/AppleMusic.list)、[QQ 音乐](Surge/Media/QQMusic.list)、[网易云音乐](Surge/Media/NetEaseMusic.list)、[Spotify](Surge/Media/Spotify.list)、[SoundCloud](Surge/Media/SoundCloud.list)、[Tidal](Surge/Media/Tidal.list)、[Deezer](Surge/Media/Deezer.list)。

</details>

---

## 业务细分

细分目录共 63 份文件、365 条规则，从已补证主库中按需拆出独立功能模块（如大文件更新/下载 CDN、实时语音/推送、企业与个人认证、开发者 API、云存储/模型推理端点），独立打包且不计入主库总数。使用时需排在对应主库或聚合包之前，完整清单见 [SPECIFIC.md](SPECIFIC.md)。

Apple 可独立订阅 [TestFlight](Specific/Apple/TestFlight.list) · [AppleNews](Specific/Apple/AppleNews.list) · [Podcasts](Specific/Apple/Podcasts.list) · [Books](Specific/Apple/Books.list) · [ApplePay](Specific/Apple/ApplePay.list) · [AppVerification](Specific/Apple/AppVerification.list) · [FindMy](Specific/Apple/FindMy.list)。

<details>
<summary>展开 9 类业务细分目录统计</summary>

| 分类 | 细分模块 | 规则数 | 示例 |
| --- | ---: | ---: | --- |
| [Apple](SPECIFIC.md#apple) | 15 | 51 | [App Store 下载](Specific/Apple/AppStoreDownload.list)、[系统更新下载](Specific/Apple/UpdateDownload.list)、[iCloud 专用代理](Specific/Apple/PrivateRelay.list) |
| [Google](SPECIFIC.md#google) | 6 | 26 | [Drive 下载](Specific/Google/DriveDownload.list)、[FCM 推送](Specific/Google/FCMDelivery.list)、[Android OTA](Specific/Google/AndroidOTA.list) |
| [Microsoft](SPECIFIC.md#microsoft) | 5 | 19 | [Entra ID 企业登录](Specific/Microsoft/EntraSignIn.list)、[Exchange Online](Specific/Microsoft/ExchangeOnline.list)、[更新分发](Specific/Microsoft/EdgeDelivery.list) |
| [云服务](SPECIFIC.md#云服务) | 6 | 196 | [AWS 对象存储](Specific/Cloud/AWSS3.list)、[AWS Bedrock 模型接口](Specific/Cloud/AWSBedrockRuntime.list)、[阿里云 OSS](Specific/Cloud/AliyunOSS.list) |
| [Developer](SPECIFIC.md#developer) | 4 | 16 | [GitHub API](Specific/Developer/GitHubAPI.list)、[Release 与大文件下载](Specific/Developer/GitHubDownloads.list)、[Packages 仓库](Specific/Developer/GitHubPackages.list) |
| [AI](SPECIFIC.md#ai) | 7 | 15 | [OpenAI API](Specific/AI/OpenAIAPI.list)、[Claude API](Specific/AI/ClaudeAPI.list)、[Hugging Face 权重 CDN](Specific/AI/HuggingFaceCDN.list) |
| [流媒体与音乐](SPECIFIC.md#流媒体与音乐) | 8 | 16 | [YouTube 视频流 CDN](Specific/Media/YouTubeVideoCDN.list)、[哔哩哔哩 CDN](Specific/Media/BilibiliCDN.list)、[Spotify CDN](Specific/Media/SpotifyCDN.list) |
| [游戏](SPECIFIC.md#游戏) | 6 | 13 | [Roblox 对局与语音](Specific/Game/RobloxGameplay.list)、[Xbox Live](Specific/Game/XboxLive.list)、[战网下载](Specific/Game/BlizzardDownload.list) |
| [社交通讯](SPECIFIC.md#社交通讯) | 6 | 13 | [企业微信](Specific/Social/WeChatWork.list)、[Discord 语音](Specific/Social/DiscordVoice.list)、[Telegram 下载与 CDN](Specific/Social/TelegramDownload.list) |

</details>

---

## 地区 IP 规则

<!-- regions -->
数据来自 [APNIC 分配报告 20261221](https://ftp.apnic.net/stats/apnic/delegated-apnic-20261221)。代码表示登记分配地区，不能据此确定服务器位置。仅统计 APNIC 这份报告所列地址。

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

- **匹配规则**：`DOMAIN` 仅匹配精确主机；`DOMAIN-SUFFIX` 匹配根域及全部层级子域。`hf.space`、`bitbucket.io`、`notion.site`、`oraclecloud.com`、`atlassian.net` 等后缀会覆盖客户与租户自建站点，按需搭配 [业务细分](SPECIFIC.md) 或自选单主机规则。
- **官方服务 IP**：主库中的 [Apple Push (APNs)](Surge/Apple/Push.list)、[Telegram](Surge/Social/Telegram.list) 与五大公共 DNS（[AliDNS](Surge/Network/AliDNS.list)、[Cloudflare](Surge/Network/CloudflareDNS.list)、[Google](Surge/Network/GoogleDNS.list)、[Quad9](Surge/Network/Quad9.list)、[AdGuard DNS](Surge/Network/AdGuardDNS.list)）均含第一方官方 IP 网段且统一自带 `no-resolve`。
- **生态拆分说明**：多业务共享域独立归档（例如 `disney-plus.net` 归入 [DisneyShared](Surge/Media/DisneyShared.list)，由 [Disney](Bundles/RuleSet/Disney.list) 与 [Hulu](Bundles/RuleSet/Hulu.list) 共同引用；ChatGPT / Auth / API 合并于 [OpenAI](Bundles/RuleSet/OpenAI.list)）。国内/海外双域服务已拆分为独立文件，避免误入 `*-Global` 聚合包。
- **零第三方溯源**：主库当前 4251 条规则有[来源记录](SOURCES.md)（0 条待补证），历次调整与历史审计归档见 [REVIEW.md](REVIEW.md) 与 [docs/audits/](docs/audits/)。[v1.0.0 起已通过 Surge 官方解析器语法检查](docs/audits/AUDIT-12.md)，本轮复查有 13 个既有精确主机在核对环境中未取得公网地址，详见[全库复查记录](docs/audits/AUDIT-14.md)和[逐服务对照表](docs/audits/AUDIT-14-services.csv)。

### 本地工具

基础检查使用 Python 标准库。策略对比额外使用 Node.js，版本差异读取本地 Git 历史。

```sh
python3 tools/history.py v2.1.1 HEAD > changes.json
python3 tools/surge_trace.py requests.json --before old.conf --after new.conf --report local-diff.json
python3 tools/surge_trace.py requests.json --before rules.txt --after rules.txt --base v2.2.0
python3 tools/boundaries.py --online
python3 tools/check.py                       # 离线校验格式、重复项、父域/IP 重叠与来源一致性
python3 tools/audit.py                       # 全视图边界与归属审计
python3 tools/build.py --refresh             # 从主库重新编译聚合包并刷新全部索引
python3 tools/surge_trace.py <导出日志路径>    # 本地离线回放 Surge 请求日志，定位漏网域名与同应用分裂
```

---

[来源索引](SOURCES.md) · [复核记录](REVIEW.md) · [维护与打包](MAINTENANCE.md) · [历史核验归档](docs/audits/) · [变更记录](CHANGELOG.md) · [MIT License](LICENSE)
