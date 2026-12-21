# 聚合规则目录

根据 [兼容聚合清单](sources/compat/bundles.json) 和 [官方 IP 数据](tools/google_ip.json) 自动编译，包含 **42 份 `RULE-SET`** 与 **33 份纯域名 `DOMAIN-SET`**。同一聚合包内自动去重、吸收被后缀覆盖的冗余主机并按类型稳定排序。

- 纯域名聚合包同时提供 `RULE-SET` 与更省内存的 Surge 原生 `DOMAIN-SET`（精确域写 `host`，后缀写 `.suffix`）。
- 生态全家桶（如 `Google`、`Apple`、`Microsoft`、`OpenAI`、`Claude`、`Steam`、`GitHub`）在编译时会将拆散在多个主库文件中的自有第一方根域自动升格为完整 `DOMAIN-SUFFIX`（可能覆盖共享服务），避免遗漏子域；如需把 `YouTube`、`Gemini` 等拆出单独策略，在 Surge `[Rule]` 中排在 `Google` 之前即可。
- `Google-IP`、`ChatGPT-Voice-IP`、`APNs-IP`、`Telegram-IP` 可独立选择。地址覆盖多种业务，建议先匹配服务域名、专用 DNS 和推送，再按需加入地址规则。
- 名称带 `-Scoped` 的精细版只合并已有主库规则，不额外扩展根后缀。请与完整版二选一。
- 包含官方服务 IP 的聚合包（包括 `Apple`、`Telegram`、`Social-Global`、`Network-DNS` 和独立 IP 包）仅提供 `RULE-SET`，并统一在 IP 行附加 `no-resolve`，避免误用 `DOMAIN-SET` 导致丢规则或触发多余 DNS 解析。

