# 变更记录

## 自动更新

每日同步官方 IP 数据与上游覆盖对照，有变化才发布。

<!-- auto -->
- 2027-01-02：APNIC 20270102；覆盖矩阵（blackmatrix7 0b6897d、ACL4SSR a901ebd、Loyalsoldier 21a767c）
- 2027-01-01：APNIC 20270101；覆盖矩阵（blackmatrix7 0b6897d、ACL4SSR a901ebd、Loyalsoldier ce630e5）
- 2026-12-31：APNIC 20261231；覆盖矩阵（blackmatrix7 0b6897d、ACL4SSR a901ebd、Loyalsoldier 28beecf）
- 2026-12-30：APNIC 20261230；覆盖矩阵（blackmatrix7 0b6897d、ACL4SSR a901ebd、Loyalsoldier 7dcb349）
- 2026-12-29：APNIC 20261229
- 2026-12-27：APNIC 20261228；覆盖矩阵（blackmatrix7 0b6897d、ACL4SSR a901ebd、Loyalsoldier da2ff54）
- 2026-12-26：APNIC 20261227；覆盖矩阵（blackmatrix7 0b6897d、ACL4SSR c694e7b、Loyalsoldier 4b4c66d）
- 2026-12-26：APNIC 20261226；覆盖矩阵（blackmatrix7 0b6897d、ACL4SSR 5ff7653、Loyalsoldier ce43c18）
- 2026-12-25：APNIC 20261225；覆盖矩阵（blackmatrix7 0b6897d、ACL4SSR 5ff7653、Loyalsoldier 1b17ffb）
- 2026-12-24：APNIC 20261224；覆盖矩阵（blackmatrix7 0b6897d、ACL4SSR 5ff7653、Loyalsoldier 417f78f）
- 2026-12-23：APNIC 20261223；覆盖矩阵（blackmatrix7 0b6897d、ACL4SSR 5ff7653、Loyalsoldier 1a3557f）
- 2026-12-22：APNIC 20261222；覆盖矩阵（blackmatrix7 0b6897d、ACL4SSR 5ff7653、Loyalsoldier eeca96b）
<!-- /auto -->

## v4.0.0 · 按服务重做：结构化源文件、场景聚合、覆盖矩阵与反馈

- 按 13 条固定标准重做分类：726 份文件重排为 1060 份产品级主库与 22 份共享源，4251 条规则每条只归一份。分类表与例外清单经批准后执行，见[分类表](docs/redesign/CLASSIFICATION.md)。
- 新增 [sources/](sources/) 结构化源文件：每个服务一份，每条规则标注作用、来源与依据链接。所有 .list 与 Pages 数据由 `tools/atlas.py` 自动生成。
- 新增 `Rules/`（主库、细分、共享源，RULE-SET 与 DOMAIN-SET 两种格式）和 `Scenes/`（7 个固定场景聚合，互不重叠，等于主库并集）。目录见 [RULES.md](RULES.md)。
- 旧版 888 个地址全部保留，内容与 v3.0.0 逐字节一致，由 `tools/compat.py` 在测试中核对。
- 新增[覆盖矩阵](docs/coverage/MATRIX.md)：对照 blackmatrix7、Loyalsoldier、ACL4SSR，只比较覆盖范围，补缺逐条留据。
- 新增反馈工具：Pages「反馈」页与 `tools/feedback.py`，本地分析 Surge 请求记录，找出走 FINAL 的域名并按标准给出归属。
- Pages 重做：打开即搜索服务和域名，复制引用并标注 RULE-SET / DOMAIN-SET，新手推荐组合整段复制，每服务显示作用与更新时间。移除配置生成器、规则迁移与策略回放。

## v3.0.0 · 规则迁移、流量回放与版本差异

