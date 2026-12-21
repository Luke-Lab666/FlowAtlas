# FlowAtlas 重做 · 分类表与例外清单（已批准）

> 状态：**2026-12-21 已获批准（全部按建议方案），批复结果见第三节开头。** 本表是重做的依据；E-06 已按批复补拆地区版入口。

数据文件：[classification.csv](classification.csv)（逐服务）· [domain-moves.csv](domain-moves.csv)（逐条移动）· [specific-review.csv](specific-review.csv)（细分核对）· 判定数据 [decisions.py](decisions.py) · 生成脚本 [gen_classification.py](gen_classification.py)。重跑：`python3 -B docs/redesign/gen_classification.py && python3 -B docs/redesign/render_classification.py`

## 一、结果概览

| 项目 | 现状 | 按标准核对后 |
| --- | ---: | ---: |
| 主库 | 726 份 | **1060 份**（其中 5 份系统级待批 E-02） |
| 规则 | 4251 条 | 4251 条（无增删，1125 条改归属） |
| 共享源文件（第 2 条③） | 0 | 22 份 |
| 细分 | 63 份 | 拆 2 份 · 待批 5 份 · 不再单列 56 份 |
| 原文件处理 | — | 原样保留 565 · 拆分 139 · 整份并入 24 · 新立主库 371 |

主库数增加，主要因为第 1 条要求同一公司的独立产品各一份：Apple、Google、Microsoft 的综合文件，以及 Kakao、Amazon、PayPal、Expedia、暴雪、EA、Riot、Xbox 等的品牌合集，按独立入口拆开。规则总数没有变。

### 各聚合场景（暂按例外清单中的建议方案计算）

| 推荐顺序 | 聚合场景 | 主库数 | 规则数 | 说明 |
| ---: | --- | ---: | ---: | --- |
| 1 | 广告拦截 | 0 | 0 | 现有数据为 0，见 E-08 |
| 2 | AI 工具 | 76 | 174 |  |
| 3 | 流媒体 | 84 | 318 |  |
| 4 | 社交 | 41 | 226 |  |
| 5 | 游戏 | 92 | 254 |  |
| 6 | 开发工具 | 120 | 708 | 含云计算（E-04） |
| 7 | 国外常用 | 346 | 1435 | 海外服务兜底（E-04） |
| 8 | 国内直连 | 274 | 870 | 国内服务优先归此（E-03） |
| 9 | 地区 IP | — | 26,086 网段 | 24 份，引用带 no-resolve，放 [Rule] 末尾 |
| — | 待批 | 27 | 98 | DNS、NTP、测速、VPN 类（E-05） |

顺序理由：广告拦截须先于一切放行规则；各用途聚合之间按第 4 条互不重叠，相对顺序只影响共享源与跨服务后缀；国外常用、国内直连作为兜底放在用途聚合之后；地区 IP 只按目标地址判断，放最后并带 no-resolve，之后接 FINAL。

## 二、执行细则（从第 1、2 条推出的操作方法，请一并确认）

| 编号 | 细则 | 依据 |
| --- | --- | --- |
| R1 | 独立入口 = 独立 App，或独立网址（自有域名，或主机名本身就是产品首页，如 drive.google.com）。只是某网站下的路径（如 bbc.co.uk/iplayer）不算独立网址 | 第 1 条 |
| R2 | 公司官网、新闻、投资者、研究、招聘、活动、帮助中心等公司级站点，合并为一份「某公司官网/公司站」主库 | 第 1 条（公司站本身是独立网址）+ 第 2 条① |
| R3 | 有独立管理网址的账号中心（account.apple.com、myaccount.google.com、account.microsoft.com、reg.163.com）各为一份主库；没有独立入口的登录域名（auth.openai.com、sso.claude.com）进该公司共享源 | 第 1 条 + 第 2 条③ |
| R4 | 停运或并入他牌的旧品牌域名（vine.co、lynda.com、skype.com、origin.com、funimation.com、picasa.com 等）没有独立入口，并入现承接产品；无承接者的列入 E-12 失效待核 | 第 1 条 + 第 8 条 |
| R5 | 第三方 CDN、托管存储、DNS 调度域名（akamaihd、edgesuite、blob.core.windows.net、s3.amazonaws.com 等）留在实际使用它的服务，表中「第三方」列逐条列出，重做时在源文件标注作用 | 第 2 条② |
| R6 | 同一公司多产品共用的静态资源、短链、账号、遥测，进「@公司-Shared」共享源；仅一个产品使用的留在该产品 | 第 2 条③ |

## 三、例外清单（2026-12-21 已批复）

| 编号 | 批复 |
| --- | --- |
| E-01 | A 产品级 |
| E-02 | A 设 5 份系统服务主库 |
| E-03 | A 国内直连优先 |
| E-04 | A 国外常用兜底，云计算归开发工具 |
| E-05 | B 不进任何聚合，只保留主库 |
| E-06 | A 地区版各一份并补拆嵌入入口 |
| E-07 | B 下载与推送不算 ③(a)，不拆 |
| E-08 | B 暂不提供广告拦截（聚合为空） |
| E-09 | A 接受 8 条重叠，靠顺序解决 |
| E-10 | C 跨场景共享源单独订阅，不进场景聚合 |
| E-11 | A 旧 URL 由新源逐字节生成，根后缀进兼容源 |
| E-12 | 保持当前归属，联网核实结果另报 |
| E-13 | A 留在父主库 |
| E-14 | A 按游戏 |
| E-15 | A 合并 |
| E-16 | 维持当前场景 |

E-06 落实：Apple/Apple-CN（Apple 中国官网）、Apple/iCloud-CN（iCloud（云上贵州））、Cloud/AlibabaCloud（阿里云国际站）、Developer/NVIDIA-CN（NVIDIA 开发者中国）、Developer/Ubuntu-CN（Ubuntu 中国）、Google/Android-CN（Android 开发者中国）、Google/Chrome-CN（Chrome 开发者中国）、Google/Cloud-CN（Google Cloud 文档中国）、Google/Developers-CN（Google 开发者中国）、Microsoft/Azure-CN（Azure 中国（世纪互联））、Microsoft/Bing-CN（必应中国）、Microsoft/MSN-CN（MSN 中国）、Microsoft/Microsoft-CN（Microsoft 中国官网）、Travel/DiDi-Global（DiDi 海外版）。gs-loc-cn.apple.com 是 Apple 地图定位接口，无独立入口，留在 Apple 地图；一加、realme、vivo 海外站入口关系待核，列入 E-12。银联国际按国际版计场景。

### A. 规则层面（影响多份主库，建议先定）