[生态全家桶](#生态全家桶) · [业务聚合](#业务聚合)

## 生态全家桶

按同一厂商或产品生态合并入口、认证、API 与资源主机。

| 聚合包 | 来源文件 | 规则数 | 类型 | RULE-SET | DOMAIN-SET |
| --- | ---: | ---: | --- | --- | --- |
| **OpenAI 全家桶**（合并 ChatGPT、认证登录、开放 API 与官网） | 4 | 7 | 纯域名 | [OpenAI](Bundles/RuleSet/OpenAI.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/OpenAI.list) | [OpenAI](Bundles/DomainSet/OpenAI.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/OpenAI.list) |
| **Claude 与 Anthropic 全家桶**（合并 Claude 客户端、Anthropic 官网与开发者控制台及 API） | 3 | 7 | 纯域名 | [Claude](Bundles/RuleSet/Claude.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/Claude.list) | [Claude](Bundles/DomainSet/Claude.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/Claude.list) |
| **Google Gemini 与 AI 生态**（合并 Gemini、AI Studio、Gemini Enterprise、DeepMind、NotebookLM、Google Labs 与 Antigravity） | 6 | 23 | 纯域名 | [Gemini](Bundles/RuleSet/Gemini.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/Gemini.list) | [Gemini](Bundles/DomainSet/Gemini.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/Gemini.list) |
| **Apple 全服务（含 APNs 官方 IP）**（合并全部 Apple 系统、iCloud、App Store、音乐、地图、推送（含 APNs 官方 IPv4/IPv6 网段）、更新与官网商城，并自动升格 apple.com / cdn-apple.com 根后缀） | 15 | 43 | 含 IP | [Apple](Bundles/RuleSet/Apple.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/Apple.list) | 含 IP，请用 RULE-SET |
| **Apple 商店与静态资源**（只选 mzstatic.com、aaplimg.com 和支持站静态资源。区分下载和商店出口时放在 AppStore 前，不笼统匹配账户与系统更新域名） | 2 | 3 | 纯域名 | [Apple-CDN](Bundles/RuleSet/Apple-CDN.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/Apple-CDN.list) | [Apple-CDN](Bundles/DomainSet/Apple-CDN.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/Apple-CDN.list) |
| **Google 核心服务**（含 186 个地区搜索后缀，另覆盖 google.com、googleapis.com 等共享后缀。区分 Gemini、YouTube 或 DNS 时请先匹配专用包，或改用 Google-Scoped） | 24 | 319 | 纯域名 | [Google](Bundles/RuleSet/Google.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/Google.list) | [Google](Bundles/DomainSet/Google.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/Google.list) |
| **Microsoft 全服务**（含 Microsoft 365、OneDrive、Outlook、Teams、Azure、Bing、Edge 与 Windows。azure.com 可覆盖 Copilot 和其他租户，独立分流可选 Microsoft-Scoped） | 20 | 96 | 纯域名 | [Microsoft](Bundles/RuleSet/Microsoft.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/Microsoft.list) | [Microsoft](Bundles/DomainSet/Microsoft.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/Microsoft.list) |
| **GitHub 完整开发与 Actions**（GitHub 主站、托管、Actions 与构建证明。githubusercontent.com 也覆盖部分 Copilot 请求） | 4 | 163 | 纯域名 | [GitHub](Bundles/RuleSet/GitHub.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/GitHub.list) | [GitHub](Bundles/DomainSet/GitHub.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/GitHub.list) |
| **Steam 全服务**（合并商店、社区、共享接口、下载节点与 Steamworks（不含蒸汽平台国服）） | 5 | 19 | 纯域名 | [Steam](Bundles/RuleSet/Steam.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/Steam.list) | [Steam](Bundles/DomainSet/Steam.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/Steam.list) |
| **Telegram（含官方 DC IP）**（包含官方域名后缀与 core.telegram.org 公布的 IPv4/IPv6 网段（no-resolve）） | 1 | 28 | 含 IP | [Telegram](Bundles/RuleSet/Telegram.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/Telegram.list) | 含 IP，请用 RULE-SET |
| **Disney+ 完整播放**（合并 Disney+ 主站、播放鉴权接口与共享资源域） | 3 | 16 | 纯域名 | [Disney](Bundles/RuleSet/Disney.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/Disney.list) | [Disney](Bundles/DomainSet/Disney.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/Disney.list) |
| **Hulu 完整服务**（合并 Hulu 主站、静态资源主机与 DisneyShared 共享域） | 2 | 11 | 纯域名 | [Hulu](Bundles/RuleSet/Hulu.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/Hulu.list) | [Hulu](Bundles/DomainSet/Hulu.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/Hulu.list) |
| **YouTube 全服务**（合并 YouTube 与 YouTube Kids） | 2 | 23 | 纯域名 | [YouTube](Bundles/RuleSet/YouTube.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/YouTube.list) | [YouTube](Bundles/DomainSet/YouTube.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/YouTube.list) |
| **微信与微信支付**（合并微信主域与微信支付独立域名） | 2 | 11 | 纯域名 | [WeChat](Bundles/RuleSet/WeChat.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/WeChat.list) | [WeChat](Bundles/DomainSet/WeChat.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/WeChat.list) |
| **阿里系国内服务**（合并淘宝、天猫、1688、闲鱼、支付宝、阿里云、钉钉、语雀、魔搭、高德、饿了么、盒马、飞猪、菜鸟、优酷与公共 CDN） | 21 | 131 | 纯域名 | [Alibaba](Bundles/RuleSet/Alibaba.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/Alibaba.list) | [Alibaba](Bundles/DomainSet/Alibaba.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/Alibaba.list) |
| **Apple 推送 IP**（只取Apple 推送的官方网段，不含域名。搭配完整服务包时按需提前指定其他策略） | 1 | 9 | 含 IP | [APNs-IP](Bundles/RuleSet/APNs-IP.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/APNs-IP.list) | 含 IP，请用 RULE-SET |
| **Telegram 数据中心 IP**（只取Telegram 数据中心的官方网段，不含域名。搭配完整服务包时按需提前指定其他策略） | 1 | 11 | 含 IP | [Telegram-IP](Bundles/RuleSet/Telegram-IP.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/Telegram-IP.list) | 含 IP，请用 RULE-SET |
| **Apple 精细版**（仅合并主库范围，保留原有后缀，不额外扩展 apple.com、cdn-apple.com。与完整版二选一） | 15 | 225 | 含 IP | [Apple-Scoped](Bundles/RuleSet/Apple-Scoped.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/Apple-Scoped.list) | 含 IP，请用 RULE-SET |
| **Google 精细版**（仅合并主库范围，保留原有后缀，不额外扩展 google.com、googleapis.com、gstatic.com、ggpht.com、googleusercontent.com、goo.gl、google.com.hk、googledrive.com。与完整版二选一） | 24 | 576 | 纯域名 | [Google-Scoped](Bundles/RuleSet/Google-Scoped.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/Google-Scoped.list) | [Google-Scoped](Bundles/DomainSet/Google-Scoped.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/Google-Scoped.list) |
| **Microsoft 精细版**（仅合并主库范围，保留原有后缀，不额外扩展 microsoft.com、live.com、live.net、bing.com、office.com、office365.com、windows.com、skype.com、cloud.microsoft、azure.com。与完整版二选一） | 20 | 215 | 纯域名 | [Microsoft-Scoped](Bundles/RuleSet/Microsoft-Scoped.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/Microsoft-Scoped.list) | [Microsoft-Scoped](Bundles/DomainSet/Microsoft-Scoped.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/Microsoft-Scoped.list) |
| **GitHub 精细版**（仅合并主库范围，保留原有后缀，不额外扩展 githubapp.com、githubusercontent.com。与完整版二选一） | 4 | 183 | 纯域名 | [GitHub-Scoped](Bundles/RuleSet/GitHub-Scoped.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/GitHub-Scoped.list) | [GitHub-Scoped](Bundles/DomainSet/GitHub-Scoped.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/GitHub-Scoped.list) |
| **Google 服务 IP**（Google 官方 goog.json 减去 cloud.json。涵盖多个产品和公共 DNS，不能判断具体服务。请放在专用服务和 DNS 之后） | 官方地址表 | 397 | 含 IP | [Google-IP](Bundles/RuleSet/Google-IP.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/Google-IP.list) | 含 IP，请用 RULE-SET |
| **ChatGPT 语音 IP**（来自 OpenAI 官方语音地址。主要用于 UDP 3478，单独订阅按地址匹配所有端口，无法仅凭 IP 确认产品） | 官方地址表 | 853 | 含 IP | [ChatGPT-Voice-IP](Bundles/RuleSet/ChatGPT-Voice-IP.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/ChatGPT-Voice-IP.list) | 含 IP，请用 RULE-SET |

## 业务聚合

按业务类别组合多个服务。China-Direct 沿用历史文件名，不指定连接策略。

| 聚合包 | 来源文件 | 规则数 | 类型 | RULE-SET | DOMAIN-SET |
| --- | ---: | ---: | --- | --- | --- |
| **海外 AI 服务**（OpenAI、Claude、Gemini、Perplexity、Grok、Cursor、Copilot 等全部非纯国内 AI 服务） | 71 | 144 | 纯域名 | [AI-Global](Bundles/RuleSet/AI-Global.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/AI-Global.list) | [AI-Global](Bundles/DomainSet/AI-Global.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/AI-Global.list) |
| **国内 AI 服务**（DeepSeek、通义千问、Kimi、豆包、文心、混元、元宝、智谱、讯飞星火与阶跃星辰） | 19 | 33 | 纯域名 | [AI-CN](Bundles/RuleSet/AI-CN.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/AI-CN.list) | [AI-CN](Bundles/DomainSet/AI-CN.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/AI-CN.list) |
| **全部 AI 服务**（合并 Surge/AI 分类下全部 AI 服务规则） | 90 | 177 | 纯域名 | [AI](Bundles/RuleSet/AI.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/AI.list) | [AI](Bundles/DomainSet/AI.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/AI.list) |
| **海外流媒体与音频**（YouTube、Netflix、Disney+、Hulu、HBO、Prime Video、Twitch、Spotify 等海外音视频平台） | 69 | 317 | 纯域名 | [Streaming-Global](Bundles/RuleSet/Streaming-Global.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/Streaming-Global.list) | [Streaming-Global](Bundles/DomainSet/Streaming-Global.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/Streaming-Global.list) |
| **国内流媒体与音频**（Bilibili、爱奇艺、优酷、腾讯视频、抖音、虎牙、斗鱼、QQ 音乐、网易云音乐、喜马拉雅等） | 20 | 151 | 纯域名 | [Streaming-CN](Bundles/RuleSet/Streaming-CN.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/Streaming-CN.list) | [Streaming-CN](Bundles/DomainSet/Streaming-CN.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/Streaming-CN.list) |
| **海外社交与通讯**（Telegram（含官方 IP）、X、Discord、Reddit、Meta 系、Signal、WhatsApp、LINE 等） | 23 | 210 | 含 IP | [Social-Global](Bundles/RuleSet/Social-Global.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/Social-Global.list) | 含 IP，请用 RULE-SET |
| **海外开发与包仓库**（GitHub、GitLab、Docker、Kubernetes、Python、Node.js、Linux、PyTorch、软件包仓库与开发工具等，不含 Gitee） | 47 | 325 | 纯域名 | [Developer](Bundles/RuleSet/Developer.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/Developer.list) | [Developer](Bundles/DomainSet/Developer.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/Developer.list) |
| **海外游戏平台**（Steam、PlayStation、Xbox、Nintendo、Epic、Blizzard、Riot、Roblox、GOG 等（不含纯国服）） | 40 | 231 | 纯域名 | [Game-Global](Bundles/RuleSet/Game-Global.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/Game-Global.list) | [Game-Global](Bundles/DomainSet/Game-Global.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/Game-Global.list) |
| **国内游戏平台**（蒸汽平台、WeGame、王者荣耀、国服英雄联盟/无畏契约/魔兽/我的世界与腾讯游戏） | 11 | 24 | 纯域名 | [Game-CN](Bundles/RuleSet/Game-CN.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/Game-CN.list) | [Game-CN](Bundles/DomainSet/Game-CN.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/Game-CN.list) |
| **中国大陆常用服务汇总**（跨国内服务、电商、金融银行、政务、交通航旅、外卖快递、国内云、社交、音视频、AI 与国服游戏） | 202 | 926 | 纯域名 | [China-Direct](Bundles/RuleSet/China-Direct.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/China-Direct.list) | [China-Direct](Bundles/DomainSet/China-Direct.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/China-Direct.list) |
| **海外云平台与托管**（AWS、Cloudflare、Vercel、Supabase、DigitalOcean、Fly.io、Hetzner、Oracle Cloud 等海外云控制台与接口） | 14 | 247 | 纯域名 | [Cloud-Global](Bundles/RuleSet/Cloud-Global.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/Cloud-Global.list) | [Cloud-Global](Bundles/DomainSet/Cloud-Global.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/Cloud-Global.list) |
| **海外效率与协作**（Notion、Figma、Slack、Zoom、Dropbox、Canva、Proton Mail、Proton Drive、Lark、1Password、Bitwarden、Linear、Obsidian 与 Atlassian） | 15 | 107 | 纯域名 | [Productivity-Global](Bundles/RuleSet/Productivity-Global.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/Productivity-Global.list) | [Productivity-Global](Bundles/DomainSet/Productivity-Global.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/Productivity-Global.list) |
| **知识库与学术教育**（Wikipedia、Wikimedia、arXiv、Internet Archive、Coursera、Duolingo 与 Khan Academy） | 8 | 25 | 纯域名 | [Knowledge](Bundles/RuleSet/Knowledge.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/Knowledge.list) | [Knowledge](Bundles/DomainSet/Knowledge.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/Knowledge.list) |
| **海外支付与金融**（Stripe、PayPal、Wise、Payoneer、Airwallex、Adyen、Visa、Mastercard、Amex、AlipayHK 等） | 11 | 64 | 纯域名 | [Finance-Global](Bundles/RuleSet/Finance-Global.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/Finance-Global.list) | [Finance-Global](Bundles/DomainSet/Finance-Global.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/Finance-Global.list) |
| **海外电商购物**（Amazon、eBay、AliExpress、BestBuy、Costco、Etsy、Mercari、Rakuten、Walmart、Shein、Temu 等） | 12 | 125 | 纯域名 | [Shopping-Global](Bundles/RuleSet/Shopping-Global.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/Shopping-Global.list) | [Shopping-Global](Bundles/DomainSet/Shopping-Global.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/Shopping-Global.list) |
| **网络测速服务**（合并全部测速入口（Ookla、Cloudflare、Fast、MLab、NPerf、SpeedtestCN 等）） | 12 | 19 | 纯域名 | [SpeedTest](Bundles/RuleSet/SpeedTest.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/SpeedTest.list) | [SpeedTest](Bundles/DomainSet/SpeedTest.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/SpeedTest.list) |
| **海外航旅出行与公共服务**（合并非中国大陆的航空、酒店旅行、公共交通、外卖餐饮、国际物流与港澳台及海外政务服务） | 134 | 348 | 纯域名 | [Life-Global](Bundles/RuleSet/Life-Global.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/Life-Global.list) | [Life-Global](Bundles/DomainSet/Life-Global.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/Life-Global.list) |
| **公共 DNS 与时间服务**（合并全部 DNS 与 NTP 服务（含官方公开 DNS IP，no-resolve）） | 13 | 77 | 含 IP | [Network-DNS](Bundles/RuleSet/Network-DNS.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/Network-DNS.list) | 含 IP，请用 RULE-SET |
| **Developer 精细版**（仅合并主库范围，保留原有后缀，不额外扩展 githubapp.com、githubusercontent.com。与完整版二选一） | 47 | 345 | 纯域名 | [Developer-Scoped](Bundles/RuleSet/Developer-Scoped.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/Developer-Scoped.list) | [Developer-Scoped](Bundles/DomainSet/Developer-Scoped.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/Developer-Scoped.list) |

## 聚合包交集

按编译后的域名和网段计算，共 63 对，其中 14 对无共同来源文件。A 在前时，表中第一列比例表示 B 被 A 完整覆盖的规则条数及 B 总条数。比例不代表流量。

| A | B | A 遮盖 B | B 遮盖 A | 共同来源文件数 | 交集示例 |
| --- | --- | ---: | ---: | ---: | --- |
| OpenAI | AI-Global | 7/144 | 7/7 | 4 | `chat.com`、`chatgpt.com`、`oaistatic.com` |
| OpenAI | AI | 7/177 | 7/7 | 4 | `chat.com`、`chatgpt.com`、`oaistatic.com` |
| Claude | AI-Global | 7/144 | 7/7 | 3 | `anthropic.ai`、`anthropic.com`、`clau.de` |
| Claude | AI | 7/177 | 7/7 | 3 | `anthropic.ai`、`anthropic.com`、`clau.de` |
| Gemini | Google | 0/319 | 16/23 | 0 | `aicode.googleapis.com`、`aistudio.google.com`、`alkalimakersuite-pa.clients6.google.com` |
| Gemini | AI-Global | 23/144 | 23/23 | 6 | `ai.google.dev`、`aicode.googleapis.com`、`aistudio.google.com` |
| Gemini | AI | 23/177 | 23/23 | 6 | `ai.google.dev`、`aicode.googleapis.com`、`aistudio.google.com` |
| Apple | Apple-CDN | 3/3 | 2/43 | 2 | `aaplimg.com`、`mzstatic.com` |
| Apple | APNs-IP | 9/9 | 9/43 | 1 | `17.57.144.0/22`、`17.188.20.0/23`、`17.188.128.0/18` |
| Apple | Apple-Scoped | 225/225 | 41/43 | 15 | `app-site-association.networking.apple`、`appldnld.apple.com.edgesuite.net`、`apple-relay.cloudflare.com` |
| Apple-CDN | Apple-Scoped | 3/225 | 3/3 | 2 | `cdsassets.apple.com`、`aaplimg.com`、`mzstatic.com` |
| Google | YouTube | 10/23 | 0/319 | 0 | `jnn-pa.googleapis.com`、`youtube.googleapis.com`、`youtubeanalytics.googleapis.com` |
| Google | AI-Global | 16/144 | 0/319 | 0 | `aicode.googleapis.com`、`aistudio.google.com`、`alkalimakersuite-pa.clients6.google.com` |
| Google | AI | 16/177 | 0/319 | 0 | `aicode.googleapis.com`、`aistudio.google.com`、`alkalimakersuite-pa.clients6.google.com` |
| Google | Streaming-Global | 10/317 | 0/319 | 0 | `jnn-pa.googleapis.com`、`youtube.googleapis.com`、`youtubeanalytics.googleapis.com` |
| Google | Social-Global | 1/210 | 0/319 | 0 | `discord-attachments-uploads-prd.storage.googleapis.com` |
| Google | Developer | 1/325 | 0/319 | 1 | `maven.google.com` |
| Google | Network-DNS | 6/77 | 0/319 | 0 | `dns.google.com`、`time.google.com`、`time1.google.com` |
| Google | Google-Scoped | 576/576 | 311/319 | 24 | `developer.android.google.cn`、`developer.chrome.google.cn`、`developers.google.cn` |
| Google | Developer-Scoped | 1/345 | 0/319 | 1 | `maven.google.com` |
| Microsoft | AI-Global | 7/144 | 0/96 | 0 | `production-copilot-host-austriaeast.webpubsub.azure.com`、`production-copilot-host-centralus-02.webpubsub.azure.com`、`production-copilot-host-centralus.webpubsub.azure.com` |
| Microsoft | AI | 7/177 | 0/96 | 0 | `production-copilot-host-austriaeast.webpubsub.azure.com`、`production-copilot-host-centralus-02.webpubsub.azure.com`、`production-copilot-host-centralus.webpubsub.azure.com` |
| Microsoft | Developer | 8/325 | 7/96 | 1 | `vscode-sync-insiders.trafficmanager.net`、`vscode-sync.trafficmanager.net`、`vscode.blob.core.windows.net` |
| Microsoft | Network-DNS | 1/77 | 0/96 | 1 | `time.windows.com` |
| Microsoft | Microsoft-Scoped | 215/215 | 86/96 | 20 | `account.activedirectory.windowsazure.com`、`accounts.accesscontrol.windows.net`、`enterpriseregistration.windows.net` |
| Microsoft | Developer-Scoped | 8/345 | 7/96 | 1 | `vscode-sync-insiders.trafficmanager.net`、`vscode-sync.trafficmanager.net`、`vscode.blob.core.windows.net` |
| GitHub | AI-Global | 2/144 | 0/163 | 0 | `copilot-proxy.githubusercontent.com`、`origin-tracker.githubusercontent.com` |
| GitHub | AI | 2/177 | 0/163 | 0 | `copilot-proxy.githubusercontent.com`、`origin-tracker.githubusercontent.com` |
| GitHub | Developer | 163/325 | 163/163 | 4 | `github-cloud.s3.amazonaws.com`、`mavenregistryv2prod.blob.core.windows.net`、`npmregistryv2prod.blob.core.windows.net` |
| GitHub | GitHub-Scoped | 183/183 | 161/163 | 4 | `github-cloud.s3.amazonaws.com`、`mavenregistryv2prod.blob.core.windows.net`、`npmregistryv2prod.blob.core.windows.net` |
| GitHub | Developer-Scoped | 183/345 | 161/163 | 4 | `github-cloud.s3.amazonaws.com`、`mavenregistryv2prod.blob.core.windows.net`、`npmregistryv2prod.blob.core.windows.net` |
| Steam | Game-Global | 19/231 | 19/19 | 5 | `steamcdn-a.akamaihd.net`、`counter-strike.net`、`dota2.com` |
| Telegram | Social-Global | 28/210 | 28/28 | 1 | `cdn-telegram.org`、`comments.app`、`contest.com` |
| Telegram | Telegram-IP | 11/11 | 11/28 | 1 | `91.105.192.0/23`、`91.108.4.0/22`、`91.108.8.0/21` |
| Disney | Hulu | 1/11 | 1/16 | 1 | `disney-plus.net` |
| Disney | Streaming-Global | 16/317 | 16/16 | 3 | `bamgrid.com`、`disney-plus.net`、`disney.asia` |
| Hulu | Streaming-Global | 11/317 | 11/11 | 2 | `assets.huluim.com`、`assetshuluimcom-a.akamaihd.net`、`disney-plus.net` |
| YouTube | Streaming-Global | 23/317 | 23/23 | 2 | `jnn-pa.googleapis.com`、`youtube.googleapis.com`、`youtubeanalytics.googleapis.com` |
| WeChat | China-Direct | 11/926 | 11/11 | 2 | `mmbiz.qpic.cn`、`weixin110.qq.com`、`servicewechat.com` |
| Alibaba | AI-CN | 6/33 | 6/131 | 4 | `dashscope-intl.aliyuncs.com`、`dashscope.aliyuncs.com`、`tongyi.aliyun.com` |
| Alibaba | AI | 6/177 | 6/131 | 4 | `dashscope-intl.aliyuncs.com`、`dashscope.aliyuncs.com`、`tongyi.aliyun.com` |
| Alibaba | Streaming-CN | 10/151 | 10/131 | 2 | `alibaba-dme.com`、`cibntv.net`、`hujing-dme.com` |
| Alibaba | China-Direct | 131/926 | 131/131 | 21 | `account.aliyun.com`、`aliyun.com`、`api.aliyun.com` |
| AI-Global | AI | 144/177 | 144/144 | 71 | `ai.google.dev`、`ai.meta.com`、`aicode.googleapis.com` |
| AI-Global | Developer | 0/325 | 2/144 | 0 | `copilot-proxy.githubusercontent.com`、`origin-tracker.githubusercontent.com` |
| AI-CN | AI | 33/177 | 33/33 | 19 | `api.hunyuan.tencent.com`、`api.moonshot.cn`、`dashscope-intl.aliyuncs.com` |
| AI-CN | China-Direct | 33/926 | 33/33 | 19 | `api.hunyuan.tencent.com`、`api.moonshot.cn`、`dashscope-intl.aliyuncs.com` |
| AI | Developer | 0/325 | 2/177 | 0 | `copilot-proxy.githubusercontent.com`、`origin-tracker.githubusercontent.com` |
| AI | China-Direct | 33/926 | 33/177 | 19 | `api.hunyuan.tencent.com`、`api.moonshot.cn`、`dashscope-intl.aliyuncs.com` |
| Streaming-CN | China-Direct | 151/926 | 151/151 | 20 | `al.flv.huya.com`、`al.hls.huya.com`、`api.huya.com` |
| Social-Global | Telegram-IP | 11/11 | 11/210 | 1 | `91.105.192.0/23`、`91.108.4.0/22`、`91.108.8.0/21` |
| Developer | Google-Scoped | 1/576 | 1/325 | 1 | `maven.google.com` |
| Developer | Microsoft-Scoped | 8/215 | 8/325 | 1 | `vscode-sync-insiders.trafficmanager.net`、`vscode-sync.trafficmanager.net`、`vscode.blob.core.windows.net` |
| Developer | GitHub-Scoped | 183/183 | 161/325 | 4 | `github-cloud.s3.amazonaws.com`、`mavenregistryv2prod.blob.core.windows.net`、`npmregistryv2prod.blob.core.windows.net` |
| Developer | Developer-Scoped | 345/345 | 323/325 | 47 | `archive.ubuntu.com`、`assets.ubuntu.com`、`bugs.python.org` |
| Game-CN | China-Direct | 24/926 | 24/24 | 11 | `game.qq.com`、`lol.qq.com`、`mc.163.com` |
| China-Direct | SpeedTest | 1/19 | 1/926 | 1 | `speedtest.cn` |
| Network-DNS | Microsoft-Scoped | 1/215 | 1/77 | 1 | `time.windows.com` |
| Network-DNS | Google-IP | 0/397 | 6/77 | 0 | `8.8.4.4/32`、`8.8.8.8/32`、`2001:4860:4860::64/128` |
| APNs-IP | Apple-Scoped | 9/225 | 9/9 | 1 | `17.57.144.0/22`、`17.188.20.0/23`、`17.188.128.0/18` |
| Google-Scoped | Developer-Scoped | 1/345 | 1/576 | 1 | `maven.google.com` |
| Microsoft-Scoped | Developer-Scoped | 8/345 | 8/215 | 1 | `vscode-sync-insiders.trafficmanager.net`、`vscode-sync.trafficmanager.net`、`vscode.blob.core.windows.net` |
| GitHub-Scoped | Developer-Scoped | 183/345 | 183/183 | 4 | `avatars.githubusercontent.com`、`camo.githubusercontent.com`、`desktop.githubusercontent.com` |