- 新增浏览器本地[规则迁移](https://luke-lab666.github.io/FlowAtlas/#migrate)、[流量回放](https://luke-lab666.github.io/FlowAtlas/#trace)和[版本差异](https://luke-lab666.github.io/FlowAtlas/#versions)。迁移保留策略名、顺序和注释。未知规则标记为无法模拟，第三方订阅地址不会被读取。
- 回放支持 Surge 请求 JSON、JSONL、CSV、文本及命令行输出，按首个命中规则对比新旧出口，提供本地 JSON 报告。命令行和网页共用匹配代码。
- 新增 APNs-IP、Telegram-IP、Google-IP 与 ChatGPT-Voice-IP 四份可选 RULE-SET。现有服务包和 884 条订阅路径保持原范围。生成器支持独立 IP 示例、共享域名提示、细分优先与撤销排序。
- 定期核对 Google 搜索清单与公共后缀。对 DNS 异常先重试，再由另一家解析服务复查，保留既有规则等待核验。
- 对照基线为 v2.2.0 和 v2.1.1，详见[验证记录](docs/audits/AUDIT-18.md)。此版本没有自动修改用户策略、移除服务或替换私人订阅。

## v2.2.0 · Surge 规则试排与精细分流

- 在线目录增加[配置生成器](https://luke-lab666.github.io/FlowAtlas/#planner)。从目录添加服务，试验顺序、查找覆盖关系、对照旧列表，导出 Pages、Raw main 或固定提交的规则片段。仅在当前页面处理输入。
- 严格区分产品关键词与真实域名匹配。支持带端口及路径的主机、IPv6 URL。分享链接移除搜索词，页面地址仅保留 URL 主机。
- 聚合包按编译后的双向覆盖计算交集，展示未共享来源但因后缀扩展而相交的包。新增 Apple-CDN 及五份可选精细版，现有链接继续有效。
- Apple 新增 TestFlight、AppleNews、Podcasts、Books、ApplePay、AppVerification 和 FindMy 细分模块。原主库新增五个精确主机，分别用于测试、新闻资源、查找和两个支付网关。完整 Apple 聚合包已有对应后缀，覆盖范围不变。
- 增加六个精确主机的 DNS 复查提示。避免巡检不完整时关闭提醒，Telegram 网段集合不变时不因行序而改写文件。
- 发布基线为 726 份主库、4,251 条规则、63 份细分、38 份聚合 RULE-SET、33 份聚合 DOMAIN-SET、24 份地区 IP，共 884 份在线列表。详见[审计记录](docs/audits/AUDIT-17.md)。

## v2.1.1 · Google 全球域补全与生态聚合包根后缀升格

- **Google 全球官方域补全与生态全家桶根后缀升格（主库达 4,246 条）**：
  - 依据 Google 官方 `supported_domains` 清单与 Google DoH / 权威 NS 独立核验，补齐全部剩余 **139 个海外 Google 地区搜索 ccTLD**（覆盖全球 186 个非 `.cn` 地区站）及 **58 个** Google 旗下第一方产品与功能域（`bdn.dev`、`floonet.goog`、`googleflights.net`、`crashlytics.com`、`widevine.com`、`google.org`、`google.net`、`google.io`、`gvt5-7/9.com`、`gmodules.com`、`recaptcha.com`、`virustotal.com`、`apigee.com`、`looker.com`、`mandiant.com`、`chronicle.security`、`dialogflow.com`、`firebase.com`、`deepmind.com`、`v8.dev`、`lit.dev` 及 `.google` 品牌域；严格排除停放域、死域、非官方域与广告追踪域）。
  - [tools/bundles.py](tools/bundles.py) 与 [tools/bundles.json](tools/bundles.json) 新增声明式 `promote_suffixes` 根后缀升格机制（内置多租户根域黑名单与来源依据校验）：在不破坏主库原子拆分边界的前提下，编译 `Google`、`Apple`、`Microsoft`、`OpenAI`、`Claude`、`Steam`、`GitHub`（及对应上游策略包 `AI-Global`/`AI`/`Game-Global`/`Developer`）时自动将拆散的自有第一方根域升格为完整 `DOMAIN-SUFFIX`（如 `google.com`/`googleapis.com`/`gstatic.com`/`ggpht.com`/`googleusercontent.com`/`goo.gl`、`apple.com`/`cdn-apple.com`、`microsoft.com`/`live.com`/`office.com`/`windows.com` 等），彻底消除全家桶聚合包的子域遗漏，同时保持纯域名 `DOMAIN-SET` 省内存优势。
  - [site/index.html](site/index.html)、[site/styles.css](site/styles.css) 与 [site/app.js](site/app.js) 补全标准 `color-scheme` 与 `darkreader-lock` 声明，避免 Safari/浏览器强制深色插件误反色浅色模式。

## v2.1.0 · 全库深度发现与独立核验升级

- **全库深度发现与独立核验升级（覆盖 318 份主库服务，净增 +1,176 条规则，主库达 4,038 条）**：
  - 结合第一方官方网络清单（Apple 101555、Microsoft 365 官方端点 JSON）、真实站点 TLS SAN / CSP 响应头 / HTTP 跳转链反查与 Google DoH / 权威 NS / 反停放页独立核验（绝不照抄第三方规则，严格剔除停放域、死域、易主域与非官方域），系统性补齐 22 个服务分类的遗漏域名与静态 CDN：
  - **Apple / Google / Microsoft 三大生态（+235 条、收拢 101 条冗余精确主机）**：补齐 Apple（`apple.co`、`apple.news`、`apple.com.cn`、`aaplimg.com`、`beatsbydre.com`、`appstore.com`、`ls.apple.com`、`me.com`、`mac.com`、`apple-icloud.cn`、`apple-dns.net` 及 Apple Music/TV+/App Store 官方主机）、Google（45 个地区搜索 ccTLD 完整后缀、`android.com`/`googlezip.net`/`chrome.com`/`chromium.org`/`googlemail.com`/`gvt1-3.com`/`1e100.net`/`pki.goog`/`recaptcha.net`/`googlesource.com` 等，不含广告追踪域）与 Microsoft（`microsoftonline.com`、`outlook.com`、`hotmail.com`、`acompli.net`、`msn.com`、`office.net`、`msocdn.com`、`svc.ms`、`sfx.ms`、`1drv.com`、`skypeassets.com`、`lync.com`、`msftconnecttest.com`、`msftncsi.com`、`aka.ms` 等；同步升级 [OutlookPersonal](Specific/Microsoft/OutlookPersonal.list) 细分）。
  - **社交、流媒体与音乐（69 份服务，+225 条）**：补齐 [X](Surge/Social/X.list)（`twittercommunity.com`、`twitpic.com`、`twitterflightschool.com`、`xadsacademy.com`、`twtrdns.net`，剔除 `twimg.co`/`twimg.org`/`tellapart.com`/`twitteroauth.com` 等失效或第三方域）、TikTok（CSP 实测 12 条海外字节 CDN 与 TikTok Shop 域）、Snapchat（`bitmoji.com`/`lensstudio.com`/`snapar.com`）、Pinterest（13 个地区 ccTLD）、Disney+、HBO/Max、DAZN、Crunchyroll、Paramount+、Niconico、Bilibili、Douyin、MangoTV、Huya、QQMusic、Pandora、Audible、Emby 等。
  - **AI、开发、云计算、网络、知识库与测速（68 份服务，+211 条）**：补齐 Grok（`grokipedia.com`、`grokbot.com`）、OpenAI（`chat.com`）、Claude（`clau.de`、`claudemcpcontent.com`）、Perplexity（`pplx.ai`）、Poe（`poecdn.net`/`poeusercontent.com`）、Bolt（`webcontainer.io`）、GitHub、StackOverflow（`stackexchange.com`/`sstatic.net`）、Ubuntu/Canonical、Mozilla、NVIDIA、Cloudflare（WARP/Tunnel/Stream/Images 与 `one.one`）、HuaweiCloud、BaiduCloud、Volcengine、Vercel、OracleCloud、Hetzner、OVH、Supabase、AdGuard、Wikimedia、InternetArchive 等。
  - **游戏、国内服务、购物、金融、办公与生活服务（152 份服务，+615 条）**：彻底补齐 Steam（`steamserver.net`/`steam-chat.com`/`steamusercontent.com`/`s.team`/`valvesoftware.com`/Akamai 镜像）、Nintendo、Xbox、Riot、Blizzard、EA、Ubisoft、WutheringWaves、Wargaming、OPPO/一加/真我、小米、华为、携程、滴滴、三大运营商、Amazon、eBay、Walmart、Taobao、JD、Costco、Rakuten、PayPal（Braintree/Venmo/Xoom）、Stripe（`link.com`）、Visa/Mastercard、国内各大银行、Atlassian、1Password、Dropbox、Linear、Proton、Lark/Feishu、WPS 及航旅/交通/外卖/物流全系地区站点。
  - **质量防线加固**：修正 [京港地铁 · BJMTR](Surge/Transit/BJMTR.list) 过宽公共二级后缀 `bj.cn` → `mtr.bj.cn`；在 [tools/test_service_coverage.py](tools/test_service_coverage.py) 新增回归测试，强制校验所有 `*-Global` 聚合包零 `.cn` 泄漏、全库零省级公共 `.cn` 后缀。

## v2.0.0 · 四视图架构重构、业务细分重整与全库 23 分类补全

- **架构精简与四视图重构（删除 `Exact/`、合并过碎系统文件、重写 `Specific/`）**：
  - 彻底移除冗余的 `Exact/` 视图（`Exact/` 目录、`EXACT.md`、`tools/exact.py`、`tools/exact_hosts.csv` 与 `Surge-Exact.zip`），全库精简为 **聚合包（`Bundles/`）· 主库服务（`Surge/`）· 业务细分（`Specific/`）· 地区 IP（`Regions/`）** 四个清晰视图，同步更新发布工作流与 Pages 界面。
  - 无损整合 `Surge/Apple/`（39→14 份）、`Surge/Google/`（30→22 份）、`Surge/Microsoft/`（29→19 份）中的 46 份极碎系统文件（零规则丢失），保留 [第十四阶段全库复查](docs/audits/AUDIT-14.md) 全部新增规则与服务，合并 HoYoverse 与菜鸟 4 份冗余单行存根（同步消除 `CainiaoExpress` 误入 `Life-Global` 的历史遗漏）。
  - 彻底重构 `Specific/` 业务细分目录（410→56 份实用功能模块，覆盖 Apple / Google / Microsoft / 云服务 / Developer / AI / 流媒体与音乐 / 游戏 / 社交通讯 9 类，保留 `PrivateRelay`、`AndroidOTA`、`AWSS3`、`AWSBedrockRuntime`、`AliyunOSS` 等高价值模块），升级校验器支持 `DOMAIN`、`DOMAIN-SUFFIX` 与服务 IP，剔除全部无分流价值的单页微拆分。
- **全库 23 个分类彻底后缀化与 CDN 补全（612/726 份主库具备完整后缀或官方 IP，零死域、零海外包国内泄漏）**：
  - **第一批（AI / 购物 / 金融 / 云计算 / 开发 / 测速 / 网络）**：升级 138 份文件、补齐 211 条完整第一方后缀与静态 CDN（如 `ssl-images-amazon.com`、`amzn.to`、`ebaystatic.com`、`kwcdn.com`、`ltwebstatic.com`、`lazcdn.com`、`mercdn.net`、`paypalobjects.com`、`stripe.network`、`ooklaserver.net`、`pythonhosted.org`、`mozilla.net`、`mozgcp.net`、`pool.ntp.org`、`openaimerge.com` 等）。
  - **第二批（流媒体 / 音乐 / 游戏 / 社交 / 国内服务 / 办公 / 知识库）**：升级 106 份文件（新增 [Vimeo](Surge/Media/Vimeo.list)），补齐 176 条完整后缀与 CDN（如 `doubanio.com`、`kakaocdn.net`、`kgimg.com`、`vimeocdn.com`、`plex.direct`、`dmcdn.net`、`espncdn.com`、`hicloud.com`/`dbankcdn.com`/`harmonyos.com`、`xiaomi.com`/`miui.com`、`heytap.com`/`coloros.com`、`sandai.net`、`pm.me` 等）。
  - **第三批（航空 / 交通 / 旅行 / 餐饮 / 物流 / 政务 6 类生活服务）**：升级 181 份文件、补齐 205 条完整后缀与航旅 CDN（如 `bstatic.com`、`agoda.net`、`muscache.com`、`trvl-media.com`、`tripcdn.com`、`qunarzz.com`、`122.gov.cn`、`nhs.uk`、`japanpost.jp` 等），同时严格保留 114 份共享政务根域与多业务/多租户域的精确边界。全部 592 条新增后缀均经 Google DoH 活区核验（100% 存活）。
- **全库旗舰应用与网站彻底补全（+462 条第一方核验规则）**：
  - **海外旗舰补全**：经 Google DoH 与第一方权威 NS 核验，彻底补全 [X](Surge/Social/X.list)（4→15 条）、[Discord](Surge/Social/Discord.list)（5→17 条）、[Facebook](Surge/Social/Facebook.list)、[Instagram](Surge/Social/Instagram.list)、[WhatsApp](Surge/Social/WhatsApp.list)、[Reddit](Surge/Social/Reddit.list)、[Telegram](Surge/Social/Telegram.list)、[LINE](Surge/Social/LINE.list)、[Snapchat](Surge/Social/Snapchat.list)、[YouTube](Surge/Media/YouTube.list)、[Netflix](Surge/Media/Netflix.list)、[Spotify](Surge/Media/Spotify.list)、[Twitch](Surge/Media/Twitch.list)、[TikTok](Surge/Media/TikTok.list)、[Prime Video](Surge/Media/PrimeVideo.list)、[Disney+](Surge/Media/DisneyPlus.list) / [DisneyPlayback](Surge/Media/DisneyPlayback.list)、[HBO / Max](Surge/Media/HBO.list)、[Hulu](Surge/Media/Hulu.list) / [HuluJP](Surge/Media/HuluJP.list)、[PlayStation](Surge/Game/PlayStation.list)、[Xbox](Surge/Game/Xbox.list)、[Nintendo](Surge/Game/Nintendo.list)、[Epic Games](Surge/Game/EpicGames.list)、[Riot Games](Surge/Game/RiotGames.list)、[Blizzard](Surge/Game/Blizzard.list)、[EA](Surge/Game/EA.list)、[HoYoverse](Surge/Game/HoYoverse.list)、[Cloudflare](Surge/Cloud/Cloudflare.list)、[AWS](Surge/Cloud/AWS.list)、[Edge](Surge/Microsoft/Edge.list)、[Apple TV+](Surge/Apple/AppleTV.list) 等 44 份海外核心服务；为 [AdGuard DNS](Surge/Network/AdGuardDNS.list) 与 [Google DNS](Surge/Network/GoogleDNS.list) 补齐 14 条官方 IPv4/IPv6 服务 IP（主库服务 IP 达 53 条）。
  - **国内核心应用补全**：将 [QQ](Surge/China/QQ.list)、[百度](Surge/China/Baidu.list)、[顺丰](Surge/China/SFExpress.list)、[菜鸟](Surge/China/Cainiao.list)、[美团](Surge/China/Meituan.list)、[大众点评](Surge/China/Dianping.list)、[滴滴](Surge/China/DiDi.list)、[携程](Surge/China/Ctrip.list)、[高德地图](Surge/China/AMap.list)、[饿了么](Surge/China/Eleme.list)、[快手](Surge/China/Kuaishou.list)、[铁路 12306](Surge/China/ChinaRail.list)、[今日头条](Surge/China/Toutiao.list)、[淘宝](Surge/Shopping/Taobao.list)、[天猫](Surge/Shopping/Tmall.list)、[京东](Surge/Shopping/JD.list)、[拼多多](Surge/Shopping/Pinduoduo.list)、[支付宝](Surge/Finance/Alipay.list)、[微信](Surge/Social/WeChat.list)、[微博](Surge/Social/Weibo.list)、[小红书](Surge/Social/Xiaohongshu.list)、[哔哩哔哩](Surge/Media/Bilibili.list)、[抖音](Surge/Media/Douyin.list)、[爱奇艺](Surge/Media/IQIYI.list)、[优酷](Surge/Media/Youku.list)、[QQ 音乐](Surge/Media/QQMusic.list)、[网易云音乐](Surge/Media/NetEaseMusic.list)、[斗鱼](Surge/Media/Douyu.list)、[虎牙](Surge/Media/Huya.list)、[钉钉](Surge/Productivity/DingTalk.list)、[飞书](Surge/Productivity/Feishu.list)、[腾讯会议](Surge/Productivity/TencentMeeting.list)、[百度网盘](Surge/Productivity/BaiduPan.list)、[腾讯云](Surge/Cloud/TencentCloud.list)、[阿里云](Surge/Cloud/Aliyun.list)、[米哈游国服](Surge/Game/MiHoYo.list) 等 38 份国内旗舰升级为完整第一方域名后缀与 CDN（严格排除多租户存储桶、停放/广告域及海外独立域）。
- [全库覆盖复查](docs/audits/AUDIT-14.md) 涉及 23 个分类，扩充 333 份原服务并新增 43 份服务。详见[逐服务对照表](docs/audits/AUDIT-14-services.csv)。
- 补充 Android 更新、Google 地图、Edge 浏览器和扩展下载、iCloud 专用代理、AI 接口与资源、开发工具下载、国内账号和订单入口。新增 [AWS 与阿里云细分](SPECIFIC.md#云服务)，增加针对共享平台租户边界及跨视图归属的[回归测试](tools/test_service_coverage.py)。

- **新增 AI 与高频服务（34 份）**：
  - AI 与翻译：新增 [Google Antigravity](Surge/AI/Antigravity.list)（11 条官方网络清单专属主机，同步并入 `Gemini` / `AI-Global`）、[Meta Muse](Surge/AI/Muse.list)、[Meta AI](Surge/AI/MetaAI.list)、[DeepL](Surge/AI/DeepL.list)、[Bolt.new](Surge/AI/Bolt.list)、[Replit](Surge/AI/Replit.list)、[Zed](Surge/AI/Zed.list)、[Trae 国际版](Surge/AI/Trae.list)、[Cline](Surge/AI/Cline.list)、[Augment Code](Surge/AI/Augment.list)、[Devin](Surge/AI/Devin.list)、[Character.ai](Surge/AI/CharacterAI.list)，以及国内 AI [Trae 国内版](Surge/AI/TraeCN.list)、[扣子国内版](Surge/AI/CozeCN.list)、[魔搭社区](Surge/AI/ModelScope.list)（均归入 `AI-CN` / `China-Direct`）。
  - 办公协作、开发、DNS 与国内服务：新增 [Lark](Surge/Productivity/Lark.list)、[1Password](Surge/Productivity/1Password.list)、[Bitwarden](Surge/Productivity/Bitwarden.list)、[Linear](Surge/Productivity/Linear.list)、[Obsidian](Surge/Productivity/Obsidian.list)、[Atlassian](Surge/Productivity/Atlassian.list)、[WPS 国际版](Surge/Productivity/WPS.list)、[WPS 国内版](Surge/Productivity/WPSCN.list)、[语雀](Surge/Productivity/Yuque.list)、[Tailscale](Surge/Developer/Tailscale.list)、[Raycast](Surge/Developer/Raycast.list)、[Postman](Surge/Developer/Postman.list)、[Sentry](Surge/Developer/Sentry.list)、[Astral](Surge/Developer/Astral.list)、[Bun](Surge/Developer/Bun.list)、[Deno](Surge/Developer/Deno.list)、[NextDNS](Surge/Network/NextDNS.list)、[AdGuard DNS](Surge/Network/AdGuardDNS.list)、[中国电信](Surge/China/ChinaTelecom.list)，以及 Apple [Messaging](Surge/Apple/Messaging.list) 与 [Weather](Surge/Apple/Weather.list)。
- **现有高频服务补全**：扩充 [Grok-Platform](Surge/AI/Grok-Platform.list)（补齐 `*.x.ai` 覆盖 `api.x.ai` 等）、[GitHub](Surge/Developer/GitHub.list)（补齐 `private-user-images.githubusercontent.com`、`media/desktop.githubusercontent.com`、`githubstatus.com`、`github.blog`）、[LINE](Surge/Social/LINE.list)（补齐 `*.line-scdn.net`、`*.line-apps.com` 及 `access/liff/store.line.me`）、[Google Play](Surge/Google/Play.list)、[Gemini](Surge/AI/Gemini.list)（含 `jules.google.com`）、[Google Cloud](Surge/Google/Cloud.list)（含 `aiplatform.googleapis.com`、`pkg.dev`、`gcr.io`）、[Windsurf](Surge/AI/Windsurf.list)（`*.windsurf.com`、`*.codeium.com`）与 [OpenAI](Surge/AI/OpenAI.list)（`*.sora.com`）。
- **精确版与 DNS 样本补齐**：补充十余个高频后缀在精确版中的已核验静态主机，并扩充 [tools/dns_samples.csv](tools/dns_samples.csv) 覆盖度（复核确认 `AUDIT-11` 中的 4 个未解析主机当前仍无 A/AAAA 记录，如实保留状态标注）。
- **Pages 搜索升级、中文服务名与生态/裸域补全**：
  - [site/networks.js](site/networks.js) 支持输入具体子域反查覆盖它的 `DOMAIN-SUFFIX` 规则，并自动规范化粘贴的 `https://...` URL、`host:port`、`[ipv6]:port` 与末尾根点；详情抽屉补齐 `role="dialog"` / `aria-modal`、焦点管理、`:focus-visible` 轮廓、双格式「复制 Raw 备选」按钮及移动端顶部操作栏高度收敛。
  - [SOURCES.md](SOURCES.md) 为 113 份早期核心服务补全 `中文名 · Stem` 双语标题（微信、淘宝、京东、百度、支付宝、哔哩哔哩、抖音、美团、携程、各大银行与国内云等），显著提升目录可读性与 Pages 中文检索命中率。
  - `Alibaba` 生态包并入 [ModelScope](Surge/AI/ModelScope.list) 与 [Yuque](Surge/Productivity/Yuque.list)；全量复测剩余 85 份 `www.*` 服务裸域，补入实测通过 DoH 与 HTTPS 验证的 5 个裸域（`linode.com`、`flypeach.com`、`caocaokeji.cn`、`rocketleague.com`、`amtrak.com`）；[pages.yml](.github/workflows/pages.yml) 升级至官方最新 Node 24 兼容 Actions 版本。
- **每日自动更新与官方上游巡检**：
  - 新增每日定时工作流 [.github/workflows/auto-update.yml](.github/workflows/auto-update.yml)（北京时间每日 04:23 自动运行，支持手动触发）：自动同步 APNIC 8 地区 IP 与 Telegram 官方 CIDR（`tools/service_ips.py --write` 同步维护 `SOURCES.md`），通过全量单测、边界审计、压缩包 SHA256 与 Pages 构建验证后自动提交至 `main` 并通过 `pages.yml`（`workflow_call`）联动重建与校验全部线上镜像。
  - 新增第一方上游变动监测工具 [tools/watch_upstream.py](tools/watch_upstream.py)（附单测 [tools/test_watch_upstream.py](tools/test_watch_upstream.py)），每日监测 Apple APNs 官方网段（首次实测即捕获并补齐遗漏的欧洲区 IPv6 网段 `2a01:b740:a42::/48`）、GitHub `/meta` Actions 主机与 Google Antigravity 网络清单，每周一附带全库 DoH 巡检；发现变动自动创建/更新追踪 Issue，同步一致后自动关闭。

## v1.1.2 · 国内/海外双域拆分、核心服务补全与 Pages 优化

- **高频核心服务补全**：依据 Apple 官方文档（`HT203609`、`101555`）与 Google DoH 核验，扩充 [Apple Push (APNs)](Surge/Apple/Push.list)（补齐 `init-p01md.apple.com`、Akamai 推送域及 8 条官方 APNs IPv4/IPv6 网段，[Apple 聚合包](Bundles/RuleSet/Apple.list)同步转为仅提供 `RULE-SET`）、[App Store](Surge/Apple/AppStore.list)（新增 7 个 `*.itunes.apple.com` 下载与购单主机）、[Apple Intelligence](Surge/Apple/AppleIntelligence.list)（补齐 `apple-relay.mask.apple-dns.net`）、[YouTube](Surge/Media/YouTube.list)（补齐 `yt3.googleusercontent.com`）与 [Telegram](Surge/Social/Telegram.list)（补齐 `cdn-telegram.org`、`telesco.pe`、`tx.me`、`tg.dev`、`tdesktop.com`、`comments.app`、`fragment.com` 及其精确主机）。
- **国内/海外双域拆分**：将原先混入 `*-Global` 聚合包的 14 处国内域名拆分为独立原子文件（如 `SiliconFlowCN`、`MiniMaxCN`、`KlingCN`、`MiHoYo`、`PUBGCN`、`TapTapCN`、`Huolala`、`AirbnbCN`、`HiltonCN`、`HotelsCN`、`VisaCN`，并将 `FamilyMart` 归入 `China-Direct`），避免国内请求被海外聚合包误命中。
- **Pages 性能与交互优化**：搜索输入增加防抖与竞态保护；非 IP/网段查询跳过扫描 52,172 条地区 CIDR 行，合并地区文件直接复用分协议匹配结果；详情抽屉打开非截断大包时自动滚动定位首个命中行；改进直达链接的容错提示。
- **工具链与文档整理**：修复 `build_pages.py` 跨目录 `root` 传递、URL 解码与全量规则不变量校验；更新 `test_pages.py` 过时固件并补齐跨项重叠与全量镜像负向测试；`surge_trace.py` 改用 `not addr.is_global` 正确归类 `100.64.0.0/10`（CGNAT / Tailscale）；`verify_links.py` 代理分支补齐 `User-Agent`；`check.yml` 新增 `pull_request` 触发；重构 [README.md](README.md) 结构并补齐漏列的 `AI` 聚合包与文档同步项。

## v1.1.1 · 规则目录和维护工具修复

- 订阅按钮只复制 URL。删除预设策略组合，保留全部订阅路径和规则内容。增加聚合包交集说明及多租户后缀提示。
- 地区 IP 搜索覆盖全部网段，支持单个 IPv4、IPv6 地址反查。详情仍默认预览前 40 行。
- Pages 构建拒绝覆盖未识别的非空目录。展示源码版本和提交，部署前运行完整离线测试，部署后核对镜像。
- 修复 ARIN、RIPE 序列号识别、DNS 结果分类、代理环境中的在线比对和 IPv6 日志解析。分别统计业务、地区、本地与未命中请求。

## v1.1.0 · 第十三阶段 · Surge 实战化与聚合发布

- 新增 [聚合规则目录](BUNDLES.md) 与声明式清单 [tools/bundles.json](tools/bundles.json)，自动编译 32 份 `RULE-SET`（14 份生态全家桶 + 18 份策略组聚合，100% 覆盖主库 683 份服务文件）与 29 份 Surge 原生纯域名 `DOMAIN-SET`。
- 主库支持第一方官方服务 IP（强制 `no-resolve`），接入 [Telegram 官方 CIDR](Surge/Social/Telegram.list) 与 Cloudflare / Google / AliDNS / Quad9 官方 DNS IP，新增 [tools/service_ips.py](tools/service_ips.py) 同步校验。
- 实测核验并补齐 294 处 HTTPS 裸域、63 处 `www.*` 入口及 JD、阿里公共 CDN、美团/点评、滴滴、AWS 控制台、Oracle Cloud、Gemini、ProtonMail、Disney+ 等高频实战缺口（371 个新增域名全部通过 Google DoH 解析核验，新增聚合包与服务 IP 已通过 Surge 官方解析器 `6012000` 校验）。
- `Regions/APNIC/` 为 8 个地区同步新增 IPv4+IPv6 合并版（如 `CN.list`），`tools/regions.py` 扩展支持本地处理 ARIN/RIPE 统计文件并补充 `no-resolve` 接入说明。
- 修复 `build.py` / `check.py` / `verify_links.py` 细节，为 `dns_report.py` 增加 DoH 观测模式，新增本地离线抓包回放工具 [tools/surge_trace.py](tools/surge_trace.py)。详见 [第十三阶段核验](docs/audits/AUDIT-13.md)。

## v1.0.0 · 第十二阶段

- [核验记录](docs/audits/AUDIT-12.md)列出 Surge 官方解析器和 1,734 个订阅链接的检查结果。未进行真机测试。
- 整理订阅入口与细分目录，保留全部规则路径和内容。增加域名大小写、末尾根点、匹配顺序和 IP 样例测试。
- 打包前自动检查目录和文本格式。手动运行 main 分支工作流时逐份比对线上原文，不自动改写规则。

## 第十一阶段 · 全库复核

- [移出 8 条业务依据不足的旧规则](docs/audits/AUDIT-11.md#移出主库的规则)。原文件路径不变，保留旧版本链接。另有 4 个主机仍未取得地址，因官方资料仍列出而保留。
- 新增 19 份主库文件和 199 个精确主机。主库现有 682 份文件、2,067 条规则，均登记了出处。没有覆盖整个公共云的存储域名。
- 新增 20 份细分文件、71 条规则，涉及 GitHub、微信、Apple、Google 与 Microsoft。精确版同步更新，地区 IP 规则未变。
- 增加跨版本归属检查、边界测试和来源链接检查。尚未在 Surge 真机验证。

## 第十阶段 · 精确主机版与托管域名复核

- 新增独立[精确版](EXACT.md)，共 662 份文件、2,108 个主机。只使用 DOMAIN，保留主库的分类和文件名。Steam 下载节点动态分配，精确版省略该文件。
- [复核 9 条历史记录](docs/audits/AUDIT-10.md)，根据哔哩哔哩下载中心的资源域声明补齐 bilivideo.cn 的依据。主库现在有 1,868 条规则有出处，8 条待补证。原主库、细分与地区 IP 规则文件不变。
- 新增精确版生成、校验和打包，DNS 复核合并同名主机。未进行 Surge 真机测试。

## 第九阶段 · 历史规则与匹配范围复核

- [复核 15 条待补证规则](docs/audits/AUDIT-9.md)。Apple Music、暴雪和 Netflix 的 3 条原规则补齐依据。Netflix 图片、Hulu 和 Twitch 的 3 个后缀改为 5 个精确主机，原后缀下其他主机不再匹配。9 条仍待补证。
- 新增 Hulu 登录页引用的专用资源主机和 Google 网页翻译的 translate.goog 后缀。保留原文件路径，细分与地区 IP 文件不变。
- 细分规则只能从已有来源的主库条目中提取。增加图标对照脚本与匹配边界测试。子域样本由 46 个调整为 48 个。未进行 Surge 真机测试。

## 第八阶段 · 游戏、流媒体、社交通讯与 AI

- [主库新增](SOURCES.md#第八阶段) 62 份文件、158 条精确规则，包括蒸汽平台、鸣潮、Kick、LINE、硅基流动和腾讯混元等。原有规则文件的路径和内容保持不变。
- [可选细分](SPECIFIC.md)增加 165 份文件、197 条精确规则。其中 83 条取自主库的精确规则，114 条取自已有后缀。细分数量单独统计。
- 区分游戏版本清单与下载、直播推流与播放、消息网关与通话转发、AI 开发接口与控制台。域名无法识别全部媒体流和动态服务器。未进行 Surge 真机测试，仍有 15 条历史规则待补证。

## 第七阶段 · 国内外生活服务

- 在公共交通与用车、航空与航班、旅行与住宿、餐饮与外卖、快递与物流、政务与公共服务六类新增 198 份文件、489 条精确规则。[核对链接](SOURCES.md#第七阶段)按来源分组。
- 增加 [生活服务细分](SPECIFIC.md#life) 48 份、54 条，全部取自主库，不计入主库增量。已保留铁路 12306、携程、滴滴、美团、顺丰和菜鸟等旧文件的原文和路径。
- 覆盖范围限于已核对的主机。未进行 Surge 真机测试，仍有 15 条历史规则待补证。

## 第六阶段 · Apple、Google 与 Microsoft

- 新增 8 份主库文件，共 9 个精确主机，覆盖 Apple 官网、Google 开发者与帮助站点、Microsoft 365 门户和文档等。原有规则文件路径及内容不变。[来源记录](SOURCES.md#第六阶段)
- 新增 [80 份可选细分文件](SPECIFIC.md#apple)，涵盖 125 个主机。其中 116 个从已有精确规则中选出，9 个取自原有后缀。主库总数不重复计算这些主机。
- 细分文件检查会拒绝整份复制、归属错误和引用待补证的精确主机。DNS 检查合并相同主机并保留主库路径。
- 本次复用前期核对的官方资料。未进行新一轮全量 DNS 复查或 Surge 真机测试。

## 第五阶段 · 历史规则复核

- 复核 30 条待查规则，补充 13 条依据，移出 2 条，仍有 15 条待查。主库现有 1,216 条规则，1,201 条有依据。
- 移出 accounts.google.cn 和 figmausercontent.com。slack-imgs.com、qqmusic.qq.com 由后缀改为精确主机。原有文件路径不变。
- [复核记录](docs/audits/AUDIT.md)列出精确主机和根域的解析异常。新增 46 个子域样本，定期检查会单独报告样本结果。未进行 Surge 真机测试。

## 第四阶段 · 音乐、游戏、流媒体、AI 与基础网络

- 主库新增 111 份文件、273 条精确主机规则。新增音乐与音频、DNS 与时间服务两个分类，核对依据见[第四阶段](SOURCES.md#第四阶段)。
- 保留原有 284 份域名文件和 16 份地区 IP 文件。将已被原有后缀覆盖的 58 个主机整理为 [42 份可选细分文件](SPECIFIC.md)，分别列出原文件、主机、依据和原文链接。
- 为细分规则增加后缀归属检查、DNS 复核和独立打包。仍有 30 条主库规则待补证，尚未完成 Surge 真机验证。

## 第三阶段 · 服务扩充

- 新增国内服务、金融与支付、购物、云计算、网络测速五类共 111 份文件、370 条精确匹配规则。没有新增整域后缀。
- 将 b23.tv、tidalhifi.com 和 www.jetbrains.net 的依据记入[来源索引](SOURCES.md#第三阶段复核)。原来的三个后缀收窄到已确认主机，其他子域不再匹配。
- 新增[规则目录](CATALOG.md)，按服务展示规则数、待补证数和原文链接。打包时核对目录是否与文件一致。
- [待补证条目](REVIEW.md#待补证)由 33 条降至 30 条。DNS 记录只用于复核，尚未进行 Surge 真机测试。

## 第二阶段 · APNIC 20261220

- 新增八个地区的 16 个 IP 规则文件，含 20,145 个 IPv4 网段及 5,941 个 IPv6 网段。地区数据按 APNIC 登记分配记录整理。
- 保留第一阶段的 173 份域名规则文件，未根据单次 DNS 结果删除条目。
- 增加 DNS 复核、地区数据更新、统计刷新、三种规则包导出及离线测试。Surge 真机验证待完成。

## [第一阶段 · bb9a827](https://github.com/Luke-Lab666/FlowAtlas/commit/bb9a827)

核对 358 条规则，调整 5 条，新增 12 个主机。详见[第一阶段记录](REVIEW.md)。

## [补充官方资料 · 60febd8](https://github.com/Luke-Lab666/FlowAtlas/commit/60febd8)

增加来源索引和离线校验，覆盖 172 份文件、564 条规则。

## [首版 · dc27e0e](https://github.com/Luke-Lab666/FlowAtlas/commit/dc27e0e)

收录 150 份文件、408 条规则。