| 编号 | 问题 | 涉及范围 | 表中暂用做法 | 可选方案 |
| --- | --- | --- | --- | --- |
| **E-01** | 第 1 条（同一公司独立产品各一份，举例 Google 的 YouTube/Gmail/Drive）与第 3 条示例冲突：第 3 条把 Apple Music、App Store 当作 Apple 的细分，把 ChatGPT/API/Auth 当作同一份 OpenAI。按第 1 条，Apple Music、App Store、ChatGPT、OpenAI 开发者平台都有独立入口，应各为一份主库。第 6 条要求同类粒度一致，两种口径不能并存 | 来自原 Apple 目录 14→34 份、Google 22→76 份、Microsoft 18→32 份，以及 OpenAI/Anthropic/Gemini 和各品牌合集 | 按第 1 条字面（产品级），并套用 R1–R6 | A. 维持产品级（本表）；B. 改为公司/品牌级：Apple、Google、Microsoft、OpenAI 等各一份，Apple Music 等改作细分，但与第 1 条的 Google 例矛盾，需你修改第 1 条 |
| **E-02** | 系统级功能没有可打开的入口：推送（APNs、FCM 收件）、系统更新、证书吊销、联网检测、时间同步、设备注册、Siri/Apple Intelligence、Windows 更新与 SmartScreen、HMS、欢太。第 1 条要求并入「所属主库」，但所属的是操作系统，不是 App 或网站 | 5 份：Apple 系统服务、Windows 系统服务、Android（官网与系统服务）、华为终端系统服务、OPPO 系统与欢太服务 | 暂立为 5 份「系统服务」主库，场景随品牌（海外→国外常用，国内→国内直连） | A. 批准设「系统服务」主库；B. 并入各自公司官网主库；C. 单列一个「系统服务」聚合（需你增加第 4 条场景） |
| **E-03** | 国内服务同时符合「国内直连」和用途场景（如哔哩哔哩=流媒体、Kimi=AI 工具、王者荣耀=游戏）。第 4 条要求只归一个 | 国内主库 276 份（2 份在 E-05） | 国内服务一律归「国内直连」，用途场景只收海外服务（与现有 China-Direct/*-Global 分法一致）。国内判定沿用现有 China-Direct 编译清单，另补 AliDNS、Speedtest.cn | A. 国内直连优先（本表）；B. 用途优先：国内流媒体进「流媒体」等，国内直连只收剩余国内服务 |
| **E-04** | 第 4 条没有对应用途的海外服务：办公、知识、金融、购物、出行、航空、旅行、餐饮、物流、政务、Apple/Google/Microsoft 大部分产品；云计算的主要用途不明确 | 国外常用 346 份；云计算 28 份 | 「国外常用」作为海外兜底；云计算（AWS、Azure、Google Cloud、Cloudflare、Vercel 等）归「开发工具」 | A. 本表做法；B. 云计算归国外常用；C. 另定 |
| **E-05** | 公共 DNS、NTP 授时、测速、WARP/AdGuard VPN 不属于任何用途场景，且多数没有面向用户的「使用」入口（如 time.nist.gov） | 27 份（Network、SpeedTest 分类及拆出的 WARP、AdGuard、AdGuard VPN） | 场景留空待批 | A. 归国外常用/国内直连（按地区）；B. 不进任何聚合，只保留主库；C. 新增场景（需修改第 4 条） |
| **E-06** | 地区版本：第 1 条「一个产品不许拆多份」与「有独立入口就是一份」在国内版/国际版上冲突。现有 13 对已分开（Trae/TraeCN、WPS/WPSCN、Airbnb/AirbnbCN 等），本次按同一口径新拆出哔哩哔哩国际版、iQIYI 国际版、VooV、原神国际服/国服等 | 13 对已核；另有 15 条国内入口嵌在国际服务里未拆（见下表 E-06 明细） | 有独立入口的地区版各一份，场景分开（国内直连 / 对应用途） | A. 地区版各一份并补拆 15 条嵌入入口（iCloud 中国、Azure 中国等）；B. 地区版合并为一份（会出现一份主库跨两个场景，违反第 4 条） |
| **E-07** | 细分第 3 条③(a)「地区/线路需求明显不同（如音乐、视频、商店、云存储这类）」是否包括下载分发和推送 | 5 份满足①②：Apple 系统更新下载、GitHub Release 下载、GitHub Packages、AWS ECR 镜像、FCM 推送通道 | 暂不拆，列为待批 | A. 包括，拆为细分；B. 不包括 |
| **E-08** | 「广告拦截」场景与细分③(b) 目前没有数据：仓库按既有原则排除广告追踪域，主库里没有可归入的条目 | 广告拦截聚合 0 条；所有主库无 ③(b) 细分 | 聚合留空 | A. 在第 8 条覆盖对照时，从厂商第一方资料（如 Google Ads、Meta Pixel 官方文档）建立广告域并逐条留据；B. 暂不提供广告拦截 |
| **E-09** | 第 4 条「聚合之间不重叠」与地区 IP 冲突：8 条服务 IP 落在 APNIC 地区网段内（AliDNS 在 CN、Cloudflare 1.1.1.1 在 AU、APNs 两段 IPv6 在 SG）。APNIC 数据不能删改 | 8 条（见 E-09 明细） | 保留重叠，靠顺序（服务在前、地区 IP 在末尾）解决 | A. 接受这 8 条重叠；B. 生成地区 IP 时扣除服务 IP（地区文件将不再等于 APNIC 原始分配） |
| **E-10** | 共享源被多个场景的主库引用（如 @Google-Shared 同时服务 YouTube=流媒体、Gemini=AI 工具、Gmail=国外常用），而第 4 条要求聚合之间不重叠 | 10 份跨场景（见第四节） | 暂不分配 | A. 跨场景共享源只进「国外常用」/「国内直连」（按地区）；B. 进引用它的每个场景（会重叠，违反第 4 条）；C. 单独订阅，不进任何场景聚合 |
| **E-11** | 第 12 条要求旧 URL 永久保持相同命中。重做后原文件内容会被拆分或合并；旧聚合包含 41 条 promote_suffixes 根后缀（Google、Microsoft、Apple 等），这些后缀不在任何主库中，与第 13 条「聚合 = 主库并集」冲突 | 888 个旧 URL；41 条根后缀 | 计划：旧 URL 全部作为兼容产物，由新源文件加 domain-moves 映射反向生成，逐字节等于原内容；41 条根后缀单独存入兼容源，只用于旧聚合 URL | A. 批准此兼容方案；B. 把 41 条根后缀补进对应主库（会扩大主库范围，需逐条依据） |
| **E-13** | 子主机产品被父后缀覆盖：YouTube Music/Studio/TV 在 .youtube.com 内，企业微信在 .weixin.qq.com 内，Google 表格/幻灯片/表单的网页实际在 docs.google.com 下，iPlayer 在 bbc.co.uk 路径下等。按第 1 条应各一份，但第 2 条要求每条域名只归一份，无法按域名拆开 | 见下表 E-13 明细 | 留在父主库并标注；Google 表格等仅拆出跳转入口主机 | A. 留在父主库；B. 拆出子主机为 DOMAIN 规则，依赖顺序先于父后缀 |
| **E-14** | 游戏粒度：现有数据有按游戏立份的（Fortnite、Rocket League、FF XIV），也有按发行商合集的（暴雪、EA、Riot、Xbox、HoYoverse、Ubisoft） | 游戏分类 51→110 份 | 按第 1 条：每款独立游戏（有独立官网/App）一份；平台与启动器（Battle.net、EA app、Steam、Epic）各一份 | A. 按游戏（本表）；B. 按发行商/平台 |
| **E-15** | 同一产品有多个独立网址：Steam 商店与 steamcommunity.com、GOG.com 与 GOG Galaxy | 2 份 | 按「一个产品不许拆多份」合并 | A. 合并（本表）；B. 按独立网址拆 |
| **E-16** | 跨分类的同类服务场景不一致：翻译（DeepL=AI 工具，Google 翻译=国外常用）、视频会议（Zoom、Meet、Webex、Teams 等分散在办公/社交）、AI 编程工具与编辑器（Zed、Replit、StackBlitz） | 12 份 | 暂按现有分类计算，已逐个标注 | 请指定：翻译→?；会议→社交 / 国外常用；编辑器→AI 工具 / 开发工具 |

### B. E-06 明细：国际服务中嵌入的国内入口（暂未拆）

| 主库 | 规则 |
| --- | --- |
| Apple/AppleMaps | `gs-loc-cn.apple.com` |

国内主库中的国际入口同样待批：`didiglobal.com`（滴滴）、`vivoglobal.com/.cn`（vivo）、`.alibabacloud.com` 与 `dashscope-intl.aliyuncs.com`（阿里云）、一加与 realme 海外站、银联国际。

### C. E-09 明细：服务 IP 与地区 IP 重叠

| 主库 | 服务 IP | 地区 | APNIC 网段 |
| --- | --- | --- | --- |
| Apple/Apple-System | `2403:300:a42::/48` | SG | `2403:300::/32` |
| Apple/Apple-System | `2403:300:a51::/48` | SG | `2403:300::/32` |
| Network/AliDNS | `223.5.5.5/32` | CN | `223.0.0.0/12` |
| Network/AliDNS | `223.6.6.6/32` | CN | `223.0.0.0/12` |
| Network/AliDNS | `2400:3200::1/128` | CN | `2400:3200::/32` |
| Network/AliDNS | `2400:3200:baba::1/128` | CN | `2400:3200::/32` |
| Network/CloudflareDNS | `1.0.0.1/32` | AU | `1.0.0.0/24` |
| Network/CloudflareDNS | `1.1.1.1/32` | AU | `1.1.1.0/24` |

### D. E-12：单项归属待核（不改变当前归属，只列出）

这些条目需要联网核实跳转、停运或实际用途后才能定归属。我不会自行决定，核实结果交你批准。

| 对象 | 问题 |
| --- | --- |
| 主库 China/OnePlus | oneplus.com 海外站与 oneplus.cn 国内站的入口关系待核（E-06） |
| 主库 China/Realme | realme.com 海外站与国内站的入口关系待核（E-06） |
| 主库 China/Vivo | vivoglobal.com / vivoglobal.cn 是否为 vivo 海外站独立入口待核（E-06） |
| 主库 Developer/VSCode | .visualstudio.com 覆盖 VS Marketplace 与 Azure DevOps 旧组织地址 |
| 主库 Game/Luna | gaming.amazon.com（Prime Gaming）是否已并入 Luna |
| 主库 Game/MetaQuest | oculus.com 已跳转 meta.com，Quest 入口在 meta.com 路径下 |
| 主库 Media/Disney | .go.com 下 abc.go.com 等为 ABC 独立站点 |
| 主库 Media/DisneyPlus | bamgrid.com / dssott.com 是否也被 ESPN+ 使用（若是应进 @Disney-Shared） |
| 主库 Media/Hotstar | JioCinema 已并入 JioHotstar，需核实 jiocinema.com 仅跳转 |
| 主库 Media/Tudou | 土豆是否仍有独立入口（否则并入优酷） |
| 主库 Microsoft/Copilot | copilot.cloud.microsoft 属 Microsoft 365 Copilot 还是消费版 Copilot |
| 主库 Microsoft/PowerApps | api.admin.powerplatform.microsoft.com 为 Power Apps 与 Power Automate 共用管理接口 |
| 主库 Social/Facebook | Workplace 已于 2026 年停运，workplace.com 是否保留 |
| `.163yun.com` | 网易云（数帆）基础设施域，不是网易云音乐专属 |
| `.21cn.com` | 21CN 门户是否独立入口 |
| `.265.com` | 265 导航归属与现状待核 |
| `.alibaba-dme.com` | 阿里数字媒体 CDN，可能为阿里共享域 |
| `.alibaba.com` | 后缀同时覆盖 Alibaba.com 与集团多项服务 |
| `.bdn.dev` | 下载重定向域，确认共享性 |
| `.bytedance.com` | 公司站后缀同时覆盖产品接口 |
| `.caviar.com` | Caviar 是否仍运营 |
| `.chromebook.com` | ChromeOS 设备站，属系统平台（E-02）还是 Chrome（当前留 Chrome） |
| `.chromecast.com` | Chromecast 已停产，域名跳转 Google Store/TV，归属待定（当前留 Chrome） |
| `.cibntv.net` | CIBN 为独立广电机构 |
| `.domains.google` | Google Domains 已出售，属失效域名 |
| `.floonet.goog` | 联邦学习端点，确认属 Android 系统（E-02）还是共享 |
| `.geeksquad.com` | Geek Squad 是否独立入口 |
| `.gmodules.com` | iGoogle 已停运，属失效域名 |
| `.hujing-dme.com` | 阿里数字媒体 CDN，可能为阿里共享域 |
| `.jdx.com` | 京东工业品还是京东其他业务待核 |
| `.jira.com` | jira.com 若仅跳转 atlassian.com 则保留在 Atlassian |
| `.koubei.com` | 口碑是否仍有独立入口 |
| `.ksyun.com` | 金山云整域后缀，仅为快手 CDN 时范围过宽（第 8 条复核） |
| `.linefriends.com` | LINE FRIENDS 为独立公司站 |
| `.looker.com` | Looker 若已跳转 cloud.google.com 则留 Google Cloud，否则独立 |
| `.mandiant.com` | Mandiant 若已跳转 cloud.google.com 则留 Google Cloud，否则独立 |
| `.mtyun.com` | 美团云已停服，解析不一致 |
| `.neixin.cn` | 用途待核 |
| `.onethingcloud.com` | 网心科技独立产品 |
| `.paypal-gifts.com` | 独立礼品卡站待核 |
| `.quoracdn.net` | Quora 的 CDN，Quora 不在库（按第 2 条②留在 Poe 并标注） |
| `.qwenwork.cn` | 与钉钉的关系待核 |
| `.ritzcarlton.com` | 酒店子品牌站是否仍独立 |
| `.soku.com` | 搜库现状待核 |
| `.stadia.com` | Stadia 已停运，属失效域名（第 8 条） |
| `.tnt.com` | TNT 已并入 FedEx，是否仍有独立入口 |
| `.waldorfastoria.com` | 酒店子品牌站是否仍独立 |
| `.xn--ngstr-lra8j.com` | 用途未在来源中说明 |
| `api.admin.powerplatform.microsoft.com` | Power Platform 共用管理接口 |
| `audiocontentdownload.apple.com` | GarageBand/Logic 声音素材下载，归系统还是对应 App |
| `pg-bootstrap.itunes.apple.com` | 用途待核（留 Business Manager） |
| `play.itunes.apple.com` | 来源仅列于 Apple 企业清单，用途待核（留 Business Manager） |
| `vpp.itunes.apple.com` | VPP 被 Business Manager 与 School Manager 共用，已放 @Apple-Shared |

### E. E-13 / E-15 / E-16 已标注的主库

| 主库 | 标注 |
| --- | --- |
| AI/DeepL | E-16 翻译类：DeepL 在 AI 工具，Google 翻译在国外常用 |
| AI/Grok-Platform | E-13 xAI 官网与 API 控制台同在 .x.ai |
| AI/Replit | E-16 在线 IDE 归 AI 工具还是开发工具 |
| AI/Zed | E-16 编辑器归 AI 工具还是开发工具 |
| China/Xiaomi | E-13 小米云服务 i.mi.com 在 .mi.com 后缀内 |
| China/Xiaomi | E-02 .miui.com 为系统服务 |
| Cloud/Oracle | E-13 Oracle Cloud 控制台 cloud.oracle.com 在 .oracle.com 后缀内 |
| Developer/StackBlitz | E-16 在线 IDE |
| Game/GOG | E-15 GOG.com 与 GOG Galaxy 合并 |
| Game/Steam | E-15 Steam 商店与 steamcommunity.com 社区按「一个产品不许拆多份」合并 |
| Google/Docs | E-13 表格/幻灯片/表单网页实际都在 docs.google.com 下，拆出的独立主库只含跳转入口 |
| Google/Forms | E-13 见 Google/Docs |
| Google/Meet | E-16 会议类 |
| Google/Sheets | E-13 见 Google/Docs |
| Google/Slides | E-13 见 Google/Docs |
| Google/Translate | E-16 翻译类 |
| Knowledge/Wikimedia | E-13 Commons 与全站图片 upload.wikimedia.org 同在 .wikimedia.org |
| Media/BBCiPlayer | E-13 iPlayer、Sounds 位于 bbc.co.uk 路径下 |
| Media/FOD | E-13 FOD 位于 fujitv.co.jp 下 |
| Media/YouTube | E-13 music.youtube.com / studio.youtube.com / tv.youtube.com 在 .youtube.com 后缀内 |
| Microsoft/Teams | E-16 会议类 |
| Productivity/Atlassian | E-13 Jira、Confluence 共用多租户 atlassian.net |
| Productivity/VooV | E-16 会议类 |
| Productivity/Zoom | E-16 会议类 |
| Social/JitsiMeet | E-16 会议类 |
| Social/WeChat | E-13 企业微信 work.weixin.qq.com、微信支付商户 pay.weixin.qq.com 在 .weixin.qq.com 后缀内 |
| Social/Webex | E-16 会议类 |
| Social/Whereby | E-16 会议类 |

## 四、共享源文件（第 2 条③）

| 共享源 | 内容 | 规则数 | 引用主库数 | 引用方所在场景 | 待批 |
| --- | --- | ---: | ---: | --- | --- |
| @Alibaba-Shared | 阿里系电商共用 CDN（淘宝、天猫、1688、闲鱼、AliExpress 等） | 2 | 6 | 国内直连、国外常用 | E-10 |
| @Amazon-Shared | Amazon 系产品共用图片 CDN 与短链（Amazon、Prime Video、IMDb、Audible 等） | 8 | 5 | 国外常用、流媒体 | E-10 |
| @Anthropic-Shared | Claude、Claude Code 与开发者平台共用 SSO | 1 | 3 | AI 工具 |  |
| @Apple-Shared | Apple 多产品共用：mzstatic 资源、IDS 消息基础设施、短链、统计、VPP | 10 | 33 | 国内直连、国外常用、开发工具、流媒体、游戏、社交 | E-10 |
| @Baidu-Shared | 百度系产品共用静态资源与账号 | 8 | 11 | 国内直连 |  |
| @ByteDance-CN-Shared | 字节跳动国内产品共用（抖音、今日头条、西瓜、飞书等） | 14 | 5 | 国内直连 |  |
| @ByteDance-Intl-Shared | 字节跳动海外产品共用（TikTok 等） | 17 | 3 | 国外常用、流媒体 | E-10 |
| @Disney-Shared | Disney+ 与 Hulu 共用 | 1 | 2 | 流媒体 |  |
| @Google-Shared | Google 多产品共用：gstatic/ggpht/googleusercontent、下载与更新、reCAPTCHA、Widevine、短链 | 47 | 62 | AI 工具、国内直连、国外常用、开发工具、流媒体、社交 | E-10 |
| @Huawei-Shared | 华为终端产品共用 CDN | 5 | 4 | 国内直连 |  |
| @JD-Shared | 京东系产品共用图片与 CDN | 2 | 5 | 国内直连 |  |
| @Kakao-Shared | Kakao 系产品共用 CDN | 1 | 5 | 国外常用、游戏、社交 | E-10 |
| @Meta-Shared | Facebook、Instagram、Meta Quest 共用账户中心 | 1 | 4 | 游戏、社交 | E-10 |
| @Microsoft-Shared | Microsoft 多产品共用：登录界面资源、Graph、遥测、通用 CDN、短链 | 21 | 31 | AI 工具、国内直连、国外常用、开发工具、社交 | E-10 |
| @OPPO-Shared | OPPO、一加、realme 共用 CDN | 4 | 4 | 国内直连 |  |
| @OpenAI-Shared | ChatGPT、Sora 与开发者平台共用的登录和 CDN | 3 | 4 | AI 工具 |  |
| @Paramount-Shared | Paramount+、CBS、CBS News 共用视频基础设施 | 3 | 3 | 流媒体 |  |
| @Proton-Shared | Proton 各产品共用账号 | 1 | 8 | 国外常用 |  |
| @Sina-Shared | 新浪网与微博共用登录 | 2 | 2 | 国内直连 |  |
| @StackBlitz-Shared | Bolt.new 与 StackBlitz 共用 WebContainer 预览域 | 2 | 2 | AI 工具、开发工具 | E-10 |
| @StackExchange-Shared | Stack Exchange 各站共用静态资源 | 1 | 6 | 国外常用、开发工具 | E-10 |
| @Tencent-Shared | 腾讯系产品共用静态资源、QQ 互联登录与下载 | 14 | 9 | 国内直连 |  |

## 五、细分核对（第 3 条，三项全满足才拆）

| 现有细分 | 规则数 | 新所属主库 | ① 可干净分开 | ② ≥5 条 | ③ a/b | ③ 说明 | 结论 |
| --- | ---: | --- | :---: | :---: | :---: | --- | --- |
| AI/ClaudeAPI | 1 | AI/Anthropic-API | ✓ | ✗ | ✗ | 接口/控制台/计算端点，与第 3 条 OpenAI API 例同类 | **不拆** |
| AI/ClaudeConsole | 2 | AI/Anthropic-API | ✓ | ✗ | ✗ | 接口/控制台/计算端点，与第 3 条 OpenAI API 例同类 | **不拆** |
| AI/DeepSeekAPI | 2 | AI/DeepSeek | ✓ | ✗ | ✗ | 接口/控制台/计算端点，与第 3 条 OpenAI API 例同类 | **不拆** |
| AI/ElevenLabsAPI | 5 | AI/ElevenLabs | ✓ | ✓ | ✗ | 接口/控制台/计算端点，与第 3 条 OpenAI API 例同类 | **不拆** |
| AI/HuggingFaceCDN | 2 | AI/HuggingFace | ✓ | ✗ | ✗ | 不属于 a 类地区/线路需求或 b 类广告追踪 | **不拆** |
| AI/OpenAIAPI | 1 | AI/OpenAI-API | ✓ | ✗ | ✗ | 接口/控制台/计算端点，与第 3 条 OpenAI API 例同类 | **不拆** |
| AI/OpenAIPlatform | 2 | AI/OpenAI-API | ✓ | ✗ | ✗ | 接口/控制台/计算端点，与第 3 条 OpenAI API 例同类 | **不拆** |
| Apple/APNsPush | 4 | Apple/Apple-System | ✓ | ✗ | ? | 推送通道 | **不拆** |
| Apple/AccountLogin | 3 | Apple/AppleAccount | ✓ | ✗ | ✗ | 登录、认证或基础功能，与第 3 条 OpenAI Auth 例同类 | **不拆** |
| Apple/AppStoreDownload | 4 | @Apple-Shared、Apple/AppStore | ✗ | ✗ | ✗ | 不属于 a 类地区/线路需求或 b 类广告追踪 | **不拆** |
| Apple/AppVerification | 2 | Apple/Apple-System | ✓ | ✗ | ✗ | 登录、认证或基础功能，与第 3 条 OpenAI Auth 例同类 | **不拆** |
| Apple/AppleNews | 6 | Apple/AppleNews | ✓ | ✓ | ✗ | 不属于 a 类地区/线路需求或 b 类广告追踪 | **不拆（已作为独立主库）** |
| Apple/ApplePay | 2 | Apple/Wallet | ✓ | ✗ | ✗ | 不属于 a 类地区/线路需求或 b 类广告追踪 | **不拆** |
| Apple/Books | 1 | Apple/Books | ✓ | ✗ | ✗ | 不属于 a 类地区/线路需求或 b 类广告追踪 | **不拆（已作为独立主库）** |
| Apple/FindMy | 3 | Apple/FindMy、Apple/iCloud | ✗ | ✗ | ✗ | 不属于 a 类地区/线路需求或 b 类广告追踪 | **不拆（已作为独立主库）** |
| Apple/OCSP | 5 | Apple/Apple-System | ✓ | ✓ | ✗ | 登录、认证或基础功能，与第 3 条 OpenAI Auth 例同类 | **不拆** |
| Apple/Podcasts | 3 | Apple/Podcasts | ✓ | ✗ | ✗ | 不属于 a 类地区/线路需求或 b 类广告追踪 | **不拆（已作为独立主库）** |
| Apple/PrivateRelay | 3 | Apple/iCloud | ✓ | ✗ | ✗ | 不属于 a 类地区/线路需求或 b 类广告追踪 | **不拆** |
| Apple/SiriAndSearch | 2 | Apple/Apple-System | ✓ | ✗ | ✗ | 不属于 a 类地区/线路需求或 b 类广告追踪 | **不拆** |
| Apple/TestFlight | 2 | Apple/TestFlight | ✓ | ✗ | ✗ | 不属于 a 类地区/线路需求或 b 类广告追踪 | **不拆（已作为独立主库）** |
| Apple/UpdateCatalog | 4 | Apple/Apple-System | ✓ | ✗ | ✗ | 不属于 a 类地区/线路需求或 b 类广告追踪 | **不拆** |
| Apple/UpdateDownload | 7 | Apple/Apple-System | ✓ | ✓ | ? | 系统更新下载 | **待批 E-07** |
| Cloud/AWSBedrockRuntime | 20 | Cloud/AWS | ✓ | ✓ | ✗ | 接口/控制台/计算端点，与第 3 条 OpenAI API 例同类 | **不拆** |
| Cloud/AWSCompute | 36 | Cloud/AWS | ✓ | ✓ | ✗ | 接口/控制台/计算端点，与第 3 条 OpenAI API 例同类 | **不拆** |
| Cloud/AWSCredentials | 36 | Cloud/AWS | ✓ | ✓ | ✗ | 接口/控制台/计算端点，与第 3 条 OpenAI API 例同类 | **不拆** |
| Cloud/AWSECR | 35 | Cloud/AWS | ✓ | ✓ | ? | 容器镜像分发 | **待批 E-07** |
| Cloud/AWSS3 | 36 | Cloud/AWS | ✓ | ✓ | ✓ | 云存储（第 3 条 a 明列） | **拆** |
| Cloud/AliyunOSS | 33 | Cloud/Aliyun | ✓ | ✓ | ✓ | 云存储（第 3 条 a 明列） | **拆** |
| Developer/GitHubAPI | 2 | Developer/GitHub | ✓ | ✗ | ✗ | 接口/控制台/计算端点，与第 3 条 OpenAI API 例同类 | **不拆** |
| Developer/GitHubActions | 1 | Developer/GitHub | ✓ | ✗ | ✗ | 不属于 a 类地区/线路需求或 b 类广告追踪 | **不拆** |
| Developer/GitHubDownloads | 6 | Developer/GitHub | ✓ | ✓ | ? | Release 与大文件下载 | **待批 E-07** |
| Developer/GitHubPackages | 7 | Developer/GitHub | ✓ | ✓ | ? | 软件包分发 | **待批 E-07** |
| Game/BlizzardDownload | 3 | Game/Blizzard | ✓ | ✗ | ✗ | 不属于 a 类地区/线路需求或 b 类广告追踪 | **不拆** |
| Game/MinecraftDownload | 3 | Game/Minecraft | ✓ | ✗ | ✗ | 不属于 a 类地区/线路需求或 b 类广告追踪 | **不拆** |
| Game/NintendoStore | 2 | Game/Nintendo | ✓ | ✗ | ✗ | 不属于 a 类地区/线路需求或 b 类广告追踪 | **不拆** |
| Game/PlayStationStore | 2 | Game/PlayStation | ✓ | ✗ | ✗ | 不属于 a 类地区/线路需求或 b 类广告追踪 | **不拆** |
| Game/RobloxGameplay | 2 | Game/Roblox | ✓ | ✗ | ✗ | 不属于 a 类地区/线路需求或 b 类广告追踪 | **不拆** |
| Game/XboxLive | 1 | Game/Xbox | ✓ | ✗ | ✗ | 不属于 a 类地区/线路需求或 b 类广告追踪 | **不拆** |
| Google/AndroidOTA | 3 | Google/Android | ✓ | ✗ | ✗ | 不属于 a 类地区/线路需求或 b 类广告追踪 | **不拆** |
| Google/DriveDownload | 3 | Google/Drive | ✓ | ✗ | ✗ | 不属于 a 类地区/线路需求或 b 类广告追踪 | **不拆** |
| Google/FCMDelivery | 10 | Google/Android | ✓ | ✓ | ? | 推送通道 | **待批 E-07** |
| Google/MeetMedia | 2 | Google/Meet | ✓ | ✗ | ✗ | 不属于 a 类地区/线路需求或 b 类广告追踪 | **不拆** |
| Google/PlayDownload | 2 | Google/Play | ✓ | ✗ | ✗ | 不属于 a 类地区/线路需求或 b 类广告追踪 | **不拆** |
| Google/WorkspaceEditors | 6 | Google/Forms、Google/Sheets、Google/Slides | ✗ | ✓ | ✗ | 不属于 a 类地区/线路需求或 b 类广告追踪 | **不拆** |
| Media/BilibiliCDN | 3 | Media/Bilibili | ✓ | ✗ | ✗ | 不属于 a 类地区/线路需求或 b 类广告追踪 | **不拆** |
| Media/NetEaseMusicCDN | 1 | Media/NetEaseMusic | ✓ | ✗ | ✗ | 不属于 a 类地区/线路需求或 b 类广告追踪 | **不拆** |
| Media/SpotifyAuth | 2 | Media/Spotify | ✓ | ✗ | ✗ | 登录、认证或基础功能，与第 3 条 OpenAI Auth 例同类 | **不拆** |
| Media/SpotifyCDN | 2 | Media/Spotify | ✓ | ✗ | ✗ | 不属于 a 类地区/线路需求或 b 类广告追踪 | **不拆** |
| Media/TwitchChat | 2 | Media/Twitch | ✓ | ✗ | ✗ | 不属于 a 类地区/线路需求或 b 类广告追踪 | **不拆** |
| Media/TwitchPlayback | 3 | Media/Twitch | ✓ | ✗ | ✗ | 不属于 a 类地区/线路需求或 b 类广告追踪 | **不拆** |
| Media/YouTubeUpload | 2 | Media/YouTube | ✓ | ✗ | ✗ | 不属于 a 类地区/线路需求或 b 类广告追踪 | **不拆** |
| Media/YouTubeVideoCDN | 1 | Media/YouTube | ✓ | ✗ | ✗ | 不属于 a 类地区/线路需求或 b 类广告追踪 | **不拆** |
| Microsoft/EdgeDelivery | 1 | Microsoft/Windows-System | ✓ | ✗ | ✗ | 不属于 a 类地区/线路需求或 b 类广告追踪 | **不拆** |
| Microsoft/EntraSignIn | 8 | Microsoft/Entra | ✓ | ✓ | ✗ | 登录、认证或基础功能，与第 3 条 OpenAI Auth 例同类 | **不拆** |
| Microsoft/ExchangeOnline | 4 | Microsoft/Outlook | ✓ | ✗ | ✗ | 登录、认证或基础功能，与第 3 条 OpenAI Auth 例同类 | **不拆** |
| Microsoft/OutlookPersonal | 3 | Microsoft/Outlook | ✓ | ✗ | ✗ | 登录、认证或基础功能，与第 3 条 OpenAI Auth 例同类 | **不拆** |
| Microsoft/PersonalAccount | 3 | Microsoft/Account | ✓ | ✗ | ✗ | 登录、认证或基础功能，与第 3 条 OpenAI Auth 例同类 | **不拆** |
| Social/DiscordMedia | 4 | Social/Discord | ✓ | ✗ | ✗ | 不属于 a 类地区/线路需求或 b 类广告追踪 | **不拆** |
| Social/DiscordVoice | 2 | Social/Discord | ✓ | ✗ | ✗ | 不属于 a 类地区/线路需求或 b 类广告追踪 | **不拆** |
| Social/TelegramBotAPI | 1 | Social/Telegram | ✓ | ✗ | ✗ | 接口/控制台/计算端点，与第 3 条 OpenAI API 例同类 | **不拆** |
| Social/TelegramDownload | 4 | Social/Telegram | ✓ | ✗ | ✗ | 不属于 a 类地区/线路需求或 b 类广告追踪 | **不拆** |
| Social/WeChatPay | 1 | Social/WeChat | ✓ | ✗ | ✗ | 不属于 a 类地区/线路需求或 b 类广告追踪 | **不拆** |
| Social/WeChatWork | 1 | Social/WeChat | ✓ | ✗ | ✗ | 不属于 a 类地区/线路需求或 b 类广告追踪 | **不拆** |

另外检查了主库中有没有满足三项、但目前未单列的子功能：存储类域名段只有 AWS S3、阿里云 OSS 两组达到 5 条，已在上表；视频、音乐 CDN 段均不足 5 条，或与主服务共用（如 googlevideo.com 同时服务 Drive 视频）。不再单列的 56 份细分，其规则仍完整保留在主库中；旧 URL 按 E-11 兼容方案继续生成。

## 六、主库分类表（全量）

列说明：**条号**＝命中的标准（1＝独立入口；1 拆出＝从原文件按第 1 条拆出；1 并入＝合并了无独立入口的原文件；2②＝含第三方域名需标注；3＝有细分；4＝场景归属）。**来源/变更**只列有变化的主库；未写的表示原文件原样成为一份主库。

### AI（93 份）

| 主库 | 名称 | 独立入口 | 聚合 | 细分 | 规则 | 条号 | 来源/变更 | 第三方（2②） | 例外 |
| --- | --- | --- | --- | --- | ---: | --- | --- | --- | --- |
| AIStudio | Google AI Studio | aistudio.google.com | AI 工具 |  | 4 | 1、1 拆出、4 | AI/Gemini |  |  |
| Anthropic | Anthropic 官网 | anthropic.ai | AI 工具 |  | 7 | 1、1 并入、4 | AI/Anthropic、AI/Claude；移出 1 条 |  |  |
| Anthropic-API | Claude 开发者平台 | console.anthropic.com | AI 工具 |  | 4 | 1、1 并入、4 | AI/Anthropic-API、AI/Anthropic |  |  |
| Antigravity | Google Antigravity | antigravity.google | AI 工具 |  | 11 | 1、4 |  |  |  |
| AssemblyAI | AssemblyAI | assemblyai.com | AI 工具 |  | 1 | 1、4 |  |  |  |
| Augment | Augment Code | augmentcode.com | AI 工具 |  | 1 | 1、4 |  |  |  |
| BlackForestLabs | FLUX | bfl.ai | AI 工具 |  | 1 | 1、4 |  |  |  |
| Bolt | Bolt.new | bolt.new | AI 工具 |  | 2 | 1、4 | 移出 3 条 |  |  |
| Cerebras | Cerebras | cerebras.ai | AI 工具 |  | 1 | 1、4 |  |  |  |
| CharacterAI | Character.ai | character.ai | AI 工具 |  | 2 | 1、4 |  |  |  |
| ChatGPT | ChatGPT | chatgpt.com | AI 工具 |  | 10 | 1、1 并入、4 | AI/ChatGPT、AI/OpenAI |  |  |
| Civitai | Civitai | civitai.com | AI 工具 |  | 1 | 1、4 |  |  |  |
| Claude | Claude | claude.ai | AI 工具 |  | 8 | 1、4 | 移出 4 条 |  |  |
| ClaudeCode | Claude Code | code.claude.com | AI 工具 |  | 1 | 1、1 拆出、4 | AI/Claude |  |  |
| Cline | Cline | cline.bot | AI 工具 |  | 1 | 1、4 |  |  |  |
| Cohere | Cohere | cohere.com | AI 工具 |  | 2 | 1、4 |  |  |  |
| Coze | Coze | coze.com | AI 工具 |  | 1 | 1、4 |  |  |  |
| CozeCN | 扣子国内版 | coze.cn | 国内直连 |  | 1 | 1、4 |  |  |  |
| Cursor | Cursor | cursor.com | AI 工具 |  | 5 | 1、4 |  |  |  |
| DeepL | DeepL | deepl.com | AI 工具 |  | 2 | 1、4 |  |  | E-16 翻译类：DeepL 在 AI 工具，Google 翻译在国外常用 |
| DeepMind | DeepMind | deepmind.google | AI 工具 |  | 2 | 1、4 |  |  |  |
| DeepSeek | 深度求索 | deepseek.com | 国内直连 |  | 1 | 1、4 |  |  |  |
| Deepgram | Deepgram | deepgram.com | AI 工具 |  | 1 | 1、4 |  |  |  |
| Devin | Devin | devin.ai | AI 工具 |  | 2 | 1、4 |  |  |  |
| Dify | Dify | dify.ai | AI 工具 |  | 1 | 1、4 |  |  |  |
| Doubao | 豆包 | doubao.com | 国内直连 |  | 1 | 1、4 |  |  |  |
| ElevenLabs | ElevenLabs | elevenlabs.io | AI 工具 |  | 2 | 1、4 |  |  |  |
| Exa | Exa | exa.ai | AI 工具 |  | 1 | 1、4 |  |  |  |
| Fal | fal平台 | fal.ai | AI 工具 |  | 2 | 1、4 |  |  |  |
| Fireworks | Fireworks | fireworks.ai | AI 工具 |  | 1 | 1、4 |  |  |  |
| FishAudio | Fish语音 | fish.audio | AI 工具 |  | 1 | 1、4 |  |  |  |
| Gemini | Gemini | gemini.google.com | AI 工具 |  | 1 | 1、4 | 移出 5 条 |  |  |
| GeminiEnterprise | GeminiEnterprise | enterprise.gemini.google.com | AI 工具 |  | 1 | 1、4 |  |  |  |
| Genspark | Genspark | genspark.ai | AI 工具 |  | 1 | 1、4 |  |  |  |
| GitHubCopilot | GitHubCopilot | githubcopilot.com | AI 工具 |  | 10 | 1、2②、4 |  | 7 条：production-copilot-host.webpubsub.azure.com production-copilot-host-centralus.webpubsub.azure.com … |  |
| GoogleLabs | GoogleLabs | labs.google | AI 工具 |  | 1 | 1、4 |  |  |  |
| Grok | Grok | grok.com | AI 工具 |  | 3 | 1、4 |  |  |  |
| Grok-Platform | Grok-Platform | x.ai | AI 工具 |  | 1 | 1、4 |  |  | E-13 xAI 官网与 API 控制台同在 .x.ai |
| Groq | Groq | groq.com | AI 工具 |  | 1 | 1、4 |  |  |  |
| HuggingFace | HuggingFace | huggingface.co | AI 工具 |  | 5 | 1、4 |  |  |  |
| Hunyuan | 腾讯混元 | hunyuan.tencent.com | 国内直连 |  | 2 | 1、4 |  |  |  |
| Ideogram | Ideogram | ideogram.ai | AI 工具 |  | 1 | 1、4 |  |  |  |
| Jules | Jules | jules.google.com | AI 工具 |  | 1 | 1、1 拆出、4 | AI/Gemini |  |  |
| Kimi | Kimi 智能助手 | kimi.com | 国内直连 |  | 4 | 1、4 |  |  |  |
| Kimi-API | 月之暗面开放平台 | kimi.ai | 国内直连 |  | 4 | 1、4 |  |  |  |
| Kling | 可灵 | klingai.com | AI 工具 |  | 1 | 1、4 |  |  |  |
| KlingCN | 可灵国内 | klingai.kuaishou.com | 国内直连 |  | 1 | 1、4 |  |  |  |
| LMStudio | LMStudio | lmstudio.ai | AI 工具 |  | 1 | 1、4 |  |  |  |
| Lovable | Lovable | lovable.dev | AI 工具 |  | 1 | 1、4 |  |  |  |
| Luma | Luma | lumalabs.ai | AI 工具 |  | 1 | 1、4 |  |  |  |
| Manus | Manus | manus.im | AI 工具 |  | 1 | 1、4 |  |  |  |
| MetaAI | Meta AI | meta.ai | AI 工具 |  | 1 | 1、4 | 移出 1 条 |  |  |
| Midjourney | Midjourney | midjourney.com | AI 工具 |  | 2 | 1、4 |  |  |  |
| MiniMax | MiniMax | www.minimax.io | AI 工具 |  | 2 | 1、4 |  |  |  |
| MiniMax-API | MiniMax-API | platform.minimax.io | AI 工具 |  | 3 | 1、4 |  |  |  |
| MiniMaxCN | MiniMax 国内 | minimax.cn | 国内直连 |  | 2 | 1、4 |  |  |  |
| Mistral | Mistral | mistral.ai | AI 工具 |  | 1 | 1、4 |  |  |  |
| ModelScope | 魔搭社区 | modelscope.cn | 国内直连 |  | 1 | 1、4 |  |  |  |
| MozillaAI | Mozilla.ai | mozilla.ai | AI 工具 |  | 1 | 1、1 拆出、4 | Developer/Mozilla |  |  |
| Muse | Meta Muse | muse.ai | AI 工具 |  | 1 | 1、4 |  |  |  |
| NotebookLM | NotebookLM | notebooklm.google.com | AI 工具 |  | 2 | 1、4 |  |  |  |
| Ollama | Ollama | ollama.com | AI 工具 |  | 2 | 1、4 |  |  |  |
| OpenAI | OpenAI 官网 | openai.com | AI 工具 |  | 6 | 1、4 | 移出 5 条 |  |  |
| OpenAI-API | OpenAI 开发者平台 | platform.openai.com | AI 工具 |  | 6 | 1、1 并入、4 | AI/OpenAI-API、AI/OpenAI |  |  |
| OpenRouter | OpenRouter | openrouter.ai | AI 工具 |  | 1 | 1、4 |  |  |  |
| OpenWebUI | OpenWebUI | openwebui.com | AI 工具 |  | 1 | 1、4 |  |  |  |
| Perplexity | Perplexity | perplexity.ai | AI 工具 |  | 3 | 1、4 |  |  |  |
| Pika | Pika | pika.art | AI 工具 |  | 1 | 1、4 |  |  |  |
| Poe | Poe | poe.com | AI 工具 |  | 4 | 1、2②、4 |  | .quoracdn.net |  |
| Qianwen | 通义千问网页版 | qianwen.com | 国内直连 |  | 1 | 1、4 |  |  |  |
| Qwen | 通义千问 | qwen.ai | 国内直连 |  | 2 | 1、4 |  |  |  |
| Replicate | Replicate | replicate.com | AI 工具 |  | 1 | 1、4 |  |  |  |
| Replit | Replit | replit.com | AI 工具 |  | 3 | 1、4 |  |  | E-16 在线 IDE 归 AI 工具还是开发工具 |
| Runway | Runway | runway.com | AI 工具 |  | 4 | 1、4 |  |  |  |
| RunwayAPI | Runway开发接口 | api.dev.runwayml.com | AI 工具 |  | 1 | 1、4 |  |  |  |
| SambaNova | SambaNova | sambanova.ai | AI 工具 |  | 1 | 1、4 |  |  |  |
| SiliconFlow | 硅基流动 | siliconflow.com | AI 工具 |  | 1 | 1、4 |  |  |  |
| SiliconFlowCN | 硅基流动国内 | siliconflow.cn | 国内直连 |  | 1 | 1、4 |  |  |  |
| Sora | Sora | sora.com | AI 工具 |  | 1 | 1、1 拆出、4 | AI/OpenAI |  |  |
| Spark | 讯飞星火 | xfyun.cn | 国内直连 |  | 1 | 1、4 |  |  |  |
| Stability | Stability | stability.ai | AI 工具 |  | 1 | 1、4 |  |  |  |
| StepFun | 阶跃星辰 | stepfun.com | 国内直连 |  | 1 | 1、4 |  |  |  |
| Suno | Suno | suno.com | AI 工具 |  | 1 | 1、4 |  |  |  |
| Tavily | Tavily | tavily.com | AI 工具 |  | 1 | 1、4 |  |  |  |
| Together | Together | together.ai | AI 工具 |  | 1 | 1、4 |  |  |  |
| Trae | Trae 国际版 | trae.ai | AI 工具 |  | 1 | 1、4 |  |  |  |
| TraeCN | Trae 国内版 | trae.cn | 国内直连 |  | 1 | 1、4 |  |  |  |
| V0 | V0 | v0.app | AI 工具 |  | 2 | 1、4 |  |  |  |
| Wenxin | 文心一言 | yiyan.baidu.com | 国内直连 |  | 2 | 1、4 |  |  |  |
| Windsurf | Windsurf | windsurf.com | AI 工具 |  | 4 | 1、4 |  |  |  |
| Yuanbao | 腾讯元宝 | yuanbao.tencent.com | 国内直连 |  | 2 | 1、4 |  |  |  |
| Zed | Zed | zed.dev | AI 工具 |  | 1 | 1、4 |  |  | E-16 编辑器归 AI 工具还是开发工具 |
| Zhipu | 智谱清言 | bigmodel.cn | 国内直连 |  | 3 | 1、4 |  |  |  |

### Apple（33 份）

| 主库 | 名称 | 独立入口 | 聚合 | 细分 | 规则 | 条号 | 来源/变更 | 第三方（2②） | 例外 |
| --- | --- | --- | --- | --- | ---: | --- | --- | --- | --- |
| AppStore | App Store | apps.apple.com | 国外常用 |  | 15 | 1、4 | 移出 5 条 |  |  |
| AppStoreConnect | App Store Connect | appstoreconnect.apple.com | 开发工具 |  | 1 | 1、1 拆出、4 | Apple/Developer |  |  |
| Apple | Apple 官网 | apple.com | 国外常用 |  | 15 | 1、1 拆出、4 | Apple/AppleCore |  |  |
| Apple-CN | Apple 中国官网 | apple.com.cn | 国内直连 |  | 1 | 1、1 拆出、4 | Apple/AppleCore |  |  |
| Apple-System | Apple 系统服务（待批 E-02） | 无（系统级） | 国外常用 |  | 79 | 1、1 并入、2②、4 | Apple/AppStore、Apple/AppleCore、Apple/AppleEnterprise、Apple/AppleIntelligence、Apple/Push、Apple/SoftwareUpdate | 6 条：apple-relay.cloudflare.com apple-relay.fastly-edge.com … |  |
| AppleAccount | Apple 账户 | account.apple.com | 国外常用 |  | 8 | 1、4 | 移出 6 条 |  |  |
| AppleBusinessConnect | Apple Business Connect | businessconnect.apple.com | 国外常用 |  | 1 | 1、1 拆出、4 | Apple/AppleEnterprise |  |  |
| AppleBusinessManager | Apple Business Manager | business.apple.com | 国外常用 |  | 12 | 1、1 拆出、4 | Apple/AppleEnterprise |  |  |
| AppleMaps | Apple 地图 | apple-mapkit.com | 国外常用 |  | 5 | 1、4 |  |  |  |
| AppleMusic | Apple Music | music.apple.com | 流媒体 |  | 11 | 1、4 | 移出 4 条 |  |  |
| AppleMusicClassical | Apple Music Classical | classical.music.apple.com | 流媒体 |  | 1 | 1、1 拆出、4 | Apple/AppleMusic |  |  |
| AppleNews | Apple News | news.apple.com | 国外常用 |  | 6 | 1、1 拆出、4 | Apple/AppleCore |  |  |
| AppleSchoolManager | Apple School Manager | school.apple.com | 国外常用 |  | 4 | 1、1 拆出、4 | Apple/AppleEnterprise |  |  |
| AppleTV | Apple TV | tv.apple.com | 流媒体 |  | 7 | 1、4 |  |  |  |
| Beats | Beats | beatsbydre.com | 国外常用 |  | 1 | 1、1 拆出、4 | Apple/AppleCore |  |  |
| Books | Apple Books | books.apple.com | 国外常用 |  | 1 | 1、1 拆出、4 | Apple/AppleCore |  |  |
| Developer | Apple Developer | developer.apple.com | 开发工具 |  | 3 | 1、4 | 移出 5 条 |  |  |
| FaceTime | FaceTime | facetime.apple.com | 社交 |  | 1 | 1、1 拆出、4 | Apple/Messaging |  |  |
| FeedbackAssistant | 反馈助理 Feedback Assistant | feedbackassistant.apple.com | 开发工具 |  | 1 | 1、1 拆出、4 | Apple/Developer |  |  |
| FindMy | 查找 Find My | findmy.apple.com | 国外常用 |  | 1 | 1、1 拆出、4 | Apple/iCloud |  |  |
| Fitness | Apple Fitness | fitness.apple.com | 国外常用 |  | 1 | 1、1 拆出、4 | Apple/AppleCore |  |  |
| GameCenter | Game Center | Game Center / 游戏 App | 游戏 |  | 1 | 1、1 拆出、4 | Apple/iCloud |  |  |
| MFi | MFi 计划 | mfi.apple.com | 开发工具 |  | 1 | 1、1 拆出、4 | Apple/Developer |  |  |
| Messages | 信息 iMessage | imessage.apple.com | 社交 |  | 1 | 1、1 拆出、4 | Apple/Messaging |  |  |
| Podcasts | Apple Podcasts | podcasts.apple.com | 流媒体 |  | 3 | 1、1 拆出、4 | Apple/AppleMusic |  |  |
| Schoolwork | 课业 Schoolwork | Schoolwork App | 国外常用 |  | 2 | 1、1 拆出、4 | Apple/AppleEnterprise |  |  |
| SwiftPlaygrounds | Swift Playgrounds | Swift Playgrounds App | 开发工具 |  | 2 | 1、1 拆出、4 | Apple/Developer |  |  |
| TestFlight | TestFlight | testflight.apple.com | 国外常用 |  | 2 | 1、1 拆出、4 | Apple/AppStore |  |  |
| Wallet | Wallet 与 Apple Pay | wallet.apple.com | 国外常用 |  | 8 | 1、1 并入、4 | Apple/AppleAccount、Apple/AppleCore |  |  |
| Weather | Apple 天气 | 天气 App | 国外常用 |  | 3 | 1、4 |  |  |  |
| iCloud | iCloud | icloud.com | 国外常用 |  | 9 | 1、4 | 移出 5 条 |  |  |
| iCloud-CN | iCloud（云上贵州） | icloud.com.cn | 国内直连 |  | 2 | 1、1 拆出、4 | Apple/iCloud |  |  |
| iWork | iWork | iwork.apple.com | 国外常用 |  | 1 | 1、1 拆出、4 | Apple/iCloud |  |  |

### Google（56 份）

| 主库 | 名称 | 独立入口 | 聚合 | 细分 | 规则 | 条号 | 来源/变更 | 第三方（2②） | 例外 |
| --- | --- | --- | --- | --- | ---: | --- | --- | --- | --- |
| Accounts | Google 账号 | myaccount.google.com | 国外常用 |  | 5 | 1、4 | 移出 4 条 |  |  |
| Android | Android（官网与系统服务，待批 E-02） | android.com | 国外常用 |  | 25 | 1、1 并入、4 | Google/Android、Google/FCM、Google/SharedServices；移出 1 条 |  |  |
| Android-CN | Android 开发者中国 | developer.android.google.cn | 国内直连 |  | 1 | 1、1 拆出、4 | Google/Android |  |  |
| AppsScript | Apps Script | script.google.com | 开发工具 |  | 2 | 1、1 拆出、4 | Google/Docs |  |  |
| ArtsAndCulture | Google 艺术与文化 | artsandculture.google.com | 国外常用 |  | 2 | 1、1 拆出、4 | Google/Search |  |  |
| Books | Google 图书 | books.google.com | 国外常用 |  | 1 | 1、1 拆出、4 | Google/Search |  |  |
| Calendar | Calendar | calendar.google.com | 国外常用 |  | 2 | 1、4 |  |  |  |
| Chat | Chat | chat.google.com | 社交 |  | 2 | 1、4 |  |  |  |
| Chrome | 谷歌浏览器 | chrome.google.com | 国外常用 |  | 12 | 1、1 并入、4 | Google/Chrome、Google/SharedServices；移出 6 条 |  |  |
| Chrome-CN | Chrome 开发者中国 | developer.chrome.google.cn | 国内直连 |  | 1 | 1、1 拆出、4 | Google/Chrome |  |  |
| ChromeWebStore | Chrome 应用商店 | chromewebstore.google.com | 国外常用 |  | 2 | 1、1 拆出、4 | Google/Chrome |  |  |
| Classroom | Google 课堂 | classroom.google.com | 国外常用 |  | 1 | 1、1 拆出、4 | Google/Workspace |  |  |
| Cloud | Cloud | pkg.dev | 开发工具 |  | 40 | 1、4 | 移出 1 条 |  |  |
| Cloud-CN | Google Cloud 文档中国 | docs.cloud.google.cn | 国内直连 |  | 1 | 1、1 拆出、4 | Google/Cloud |  |  |
| Developers | Developers | googlesource.com | 开发工具 |  | 9 | 1、4 | 移出 14 条 |  |  |
| Developers-CN | Google 开发者中国 | developers.google.cn | 国内直连 |  | 1 | 1、1 拆出、4 | Google/Developers |  |  |
| Docs | Docs | docs.google.com | 国外常用 |  | 2 | 1、4 | 移出 10 条 |  | E-13 表格/幻灯片/表单网页实际都在 docs.google.com 下，拆出的独立主库只含跳转入口 |
| Drive | Drive | drive.google.com | 国外常用 |  | 7 | 1、4 | 移出 1 条 |  |  |
| Earth | Google 地球 | earth.google.com | 国外常用 |  | 2 | 1、1 并入、4 | Google/Search、Google/SharedServices |  |  |
| FeedBurner | FeedBurner | feedburner.google.com | 国外常用 |  | 1 | 1、1 拆出、4 | Google/Search |  |  |
| Finance | Google 财经 | finance.google.com | 国外常用 |  | 1 | 1、1 拆出、4 | Google/Search |  |  |
| Fitbit | Fitbit | fitbit.com | 国外常用 |  | 1 | 1、1 拆出、4 | Google/SharedServices |  |  |
| Flights | Google 航班 | flights.google.com | 国外常用 |  | 2 | 1、1 拆出、4 | Google/Search |  |  |
| Fonts | Fonts | fonts.google.com | 国外常用 |  | 3 | 1、4 |  |  |  |
| Forms | Google 表单 | forms.google.com | 国外常用 |  | 3 | 1、1 拆出、4 | Google/Docs |  | E-13 见 Google/Docs |
| Gmail | Gmail | gmail.com | 国外常用 |  | 6 | 1、4 |  |  |  |
| Google | Google 官网与公司站 | about.google | 国外常用 |  | 25 | 1、1 并入、4 | Google/Search、Google/SharedServices |  |  |
| GoogleAdmin | Google 管理控制台 | admin.google.com | 国外常用 |  | 2 | 1、1 拆出、4 | Google/Accounts |  |  |
| GoogleFiber | Google Fiber | fiber.google.com | 国外常用 |  | 2 | 1、1 并入、4 | Google/Search、SpeedTest/GoogleFiber |  |  |
| GoogleHome | Google Home 与 Nest | home.google | 国外常用 |  | 2 | 1、1 并入、4 | Google/Search、Google/SharedServices |  |  |
| GoogleOne | Google One | one.google.com | 国外常用 |  | 1 | 1、1 拆出、4 | Google/Drive |  |  |
| GoogleTV | Google TV | tv.google | 流媒体 |  | 1 | 1、1 拆出、4 | Google/Search |  |  |
| Groups | Google 网上论坛 | groups.google.com | 国外常用 |  | 2 | 1、1 并入、4 | Google/Search、Google/Workspace |  |  |
| Keep | Google Keep | keep.google.com | 国外常用 |  | 1 | 1、1 拆出、4 | Google/Workspace |  |  |
| Lens | Google 智能镜头 | lens.google | 国外常用 |  | 1 | 1、1 拆出、4 | Google/Search |  |  |
| Maps | Maps | maps.google.com | 国外常用 |  | 54 | 1、1 并入、4 | Google/Maps、Google/Search |  |  |
| Meet | Meet | meet.google | 国外常用 |  | 6 | 1、4 |  |  | E-16 会议类 |
| News | Google 新闻 | news.google.com | 国外常用 |  | 1 | 1、1 拆出、4 | Google/Search |  |  |
| Patents | Google 专利 | patents.google.com | 国外常用 |  | 1 | 1、1 拆出、4 | Google/Search |  |  |
| Photos | Photos | picasa.com | 国外常用 |  | 5 | 1、1 并入、4 | Google/Photos、Google/Search |  |  |
| Play | Play | play.google | 国外常用 |  | 14 | 1、4 |  |  |  |
| Scholar | Scholar | googlescholar.com | 国外常用 |  | 3 | 1、4 |  |  |  |
| Search | Google 搜索 | google.ae | 国外常用 |  | 196 | 1、4 | 移出 52 条 |  |  |
| Sheets | Google 表格 | sheets.google.com | 国外常用 |  | 2 | 1、1 拆出、4 | Google/Docs |  | E-13 见 Google/Docs |
| Shopping | Google 购物 | shopping.google.com | 国外常用 |  | 1 | 1、1 拆出、4 | Google/Search |  |  |
| Sites | Google 协作平台 | sites.google.com | 国外常用 |  | 1 | 1、1 拆出、4 | Google/Docs |  |  |
| Slides | Google 幻灯片 | slides.google.com | 国外常用 |  | 2 | 1、1 拆出、4 | Google/Docs |  | E-13 见 Google/Docs |
| Snapseed | Snapseed | snapseed.com | 国外常用 |  | 1 | 1、1 拆出、4 | Google/Search |  |  |
| Store | Google Store | store.google.com | 国外常用 |  | 5 | 1、1 拆出、4 | Google/Search |  |  |
| Takeout | Google Takeout | takeout.google.com | 国外常用 |  | 1 | 1、1 拆出、4 | Google/Accounts |  |  |
| Tasks | Google Tasks | tasks.google.com | 国外常用 |  | 1 | 1、1 拆出、4 | Google/Workspace |  |  |
| Translate | Translate | translate.goog | 国外常用 |  | 3 | 1、4 |  |  | E-16 翻译类 |
| Trends | Google 趋势 | trends.google.com | 国外常用 |  | 1 | 1、1 拆出、4 | Google/Search |  |  |
| Vault | Google Vault | vault.google.com | 国外常用 |  | 1 | 1、1 拆出、4 | Google/Accounts |  |  |
| Wallet | Wallet | wallet.google.com | 国外常用 |  | 5 | 1、4 |  |  |  |
| Workspace | 谷歌办公套件 | workspace.google.com | 国外常用 |  | 9 | 1、4 | 移出 4 条 |  |  |

### Microsoft（28 份）

| 主库 | 名称 | 独立入口 | 聚合 | 细分 | 规则 | 条号 | 来源/变更 | 第三方（2②） | 例外 |
| --- | --- | --- | --- | --- | ---: | --- | --- | --- | --- |
| Account | Microsoft 账户 | account.microsoft.com | 国外常用 |  | 5 | 1、4 | 移出 21 条 |  |  |
| Azure | Azure | portal.azure.com | 开发工具 |  | 10 | 1、4 | 移出 13 条 |  |  |
| Azure-CN | Azure 中国（世纪互联） | azure.cn | 国内直连 |  | 1 | 1、1 拆出、4 | Microsoft/Azure |  |  |
| Bing | Bing | bing.com | 国外常用 |  | 10 | 1、4 | 移出 2 条 |  |  |
| Bing-CN | 必应中国 | cn.bing.com | 国内直连 |  | 2 | 1、1 拆出、4 | Microsoft/Bing |  |  |
| Copilot | Copilot | copilot.microsoft.com | AI 工具 |  | 4 | 1、4 |  |  | E-12 copilot.cloud.microsoft 属 Microsoft 365 Copilot 还是消费版 Copilot |
| Defender | Microsoft Defender | defender.microsoft.com | 国外常用 |  | 3 | 1、1 并入、4 | Microsoft/Azure、Microsoft/Office；移出 6 条 |  |  |
| Edge | Edge | microsoft.com/edge | 国外常用 |  | 6 | 1、4 | 移出 2 条 |  |  |
| Entra | Microsoft Entra ID | entra.microsoft.com | 国外常用 |  | 18 | 1、1 并入、4 | Microsoft/Account、Microsoft/Azure、Microsoft/SharedServices |  |  |
| MSN | 微软资讯 | msn.com | 国外常用 |  | 2 | 1、4 | 移出 1 条 |  |  |
| MSN-CN | MSN 中国 | msn.cn | 国内直连 |  | 1 | 1、1 拆出、4 | Microsoft/MSN |  |  |
| Marketplace | Microsoft Marketplace | marketplace.microsoft.com | 国外常用 |  | 5 | 1、1 并入、4 | Microsoft/Azure、Microsoft/SharedServices |  |  |
| Microsoft | Microsoft 官网与支持 | microsoft.com | 国外常用 |  | 5 | 1、1 并入、4 | Microsoft/SharedServices、Microsoft/Support |  |  |
| Microsoft-CN | Microsoft 中国官网 | microsoft.com.cn | 国内直连 |  | 1 | 1、1 拆出、4 | Microsoft/SharedServices |  |  |
| Office | Microsoft 365 | office.com | 国外常用 |  | 25 | 1、4 | 移出 20 条 |  |  |
| OneDrive | OneDrive | onedrive.com | 国外常用 |  | 7 | 1、4 |  |  |  |
| OneNote | OneNote | onenote.com | 国外常用 |  | 2 | 1、1 拆出、4 | Microsoft/Office |  |  |
| Outlook | Outlook | outlook.com | 国外常用 |  | 10 | 1、4 |  |  |  |
| PowerApps | Power Apps | powerapps.com | 国外常用 |  | 2 | 1、1 拆出、4 | Microsoft/PowerPlatform |  | E-12 api.admin.powerplatform.microsoft.com 为 Power Apps 与 Power Automate 共用管理接口 |
| PowerAutomate | Power Automate | powerautomate.com | 国外常用 |  | 2 | 1、1 拆出、4 | Microsoft/PowerPlatform |  |  |
| Purview | Microsoft Purview | purview.microsoft.com | 国外常用 |  | 6 | 1、1 并入、4 | Microsoft/Account、Microsoft/Azure、Microsoft/Office |  |  |
| SharePoint | SharePoint | sharepoint.com | 国外常用 |  | 3 | 1、2②、4 |  | spoprod-a.akamaihd.net |  |
| Store | 微软共享服务 | apps.microsoft.com | 国外常用 |  | 7 | 1、1 并入、4 | Microsoft/SharedServices、Microsoft/Store |  |  |
| Sway | Sway | sway.cloud.microsoft | 国外常用 |  | 3 | 1、1 拆出、4 | Microsoft/Office |  |  |
| Teams | Teams | teams.microsoft.com | 社交 |  | 12 | 1、4 |  |  | E-16 会议类 |
| ToDo | Microsoft To Do | to-do.microsoft.com | 国外常用 |  | 1 | 1、1 拆出、4 | Microsoft/Office |  |  |
| VivaEngage | Viva Engage（Yammer） | yammer.com | 国外常用 |  | 3 | 1、1 拆出、4 | Microsoft/Office |  |  |
| Windows-System | Windows 系统服务（待批 E-02） | 无（系统级） | 国外常用 |  | 21 | 1、1 并入、4 | Microsoft/Defender、Microsoft/Windows、Microsoft/WindowsUpdate |  |  |

### 流媒体（87 份）

| 主库 | 名称 | 独立入口 | 聚合 | 细分 | 规则 | 条号 | 来源/变更 | 第三方（2②） | 例外 |
| --- | --- | --- | --- | --- | ---: | --- | --- | --- | --- |
| Abema | Abema | abema.tv | 流媒体 |  | 4 | 1、2②、4 | 移出 3 条 | abematv.akamaized.net |  |
| AcFun | AcFun 弹幕视频网 | acfun.cn | 国内直连 |  | 2 | 1、4 |  |  |  |
| BBCiPlayer | BBC（含 iPlayer） | bbc.co.uk | 流媒体 |  | 7 | 1、4 |  |  | E-13 iPlayer、Sounds 位于 bbc.co.uk 路径下 |
| BigoLive | BIGO直播 | bigo.tv | 流媒体 |  | 1 | 1、4 |  |  |  |
| Bilibili | 哔哩哔哩 | bilibili.com | 国内直连 |  | 14 | 1、4 | 移出 7 条 |  |  |
| BilibiliComics | 哔哩哔哩漫画 | manga.bilibili.com | 国内直连 |  | 2 | 1、1 拆出、4 | Media/Bilibili |  |  |
| BilibiliIntl | 哔哩哔哩国际版 | bilibili.tv | 流媒体 |  | 2 | 1、1 拆出、4 | Media/Bilibili |  |  |
| BritBox | BritBox | britbox.com | 流媒体 |  | 2 | 1、4 |  |  |  |
| CBS | CBS | cbs.com | 流媒体 |  | 1 | 1、1 拆出、4 | Media/ParamountPlus |  |  |
| CBSNews | CBS News | cbsnews.com | 流媒体 |  | 1 | 1、1 拆出、4 | Media/ParamountPlus |  |  |
| CCTV | 央视网 | cctv.cn | 国内直连 |  | 6 | 1、4 | 移出 1 条 |  |  |
| CNR | 央广网 | cnr.cn | 国内直连 |  | 1 | 1、1 拆出、4 | Media/CCTV |  |  |
| Catchplay | Catchplay | catchplay.com | 流媒体 |  | 1 | 1、4 |  |  |  |
| Channel4 | Channel4 | channel4.com | 流媒体 |  | 2 | 1、4 |  |  |  |
| Crunchyroll | Crunchyroll | crunchyroll.com | 流媒体 |  | 5 | 1、4 |  |  |  |
| DAZN | DAZN | dazn.com | 流媒体 |  | 4 | 1、4 |  |  |  |
| Dailymotion | Dailymotion | dailymotion.com | 流媒体 |  | 3 | 1、4 |  |  |  |
| Deezer | Deezer | deezer.com | 流媒体 |  | 2 | 1、4 |  |  |  |
| DiscoveryPlus | DiscoveryPlus | discoveryplus.com | 流媒体 |  | 6 | 1、4 |  |  |  |
| Disney | Disney 官网 | disney.com | 流媒体 |  | 7 | 1、1 拆出、4 | Media/DisneyPlus |  | E-12 .go.com 下 abc.go.com 等为 ABC 独立站点 |
| DisneyPlus | DisneyPlayback | bamgrid.com | 流媒体 |  | 8 | 1、1 并入、4 | Media/DisneyPlayback、Media/DisneyPlus；移出 7 条 |  | E-12 bamgrid.com / dssott.com 是否也被 ESPN+ 使用（若是应进 @Disney-Shared） |
| Douyin | 抖音 | douyin.com | 国内直连 |  | 10 | 1、4 | 移出 10 条 |  |  |
| DouyinHuoshan | 抖音火山版 | huoshan.com | 国内直连 |  | 2 | 1、1 拆出、4 | Media/Douyin |  |  |
| Douyu | 斗鱼直播 | douyu.com | 国内直连 |  | 6 | 1、4 |  |  |  |
| ESPN | ESPN | espn.com | 流媒体 |  | 3 | 1、4 |  |  |  |
| Emby | Emby | emby.media | 流媒体 |  | 3 | 1、4 |  |  |  |
| FOD | FOD | fujitv.co.jp | 流媒体 |  | 1 | 1、4 |  |  | E-13 FOD 位于 fujitv.co.jp 下 |
| FandangoAtHome | Vudu | vudu.com | 流媒体 |  | 1 | 1、4 |  |  |  |
| Fanxing | 酷狗繁星直播 | fanxing.com | 国内直连 |  | 1 | 1、1 拆出、4 | Music/Kugou |  |  |
| Fubo | Fubo | fubo.tv | 流媒体 |  | 1 | 1、4 |  |  |  |
| HBO | HBO | hbomax.com | 流媒体 |  | 13 | 1、4 | 移出 3 条 |  |  |
| Hotstar | Hotstar | hotstar.com | 流媒体 |  | 5 | 1、1 并入、4 | Media/Hotstar、Media/JioCinema |  | E-12 JioCinema 已并入 JioHotstar，需核实 jiocinema.com 仅跳转 |
| Hulu | Hulu | hulu.com | 流媒体 |  | 10 | 1、2②、4 |  | assetshuluimcom-a.akamaihd.net |  |
| HuluJP | HuluJP | hulu.jp | 流媒体 |  | 5 | 1、4 |  |  |  |
| Huya | 虎牙直播 | msstatic.com | 国内直连 |  | 17 | 1、1 并入、4 | Media/Huya、Media/HuyaLive；移出 3 条 |  |  |
| IMDb | IMDb | imdb.com | 流媒体 |  | 1 | 1、1 拆出、4 | Shopping/Amazon |  |  |
| IQIYI | 爱奇艺 | iqiyi.com | 国内直连 |  | 15 | 1、4 | 移出 1 条 |  |  |
| ITVX | ITVX | itv.com | 流媒体 |  | 2 | 1、4 |  |  |  |
| Jellyfin | Jellyfin | jellyfin.org | 流媒体 |  | 1 | 1、4 |  |  |  |
| Kick | Kick | kick.com | 流媒体 |  | 1 | 1、4 |  |  |  |
| LineTV | LineTV | linetv.tw | 流媒体 |  | 2 | 1、4 |  |  |  |
| MangoTV | 芒果 TV | mgtv.com | 国内直连 |  | 6 | 1、4 |  |  |  |
| Maoyan | 猫眼 | maoyan.com | 国内直连 |  | 1 | 1、1 拆出、4 | China/Meituan |  |  |
| MiguVideo | 咪咕视频 | miguvideo.com | 国内直连 |  | 2 | 1、1 拆出、4 | Music/Migu |  |  |
| MyTVSuper | MyTVSuper | mytvsuper.com | 流媒体 |  | 1 | 1、4 | 移出 4 条 |  |  |
| NBC | NBC | nbc.com | 流媒体 |  | 1 | 1、1 拆出、4 | Media/Peacock |  |  |
| NBCUniversal | NBCUniversal 公司站 | nbcuniversal.com | 流媒体 |  | 2 | 1、1 拆出、4 | Media/Peacock |  |  |
| NetEaseMusic | 网易云音乐 | music.163.com | 国内直连 |  | 5 | 1、4 |  |  |  |
| Netflix | 网飞 | netflix.com | 流媒体 |  | 15 | 1、4 |  |  |  |
| Niconico | Niconico | nicovideo.jp | 流媒体 |  | 8 | 1、4 |  |  |  |
| Paramount | Paramount 公司站 | paramount.com | 流媒体 |  | 4 | 1、1 拆出、4 | Media/ParamountPlus |  |  |
| ParamountPlus | ParamountPlus | paramountplus.com | 流媒体 |  | 2 | 1、4 | 移出 9 条 |  |  |
| Peacock | Peacock | peacocktv.com | 流媒体 |  | 1 | 1、4 | 移出 3 条 |  |  |
| Philo | Philo | philo.com | 流媒体 |  | 1 | 1、4 |  |  |  |
| Plex | Plex | plex.tv | 流媒体 |  | 5 | 1、4 |  |  |  |
| Pluto | Pluto | pluto.tv | 流媒体 |  | 2 | 1、4 |  |  |  |
| PrimeVideo | PrimeVideo | primevideo.com | 流媒体 |  | 12 | 1、2②、4 |  | avodmp4s3ww-a.akamaihd.net |  |
| QQMusic | QQ 音乐 | y.qq.com | 国内直连 |  | 8 | 1、4 | 移出 4 条 |  |  |
| Roku | Roku | roku.com | 流媒体 |  | 3 | 1、4 |  |  |  |
| SlingTV | Sling电视 | sling.com | 流媒体 |  | 3 | 1、4 |  |  |  |
| Soompi | Soompi | soompi.com | 流媒体 |  | 2 | 1、1 拆出、4 | Media/Viki |  |  |
| SoundCloud | SoundCloud | soundcloud.com | 流媒体 |  | 2 | 1、4 |  |  |  |
| Spotify | Spotify | spotify.com | 流媒体 |  | 15 | 1、4 |  |  |  |
| Streamable | Streamable | streamable.com | 流媒体 |  | 1 | 1、4 |  |  |  |
| TVB | TVB | tvb.com | 流媒体 |  | 3 | 1、1 拆出、4 | Media/MyTVSuper |  |  |
| TVBAnywhere | TVB Anywhere | tvbanywhere.com | 流媒体 |  | 1 | 1、1 拆出、4 | Media/MyTVSuper |  |  |
| TVer | TVer | tver.jp | 流媒体 |  | 3 | 1、4 |  |  |  |
| Taopiaopiao | 淘票票 | taopiaopiao.com | 国内直连 |  | 1 | 1、1 拆出、4 | Shopping/Taobao |  |  |
| TencentVideo | 腾讯视频 | v.qq.com | 国内直连 |  | 9 | 1、4 |  |  |  |
| Tidal | Tidal | tidal.com | 流媒体 |  | 2 | 1、4 |  |  |  |
| TikTok | TikTok | tiktok.com | 流媒体 |  | 13 | 1、4 | 移出 19 条 |  |  |
| Tubi | Tubi | tubitv.com | 流媒体 |  | 3 | 1、4 |  |  |  |
| Tudou | 土豆视频 | tudou.com | 国内直连 |  | 1 | 1、4 |  |  | E-12 土豆是否仍有独立入口（否则并入优酷） |
| Twitch | Twitch | twitch.tv | 流媒体 |  | 10 | 1、4 |  |  |  |
| UNext | UNext | unext.jp | 流媒体 |  | 2 | 1、4 |  |  |  |
| Viki | Viki | viki.com | 流媒体 |  | 2 | 1、4 | 移出 2 条 |  |  |
| Vimeo | Vimeo | vimeo.com | 流媒体 |  | 5 | 1、4 |  |  |  |
| Viu | Viu | viu.com | 流媒体 |  | 2 | 1、4 |  |  |  |
| WarnerBros | Warner Bros. | warnerbros.com | 流媒体 |  | 3 | 1、1 拆出、4 | Media/HBO |  |  |
| Wowow | Wowow | wowow.co.jp | 流媒体 |  | 1 | 1、4 |  |  |  |
| Xigua | 西瓜视频 | ixigua.com | 国内直连 |  | 2 | 1、1 拆出、4 | Media/Douyin |  |  |
| YY | YY 直播 | yy.com | 国内直连 |  | 2 | 1、1 拆出、4 | Media/Huya |  |  |
| Yangshipin | 央视频 | yangshipin.cn | 国内直连 |  | 2 | 1、4 |  |  |  |
| YouTube | YouTube | youtube.com | 流媒体 |  | 22 | 1、4 |  |  | E-13 music.youtube.com / studio.youtube.com / tv.youtube.com 在 .youtube.com 后缀内 |
| YouTubeKids | 儿童版 | youtubekids.com | 流媒体 |  | 1 | 1、4 |  |  |  |
| Youku | 优酷 | youku.com | 国内直连 |  | 9 | 1、4 |  |  |  |
| iQIYIIntl | iQIYI 国际版 | iq.com | 流媒体 |  | 1 | 1、1 拆出、4 | Media/IQIYI |  |  |

### 音乐与音频（23 份）

| 主库 | 名称 | 独立入口 | 聚合 | 细分 | 规则 | 条号 | 来源/变更 | 第三方（2②） | 例外 |
| --- | --- | --- | --- | --- | ---: | --- | --- | --- | --- |
| AmazonMusic | AmazonMusic | music.amazon.com | 流媒体 |  | 1 | 1、4 |  |  |  |
| Audible | Audible | audible.co.jp | 流媒体 |  | 10 | 1、4 |  |  |  |
| Audiomack | Audiomack | audiomack.com | 流媒体 |  | 1 | 1、4 |  |  |  |
| Bandcamp | Bandcamp | bandcamp.com | 流媒体 |  | 2 | 1、4 |  |  |  |
| Castbox | Castbox | castbox.fm | 流媒体 |  | 1 | 1、4 |  |  |  |
| Genie | Genie | genie.co.kr | 流媒体 |  | 2 | 1、4 |  |  |  |
| IHeart | IHeart | iheart.com | 流媒体 |  | 4 | 1、4 |  |  |  |
| Joox | Joox | i-joox.com | 流媒体 |  | 2 | 1、4 |  |  |  |
| Kugou | Kugou | kugou.com | 国内直连 |  | 3 | 1、4 | 移出 1 条 |  |  |
| Kuwo | 酷我音乐 | kuwo.cn | 国内直连 |  | 2 | 1、1 拆出、4 | Media/QQMusic |  |  |
| LineMusic | LineMusic | music.line.me | 流媒体 |  | 1 | 1、4 |  |  |  |
| Lizhi | Lizhi | lizhi.fm | 国内直连 |  | 2 | 1、4 |  |  |  |
| MaoerFM | 猫耳FM | missevan.com | 国内直连 |  | 1 | 1、1 拆出、4 | Media/Bilibili |  |  |
| Melon | Melon | melon.co.kr | 流媒体 |  | 2 | 1、4 |  |  |  |
| Migu | Migu | migu.cn | 国内直连 |  | 2 | 1、4 | 移出 2 条 |  |  |
| Mixcloud | Mixcloud | mixcloud.com | 流媒体 |  | 1 | 1、4 |  |  |  |
| Pandora | Pandora | pandora.com | 流媒体 |  | 3 | 1、4 |  |  |  |
| PocketCasts | PocketCasts | pocketcasts.com | 流媒体 |  | 3 | 1、4 |  |  |  |
| Qobuz | Qobuz | qobuz.com | 流媒体 |  | 1 | 1、4 |  |  |  |
| Shazam | Shazam | shazam.com | 流媒体 |  | 2 | 1、4 |  |  |  |
| TencentMusic | 腾讯音乐娱乐集团 | tencentmusic.com | 国内直连 |  | 2 | 1、1 拆出、4 | Media/QQMusic |  |  |
| Xiaoyuzhou | Xiaoyuzhou | xiaoyuzhoufm.com | 国内直连 |  | 2 | 1、4 |  |  |  |
| Ximalaya | Ximalaya | ximalaya.com | 国内直连 |  | 3 | 1、4 |  |  |  |

### 社交（43 份）

| 主库 | 名称 | 独立入口 | 聚合 | 细分 | 规则 | 条号 | 来源/变更 | 第三方（2②） | 例外 |
| --- | --- | --- | --- | --- | ---: | --- | --- | --- | --- |
| Ameba | Ameba | ameba.jp | 社交 |  | 3 | 1、1 拆出、4 | Media/Abema |  |  |
| ArtStation | ArtStation | artstation.com | 社交 |  | 1 | 1、1 拆出、4 | Game/EpicGames |  |  |
| Bitmoji | Bitmoji | bitmoji.com | 社交 |  | 1 | 1、1 拆出、4 | Social/Snapchat |  |  |
| Blogger | Blogger | blogger.com | 社交 |  | 2 | 1、1 拆出、4 | Google/SharedServices |  |  |
| Bluesky | Bluesky | bsky.app | 社交 |  | 3 | 1、4 | 移出 1 条 |  |  |
| Brunch | Brunch | brunch.co.kr | 社交 |  | 1 | 1、1 拆出、4 | Social/Kakao |  |  |
| CommentsApp | Comments.app | comments.app | 社交 |  | 1 | 1、1 拆出、4 | Social/Telegram |  |  |
| Daum | Daum | daum.net | 社交 |  | 2 | 1、1 拆出、4 | Social/Kakao |  |  |
| Discord | Discord | discord.com | 社交 |  | 19 | 1、2②、4 |  | discord-attachments-uploads-prd.storage.googleapis.com |  |
| Element | Element | element.io | 社交 |  | 1 | 1、4 |  |  |  |
| Facebook | Facebook | facebook.com | 社交 |  | 13 | 1、4 | 移出 5 条 |  | E-12 Workplace 已于 2026 年停运，workplace.com 是否保留 |
| Fragment | Fragment | fragment.com | 社交 |  | 1 | 1、1 拆出、4 | Social/Telegram |  |  |
| Gitter | Gitter | gitter.im | 社交 |  | 1 | 1、1 拆出、4 | Developer/GitLab |  |  |
| Goodreads | Goodreads | goodreads.com | 社交 |  | 1 | 1、1 拆出、4 | Shopping/Amazon |  |  |
| Instagram | Instagram | instagram.com | 社交 |  | 5 | 1、4 |  |  |  |
| JitsiMeet | Jitsi会议 | jit.si | 社交 |  | 2 | 1、4 |  |  | E-16 会议类 |
| Kakao | Kakao / KakaoTalk | kakao.com | 社交 |  | 4 | 1、4 | 移出 8 条 |  |  |
| LINE | LINE | line-scdn.net | 社交 |  | 15 | 1、4 |  |  |  |
| LinkedIn | LinkedIn | linkedin.com | 社交 |  | 5 | 1、4 | 移出 2 条 |  |  |
| MastodonSocial | Mastodon.social | mastodon.social | 社交 |  | 1 | 1、4 |  |  |  |
| Matrix | Matrix | matrix.org | 社交 |  | 2 | 1、4 |  |  |  |
| Messenger | Messenger | messenger.com | 社交 |  | 2 | 1、4 |  |  |  |
| Meta | Meta 公司站 | meta.com | 社交 |  | 3 | 1、1 并入、4 | AI/MetaAI、Social/Facebook |  |  |
| Pinterest | Pinterest | pinterest.com | 社交 |  | 24 | 1、4 |  |  |  |
| Qzone | QQ 空间 | qzone.qq.com | 国内直连 |  | 7 | 1、1 拆出、4 | China/QQ |  |  |
| Reddit | Reddit | reddit.com | 社交 |  | 13 | 1、4 |  |  |  |
| Signal | Signal | signal.org | 社交 |  | 7 | 1、4 |  |  |  |
| Snapchat | Snapchat | snapchat.com | 社交 |  | 12 | 1、4 | 移出 4 条 |  |  |
| Spectacles | Spectacles | spectacles.com | 社交 |  | 1 | 1、1 拆出、4 | Social/Snapchat |  |  |
| TIM | TIM | tim.qq.com | 国内直连 |  | 1 | 1、1 拆出、4 | China/QQ |  |  |
| Telegram | Telegram | telegram.org | 社交 |  | 26 | 1、4 | 移出 5 条 |  |  |
| Telegraph | Telegraph | telegra.ph | 社交 |  | 3 | 1、1 拆出、4 | Social/Telegram |  |  |
| Threads | Threads | threads.net | 社交 |  | 2 | 1、4 |  |  |  |
| Tistory | Tistory | tistory.com | 社交 |  | 1 | 1、1 拆出、4 | Social/Kakao |  |  |
| Viber | Viber | viber.com | 社交 |  | 2 | 1、4 |  |  |  |
| WeChat | 微信 | wechat.com | 国内直连 |  | 10 | 1、4 |  |  | E-13 企业微信 work.weixin.qq.com、微信支付商户 pay.weixin.qq.com 在 .weixin.qq.com 后缀内 |
| Webex | Webex | webex.com | 社交 |  | 1 | 1、4 |  |  | E-16 会议类 |
| Weibo | 微博 | weibo.com | 国内直连 |  | 10 | 1、4 | 移出 1 条 |  |  |
| WhatsApp | WhatsApp | whatsapp.com | 社交 |  | 8 | 1、4 |  |  |  |
| Whereby | Whereby | whereby.com | 社交 |  | 1 | 1、4 |  |  | E-16 会议类 |
| X | X | x.com | 社交 |  | 20 | 1、4 |  |  |  |
| Xiaohongshu | 小红书 | xiaohongshu.com | 国内直连 |  | 7 | 1、4 |  |  |  |
| Zhihu | 知乎 | zhihu.com | 国内直连 |  | 3 | 1、4 |  |  |  |

### 开发（95 份）

| 主库 | 名称 | 独立入口 | 聚合 | 细分 | 规则 | 条号 | 来源/变更 | 第三方（2②） | 例外 |
| --- | --- | --- | --- | --- | ---: | --- | --- | --- | --- |
| AMP | AMP | amp.dev | 开发工具 |  | 2 | 1、1 拆出、4 | Google/SharedServices |  |  |
| ATProtocol | AT Protocol | atproto.com | 开发工具 |  | 1 | 1、1 拆出、4 | Social/Bluesky |  |  |
| Angular | Angular | angular.dev | 开发工具 |  | 2 | 1、1 拆出、4 | Google/Developers |  |  |
| AskUbuntu | Ask Ubuntu | askubuntu.com | 开发工具 |  | 1 | 1、1 拆出、4 | Developer/StackOverflow |  |  |
| Astral | Astral (uv/Ruff) | astral.sh | 开发工具 |  | 1 | 1、4 |  |  |  |
| AzureDevOps | Azure DevOps | dev.azure.com | 开发工具 |  | 1 | 1、1 拆出、4 | Microsoft/Azure |  |  |
| Bazel | Bazel | bazel.build | 开发工具 |  | 1 | 1、1 拆出、4 | Google/Developers |  |  |
| Bitbucket | Bitbucket | bitbucket.org | 开发工具 |  | 4 | 1、4 |  |  |  |
| Bun | Bun | bun.sh | 开发工具 |  | 2 | 1、4 |  |  |  |
| CNCF | CNCF | cncf.io | 开发工具 |  | 1 | 1、1 拆出、4 | Developer/Kubernetes |  |  |
| Canonical | Canonical 公司站 | canonical.com | 开发工具 |  | 1 | 1、1 拆出、4 | Developer/Ubuntu |  |  |
| Chromium | Chromium | chromium.org | 开发工具 |  | 2 | 1、1 拆出、4 | Google/Chrome |  |  |
| Codeberg | Codeberg | codeberg.org | 开发工具 |  | 1 | 1、4 |  |  |  |
| Colab | Google Colab | colab.research.google.com | 开发工具 |  | 1 | 1、1 拆出、4 | Google/Developers |  |  |
| ComposeSpec | Compose Specification | compose-spec.io | 开发工具 |  | 1 | 1、1 拆出、4 | Developer/Docker |  |  |
| Composer | PHP依赖管理 | getcomposer.org | 开发工具 |  | 1 | 1、4 |  |  |  |
| Crates | Crates | crates.io | 开发工具 |  | 1 | 1、4 | 移出 2 条 |  |  |
| Dart | Dart | dart.dev | 开发工具 |  | 1 | 1、1 拆出、4 | Google/Developers |  |  |
| Debian | Debian系统 | debian.org | 开发工具 |  | 2 | 1、4 |  |  |  |
| Deno | Deno 与 JSR | deno.com | 开发工具 |  | 2 | 1、4 | 移出 1 条 |  |  |
| Docker | Docker | docker.com | 开发工具 |  | 5 | 1、2②、4 | 移出 2 条 | docker-pinata-support.s3.amazonaws.com |  |
| DocsRs | Docs.rs | docs.rs | 开发工具 |  | 1 | 1、1 拆出、4 | Developer/Crates |  |  |
| Fab | Fab | fab.com | 开发工具 |  | 2 | 1、1 拆出、4 | Game/EpicGames |  |  |
| Firefox | 火狐浏览器 | firefox.com | 开发工具 |  | 2 | 1、4 |  |  |  |
| Flutter | Flutter | flutter.dev | 开发工具 |  | 1 | 1、1 拆出、4 | Google/Developers |  |  |
| Fuchsia | Fuchsia | fuchsia.dev | 开发工具 |  | 1 | 1、1 拆出、4 | Google/Developers |  |  |
| GitHub | GitHub | github.com | 开发工具 |  | 183 | 1、1 并入、2②、4 | Developer/GitHub、Developer/GitHubActionsCompute、Developer/GitHubActionsStorage、Developer/GitHubAttestations | 145 条：mavenregistryv2prod.blob.core.windows.net npmregistryv2prod.blob.core.windows.net … |  |
| GitLab | GitLab | gitlab.com | 开发工具 |  | 4 | 1、4 | 移出 1 条 |  |  |
| Gitee | Gitee | gitee.com | 国内直连 |  | 1 | 1、4 |  |  |  |
| Go | Go | golang.org | 开发工具 |  | 2 | 1、4 |  |  |  |
| GoogleMaven | GoogleMaven | maven.google.com | 开发工具 |  | 1 | 1、4 |  |  |  |
| Homebrew | Homebrew | brew.sh | 开发工具 |  | 1 | 1、4 |  |  |  |
| JSR | JSR | jsr.io | 开发工具 |  | 1 | 1、1 拆出、4 | Developer/Deno |  |  |
| Java | Java | java.com | 开发工具 |  | 2 | 1、1 拆出、4 | Cloud/OracleCloud |  |  |
| JetBrains | JetBrains | jetbrains.com | 开发工具 |  | 4 | 1、4 | 移出 2 条 |  |  |
| Kaggle | Kaggle | kaggle.com | 开发工具 |  | 1 | 1、1 拆出、4 | Google/SharedServices |  |  |
| Kotlin | Kotlin | kotlinlang.org | 开发工具 |  | 1 | 1、1 拆出、4 | Developer/JetBrains |  |  |
| Ktor | Ktor | ktor.io | 开发工具 |  | 1 | 1、1 拆出、4 | Developer/JetBrains |  |  |
| Kubernetes | 容器编排 | k8s.io | 开发工具 |  | 3 | 1、4 | 移出 1 条 |  |  |
| Launchpad | Launchpad | launchpad.net | 开发工具 |  | 2 | 1、1 拆出、4 | Developer/Ubuntu |  |  |
| LensStudio | Lens Studio | lensstudio.com | 开发工具 |  | 2 | 1、1 拆出、4 | Social/Snapchat |  |  |
| LinuxKernel | Linux内核 | kernel.org | 开发工具 |  | 1 | 1、4 |  |  |  |
| Lit | Lit | lit.dev | 开发工具 |  | 1 | 1、1 拆出、4 | Google/Developers |  |  |
| MaterialDesign | Material Design | material.io | 开发工具 |  | 1 | 1、1 拆出、4 | Google/Developers |  |  |
| Maven | Maven | maven.org | 开发工具 |  | 4 | 1、4 |  |  |  |
| MicrosoftDeveloper | Microsoft Developer | developer.microsoft.com | 开发工具 |  | 1 | 1、1 拆出、4 | Microsoft/SharedServices |  |  |
| MicrosoftLearn | Microsoft Learn | learn.microsoft.com | 开发工具 |  | 4 | 1、1 拆出、4 | Microsoft/Support |  |  |
| Moby | Moby | mobyproject.org | 开发工具 |  | 1 | 1、1 拆出、4 | Developer/Docker |  |  |
| Mozilla | Mozilla开发者 | mozilla.org | 开发工具 |  | 8 | 1、4 | 移出 2 条 |  |  |
| MySQL | MySQL | mysql.com | 开发工具 |  | 1 | 1、1 拆出、4 | Cloud/OracleCloud |  |  |
| NPM | NPM | npmjs.com | 开发工具 |  | 3 | 1、4 |  |  |  |
| NVIDIA | 英伟达开发者 | nvidia.com | 开发工具 |  | 14 | 1、4 | 移出 1 条 |  |  |
| NVIDIA-CN | NVIDIA 开发者中国 | developer.nvidia.cn | 国内直连 |  | 1 | 1、1 拆出、4 | Developer/NVIDIA |  |  |
| NextJS | Next.js | nextjs.org | 开发工具 |  | 1 | 1、1 拆出、4 | Cloud/Vercel |  |  |
| NodeJS | Node.js运行时 | nodejs.org | 开发工具 |  | 1 | 1、4 | 移出 1 条 |  |  |
| NuGet | NuGet | nuget.org | 开发工具 |  | 1 | 1、4 |  |  |  |
| OpenJSF | OpenJS Foundation | openjsf.org | 开发工具 |  | 1 | 1、1 拆出、4 | Developer/NodeJS |  |  |
| Opsgenie | Opsgenie | opsgenie.com | 开发工具 |  | 1 | 1、1 拆出、4 | Productivity/Atlassian |  |  |
| PHP | PHP语言 | php.net | 开发工具 |  | 1 | 1、4 |  |  |  |
| PNPM | pnpm软件包管理 | pnpm.io | 开发工具 |  | 1 | 1、4 |  |  |  |
| Packagist | PHP软件包 | packagist.org | 开发工具 |  | 2 | 1、4 |  |  |  |
| Polymer | Polymer | polymer-project.org | 开发工具 |  | 1 | 1、1 拆出、4 | Google/Developers |  |  |
| Postman | Postman | postman.com | 开发工具 |  | 4 | 1、4 |  |  |  |
| Protobuf | Protocol Buffers | protobuf.dev | 开发工具 |  | 1 | 1、1 拆出、4 | Google/Developers |  |  |
| PyPI | PyPI | pypi.org | 开发工具 |  | 3 | 1、4 |  |  |  |
| PyTorch | 深度学习框架 | pytorch.org | 开发工具 |  | 1 | 1、4 |  |  |  |
| Python | Python语言 | devguide.python.org | 开发工具 |  | 10 | 1、4 |  |  |  |
| RaySo | ray.so | ray.so | 开发工具 |  | 1 | 1、1 拆出、4 | Developer/Raycast |  |  |
| Raycast | Raycast | raycast.com | 开发工具 |  | 2 | 1、4 | 移出 1 条 |  |  |
| Ruby | Ruby语言 | ruby-lang.org | 开发工具 |  | 1 | 1、4 |  |  |  |
| RubyGems | Ruby软件包 | rubygems.org | 开发工具 |  | 1 | 1、4 |  |  |  |
| Rust | Rust | rust-lang.org | 开发工具 |  | 2 | 1、4 |  |  |  |
| RustSec | RustSec | rustsec.org | 开发工具 |  | 1 | 1、1 拆出、4 | Developer/Crates |  |  |
| Sentry | Sentry | sentry.io | 开发工具 |  | 4 | 1、4 |  |  |  |
| ServerFault | Server Fault | serverfault.com | 开发工具 |  | 1 | 1、1 拆出、4 | Developer/StackOverflow |  |  |
| Sketchfab | Sketchfab | sketchfab.com | 开发工具 |  | 1 | 1、1 拆出、4 | Game/EpicGames |  |  |
| Snapcraft | Snap Store | snapcraft.io | 开发工具 |  | 1 | 1、1 拆出、4 | Developer/Ubuntu |  |  |
| StackBlitz | StackBlitz | stackblitz.com | 开发工具 |  | 1 | 1、1 拆出、4 | AI/Bolt |  | E-16 在线 IDE |
| StackOverflow | StackOverflow | stackoverflow.com | 开发工具 |  | 3 | 1、4 | 移出 7 条 |  |  |
| Statuspage | Statuspage | statuspage.io | 开发工具 |  | 1 | 1、1 拆出、4 | Productivity/Atlassian |  |  |
| SuperUser | Super User | superuser.com | 开发工具 |  | 1 | 1、1 拆出、4 | Developer/StackOverflow |  |  |
| Tailscale | Tailscale | tailscale.com | 开发工具 |  | 3 | 1、4 |  |  |  |
| TensorFlow | 机器学习框架 | tensorflow.org | 开发工具 |  | 1 | 1、4 |  |  |  |
| Turborepo | Turborepo | turborepo.com | 开发工具 |  | 2 | 1、1 拆出、4 | Cloud/Vercel |  |  |
| Ubuntu | Ubuntu系统 | assets.ubuntu.com | 开发工具 |  | 17 | 1、4 | 移出 5 条 |  |  |
| Ubuntu-CN | Ubuntu 中国 | cn.ubuntu.com | 国内直连 |  | 1 | 1、1 拆出、4 | Developer/Ubuntu |  |  |
| Unity | Unity | unity.com | 开发工具 |  | 2 | 1、4 |  |  |  |
| UnrealEngine | UnrealEngine | unrealengine.com | 开发工具 |  | 1 | 1、4 |  |  |  |
| V8 | V8 | v8.dev | 开发工具 |  | 1 | 1、1 拆出、4 | Google/Developers |  |  |
| VSCode | VSCode | code.visualstudio.com | 开发工具 |  | 8 | 1、2②、4 |  | vscode-sync-insiders.trafficmanager.net vscode-sync.trafficmanager.net vscode.blob.core.windows.net | E-12 .visualstudio.com 覆盖 VS Marketplace 与 Azure DevOps 旧组织地址 |
| VirtualBox | VirtualBox | virtualbox.org | 开发工具 |  | 1 | 1、1 拆出、4 | Cloud/OracleCloud |  |  |
| VirusTotal | VirusTotal | virustotal.com | 开发工具 |  | 1 | 1、1 拆出、4 | Google/SharedServices |  |  |
| VisualStudio | Visual Studio | visualstudio.microsoft.com | 开发工具 |  | 2 | 1、1 并入、4 | Microsoft/Azure、Microsoft/SharedServices |  |  |
| WebDev | web.dev | web.dev | 开发工具 |  | 1 | 1、1 拆出、4 | Google/Developers |  |  |
| Yarn | Yarn软件包管理 | yarnpkg.com | 开发工具 |  | 1 | 1、4 |  |  |  |

### 游戏（110 份）

| 主库 | 名称 | 独立入口 | 聚合 | 细分 | 规则 | 条号 | 来源/变更 | 第三方（2②） | 例外 |
| --- | --- | --- | --- | --- | ---: | --- | --- | --- | --- |
| 2K | 2K | 2k.com | 游戏 |  | 1 | 1、1 拆出、4 | Game/Rockstar |  |  |
| Activision | Activision | activision.com | 游戏 |  | 1 | 1、1 拆出、4 | Game/Xbox |  |  |
| ApexLegends | Apex 英雄 | apexlegends.com | 游戏 |  | 1 | 1、1 拆出、4 | Game/EA |  |  |
| AssassinsCreed | 刺客信条 | assassinscreed.com | 游戏 |  | 1 | 1、1 拆出、4 | Game/Ubisoft |  |  |
| Battlefield | 战地 | battlefield.com | 游戏 |  | 1 | 1、1 拆出、4 | Game/EA |  |  |
| Bethesda | Bethesda | bethesda.net | 游戏 |  | 2 | 1、1 拆出、4 | Game/Xbox |  |  |
| BiliGame | 哔哩哔哩游戏 | biligame.com | 国内直连 |  | 2 | 1、1 拆出、4 | Media/Bilibili |  |  |
| Blizzard | 暴雪 Battle.net | blizzard.com | 游戏 |  | 5 | 1、4 | 移出 11 条 |  |  |
| Bungie | Bungie | bungie.net | 游戏 |  | 3 | 1、4 |  |  |  |
| CDProjektRed | CD PROJEKT RED | cdprojektred.com | 游戏 |  | 1 | 1、1 拆出、4 | Game/GOG |  |  |
| CallOfDuty | 使命召唤 | callofduty.com | 游戏 |  | 1 | 1、1 拆出、4 | Game/Xbox |  |  |
| CounterStrike | Counter-Strike | counter-strike.net | 游戏 |  | 1 | 1、1 拆出、4 | Game/SteamShared |  |  |
| Cyberpunk2077 | 赛博朋克 2077 | cyberpunk.net | 游戏 |  | 1 | 1、1 拆出、4 | Game/GOG |  |  |
| Deadlock | Deadlock | playdeadlock.com | 游戏 |  | 1 | 1、1 拆出、4 | Game/SteamShared |  |  |
| Diablo3 | 暗黑破坏神 III | diablo3.com | 游戏 |  | 1 | 1、1 拆出、4 | Game/Blizzard |  |  |
| Diablo4 | 暗黑破坏神 IV | diablo4.com | 游戏 |  | 1 | 1、1 拆出、4 | Game/Blizzard |  |  |
| DiabloImmortal | 暗黑破坏神：不朽 | diabloimmortal.com | 游戏 |  | 1 | 1、1 拆出、4 | Game/Blizzard |  |  |
| Dota2 | Dota 2 | dota2.com | 游戏 |  | 1 | 1、1 拆出、4 | Game/SteamShared |  |  |
| DragonAgeKeep | Dragon Age Keep | dragonagekeep.com | 游戏 |  | 1 | 1、1 拆出、4 | Game/EA |  |  |
| DragonQuest | 勇者斗恶龙 | dragonquest.jp | 游戏 |  | 1 | 1、1 拆出、4 | Game/SquareEnix |  |  |
| Duowan | 多玩游戏网 | duowan.com | 国内直连 |  | 1 | 1、1 拆出、4 | Media/Huya |  |  |
| EA | EA | ea.com | 游戏 |  | 11 | 1、4 | 移出 6 条 |  |  |
| EasyAntiCheat | Easy Anti-Cheat | easy.ac | 游戏 |  | 2 | 1、1 拆出、4 | Game/EpicGames |  |  |
| ElderScrollsOnline | 上古卷轴 OL | elderscrollsonline.com | 游戏 |  | 1 | 1、1 拆出、4 | Game/Xbox |  |  |
| EpicGames | EpicGames | epicgames.com | 游戏 |  | 5 | 1、4 | 移出 6 条 |  |  |
| Faceit | Faceit | faceit-cdn.net | 游戏 |  | 2 | 1、4 |  |  |  |
| FallGuys | 糖豆人 | fallguys.com | 游戏 |  | 1 | 1、4 |  |  |  |
| FinalFantasy | 最终幻想 | finalfantasy.com | 游戏 |  | 1 | 1、1 拆出、4 | Game/SquareEnix |  |  |
| FinalFantasyXIV | FinalFantasyXIV | finalfantasyxiv.com | 游戏 |  | 2 | 1、4 |  |  |  |
| Fortnite | 堡垒之夜 | fortnite.com | 游戏 |  | 1 | 1、4 |  |  |  |
| ForzaMotorsport | 极限竞速 | forzamotorsport.net | 游戏 |  | 1 | 1、1 拆出、4 | Game/Xbox |  |  |
| GOG | GOG | gogalaxy.com | 游戏 |  | 10 | 1、1 并入、4 | Game/GOG、Game/GOGDownload、Game/GOGGalaxy；移出 3 条 |  | E-15 GOG.com 与 GOG Galaxy 合并 |
| GeForceNow | GeForceNow | geforcenow.com | 游戏 |  | 1 | 1、4 |  |  |  |
| GenshinImpact | 原神（国际服） | genshinimpact.com | 游戏 |  | 1 | 1、1 拆出、4 | Game/HoYoverse |  |  |
| GuildWars2 | GuildWars2 | guildwars2.com | 游戏 |  | 2 | 1、4 |  |  |  |
| HaloWaypoint | Halo Waypoint | halowaypoint.com | 游戏 |  | 1 | 1、1 拆出、4 | Game/Xbox |  |  |
| Hearthstone | 炉石传说 | hearthstone.com | 游戏 |  | 2 | 1、1 拆出、4 | Game/Blizzard |  |  |
| HeroesOfTheStorm | 风暴英雄 | heroesofthestorm.com | 游戏 |  | 1 | 1、1 拆出、4 | Game/Blizzard |  |  |
| HoYoLAB | HoYoLAB | hoyolab.com | 游戏 |  | 1 | 1、1 拆出、4 | Game/HoYoverse |  |  |
| HoYoverse | HoYoverse 公司站 | hoyoverse.com | 游戏 |  | 3 | 1、4 | 移出 5 条 |  |  |
| Honkai3CN | 崩坏3（国服） | bh3.com | 国内直连 |  | 1 | 1、1 拆出、4 | Game/MiHoYo |  |  |
| HonkaiImpact3 | 崩坏3（国际服） | honkaiimpact3.com | 游戏 |  | 1 | 1、1 拆出、4 | Game/HoYoverse |  |  |
| HonkaiStarRail | 崩坏：星穹铁道（国际服） | starrails.com | 游戏 |  | 1 | 1、1 拆出、4 | Game/HoYoverse |  |  |
| HonorOfKings | 王者荣耀 | pvp.qq.com | 国内直连 |  | 1 | 1、4 |  |  |  |
| HumbleBundle | HumbleBundle | humblebundle.com | 游戏 |  | 1 | 1、4 |  |  |  |
| Itch | Itch | itch.io | 游戏 |  | 1 | 1、4 |  |  |  |
| KakaoGames | Kakao Games | kakaogames.com | 游戏 |  | 1 | 1、1 拆出、4 | Social/Kakao |  |  |
| Krafton | KRAFTON 公司站 | krafton.com | 游戏 |  | 1 | 1、1 拆出、4 | Game/PUBG |  |  |
| KuroGames | 库洛游戏 | kurogames.com | 游戏 |  | 4 | 1、1 拆出、4 | Game/WutheringWaves |  |  |
| LeagueOfLegends | 英雄联盟（国际服） | leagueoflegends.com | 游戏 |  | 3 | 1、1 拆出、4 | Game/RiotGames |  |  |
| LoLCN | 英雄联盟国服 | lol.qq.com | 国内直连 |  | 1 | 1、4 |  |  |  |
| LoLEsports | LoL Esports | lolesports.com | 游戏 |  | 1 | 1、1 拆出、4 | Game/RiotGames |  |  |
| Luna | Luna | gaming.amazon.com | 游戏 |  | 2 | 1、4 |  |  | E-12 gaming.amazon.com（Prime Gaming）是否已并入 Luna |
| MetaQuest | Meta Quest | meta.com/quest | 游戏 |  | 2 | 1、1 拆出、4 | Social/Facebook |  | E-12 oculus.com 已跳转 meta.com，Quest 入口在 meta.com 路径下 |
| MiHoYo | 米哈游公司站 | mihoyo.com | 国内直连 |  | 2 | 1、4 | 移出 6 条 |  |  |
| Minecraft | Minecraft | minecraft.net | 游戏 |  | 6 | 1、4 |  |  |  |
| MinecraftCN | 我的世界中国版 | mc.163.com | 国内直连 |  | 2 | 1、4 |  |  |  |
| Miyoushe | 米游社 | miyoushe.com | 国内直连 |  | 1 | 1、1 拆出、4 | Game/MiHoYo |  |  |
| NeedForSpeed | 极品飞车 | needforspeed.com | 游戏 |  | 1 | 1、1 拆出、4 | Game/EA |  |  |
| Nintendo | 任天堂 | nintendo.com | 游戏 |  | 25 | 1、4 | 移出 2 条 |  |  |
| Osu | osu! | ppy.sh | 游戏 |  | 1 | 1、4 |  |  |  |
| Overwatch | 守望先锋 | overwatch.com | 游戏 |  | 2 | 1、1 拆出、4 | Game/Blizzard |  |  |
| PUBG | PUBG | pubg.com | 游戏 |  | 3 | 1、4 | 移出 1 条 |  |  |
| PUBGCN | 绝地求生国服 | pubg.qq.com | 国内直连 |  | 1 | 1、4 |  |  |  |
| PUBGMobile | 绝地求生手游 | pubgmobile.com | 游戏 |  | 2 | 1、4 |  |  |  |
| PerfectWorld | 完美世界 | wanmei.com | 国内直连 |  | 2 | 1、1 拆出、4 | Game/SteamChina |  |  |
| PlayOnline | PlayOnline | playonline.com | 游戏 |  | 1 | 1、1 拆出、4 | Game/SquareEnix |  |  |
| PlayStation | 索尼 PlayStation | playstation.com | 游戏 |  | 8 | 1、4 |  |  |  |
| Pogo | Pogo | pogo.com | 游戏 |  | 1 | 1、1 拆出、4 | Game/EA |  |  |
| Pokemon | Pokémon | pokemon.com | 游戏 |  | 2 | 1、1 拆出、4 | Game/Nintendo |  |  |
| RainbowSix | 彩虹六号 | rainbow6.com | 游戏 |  | 1 | 1、1 拆出、4 | Game/Ubisoft |  |  |
| RiotGames | Riot Games 与 Riot Client | riotgames.com | 游戏 |  | 6 | 1、4 | 移出 9 条 |  |  |
| Roblox | Roblox | roblox.com | 游戏 |  | 6 | 1、4 |  |  |  |
| RocketLeague | 火箭联盟 | rocketleague.com | 游戏 |  | 1 | 1、4 |  |  |  |
| Rockstar | Rockstar | rockstargames.com | 游戏 |  | 3 | 1、4 | 移出 2 条 |  |  |
| Runeterra | 符文之地传说 | playruneterra.com | 游戏 |  | 1 | 1、1 拆出、4 | Game/RiotGames |  |  |
| Soulframe | Soulframe | soulframe.com | 游戏 |  | 1 | 1、1 拆出、4 | Game/Warframe |  |  |
| SquareEnix | SquareEnix | square-enix-games.com | 游戏 |  | 4 | 1、4 | 移出 3 条 |  |  |
| StarCraft | 星际争霸 | starcraft.com | 游戏 |  | 2 | 1、1 拆出、4 | Game/Blizzard |  |  |
| StarRailCN | 崩坏：星穹铁道（国服） | sr.mihoyo.com | 国内直连 |  | 1 | 1、1 拆出、4 | Game/MiHoYo |  |  |
| Steam | Steam | store.steampowered.com | 游戏 |  | 33 | 1、1 并入、2②、4 | Game/SteamCommunity、Game/SteamDownload、Game/SteamShared、Game/SteamStore | steamcdn-a.akamaihd.net | E-15 Steam 商店与 steamcommunity.com 社区按「一个产品不许拆多份」合并 |
| SteamChina | 蒸汽平台 | steamchina.com | 国内直连 |  | 2 | 1、4 | 移出 2 条 |  |  |
| SteamDeck | Steam Deck | steamdeck.com | 游戏 |  | 1 | 1、1 拆出、4 | Game/SteamShared |  |  |
| Steamworks | Steamworks | partner.steamgames.com | 游戏 |  | 3 | 1、4 |  |  |  |
| TakeTwo | Take-Two 公司站 | take2games.com | 游戏 |  | 1 | 1、1 拆出、4 | Game/Rockstar |  |  |
| TapTap | TapTap | taptap.io | 游戏 |  | 1 | 1、4 |  |  |  |
| TapTapCN | TapTap 国内 | taptap.cn | 国内直连 |  | 1 | 1、4 |  |  |  |
| Tellstones | Tellstones | playtellstones.com | 游戏 |  | 2 | 1、1 拆出、4 | Game/RiotGames |  |  |
| TencentGames | 腾讯游戏 | game.qq.com | 国内直连 |  | 1 | 1、4 |  |  |  |
| TheSims | 模拟人生 | thesims.com | 游戏 |  | 1 | 1、1 拆出、4 | Game/EA |  |  |
| TheWitcher | 巫师 | thewitcher.com | 游戏 |  | 1 | 1、1 拆出、4 | Game/GOG |  |  |
| Trackmania | Trackmania | trackmania.com | 游戏 |  | 1 | 1、1 拆出、4 | Game/Ubisoft |  |  |
| Ubisoft | Ubisoft | ubisoft.com | 游戏 |  | 6 | 1、4 | 移出 3 条 |  |  |
| Underlords | Dota Underlords | underlords.com | 游戏 |  | 1 | 1、1 拆出、4 | Game/SteamShared |  |  |
| Valorant | 无畏契约（国际服） | playvalorant.com | 游戏 |  | 1 | 1、1 拆出、4 | Game/RiotGames |  |  |
| ValorantCN | 无畏契约国服 | val.qq.com | 国内直连 |  | 1 | 1、4 |  |  |  |
| ValorantEsports | VALORANT Esports | valorantesports.com | 游戏 |  | 1 | 1、1 拆出、4 | Game/RiotGames |  |  |
| Valve | Valve 公司站 | valvesoftware.com | 游戏 |  | 1 | 1、1 拆出、4 | Game/SteamShared |  |  |
| Warframe | Warframe | digitalextremes.com | 游戏 |  | 5 | 1、1 并入、4 | Game/Warframe、Game/WarframeDownload；移出 1 条 |  |  |
| Wargaming | Wargaming | wargaming.net | 游戏 |  | 3 | 1、1 拆出、4 | Game/WorldOfWarships |  |  |
| WeGame | WeGame | wegame.com.cn | 国内直连 |  | 2 | 1、4 |  |  |  |
| WoWCN | 魔兽世界国服 | wow.blizzard.cn | 国内直连 |  | 2 | 1、4 |  |  |  |
| WorldOfTanks | 坦克世界 | worldoftanks.com | 游戏 |  | 3 | 1、1 拆出、4 | Game/WorldOfWarships |  |  |
| WorldOfWarcraft | 魔兽世界 | worldofwarcraft.com | 游戏 |  | 1 | 1、1 拆出、4 | Game/Blizzard |  |  |
| WorldOfWarships | 战舰世界 | worldofwarships.asia | 游戏 |  | 3 | 1、4 | 移出 6 条 |  |  |
| WutheringWaves | 鸣潮 | aki-game.com | 游戏 |  | 2 | 1、4 | 移出 4 条 |  |  |
| Xbox | Xbox | xbox.com | 游戏 |  | 11 | 1、4 | 移出 7 条 |  |  |
| YuanshenCN | 原神（国服） | ys.mihoyo.com | 国内直连 |  | 2 | 1、1 拆出、4 | Game/MiHoYo |  |  |
| ZZZCN | 绝区零（国服） | zzz.mihoyo.com | 国内直连 |  | 1 | 1、1 拆出、4 | Game/MiHoYo |  |  |
| ZenlessZoneZero | 绝区零（国际服） | zenlesszonezero.com | 游戏 |  | 1 | 1、1 拆出、4 | Game/HoYoverse |  |  |

### 办公（38 份）

| 主库 | 名称 | 独立入口 | 聚合 | 细分 | 规则 | 条号 | 来源/变更 | 第三方（2②） | 例外 |
| --- | --- | --- | --- | --- | ---: | --- | --- | --- | --- |
| 1Password | 1Password | 1password.com | 国外常用 |  | 8 | 1、4 |  |  |  |
| AliyunDrive | 阿里云盘 | aliyundrive.com | 国内直连 |  | 3 | 1、4 |  |  |  |
| Atlassian | Atlassian 与 Trello | atlassian.com | 国外常用 |  | 9 | 1、4 | 移出 5 条 |  | E-13 Jira、Confluence 共用多租户 atlassian.net |
| BaiduPan | 百度网盘 | pan.baidu.com | 国内直连 |  | 6 | 1、4 |  |  |  |
| Bitwarden | Bitwarden | bitwarden.com | 国外常用 |  | 3 | 1、4 |  |  |  |
| Canva | Canva | canva.com | 国外常用 |  | 4 | 1、4 |  |  |  |
| DingTalk | 钉钉 | dingtalk.com | 国内直连 |  | 9 | 1、4 |  |  |  |
| DocSend | DocSend | docsend.com | 国外常用 |  | 1 | 1、1 拆出、4 | Productivity/Dropbox |  |  |
| Dropbox | Dropbox | dropbox.com | 国外常用 |  | 10 | 1、4 | 移出 3 条 |  |  |
| DropboxSign | Dropbox Sign | hellosign.com | 国外常用 |  | 2 | 1、1 拆出、4 | Productivity/Dropbox |  |  |
| Feishu | 飞书 | feishu.cn | 国内直连 |  | 7 | 1、4 | 移出 1 条 |  |  |
| Figma | Figma | figma.com | 国外常用 |  | 4 | 1、4 |  |  |  |
| KDocs | 金山文档 | kdocs.cn | 国内直连 |  | 1 | 1、1 拆出、4 | Productivity/WPSCN |  |  |
| Kingsoft | 金山办公公司站 | kingsoft.com | 国内直连 |  | 1 | 1、1 拆出、4 | Productivity/WPSCN |  |  |
| Lark | 飞书国际版 | larksuite.com | 国外常用 |  | 8 | 1、4 |  |  |  |
| Linear | Linear | linear.app | 国外常用 |  | 4 | 1、4 |  |  |  |
| Loom | Loom | loom.com | 国外常用 |  | 1 | 1、1 拆出、4 | Productivity/Atlassian |  |  |
| Notion | Notion | notion.so | 国外常用 |  | 5 | 1、4 | 移出 1 条 |  |  |
| NotionCalendar | Notion Calendar | cron.com | 国外常用 |  | 1 | 1、1 拆出、4 | Productivity/Notion |  |  |
| Obsidian | Obsidian | obsidian.md | 国外常用 |  | 1 | 1、4 |  |  |  |
| Proton | Proton 官网 | proton.me | 国外常用 |  | 7 | 1、1 并入、4 | Productivity/Proton、Productivity/ProtonMail；移出 5 条 |  |  |
| ProtonCalendar | Proton Calendar | calendar.proton.me | 国外常用 |  | 1 | 1、1 拆出、4 | Productivity/Proton |  |  |
| ProtonDrive | Proton Drive | drive.proton.me | 国外常用 |  | 1 | 1、1 拆出、4 | Productivity/Proton |  |  |
| ProtonMail | Proton Mail | mail.proton.me | 国外常用 |  | 4 | 1、4 | 改名；移出 13 条 |  |  |
| ProtonMeet | Proton Meet | meet.proton.me | 国外常用 |  | 1 | 1、1 拆出、4 | Productivity/Proton |  |  |
| ProtonPass | Proton Pass | pass.proton.me | 国外常用 |  | 1 | 1、1 拆出、4 | Productivity/Proton |  |  |
| ProtonVPN | Proton VPN | protonvpn.com | 国外常用 |  | 3 | 1、1 拆出、4 | Productivity/ProtonMail |  |  |
| SimpleLogin | SimpleLogin | simplelogin.io | 国外常用 |  | 2 | 1、1 拆出、4 | Productivity/ProtonMail |  |  |
| Slack | Slack | slack.com | 国外常用 |  | 12 | 1、4 |  |  |  |
| StandardNotes | Standard Notes | standardnotes.com | 国外常用 |  | 1 | 1、1 拆出、4 | Productivity/ProtonMail |  |  |
| TencentMeeting | 腾讯会议 | meeting.tencent.com | 国内直连 |  | 3 | 1、4 | 移出 1 条 |  |  |
| Thunderbird | Thunderbird | thunderbird.net | 国外常用 |  | 1 | 1、1 拆出、4 | Developer/Mozilla |  |  |
| Trello | Trello | trello.com | 国外常用 |  | 2 | 1、1 拆出、4 | Productivity/Atlassian |  |  |
| VooV | VooV Meeting | voovmeeting.com | 国外常用 |  | 1 | 1、1 拆出、4 | Productivity/TencentMeeting |  | E-16 会议类 |
| WPS | WPS 国际版 | wps.com | 国外常用 |  | 1 | 1、4 |  |  |  |
| WPSCN | WPS 国内版与金山文档 | wps.cn | 国内直连 |  | 6 | 1、4 | 移出 2 条 |  |  |
| Yuque | 语雀 | yuque.com | 国内直连 |  | 1 | 1、4 |  |  |  |
| Zoom | Zoom | zoom.us | 国外常用 |  | 6 | 1、4 |  |  | E-16 会议类 |

### 知识与教育（24 份）

| 主库 | 名称 | 独立入口 | 聚合 | 细分 | 规则 | 条号 | 来源/变更 | 第三方（2②） | 例外 |
| --- | --- | --- | --- | --- | ---: | --- | --- | --- | --- |
| ArchiveIt | Archive-It | archive-it.org | 国外常用 |  | 1 | 1、1 拆出、4 | Knowledge/InternetArchive |  |  |
| Arxiv | Arxiv | arxiv.org | 国外常用 |  | 1 | 1、4 |  |  |  |
| Coursera | Coursera | coursera.org | 国外常用 |  | 2 | 1、4 |  |  |  |
| Downdetector | Downdetector | downdetector.com | 国外常用 |  | 2 | 1、1 拆出、4 | SpeedTest/Ookla |  |  |
| Duolingo | Duolingo | duolingo.com | 国外常用 |  | 2 | 1、4 |  |  |  |
| InternetArchive | InternetArchive | archive.org | 国外常用 |  | 2 | 1、4 | 移出 2 条 |  |  |
| KhanAcademy | KhanAcademy | khanacademy.org | 国外常用 |  | 2 | 1、4 |  |  |  |
| MathOverflow | MathOverflow | mathoverflow.net | 国外常用 |  | 1 | 1、1 拆出、4 | Developer/StackOverflow |  |  |
| MediaWiki | MediaWiki | mediawiki.org | 国外常用 |  | 1 | 1、1 拆出、4 | Knowledge/Wikimedia |  |  |
| OpenLibrary | Open Library | openlibrary.org | 国外常用 |  | 1 | 1、1 拆出、4 | Knowledge/InternetArchive |  |  |
| SlideShare | SlideShare | slideshare.net | 国外常用 |  | 2 | 1、1 拆出、4 | Social/LinkedIn |  |  |
| StackExchange | Stack Exchange | stackexchange.com | 国外常用 |  | 2 | 1、1 拆出、4 | Developer/StackOverflow |  |  |
| Wikibooks | 维基教科书 | wikibooks.org | 国外常用 |  | 1 | 1、1 拆出、4 | Knowledge/Wikimedia |  |  |
| Wikidata | Wikidata | wikidata.org | 国外常用 |  | 1 | 1、1 拆出、4 | Knowledge/Wikimedia |  |  |
| Wikifunctions | Wikifunctions | wikifunctions.org | 国外常用 |  | 1 | 1、1 拆出、4 | Knowledge/Wikimedia |  |  |
| Wikimedia | Wikimedia | wikimedia.org | 国外常用 |  | 2 | 1、4 | 移出 10 条 |  | E-13 Commons 与全站图片 upload.wikimedia.org 同在 .wikimedia.org |
| WikimediaFoundation | 维基媒体基金会 | wikimediafoundation.org | 国外常用 |  | 1 | 1、1 拆出、4 | Knowledge/Wikimedia |  |  |
| Wikinews | 维基新闻 | wikinews.org | 国外常用 |  | 1 | 1、1 拆出、4 | Knowledge/Wikimedia |  |  |
| Wikipedia | Wikipedia | wikipedia.org | 国外常用 |  | 1 | 1、4 |  |  |  |
| Wikiquote | 维基语录 | wikiquote.org | 国外常用 |  | 1 | 1、1 拆出、4 | Knowledge/Wikimedia |  |  |
| Wikisource | Wikisource | wikisource.org | 国外常用 |  | 1 | 1、4 |  |  |  |
| Wikiversity | 维基学院 | wikiversity.org | 国外常用 |  | 1 | 1、1 拆出、4 | Knowledge/Wikimedia |  |  |
| Wikivoyage | 维基导游 | wikivoyage.org | 国外常用 |  | 1 | 1、1 拆出、4 | Knowledge/Wikimedia |  |  |
| Wiktionary | 维基词典 | wiktionary.org | 国外常用 |  | 1 | 1、1 拆出、4 | Knowledge/Wikimedia |  |  |

### 国内服务（61 份）

| 主库 | 名称 | 独立入口 | 聚合 | 细分 | 规则 | 条号 | 来源/变更 | 第三方（2②） | 例外 |
| --- | --- | --- | --- | --- | ---: | --- | --- | --- | --- |
| 139Mail | 139 邮箱 | mail.10086.cn / 139.com | 国内直连 |  | 1 | 1、1 拆出、4 | China/ChinaMobile |  |  |
| AMap | 高德地图 | amap.com | 国内直连 |  | 4 | 1、4 |  |  |  |
| Baidu | 百度搜索 | baidu.cn | 国内直连 |  | 12 | 1、4 | 移出 19 条 |  |  |
| BaiduBaike | 百度百科 | baike.baidu.com | 国内直连 |  | 1 | 1、1 拆出、4 | China/Baidu |  |  |
| BaiduDeveloper | 百度开发者中心 | developer.baidu.com | 国内直连 |  | 1 | 1、1 拆出、4 | China/Baidu |  |  |
| BaiduFanyi | 百度翻译 | fanyi.baidu.com | 国内直连 |  | 2 | 1、1 拆出、4 | China/Baidu |  |  |
| BaiduMaps | 百度地图 | map.baidu.com | 国内直连 |  | 4 | 1、4 |  |  |  |
| BaiduTieba | 百度贴吧 | tieba.baidu.com | 国内直连 |  | 1 | 1、1 拆出、4 | China/Baidu |  |  |
| BaiduWenku | 百度文库 | wenku.baidu.com | 国内直连 |  | 1 | 1、1 拆出、4 | China/Baidu |  |  |
| BaiduZhidao | 百度知道 | zhidao.baidu.com | 国内直连 |  | 1 | 1、1 拆出、4 | China/Baidu |  |  |
| ByteDance | 字节跳动公司站 | bytedance.com | 国内直连 |  | 1 | 1、1 拆出、4 | China/Toutiao |  |  |
| Cainiao | 菜鸟 | cainiao.com | 国内直连 |  | 4 | 1、4 |  |  |  |
| ChinaMobile | 中国移动 | 10086.cn | 国内直连 |  | 3 | 1、4 | 移出 1 条 |  |  |
| ChinaRail | 铁路 12306 | 12306.cn | 国内直连 |  | 1 | 1、4 | 移出 2 条 |  |  |
| ChinaRailway | 中国国家铁路集团 | china-railway.com.cn | 国内直连 |  | 1 | 1、1 拆出、4 | China/ChinaRail |  |  |
| ChinaTelecom | 中国电信 | 189.cn | 国内直连 |  | 6 | 1、4 |  |  |  |
| ChinaUnicom | 中国联通 | 10010.com | 国内直连 |  | 7 | 1、4 |  |  |  |
| Ctrip | 携程 | ctrip.com | 国内直连 |  | 13 | 1、4 |  |  |  |
| DiDi | 滴滴出行 | didistatic.com | 国内直连 |  | 10 | 1、4 | 移出 1 条 |  |  |
| Dianping | 大众点评 | dianping.com | 国内直连 |  | 3 | 1、4 |  |  |  |
| Douban | 豆瓣 | douban.com | 国内直连 |  | 4 | 1、4 |  |  |  |
| Duokan | 多看 | duokan.com | 国内直连 |  | 1 | 1、1 拆出、4 | China/XiaomiCloud |  |  |
| Eleme | 饿了么 | ele.me | 国内直连 |  | 3 | 1、4 |  |  |  |
| Foxmail | Foxmail | foxmail.com | 国内直连 |  | 1 | 1、1 拆出、4 | China/QQMail |  |  |
| Hao123 | hao123 | hao123.com | 国内直连 |  | 1 | 1、1 拆出、4 | China/Baidu |  |  |
| HiSilicon | 海思 | hisilicon.com | 国内直连 |  | 1 | 1、1 拆出、4 | China/Huawei |  |  |
| Honor | 荣耀 | honor.com | 国内直连 |  | 4 | 1、4 |  |  |  |
| Huawei | 华为 | huawei.com.cn | 国内直连 |  | 7 | 1、4 | 移出 9 条 |  |  |
| Huawei-System | 华为终端系统服务（待批 E-02） | 无（系统级） | 国内直连 |  | 2 | 1、1 拆出、4 | China/Huawei |  |  |
| HuaweiCloudDrive | 华为云空间 | cloud.huawei.com | 国内直连 |  | 1 | 1、4 |  |  |  |
| HuaweiDeveloper | 华为开发者联盟 | developer.huawei.com | 国内直连 |  | 1 | 1、1 拆出、4 | China/Huawei |  |  |
| ITHome | IT之家 | ithome.com | 国内直连 |  | 2 | 1、4 | 移出 1 条 |  |  |
| Kuaishou | 快手 | kuaishou.cn | 国内直连 |  | 17 | 1、2②、4 |  | .ksyun.com |  |
| Meituan | 美团 | meituan.net | 国内直连 |  | 7 | 1、4 | 移出 1 条 |  |  |
| NetEaseAccount | 网易账号 | dl.reg.163.com | 国内直连 |  | 5 | 1、4 |  |  |  |
| NetEaseMail | 网易邮箱 | yeah.net | 国内直连 |  | 12 | 1、4 | 移出 1 条 |  |  |
| NetEaseNews | 网易新闻 | m.163.com | 国内直连 |  | 3 | 1、4 |  |  |  |
| NetEaseQiye | 网易企业邮箱 | qiye.163.com | 国内直连 |  | 1 | 1、1 拆出、4 | China/NetEaseMail |  |  |
| OPPO | OPPO手机 | oppo.com | 国内直连 |  | 3 | 1、4 | 移出 17 条 |  |  |
| OPPO-System | OPPO 系统与欢太服务（待批 E-02） | 无（系统级） | 国内直连 |  | 7 | 1、1 拆出、4 | China/OPPO |  |  |
| OnePlus | 一加 | oneplus.com | 国内直连 |  | 4 | 1、1 拆出、4 | China/OPPO |  | E-12 oneplus.com 海外站与 oneplus.cn 国内站的入口关系待核（E-06） |
| QQ | 腾讯 QQ | im.qq.com | 国内直连 |  | 13 | 1、4 | 移出 23 条 |  |  |
| QQBrowser | QQ 浏览器 | browser.qq.com | 国内直连 |  | 1 | 1、1 拆出、4 | China/QQ |  |  |
| QQMail | 腾讯 QQ | qqmail.com | 国内直连 |  | 2 | 1、1 并入、4 | China/QQ、China/QQMail；移出 2 条 |  |  |
| Realme | 真我 realme | realme.com | 国内直连 |  | 2 | 1、1 拆出、4 | China/OPPO |  | E-12 realme.com 海外站与国内站的入口关系待核（E-06） |
| SFExpress | 顺丰速运 | sf-tech.com.cn | 国内直连 |  | 5 | 1、4 | 移出 3 条 |  |  |
| SinaNews | 新浪网 | sina.cn | 国内直连 |  | 19 | 1、1 并入、4 | China/SinaNews、Social/Weibo |  |  |
| Sogou | 搜狗 | sogou.com | 国内直连 |  | 3 | 1、1 拆出、4 | China/Tencent |  |  |
| Tencent | 腾讯公司站与客服 | tencent.com.cn | 国内直连 |  | 5 | 1、4 | 移出 6 条 |  |  |
| TencentDocs | 腾讯文档 | docs.qq.com | 国内直连 |  | 1 | 1、4 |  |  |  |
| TencentExmail | 腾讯企业邮 | exmail.qq.com | 国内直连 |  | 1 | 1、1 拆出、4 | China/QQMail |  |  |
| TencentMaps | 腾讯地图 | map.qq.com | 国内直连 |  | 8 | 1、4 |  |  |  |
| TencentNews | 腾讯 QQ | qq.com | 国内直连 |  | 3 | 1、1 并入、4 | China/QQ、China/TencentNews |  |  |
| Toutiao | 今日头条 | toutiao.com | 国内直连 |  | 7 | 1、4 | 移出 8 条 |  |  |
| Vivo | vivo手机 | vivo.com | 国内直连 |  | 5 | 1、4 | 移出 1 条 |  | E-12 vivoglobal.com / vivoglobal.cn 是否为 vivo 海外站独立入口待核（E-06） |
| WeRead | 微信读书 | cdn.weread.qq.com | 国内直连 |  | 4 | 1、2②、4 |  | weread-1258476243.file.myqcloud.com wfqqreader-1252317822.image.myqcloud.com |  |
| Xiaomi | 小米 | mi.com | 国内直连 |  | 14 | 1、1 拆出、4 | China/XiaomiCloud |  | E-13 小米云服务 i.mi.com 在 .mi.com 后缀内<br>E-02 .miui.com 为系统服务 |
| XiaomiEV | 小米汽车 | xiaomiev.com | 国内直连 |  | 1 | 1、1 拆出、4 | China/XiaomiCloud |  |  |
| Xunlei | 迅雷 | xunlei.com | 国内直连 |  | 7 | 1、4 |  |  |  |
| Yingyongbao | 应用宝 | sj.qq.com | 国内直连 |  | 1 | 1、1 拆出、4 | China/QQ |  |  |
| iQOO | iQOO | iqoo.com | 国内直连 |  | 1 | 1、1 拆出、4 | China/Vivo |  |  |

### 金融与支付（49 份）

| 主库 | 名称 | 独立入口 | 聚合 | 细分 | 规则 | 条号 | 来源/变更 | 第三方（2②） | 例外 |
| --- | --- | --- | --- | --- | ---: | --- | --- | --- | --- |
| ABC | 中国农业银行 | abchina.com | 国内直连 |  | 3 | 1、4 |  |  |  |
| Adyen | Adyen | adyen.com | 国外常用 |  | 3 | 1、4 |  |  |  |
| Airwallex | Airwallex | airwallex.com | 国外常用 |  | 1 | 1、4 |  |  |  |
| Alipay | 支付宝 | alipay.com | 国内直连 |  | 8 | 1、4 | 移出 4 条 |  |  |
| AlipayHK | 支付宝香港 | alipay.hk | 国外常用 |  | 2 | 1、4 |  |  |  |
| AlipayPlus | AlipayPlus | alipayplus.com | 国外常用 |  | 1 | 1、4 |  |  |  |
| Amex | Amex | americanexpress.com | 国外常用 |  | 7 | 1、4 |  |  |  |
| AntGroup | 蚂蚁集团公司站 | antgroup.com | 国内直连 |  | 3 | 1、1 拆出、4 | Finance/Alipay |  |  |
| BOCHK | 中银香港 | bochk.com | 国外常用 |  | 1 | 1、1 拆出、4 | Finance/BankOfChina |  |  |
| BOCMacau | 中国银行澳门分行 | bocmacau.com | 国外常用 |  | 1 | 1、1 拆出、4 | Finance/BankOfChina |  |  |
| BankOfChina | 中国银行 | bankofchina.com | 国内直连 |  | 3 | 1、4 | 移出 2 条 |  |  |
| BankOfCommunications | 交通银行 | bankcomm.cn | 国内直连 |  | 4 | 1、4 |  |  |  |
| Braintree | Braintree | braintreepayments.com | 国外常用 |  | 3 | 1、1 拆出、4 | Finance/PayPal |  |  |
| CCB | 中国建设银行 | ccb.com | 国内直连 |  | 3 | 1、4 | 移出 1 条 |  |  |
| CCBIntl | 建银国际 | ccbintl.com | 国外常用 |  | 1 | 1、1 拆出、4 | Finance/CCB |  |  |
| CITIC | 中信银行 | citicbank.com | 国内直连 |  | 2 | 1、4 | 移出 1 条 |  |  |
| CMBC | 中国民生银行 | cmbc.com.cn | 国内直连 |  | 1 | 1、4 |  |  |  |
| CMBWingLung | 招商永隆银行 | cmbwinglungbank.com | 国外常用 |  | 1 | 1、1 拆出、4 | Finance/ChinaMerchantsBank |  |  |
| CNCBI | 信银国际 | cncbinternational.com | 国外常用 |  | 1 | 1、1 拆出、4 | Finance/CITIC |  |  |
| ChinaMerchantsBank | 招商银行 | cmbchina.com | 国内直连 |  | 3 | 1、4 | 移出 1 条 |  |  |
| Duxiaoman | 度小满（原百度钱包） | baifubao.com | 国内直连 |  | 1 | 1、1 拆出、4 | China/Baidu |  |  |
| GoPay | GoPay | gopay.co.id | 国外常用 |  | 1 | 1、1 拆出、4 | Transit/Gojek |  |  |
| Hyperwallet | Hyperwallet | hyperwallet.com | 国外常用 |  | 1 | 1、1 拆出、4 | Finance/PayPal |  |  |
| ICBC | 中国工商银行 | icbc.com.cn | 国内直连 |  | 2 | 1、4 | 移出 3 条 |  |  |
| ICBCAsia | 工银亚洲 | icbcasia.com | 国外常用 |  | 2 | 1、1 拆出、4 | Finance/ICBC |  |  |
| ICBCSingapore | 工银新加坡 | icbc.com.sg | 国外常用 |  | 1 | 1、1 拆出、4 | Finance/ICBC |  |  |
| JDPay | 京东支付 | jdpay.com | 国内直连 |  | 4 | 1、1 并入、4 | Finance/JDPay、Shopping/JD |  |  |
| KakaoBank | KakaoBank | kakaobank.com | 国外常用 |  | 1 | 1、1 拆出、4 | Social/Kakao |  |  |
| KakaoPay | KakaoPay | kakaopay.com | 国外常用 |  | 1 | 1、1 拆出、4 | Social/Kakao |  |  |
| Link | Link（Stripe） | link.com | 国外常用 |  | 1 | 1、1 拆出、4 | Finance/Stripe |  |  |
| MYbank | 网商银行 | mybank.cn | 国内直连 |  | 1 | 1、1 拆出、4 | Finance/Alipay |  |  |
| Mastercard | Mastercard | mastercard.com | 国外常用 |  | 12 | 1、4 |  |  |  |
| PSBC | 中国邮政储蓄银行 | psbc.com | 国内直连 |  | 1 | 1、4 |  |  |  |
| PayPal | PayPal | paypal.com | 国外常用 |  | 4 | 1、4 | 移出 8 条 |  |  |
| Payoneer | Payoneer | payoneer.com | 国外常用 |  | 1 | 1、4 |  |  |  |
| ProtonWallet | Proton Wallet | wallet.proton.me | 国外常用 |  | 1 | 1、1 拆出、4 | Productivity/Proton |  |  |
| SFFinancial | 顺丰金融 | sf-financial.com | 国内直连 |  | 1 | 1、1 拆出、4 | China/SFExpress |  |  |
| SPDB | 浦发银行 | spdb.com.cn | 国内直连 |  | 1 | 1、4 |  |  |  |
| Stripe | Stripe | stripe.com | 国外常用 |  | 8 | 1、4 | 移出 1 条 |  |  |
| Tenpay | 财付通 | tenpay.com | 国内直连 |  | 1 | 1、4 |  |  |  |
| UnionPay | 中国银联 | unionpay.com | 国内直连 |  | 5 | 1、4 | 移出 1 条 |  |  |
| UnionPayIntl | 银联国际 | unionpayintl.com | 国外常用 |  | 1 | 1、1 拆出、4 | Finance/UnionPay |  |  |
| Venmo | Venmo | venmo.com | 国外常用 |  | 1 | 1、1 拆出、4 | Finance/PayPal |  |  |
| Visa | Visa | visa.com | 国外常用 |  | 11 | 1、4 |  |  |  |
| VisaCN | Visa 中国 | visa.cn | 国内直连 |  | 2 | 1、4 |  |  |  |
| WeChatPay | 微信支付 | wechatpay.cn | 国内直连 |  | 1 | 1、4 |  |  |  |
| Wise | Wise | wise-sandbox.com | 国外常用 |  | 5 | 1、4 |  |  |  |
| Xoom | Xoom | xoom.com | 国外常用 |  | 1 | 1、1 拆出、4 | Finance/PayPal |  |  |
| Zettle | Zettle | zettle.com | 国外常用 |  | 1 | 1、1 拆出、4 | Finance/PayPal |  |  |

### 购物（38 份）

| 主库 | 名称 | 独立入口 | 聚合 | 细分 | 规则 | 条号 | 来源/变更 | 第三方（2②） | 例外 |
| --- | --- | --- | --- | --- | ---: | --- | --- | --- | --- |
| 1688 | 阿里巴巴 1688 | 1688.com | 国内直连 |  | 1 | 1、4 |  |  |  |
| AboutAmazon | Amazon 公司站 | aboutamazon.com | 国外常用 |  | 1 | 1、1 拆出、4 | Shopping/Amazon |  |  |
| AliExpress | 速卖通 | aliexpress.com | 国外常用 |  | 5 | 1、4 |  |  |  |
| AlibabaCom | Alibaba.com | alibaba.com | 国外常用 |  | 1 | 1、1 拆出、4 | Shopping/Taobao |  |  |
| Amazon | 亚马逊 | amazon.ca | 国外常用 |  | 22 | 1、4 | 移出 14 条 |  |  |
| AppleStore | AppleCore | locate.apple.com | 国外常用 |  | 5 | 1、1 并入、4 | Apple/AppleCore、Shopping/AppleStore |  |  |
| BestBuy | BestBuy | bestbuy.com | 国外常用 |  | 5 | 1、4 |  |  |  |
| Costco | Costco | costco.com | 国外常用 |  | 12 | 1、4 |  |  |  |
| Dangdang | 当当网 | dangdang.com | 国内直连 |  | 2 | 1、4 |  |  |  |
| Etao | 一淘 | etao.com | 国内直连 |  | 1 | 1、1 拆出、4 | Shopping/Taobao |  |  |
| Etsy | Etsy | etsy.com | 国外常用 |  | 3 | 1、4 |  |  |  |
| Honey | Honey | joinhoney.com | 国外常用 |  | 1 | 1、1 拆出、4 | Finance/PayPal |  |  |
| HuaweiStore | 华为商城 | vmall.com | 国内直连 |  | 2 | 1、4 |  |  |  |
| JD | 京东 | jd.com | 国内直连 |  | 6 | 1、4 | 移出 14 条 |  |  |
| JDHealth | 京东健康 | jdhealth.com | 国内直连 |  | 2 | 1、1 拆出、4 | Shopping/JD |  |  |
| Jingxi | 京喜 | jingxi.com | 国内直连 |  | 2 | 1、1 拆出、4 | Shopping/JD |  |  |
| Joybuy | Joybuy | joybuy.com | 国外常用 |  | 1 | 1、1 拆出、4 | Shopping/JD |  |  |
| Lapin | 辣品 | lapin365.com | 国内直连 |  | 1 | 1、1 拆出、4 | China/ITHome |  |  |
| Lazada | Lazada | lazada.co.th | 国外常用 |  | 7 | 1、4 |  |  |  |
| Mercari | Mercari | mercari.com | 国外常用 |  | 3 | 1、4 |  |  |  |
| Pinduoduo | 拼多多 | pinduoduo.com | 国内直连 |  | 6 | 1、4 |  |  |  |
| Rakuten | Rakuten | r10s.jp | 国外常用 |  | 6 | 1、4 |  |  |  |
| RakutenUS | Rakuten（美国） | rakuten.com | 国外常用 |  | 1 | 1、1 拆出、4 | Travel/RakutenTravel |  |  |
| SMZDM | 什么值得买 | smzdm.com | 国内直连 |  | 2 | 1、4 |  |  |  |
| SamsClub | Sam's Club | samsclub.com | 国外常用 |  | 1 | 1、1 拆出、4 | Shopping/Walmart |  |  |
| Shein | Shein | shein.com | 国外常用 |  | 11 | 1、4 |  |  |  |
| Suning | 苏宁易购 | suning.com | 国内直连 |  | 4 | 1、4 |  |  |  |
| Taobao | 淘宝 | taobao.com | 国内直连 |  | 7 | 1、4 | 移出 4 条 |  |  |
| Temu | Temu | temu.com | 国外常用 |  | 2 | 1、4 |  |  |  |
| TikTokShop | TikTok Shop | tiktokshop.com | 国外常用 |  | 2 | 1、1 拆出、4 | Media/TikTok |  |  |
| Tmall | 天猫 | tmall.com | 国内直连 |  | 2 | 1、4 |  |  |  |
| Vipshop | 唯品会 | vip.com | 国内直连 |  | 3 | 1、4 |  |  |  |
| Walmart | Walmart | walmart.com | 国外常用 |  | 8 | 1、4 | 移出 1 条 |  |  |
| Woot | Woot | woot.com | 国外常用 |  | 1 | 1、1 拆出、4 | Shopping/Amazon |  |  |
| Xianyu | 闲鱼 | goofish.com | 国内直连 |  | 1 | 1、4 |  |  |  |
| Youpin | 小米有品 | xiaomiyoupin.com | 国内直连 |  | 1 | 1、1 拆出、4 | China/XiaomiCloud |  |  |
| Zappos | Zappos | zappos.com | 国外常用 |  | 1 | 1、1 拆出、4 | Shopping/Amazon |  |  |
| eBay | eBay | ebay.co.uk | 国外常用 |  | 26 | 1、4 |  |  |  |

### 云计算（28 份）

| 主库 | 名称 | 独立入口 | 聚合 | 细分 | 规则 | 条号 | 来源/变更 | 第三方（2②） | 例外 |
| --- | --- | --- | --- | --- | ---: | --- | --- | --- | --- |
| AWS | AWS | aws.amazon.com | 开发工具 | AWSS3 | 177 | 1、4、3 |  |  |  |
| AlibabaCloud | 阿里云国际站 | alibabacloud.com | 开发工具 |  | 2 | 1、1 并入、4 | AI/Qwen-API、Cloud/Aliyun |  |  |
| Aliyun | 阿里云百炼接口 | aliyun.com | 国内直连 | AliyunOSS | 56 | 1、1 并入、4、3 | AI/Qwen-API、Cloud/Aliyun；移出 1 条 |  |  |
| BaiduCloud | 百度 | bcebos.com | 国内直连 |  | 7 | 1、1 并入、4 | China/Baidu、Cloud/BaiduCloud |  |  |
| Cloudflare | Cloudflare | cloudflare.net | 开发工具 |  | 15 | 1、4 | 移出 3 条 |  |  |
| DNSPod | DNSPod | dnspod.cn | 国内直连 |  | 3 | 1、1 拆出、4 | Cloud/TencentCloud |  |  |
| DigitalOcean | DigitalOcean | digitalocean.com | 开发工具 |  | 3 | 1、4 |  |  |  |
| Firebase | Firebase | firebase.com | 开发工具 |  | 21 | 1、1 并入、4 | Cloud/Firebase、Google/FCM |  |  |
| FlyIO | FlyIO | fly.io | 开发工具 |  | 2 | 1、4 |  |  |  |
| Heroku | Heroku | heroku.com | 开发工具 |  | 4 | 1、4 |  |  |  |
| Hetzner | Hetzner | hetzner.cloud | 开发工具 |  | 5 | 1、4 |  |  |  |
| HuaweiCloud | 华为云 | huaweicloud.com | 国内直连 |  | 10 | 1、4 |  |  |  |
| JDCloud | 京东云 | jdcloud.com | 国内直连 |  | 2 | 1、1 拆出、4 | Shopping/JD |  |  |
| Kimsufi | Kimsufi | kimsufi.com | 开发工具 |  | 1 | 1、1 拆出、4 | Cloud/OVH |  |  |
| Linode | Linode | linode.com | 开发工具 |  | 2 | 1、4 |  |  |  |
| Netlify | Netlify | netlify.com | 开发工具 |  | 3 | 1、4 |  |  |  |
| OVH | OVH | ovhcloud.com | 开发工具 |  | 7 | 1、4 | 移出 2 条 |  |  |
| Oracle | Oracle 官网 | oracle.com | 开发工具 |  | 3 | 1、1 拆出、4 | Cloud/OracleCloud |  | E-13 Oracle Cloud 控制台 cloud.oracle.com 在 .oracle.com 后缀内 |
| OracleCloud | Oracle Cloud | oraclecloud.com | 开发工具 |  | 1 | 1、4 | 改名；移出 7 条 |  |  |
| Qiniu | 七牛云 | qiniu.com | 国内直连 |  | 4 | 1、4 |  |  |  |
| Railway | Railway | railway.com | 开发工具 |  | 1 | 1、4 |  |  |  |
| Render | Render | render.com | 开发工具 |  | 1 | 1、4 |  |  |  |
| SoYouStart | So you Start | soyoustart.com | 开发工具 |  | 1 | 1、1 拆出、4 | Cloud/OVH |  |  |
| Supabase | Supabase | supabase.com | 开发工具 |  | 4 | 1、4 |  |  |  |
| TencentCloud | 腾讯云 | cloud.tencent.com | 国内直连 |  | 11 | 1、4 | 移出 3 条 |  |  |
| Upyun | 又拍云 | upyun.com | 国内直连 |  | 1 | 1、4 |  |  |  |
| Vercel | Vercel | vercel.com | 开发工具 |  | 7 | 1、4 | 移出 3 条 |  |  |
| Volcengine | 火山引擎 | volccdn.com | 国内直连 |  | 8 | 1、4 |  |  |  |

### 网络测速（11 份）

| 主库 | 名称 | 独立入口 | 聚合 | 细分 | 规则 | 条号 | 来源/变更 | 第三方（2②） | 例外 |
| --- | --- | --- | --- | --- | ---: | --- | --- | --- | --- |
| Cloudflare | Cloudflare | speed.cloudflare.com | 待批 E-05 |  | 1 | 1、4 |  |  |  |
| Fast | Fast | fast.com | 待批 E-05 |  | 1 | 1、4 |  |  |  |
| LibreSpeed | LibreSpeed | librespeed.org | 待批 E-05 |  | 1 | 1、4 |  |  |  |
| MLab | MLab | measurementlab.net | 待批 E-05 |  | 1 | 1、4 |  |  |  |
| MSpeed | MSpeed | speedtest.im | 待批 E-05 |  | 1 | 1、4 |  |  |  |
| Meter | Meter | meter.net | 待批 E-05 |  | 1 | 1、4 |  |  |  |
| NPerf | NPerf | nperf.com | 待批 E-05 |  | 1 | 1、4 |  |  |  |
| Ookla | Ookla | cdnst.net | 待批 E-05 |  | 6 | 1、4 | 移出 2 条 |  |  |
| SpeedOfMe | SpeedOfMe | speedof.me | 待批 E-05 |  | 1 | 1、4 |  |  |  |
| SpeedtestCN | SpeedtestCN | speedtest.cn | 待批 E-05 |  | 1 | 1、4 |  |  |  |
| TestMy | TestMy | testmy.net | 待批 E-05 |  | 1 | 1、4 |  |  |  |

### DNS 与网络（16 份）

| 主库 | 名称 | 独立入口 | 聚合 | 细分 | 规则 | 条号 | 来源/变更 | 第三方（2②） | 例外 |
| --- | --- | --- | --- | --- | ---: | --- | --- | --- | --- |
| AWSTime | AWSTime | time.aws.com | 待批 E-05 |  | 1 | 1、4 |  |  |  |
| AdGuard | AdGuard | adguard.com | 待批 E-05 |  | 4 | 1、1 拆出、4 | Network/AdGuardDNS |  |  |
| AdGuardDNS | AdGuard DNS | adguard-dns.com | 待批 E-05 |  | 14 | 1、4 | 移出 5 条 |  |  |
| AdGuardVPN | AdGuard VPN | adguard-vpn.com | 待批 E-05 |  | 1 | 1、1 拆出、4 | Network/AdGuardDNS |  |  |
| AliDNS | AliDNS | alidns.com | 待批 E-05 |  | 5 | 1、4 |  |  |  |
| CloudflareDNS | CloudflareDNS | cloudflare-dns.com | 待批 E-05 |  | 6 | 1、4 |  |  |  |
| CloudflareTime | CloudflareTime | time.cloudflare.com | 待批 E-05 |  | 1 | 1、4 |  |  |  |
| CloudflareWARP | Cloudflare WARP | 1.1.1.1 App | 待批 E-05 |  | 3 | 1、1 拆出、4 | Cloud/Cloudflare |  |  |
| GoogleDNS | GoogleDNS | dns.google | 待批 E-05 |  | 8 | 1、4 |  |  |  |
| GoogleTime | GoogleTime | time.google.com | 待批 E-05 |  | 5 | 1、4 |  |  |  |
| NIST | NIST | time.nist.gov | 待批 E-05 |  | 17 | 1、4 |  |  |  |
| NTPPool | NTPPool | pool.ntp.org | 待批 E-05 |  | 1 | 1、4 |  |  |  |
| NextDNS | NextDNS | nextdns.io | 待批 E-05 |  | 2 | 1、4 |  |  |  |
| Quad9 | Quad9 | quad9.net | 待批 E-05 |  | 6 | 1、4 |  |  |  |
| UbuntuTime | UbuntuTime | ntp.ubuntu.com | 待批 E-05 |  | 7 | 1、4 |  |  |  |
| WindowsTime | WindowsTime | time.windows.com | 待批 E-05 |  | 1 | 1、4 |  |  |  |

### 公共交通与用车（56 份）

| 主库 | 名称 | 独立入口 | 聚合 | 细分 | 规则 | 条号 | 来源/变更 | 第三方（2②） | 例外 |
| --- | --- | --- | --- | --- | ---: | --- | --- | --- | --- |
| Alamo | Alamo | alamo.com | 国外常用 |  | 1 | 1、1 拆出、4 | Transit/Enterprise |  |  |
| Amtrak | 美铁 | amtrak.com | 国外常用 |  | 1 | 1、4 |  |  |  |
| Apollo | 萝卜快跑 / Apollo | apollo.auto | 国内直连 |  | 1 | 1、1 拆出、4 | China/Baidu |  |  |
| Avis | 安飞士 | avis.com | 国外常用 |  | 4 | 1、4 | 移出 1 条 |  |  |
| BART | 湾区捷运 | bart.gov | 国外常用 |  | 1 | 1、4 |  |  |  |
| BJMTR | 京港地铁 | mtr.bj.cn | 国内直连 |  | 1 | 1、4 |  |  |  |
| BeijingBus | 北京公交 | bjbus.com | 国内直连 |  | 1 | 1、4 |  |  |  |
| BeijingTransport | 北京市交通委 | jtw.beijing.gov.cn | 国内直连 |  | 2 | 1、4 |  |  |  |
| Bolt | Bolt | bolt.eu | 国外常用 |  | 3 | 1、4 |  |  |  |
| Budget | Budget | budget.com | 国外常用 |  | 1 | 1、1 拆出、4 | Transit/Avis |  |  |
| Caocao | 曹操出行 | caocao.com.cn | 国内直连 |  | 2 | 1、4 |  |  |  |
| Citymapper | Citymapper | citymapper.com | 国外常用 |  | 1 | 1、4 |  |  |  |
| DeutscheBahn | 德铁 | bahn.de | 国外常用 |  | 4 | 1、4 |  |  |  |
| EHi | 一嗨租车 | 1hai.cn | 国内直连 |  | 1 | 1、4 |  |  |  |
| EkiNet | 日本铁路订票 | eki-net.com | 国外常用 |  | 1 | 1、4 |  |  |  |
| Enterprise | Enterprise | enterprise.com | 国外常用 |  | 3 | 1、4 | 移出 2 条 |  |  |
| GoTaxi | 日本GO出租车 | goinc.jp | 国外常用 |  | 1 | 1、4 |  |  |  |
| Gojek | Gojek | gojek.com | 国外常用 |  | 3 | 1、4 | 移出 1 条 |  |  |
| Grab | Grab | grabtaxi.com | 国外常用 |  | 8 | 1、4 |  |  |  |
| Hertz | 赫兹 | hertz.com | 国外常用 |  | 6 | 1、4 |  |  |  |
| Huolala | 货拉拉 | huolala.cn | 国内直连 |  | 1 | 1、4 |  |  |  |
| Italo | 意大利Italo | italotreno.com | 国外常用 |  | 1 | 1、4 |  |  |  |
| JRCentral | JR 东海 | jr-central.co.jp | 国外常用 |  | 1 | 1、4 |  |  |  |
| JREast | JR 东日本 | jreast.co.jp | 国外常用 |  | 1 | 1、4 |  |  |  |
| JRWest | JR 西日本 | westjr.co.jp | 国外常用 |  | 1 | 1、4 |  |  |  |
| JapanRailPass | 日本铁路通票 | japanrailpass-reservation.net | 国外常用 |  | 1 | 1、4 |  |  |  |
| KMB | 香港九巴 | kmb.hk | 国外常用 |  | 2 | 1、4 |  |  |  |
| Lalamove | Lalamove | lalamove.com | 国外常用 |  | 1 | 1、4 |  |  |  |
| Lyft | Lyft | lyft.com | 国外常用 |  | 2 | 1、4 |  |  |  |
| MTA | 纽约大都会运输署 | mta.info | 国外常用 |  | 1 | 1、4 |  |  |  |
| MTR | 港铁 | mtr.com.hk | 国外常用 |  | 1 | 1、4 |  |  |  |
| MacauTransport | 澳门交通事务局 | dsat.gov.mo | 国外常用 |  | 1 | 1、4 |  |  |  |
| MetroHZ | 杭州地铁 | hzmetro.com | 国内直连 |  | 1 | 1、4 |  |  |  |
| NS | 荷兰铁路 | ns.nl | 国外常用 |  | 1 | 1、4 |  |  |  |
| NationalCar | National Car Rental | nationalcar.com | 国外常用 |  | 1 | 1、1 拆出、4 | Transit/Enterprise |  |  |
| NationalRail | 英国国家铁路 | nationalrail.co.uk | 国外常用 |  | 1 | 1、4 |  |  |  |
| OeBB | 奥地利联邦铁路 | oebb.at | 国外常用 |  | 2 | 1、4 |  |  |  |
| RATP | 巴黎公交 | ratp.fr | 国外常用 |  | 1 | 1、4 |  |  |  |
| Renfe | 西班牙国家铁路 | renfe.com | 国外常用 |  | 1 | 1、4 |  |  |  |
| SMRT | 新加坡SMRT | smrt.com.sg | 国外常用 |  | 1 | 1、4 |  |  |  |
| ShanghaiTransport | 上海市交通委 | jtw.sh.gov.cn | 国内直连 |  | 2 | 1、4 |  |  |  |
| Shenzhou | 神州租车 | zuche.com | 国内直连 |  | 2 | 1、4 |  |  |  |
| SimplyGo | 新加坡SimplyGo | simplygo.com.sg | 国外常用 |  | 1 | 1、4 |  |  |  |
| Sixt | Sixt租车 | sixt.com | 国外常用 |  | 6 | 1、4 |  |  |  |
| SmartEX | 新干线SmartEX | smart-ex.jp | 国外常用 |  | 1 | 1、4 |  |  |  |
| SuicaMobile | 移动Suica | mobilesuica.com | 国外常用 |  | 1 | 1、4 |  |  |  |
| THSR | 台湾高铁 | thsrc.com.tw | 国外常用 |  | 1 | 1、4 |  |  |  |
| TaipeiMetro | 台北捷运 | metro.taipei | 国外常用 |  | 1 | 1、4 |  |  |  |
| TaiwanRail | 台湾铁路 | railway.gov.tw | 国外常用 |  | 1 | 1、4 |  |  |  |
| TfL | 伦敦交通局 | tfl.gov.uk | 国外常用 |  | 1 | 1、4 |  |  |  |
| TokyoMetro | 东京地铁 | tokyometro.jp | 国外常用 |  | 1 | 1、4 |  |  |  |
| Trainline | Trainline | thetrainline.com | 国外常用 |  | 4 | 1、4 |  |  |  |
| Uber | 优步 | uberinternal.com | 国外常用 |  | 8 | 1、4 |  |  |  |
| Waymo | Waymo | waymo.com | 国外常用 |  | 1 | 1、1 拆出、4 | Google/SharedServices |  |  |
| Waze | Waze | waze.com | 国外常用 |  | 1 | 1、1 拆出、4 | Google/SharedServices |  |  |
| Zipcar | Zipcar | zipcar.com | 国外常用 |  | 1 | 1、4 |  |  |  |

### 航空与航班（35 份）

| 主库 | 名称 | 独立入口 | 聚合 | 细分 | 规则 | 条号 | 来源/变更 | 第三方（2②） | 例外 |
| --- | --- | --- | --- | --- | ---: | --- | --- | --- | --- |
| ANA | 全日空 | ana.co.jp | 国外常用 |  | 2 | 1、4 |  |  |  |
| AirAsia | 亚洲航空 | airasia.com | 国外常用 |  | 1 | 1、4 |  |  |  |
| AirCanada | 加拿大航空 | aircanada.com | 国外常用 |  | 1 | 1、4 |  |  |  |
| AirChina | 中国国航 | airchina.com.cn | 国内直连 |  | 5 | 1、4 |  |  |  |
| AirNewZealand | 新西兰航空 | airnewzealand.com | 国外常用 |  | 1 | 1、4 |  |  |  |
| AmericanAir | 美国航空 | aa.com | 国外常用 |  | 3 | 1、4 |  |  |  |
| BritishAirways | 英国航空 | britishairways.com | 国外常用 |  | 2 | 1、4 |  |  |  |
| Cathay | 国泰航空 | cathaypacific.com | 国外常用 |  | 3 | 1、4 |  |  |  |
| ChinaAirlines | 中华航空 | china-airlines.com | 国外常用 |  | 1 | 1、4 |  |  |  |
| ChinaEastern | 东方航空 | ceair.com | 国内直连 |  | 1 | 1、4 |  |  |  |
| ChinaSouthern | 南方航空 | csair.com | 国内直连 |  | 2 | 1、4 |  |  |  |
| Delta | 达美航空 | delta.com | 国外常用 |  | 1 | 1、4 |  |  |  |
| EVA | 长荣航空 | evaair.com | 国外常用 |  | 1 | 1、4 |  |  |  |
| EasyJet | 易捷航空 | easyjet.com | 国外常用 |  | 1 | 1、4 |  |  |  |
| Emirates | 阿联酋航空 | emirates.com | 国外常用 |  | 2 | 1、4 |  |  |  |
| FlightAware | FlightAware | flightaware.com | 国外常用 |  | 1 | 1、4 |  |  |  |
| Flightradar24 | Flightradar24 | flightradar24.com | 国外常用 |  | 1 | 1、4 |  |  |  |
| HainanAir | 海南航空 | hainanairlines.com | 国内直连 |  | 2 | 1、4 |  |  |  |
| HongKongAirlines | 香港航空 | hongkongairlines.com | 国外常用 |  | 1 | 1、4 |  |  |  |
| JAL | 日本航空 | jal.co.jp | 国外常用 |  | 2 | 1、4 |  |  |  |
| Lufthansa | 汉莎航空 | lufthansa.com | 国外常用 |  | 3 | 1、4 |  |  |  |
| Peach | 乐桃航空 | flypeach.com | 国外常用 |  | 1 | 1、4 |  |  |  |
| Ryanair | 瑞安航空 | ryanair.com | 国外常用 |  | 1 | 1、4 |  |  |  |
| Scoot | 酷航 | flyscoot.com | 国外常用 |  | 1 | 1、4 |  |  |  |
| ShenzhenAir | 深圳航空 | shenzhenair.com | 国内直连 |  | 1 | 1、4 |  |  |  |
| SichuanAir | 四川航空 | sichuanair.com | 国内直连 |  | 1 | 1、4 |  |  |  |
| SingaporeAir | 新加坡航空 | singaporeair.com | 国外常用 |  | 2 | 1、4 |  |  |  |
| Southwest | 西南航空 | southwest.com | 国外常用 |  | 1 | 1、4 |  |  |  |
| SpringAir | 春秋航空 | ch.com | 国内直连 |  | 2 | 1、4 |  |  |  |
| TurkishAirlines | 土耳其航空 | turkishairlines.com | 国外常用 |  | 1 | 1、4 |  |  |  |
| Umetrip | 航旅纵横 | umetrip.com | 国内直连 |  | 2 | 1、4 |  |  |  |
| United | 美联航 | united.com | 国外常用 |  | 2 | 1、4 |  |  |  |
| VariFlight | 飞常准 | variflight.com | 国内直连 |  | 1 | 1、4 |  |  |  |
| XiamenAir | 厦门航空 | xiamenair.com | 国内直连 |  | 1 | 1、4 |  |  |  |
| Zipair | Zipair | zipair.net | 国外常用 |  | 1 | 1、4 |  |  |  |

### 旅行与住宿（35 份）

| 主库 | 名称 | 独立入口 | 聚合 | 细分 | 规则 | 条号 | 来源/变更 | 第三方（2②） | 例外 |
| --- | --- | --- | --- | --- | ---: | --- | --- | --- | --- |
| Accor | 雅高 | accor.com | 国外常用 |  | 3 | 1、4 |  |  |  |
| Agoda | Agoda | agoda.com | 国外常用 |  | 4 | 1、4 |  |  |  |
| Airbnb | 爱彼迎 | airbnb.com | 国外常用 |  | 15 | 1、4 |  |  |  |
| AirbnbCN | 爱彼迎中国 | airbnb.cn | 国内直连 |  | 1 | 1、4 |  |  |  |
| Booking | Booking.com | booking.com | 国外常用 |  | 2 | 1、4 | 移出 3 条 |  |  |
| DiDi-Global | DiDi 海外版 | didiglobal.com | 国外常用 |  | 1 | 1、1 拆出、4 | China/DiDi |  |  |
| Expedia | Expedia | expedia.com | 国外常用 |  | 13 | 1、4 | 移出 4 条 |  |  |
| Fliggy | 飞猪 | fliggy.com | 国内直连 |  | 5 | 1、4 |  |  |  |
| HWorld | 华住 | huazhu.com | 国内直连 |  | 3 | 1、4 |  |  |  |
| Hilton | 希尔顿 | hilton.com | 国外常用 |  | 5 | 1、4 |  |  |  |
| HiltonCN | 希尔顿中国 | hilton.com.cn | 国内直连 |  | 1 | 1、4 |  |  |  |
| HomeInn | 首旅如家 | bthhotels.com | 国内直连 |  | 1 | 1、4 |  |  |  |
| Hostelworld | Hostelworld | hostelworld.com | 国外常用 |  | 1 | 1、4 |  |  |  |
| Hotels | Hotels.com | hotels.com | 国外常用 |  | 2 | 1、4 |  |  |  |
| HotelsCN | Hotels.com 中国 | hotels.cn | 国内直连 |  | 1 | 1、4 |  |  |  |
| Hotwire | Hotwire | hotwire.com | 国外常用 |  | 1 | 1、1 拆出、4 | Travel/Expedia |  |  |
| Hyatt | 凯悦 | hyatt.com | 国外常用 |  | 3 | 1、4 |  |  |  |
| JinJiang | 锦江 | jinjianghotels.com | 国内直连 |  | 2 | 1、4 |  |  |  |
| KKday | KKday | kkday.com | 国外常用 |  | 2 | 1、4 |  |  |  |
| Kayak | KAYAK | kayak.com | 国外常用 |  | 1 | 1、1 拆出、4 | Travel/Booking |  |  |
| Klook | 客路 | klook.com | 国外常用 |  | 3 | 1、4 |  |  |  |
| Mafengwo | 马蜂窝 | mafengwo.cn | 国内直连 |  | 3 | 1、4 |  |  |  |
| Marriott | 万豪 | marriott.com | 国外常用 |  | 6 | 1、4 |  |  |  |
| Orbitz | Orbitz | orbitz.com | 国外常用 |  | 1 | 1、1 拆出、4 | Travel/Expedia |  |  |
| Priceline | Priceline | priceline.com | 国外常用 |  | 1 | 1、1 拆出、4 | Travel/Booking |  |  |
| Qunar | 去哪儿 | qunar.com | 国内直连 |  | 2 | 1、4 |  |  |  |
| RakutenTravel | 乐天旅行 | travel.rakuten.co.jp | 国外常用 |  | 6 | 1、4 | 移出 1 条 |  |  |
| Rentalcars | Rentalcars.com | rentalcars.com | 国外常用 |  | 1 | 1、1 拆出、4 | Travel/Booking |  |  |
| Skyscanner | 天巡 | skyscanner.com | 国外常用 |  | 13 | 1、4 |  |  |  |
| Tongcheng | 同程旅行 | ly.com | 国内直连 |  | 5 | 1、4 |  |  |  |
| Travelocity | Travelocity | travelocity.com | 国外常用 |  | 1 | 1、1 拆出、4 | Travel/Expedia |  |  |
| Traveloka | Traveloka | traveloka.com | 国外常用 |  | 1 | 1、4 |  |  |  |
| TripCom | Trip.com | trip.com | 国外常用 |  | 2 | 1、4 |  |  |  |
| Tujia | 途家 | tujia.com | 国内直连 |  | 2 | 1、4 |  |  |  |
| Vrbo | Vrbo | vrbo.com | 国外常用 |  | 1 | 1、1 拆出、4 | Travel/Expedia |  |  |

### 餐饮与外卖（33 份）

| 主库 | 名称 | 独立入口 | 聚合 | 细分 | 规则 | 条号 | 来源/变更 | 第三方（2②） | 例外 |
| --- | --- | --- | --- | --- | ---: | --- | --- | --- | --- |
| 7Fresh | 七鲜 | 7fresh.com | 国内直连 |  | 1 | 1、1 拆出、4 | Shopping/JD |  |  |
| BoltFood | Bolt 外卖 | food.bolt.eu | 国外常用 |  | 1 | 1、4 |  |  |  |
| Deliveroo | Deliveroo | deliveroo.co.uk | 国外常用 |  | 7 | 1、4 |  |  |  |
| Dingdong | 叮咚买菜 | 100.me | 国内直连 |  | 1 | 1、4 |  |  |  |
| Dominos | 达美乐 | dominos.com | 国外常用 |  | 5 | 1、4 |  |  |  |
| DoorDash | DoorDash | doordash.com | 国外常用 |  | 3 | 1、4 | 移出 1 条 |  |  |
| FamilyMart | 全家中国 | familymart.com.cn | 国内直连 |  | 1 | 1、4 |  |  |  |
| Foodpanda | Foodpanda | foodpanda.com | 国外常用 |  | 5 | 1、4 |  |  |  |
| GrabFood | Grab 外卖 | food.grab.com | 国外常用 |  | 1 | 1、4 |  |  |  |
| Grubhub | Grubhub | grubhub.com | 国外常用 |  | 1 | 1、4 | 移出 1 条 |  |  |
| Haidilao | 海底捞 | haidilao.com | 国内直连 |  | 1 | 1、4 |  |  |  |
| Hema | 盒马 | freshippo.com | 国内直连 |  | 2 | 1、4 |  |  |  |
| HeyTea | 喜茶 | heytea.com | 国内直连 |  | 1 | 1、4 |  |  |  |
| JustEat | JustEat | just-eat.co.uk | 国外常用 |  | 5 | 1、4 | 移出 4 条 |  |  |
| KFCChina | 肯德基中国 | kfc.com.cn | 国内直连 |  | 1 | 1、4 |  |  |  |
| Lieferando | Lieferando | lieferando.de | 国外常用 |  | 1 | 1、1 拆出、4 | Food/JustEat |  |  |
| Luckin | 瑞幸咖啡 | lkcoffee.com | 国内直连 |  | 2 | 1、4 |  |  |  |
| McDonalds | 麦当劳 | mcdonalds.com | 国外常用 |  | 10 | 1、4 |  |  |  |
| McDonaldsChina | 麦当劳中国 | mcdonalds.com.cn | 国内直连 |  | 1 | 1、4 |  |  |  |
| OpenTable | OpenTable | opentable.ca | 国外常用 |  | 3 | 1、4 |  |  |  |
| PizzaHutChina | 必胜客中国 | pizzahut.com.cn | 国内直连 |  | 1 | 1、4 |  |  |  |
| Seamless | Seamless | seamless.com | 国外常用 |  | 1 | 1、1 拆出、4 | Food/Grubhub |  |  |
| SkipTheDishes | SkipTheDishes | skipthedishes.com | 国外常用 |  | 1 | 1、1 拆出、4 | Food/JustEat |  |  |
| Starbucks | 星巴克 | starbucks.com | 国外常用 |  | 8 | 1、4 |  |  |  |
| StarbucksChina | 星巴克中国 | starbucks.com.cn | 国内直连 |  | 1 | 1、4 |  |  |  |
| Subway | 赛百味 | subway.com | 国外常用 |  | 1 | 1、4 |  |  |  |
| Tabelog | 食べログ | tabelog.com | 国外常用 |  | 1 | 1、4 |  |  |  |
| Takeaway | Takeaway.com | takeaway.com | 国外常用 |  | 1 | 1、1 拆出、4 | Food/JustEat |  |  |
| Thuisbezorgd | Thuisbezorgd | thuisbezorgd.nl | 国外常用 |  | 1 | 1、1 拆出、4 | Food/JustEat |  |  |
| TimHortons | TimHortons | timhortons.com | 国外常用 |  | 1 | 1、4 |  |  |  |
| UberEats | UberEats | ubereats.com | 国外常用 |  | 2 | 1、4 |  |  |  |
| WholeFoods | Whole Foods Market | wholefoodsmarket.com | 国外常用 |  | 1 | 1、1 拆出、4 | Shopping/Amazon |  |  |
| Wolt | Wolt | wolt.com | 国外常用 |  | 1 | 1、1 拆出、4 | Food/DoorDash |  |  |

### 快递与物流（32 份）

| 主库 | 名称 | 独立入口 | 聚合 | 细分 | 规则 | 条号 | 来源/变更 | 第三方（2②） | 例外 |
| --- | --- | --- | --- | --- | ---: | --- | --- | --- | --- |
| AustraliaPost | 澳大利亚邮政 | auspost.com.au | 国外常用 |  | 1 | 1、4 |  |  |  |
| CanadaPost | 加拿大邮政 | canadapost-postescanada.ca | 国外常用 |  | 1 | 1、4 |  |  |  |
| ChinaPost | 中国邮政 | chinapost.com.cn | 国内直连 |  | 1 | 1、4 |  |  |  |
| ChunghwaPost | 中华邮政 | post.gov.tw | 国外常用 |  | 1 | 1、4 |  |  |  |
| DHL | DHL | dhl.com | 国外常用 |  | 14 | 1、4 |  |  |  |
| DPD | DPD | dpd.com | 国外常用 |  | 1 | 1、4 |  |  |  |
| Deppon | 德邦快递 | deppon.com | 国内直连 |  | 1 | 1、4 |  |  |  |
| EMS | 邮政速递 | ems.com.cn | 国内直连 |  | 2 | 1、4 |  |  |  |
| FedEx | FedEx | fedex.com | 国外常用 |  | 4 | 1、4 |  |  |  |
| JDL | 京东物流 | jdl.com | 国内直连 |  | 3 | 1、1 并入、4 | Logistics/JDL、Shopping/JD |  |  |
| JNT | 极兔速递 | jtexpress.cn | 国内直连 |  | 2 | 1、4 |  |  |  |
| JapanPost | 日本邮便 | japanpost.jp | 国外常用 |  | 2 | 1、4 |  |  |  |
| KoreaPost | 韩国邮政 | epost.go.kr | 国外常用 |  | 1 | 1、4 |  |  |  |
| Kuaidi100 | 快递100 | kuaidi100.com | 国内直连 |  | 1 | 1、4 |  |  |  |
| LaPoste | 法国邮政 | laposte.fr | 国外常用 |  | 1 | 1、4 |  |  |  |
| Parcelforce | Parcelforce | parcelforce.com | 国外常用 |  | 1 | 1、1 拆出、4 | Logistics/RoyalMail |  |  |
| Railway95306 | 铁路 95306 | 95306.cn | 国内直连 |  | 1 | 1、1 拆出、4 | China/ChinaRail |  |  |
| RoyalMail | 皇家邮政 | royalmail.com | 国外常用 |  | 1 | 1、4 | 移出 1 条 |  |  |
| SFAirlines | 顺丰航空 | sf-airlines.com | 国内直连 |  | 1 | 1、1 拆出、4 | China/SFExpress |  |  |
| SFCityRush | 顺丰同城 | sf-cityrush.com | 国内直连 |  | 1 | 1、1 拆出、4 | China/SFExpress |  |  |
| SFHK | 顺丰香港 | htm.sf-express.com | 国外常用 |  | 2 | 1、4 |  |  |  |
| SFInternational | 顺丰国际 | sf-international.com | 国外常用 |  | 1 | 1、4 |  |  |  |
| STO | 申通快递 | sto.cn | 国内直连 |  | 1 | 1、4 |  |  |  |
| Sagawa | 佐川急便 | sagawa-exp.co.jp | 国外常用 |  | 1 | 1、4 |  |  |  |
| SingPost | 新加坡邮政 | singpost.com | 国外常用 |  | 1 | 1、4 |  |  |  |
| Tracking17 | 17TRACK | 17track.net | 国外常用 |  | 1 | 1、4 |  |  |  |
| UPS | UPS | ups.com | 国外常用 |  | 2 | 1、4 |  |  |  |
| USPS | 美国邮政 | usps.com | 国外常用 |  | 2 | 1、4 |  |  |  |
| YTO | 圆通速递 | yto.net.cn | 国内直连 |  | 2 | 1、4 |  |  |  |
| Yamato | 雅玛多 | kuronekoyamato.co.jp | 国外常用 |  | 1 | 1、4 |  |  |  |
| Yunda | 韵达快递 | yundaex.com | 国内直连 |  | 2 | 1、4 |  |  |  |
| ZTO | 中通快递 | zto.com | 国内直连 |  | 2 | 1、4 |  |  |  |

### 政务与公共服务（36 份）

| 主库 | 名称 | 独立入口 | 聚合 | 细分 | 规则 | 条号 | 来源/变更 | 第三方（2②） | 例外 |
| --- | --- | --- | --- | --- | ---: | --- | --- | --- | --- |
| BeijingGov | 首都之窗 | www.beijing.gov.cn | 国内直连 |  | 3 | 1、4 |  |  |  |
| CMA | 中国气象局 | cma.cn | 国内直连 |  | 2 | 1、4 |  |  |  |
| CWA | 台湾气象署 | cwa.gov.tw | 国外常用 |  | 1 | 1、4 |  |  |  |
| GovAU | 澳大利亚 myGov | www.australia.gov.au | 国外常用 |  | 5 | 1、4 |  |  |  |
| GovCA | 加拿大政府 | www.canada.ca | 国外常用 |  | 3 | 1、4 |  |  |  |
| GovCN | 中国政府网 | www.gov.cn | 国内直连 |  | 4 | 1、4 |  |  |  |
| GovHK | 香港政府一站通 | www.gov.hk | 国外常用 |  | 1 | 1、4 |  |  |  |
| GovMO | 澳门政府入口 | www.gov.mo | 国外常用 |  | 4 | 1、4 |  |  |  |
| GovSG | 新加坡政府 | www.gov.sg | 国外常用 |  | 2 | 1、4 |  |  |  |
| GovTW | 我的E政府 | www.gov.tw | 国外常用 |  | 4 | 1、4 |  |  |  |
| GovUK | 英国政府 | www.gov.uk | 国外常用 |  | 2 | 1、4 |  |  |  |
| GovUS | 美国政府 | www.usa.gov | 国外常用 |  | 3 | 1、4 |  |  |  |
| GovernmentServices | 国家政务服务平台 | gjzwfw.gov.cn | 国内直连 |  | 2 | 1、4 |  |  |  |
| GuangdongGov | 广东政务服务网 | gdzwfw.gov.cn | 国内直连 |  | 1 | 1、4 |  |  |  |
| HKO | 香港天文台 | hko.gov.hk | 国外常用 |  | 2 | 1、4 |  |  |  |
| HealthHubSG | 新加坡HealthHub | healthhub.sg | 国外常用 |  | 1 | 1、4 |  |  |  |
| HealthcareCN | 国家医疗保障局 | nhsa.gov.cn | 国内直连 |  | 1 | 1、4 |  |  |  |
| IAMSmart | 智方便 | iamsmart.gov.hk | 国外常用 |  | 1 | 1、4 |  |  |  |
| ImmigrationCN | 国家移民管理局 | nia.gov.cn | 国内直连 |  | 1 | 1、4 |  |  |  |
| InvoiceCheck | 增值税发票查验 | inv-veri.chinatax.gov.cn | 国内直连 |  | 1 | 1、4 |  |  |  |
| JMA | 日本气象厅 | jma.go.jp | 国外常用 |  | 1 | 1、4 |  |  |  |
| JiangsuGov | 江苏政务服务 | jszwfw.gov.cn | 国内直连 |  | 1 | 1、4 |  |  |  |
| LegalAid | 中国法律服务网 | 12348.gov.cn | 国内直连 |  | 1 | 1、4 |  |  |  |
| LifeSG | 新加坡LifeSG | life.gov.sg | 国外常用 |  | 1 | 1、4 |  |  |  |
| MeteorologyAU | 澳大利亚气象局 | bom.gov.au | 国外常用 |  | 1 | 1、4 |  |  |  |
| NHS | 英国国家医疗服务 | nhs.uk | 国外常用 |  | 1 | 1、4 |  |  |  |
| NMC | 中央气象台 | nmc.cn | 国内直连 |  | 1 | 1、4 |  |  |  |
| ShanghaiGov | 上海一网通办 | shanghai.gov.cn | 国内直连 |  | 2 | 1、4 |  |  |  |
| Singpass | 新加坡 Singpass | singpass.gov.sg | 国外常用 |  | 1 | 1、4 |  |  |  |
| SocialInsurance | 国家社会保险公共服务平台 | 12333.gov.cn | 国内直连 |  | 1 | 1、4 |  |  |  |
| StateGrid | 国家电网 95598 | 95598.cn | 国内直连 |  | 1 | 1、4 |  |  |  |
| TaxCN | 国家税务总局 | www.chinatax.gov.cn | 国内直连 |  | 4 | 1、4 |  |  |  |
| Traffic12123 | 北京交管服务 | 122.gov.cn | 国内直连 |  | 1 | 1、4 |  |  |  |
| WeatherChina | 中国天气网 | weather.com.cn | 国内直连 |  | 1 | 1、4 |  |  |  |
| WeatherSG | 新加坡气象署 | weather.gov.sg | 国外常用 |  | 1 | 1、4 |  |  |  |
| WeatherUS | 美国天气预报 | weather.gov | 国外常用 |  | 1 | 1、4 |  |  |  |

## 七、一致性自查（第 6 条）

| 检查 | 结果 | 说明 |
| --- | :---: | --- |
| 每条原规则恰好归属一处 | 通过 | 4251 条，0 重复 |
| 无空主库 | 通过 | 1060 份主库均有规则 |
| 共享源被 ≥2 份主库引用 | 通过 | 全部满足 |
| 共享源只落在一个聚合场景 | 未通过 | 10 份跨场景（E-10） |
| 每份主库有且只有一个场景 | 未通过 | 27 份场景待批（E-05） |
| 国内/国际版成对且场景不同 | 通过 | 13 对核对 |

未通过的两项都对应例外：共享源跨场景见 E-10，场景待批见 E-05。另做了人工粒度核对：
同一公司的独立产品已全部拆开（Apple/Google/Microsoft/字节/腾讯/百度/阿里/京东/Kakao/Amazon/PayPal/Expedia/Booking/Proton/Wikimedia 等）；同一产品的无入口组件已全部并入（GitHub Actions 三份、Steam 五份、GOG 三份、虎牙直播流、Disney 播放、Warframe 下载）；游戏统一为按游戏立份（E-14）；国内/国际版统一为各一份（E-06，13 对校验通过）。

## 八、你确认之后的步骤（本轮不执行）

1. 按批准后的分类生成结构化源文件（每服务一份，逐条标注作用与来源），由生成器产出全部 .list、两种格式和 Pages 数据。
2. 按 E-11 生成旧 URL 兼容产物并逐字节核对。
3. 第 8 条覆盖矩阵（blackmatrix7、Loyalsoldier、ACL4SSR）与差异报告；新增域名逐条留据，拿不准的列待确认。
4. 第 9 条反馈工具、第 10/11 条格式与 Pages、第 12 条自动更新迁移、第 13 条验证。每块单独提交推送。

