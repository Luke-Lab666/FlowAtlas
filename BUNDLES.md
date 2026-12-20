# 聚合规则目录

由 [聚合清单](tools/bundles.json) 从已补证主库自动编译，包含 **32 份 `RULE-SET`** 与 **28 份纯域名 `DOMAIN-SET`**。同一聚合包内自动去重、吸收被后缀覆盖的冗余主机并按类型稳定排序。

- 纯域名聚合包同时提供 `RULE-SET` 与更省内存的 Surge 原生 `DOMAIN-SET`（精确域写 `host`，后缀写 `.suffix`）。
- 生态全家桶（如 `Google`、`Apple`、`Microsoft`、`OpenAI`、`Claude`、`Steam`、`GitHub`）在编译时会将拆散在多个主库文件中的自有第一方根域自动升格为完整 `DOMAIN-SUFFIX`（严格排除多租户公共云域），避免遗漏子域；如需把 `YouTube`、`Gemini` 等拆出单独策略，在 Surge `[Rule]` 中排在 `Google` 之前即可。
- 包含官方服务 IP 的聚合包（如 `Apple`、`Telegram`、`Social-Global`、`Network-DNS`）仅提供 `RULE-SET`，并统一在 IP 行附加 `no-resolve`，避免误用 `DOMAIN-SET` 导致丢规则或触发多余 DNS 解析。

[生态全家桶](#生态全家桶) · [业务聚合](#业务聚合)

## 生态全家桶

按同一厂商或产品生态合并入口、认证、API 与资源主机。

| 聚合包 | 来源文件 | 规则数 | 类型 | RULE-SET | DOMAIN-SET |
| --- | ---: | ---: | --- | --- | --- |
| **OpenAI 全家桶**（合并 ChatGPT、认证登录、开放 API 与官网） | 4 | 7 | 纯域名 | [OpenAI](Bundles/RuleSet/OpenAI.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/OpenAI.list) | [OpenAI](Bundles/DomainSet/OpenAI.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/OpenAI.list) |
| **Claude 与 Anthropic 全家桶**（合并 Claude 客户端、Anthropic 官网与开发者控制台及 API） | 3 | 7 | 纯域名 | [Claude](Bundles/RuleSet/Claude.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/Claude.list) | [Claude](Bundles/DomainSet/Claude.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/Claude.list) |
| **Google Gemini 与 AI 生态**（合并 Gemini、AI Studio、Gemini Enterprise、DeepMind、NotebookLM、Google Labs 与 Antigravity） | 6 | 23 | 纯域名 | [Gemini](Bundles/RuleSet/Gemini.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/Gemini.list) | [Gemini](Bundles/DomainSet/Gemini.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/Gemini.list) |
| **Apple 全服务（含 APNs 官方 IP）**（合并全部 Apple 系统、iCloud、App Store、音乐、地图、推送（含 APNs 官方 IPv4/IPv6 网段）、更新与官网商城，并自动升格 apple.com / cdn-apple.com 根后缀） | 15 | 43 | 含 IP | [Apple](Bundles/RuleSet/Apple.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/Apple.list) | 含 IP，请用 RULE-SET |
| **Google 核心服务**（合并全球 186 个地区站与全部 Google 核心服务，并自动升格 google.com / googleapis.com / gstatic.com / ggpht.com / googleusercontent.com / goo.gl 等第一方根后缀（不含广告域；YouTube 与 Gemini 若需单独策略请排在前面）） | 24 | 315 | 纯域名 | [Google](Bundles/RuleSet/Google.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/Google.list) | [Google](Bundles/DomainSet/Google.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/Google.list) |
| **Microsoft 全服务**（合并 Microsoft 365、OneDrive、Outlook、Teams、Azure、Bing、Edge、Store、Windows 更新与 VS Code，并自动升格 microsoft.com / live.com / office.com / windows.com 等第一方根后缀（保持多租户 windows.net 精确边界）） | 20 | 96 | 纯域名 | [Microsoft](Bundles/RuleSet/Microsoft.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/Microsoft.list) | [Microsoft](Bundles/DomainSet/Microsoft.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/Microsoft.list) |
| **GitHub 完整开发与 Actions**（合并 GitHub 主站、资源托管、Actions 调度与 140 个存储节点、构建证明） | 4 | 163 | 纯域名 | [GitHub](Bundles/RuleSet/GitHub.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/GitHub.list) | [GitHub](Bundles/DomainSet/GitHub.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/GitHub.list) |
| **Steam 全服务**（合并商店、社区、共享接口、下载节点与 Steamworks（不含蒸汽平台国服）） | 5 | 19 | 纯域名 | [Steam](Bundles/RuleSet/Steam.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/Steam.list) | [Steam](Bundles/DomainSet/Steam.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/Steam.list) |
| **Telegram（含官方 DC IP）**（包含官方域名后缀与 core.telegram.org 公布的 IPv4/IPv6 网段（no-resolve）） | 1 | 28 | 含 IP | [Telegram](Bundles/RuleSet/Telegram.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/Telegram.list) | 含 IP，请用 RULE-SET |
| **Disney+ 完整播放**（合并 Disney+ 主站、播放鉴权接口与共享资源域） | 3 | 16 | 纯域名 | [Disney](Bundles/RuleSet/Disney.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/Disney.list) | [Disney](Bundles/DomainSet/Disney.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/Disney.list) |
| **Hulu 完整服务**（合并 Hulu 主站、静态资源主机与 DisneyShared 共享域） | 2 | 11 | 纯域名 | [Hulu](Bundles/RuleSet/Hulu.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/Hulu.list) | [Hulu](Bundles/DomainSet/Hulu.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/Hulu.list) |
| **YouTube 全服务**（合并 YouTube 与 YouTube Kids） | 2 | 23 | 纯域名 | [YouTube](Bundles/RuleSet/YouTube.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/YouTube.list) | [YouTube](Bundles/DomainSet/YouTube.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/YouTube.list) |
| **微信与微信支付**（合并微信主域与微信支付独立域名） | 2 | 11 | 纯域名 | [WeChat](Bundles/RuleSet/WeChat.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/WeChat.list) | [WeChat](Bundles/DomainSet/WeChat.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/WeChat.list) |
| **阿里系国内服务**（合并淘宝、天猫、1688、闲鱼、支付宝、阿里云、钉钉、语雀、魔搭、高德、饿了么、盒马、飞猪、菜鸟、优酷与公共 CDN） | 21 | 131 | 纯域名 | [Alibaba](Bundles/RuleSet/Alibaba.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/RuleSet/Alibaba.list) | [Alibaba](Bundles/DomainSet/Alibaba.list) · [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Bundles/DomainSet/Alibaba.list) |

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

## 聚合包交集

按共同主库文件统计。包含关系和部分重叠都可能使同一请求命中多个包，Surge 按顺序取首个匹配。

| A | B | 关系 | 共同文件数 | 共同来源 |
| --- | --- | --- | ---: | --- |
| OpenAI | AI-Global | B 包含 A | 4 | [AI/ChatGPT](Surge/AI/ChatGPT.list)、[AI/OpenAI-API](Surge/AI/OpenAI-API.list)、[AI/OpenAI-Auth](Surge/AI/OpenAI-Auth.list) 等 |
| OpenAI | AI | B 包含 A | 4 | [AI/ChatGPT](Surge/AI/ChatGPT.list)、[AI/OpenAI-API](Surge/AI/OpenAI-API.list)、[AI/OpenAI-Auth](Surge/AI/OpenAI-Auth.list) 等 |
| Claude | AI-Global | B 包含 A | 3 | [AI/Anthropic-API](Surge/AI/Anthropic-API.list)、[AI/Anthropic](Surge/AI/Anthropic.list)、[AI/Claude](Surge/AI/Claude.list) |
| Claude | AI | B 包含 A | 3 | [AI/Anthropic-API](Surge/AI/Anthropic-API.list)、[AI/Anthropic](Surge/AI/Anthropic.list)、[AI/Claude](Surge/AI/Claude.list) |
| Gemini | AI-Global | B 包含 A | 6 | [AI/Antigravity](Surge/AI/Antigravity.list)、[AI/DeepMind](Surge/AI/DeepMind.list)、[AI/Gemini](Surge/AI/Gemini.list) 等 |
| Gemini | AI | B 包含 A | 6 | [AI/Antigravity](Surge/AI/Antigravity.list)、[AI/DeepMind](Surge/AI/DeepMind.list)、[AI/Gemini](Surge/AI/Gemini.list) 等 |
| Google | Developer | 部分重叠 | 1 | [Developer/GoogleMaven](Surge/Developer/GoogleMaven.list) |
| Microsoft | Developer | 部分重叠 | 1 | [Developer/VSCode](Surge/Developer/VSCode.list) |
| Microsoft | Network-DNS | 部分重叠 | 1 | [Network/WindowsTime](Surge/Network/WindowsTime.list) |
| GitHub | Developer | B 包含 A | 4 | [Developer/GitHub](Surge/Developer/GitHub.list)、[Developer/GitHubActionsCompute](Surge/Developer/GitHubActionsCompute.list)、[Developer/GitHubActionsStorage](Surge/Developer/GitHubActionsStorage.list) 等 |
| Steam | Game-Global | B 包含 A | 5 | [Game/SteamCommunity](Surge/Game/SteamCommunity.list)、[Game/SteamDownload](Surge/Game/SteamDownload.list)、[Game/SteamShared](Surge/Game/SteamShared.list) 等 |
| Telegram | Social-Global | B 包含 A | 1 | [Social/Telegram](Surge/Social/Telegram.list) |
| Disney | Hulu | 部分重叠 | 1 | [Media/DisneyShared](Surge/Media/DisneyShared.list) |
| Disney | Streaming-Global | B 包含 A | 3 | [Media/DisneyPlayback](Surge/Media/DisneyPlayback.list)、[Media/DisneyPlus](Surge/Media/DisneyPlus.list)、[Media/DisneyShared](Surge/Media/DisneyShared.list) |
| Hulu | Streaming-Global | B 包含 A | 2 | [Media/DisneyShared](Surge/Media/DisneyShared.list)、[Media/Hulu](Surge/Media/Hulu.list) |
| YouTube | Streaming-Global | B 包含 A | 2 | [Media/YouTube](Surge/Media/YouTube.list)、[Media/YouTubeKids](Surge/Media/YouTubeKids.list) |
| WeChat | China-Direct | B 包含 A | 2 | [Finance/WeChatPay](Surge/Finance/WeChatPay.list)、[Social/WeChat](Surge/Social/WeChat.list) |
| Alibaba | AI-CN | 部分重叠 | 4 | [AI/ModelScope](Surge/AI/ModelScope.list)、[AI/Qianwen](Surge/AI/Qianwen.list)、[AI/Qwen-API](Surge/AI/Qwen-API.list) 等 |
| Alibaba | AI | 部分重叠 | 4 | [AI/ModelScope](Surge/AI/ModelScope.list)、[AI/Qianwen](Surge/AI/Qianwen.list)、[AI/Qwen-API](Surge/AI/Qwen-API.list) 等 |
| Alibaba | Streaming-CN | 部分重叠 | 2 | [Media/Tudou](Surge/Media/Tudou.list)、[Media/Youku](Surge/Media/Youku.list) |
| Alibaba | China-Direct | B 包含 A | 21 | [AI/ModelScope](Surge/AI/ModelScope.list)、[AI/Qianwen](Surge/AI/Qianwen.list)、[AI/Qwen-API](Surge/AI/Qwen-API.list) 等 |
| AI-Global | AI | B 包含 A | 71 | [AI/Anthropic-API](Surge/AI/Anthropic-API.list)、[AI/Anthropic](Surge/AI/Anthropic.list)、[AI/Antigravity](Surge/AI/Antigravity.list) 等 |
| AI-CN | AI | B 包含 A | 19 | [AI/CozeCN](Surge/AI/CozeCN.list)、[AI/DeepSeek](Surge/AI/DeepSeek.list)、[AI/Doubao](Surge/AI/Doubao.list) 等 |
| AI-CN | China-Direct | B 包含 A | 19 | [AI/CozeCN](Surge/AI/CozeCN.list)、[AI/DeepSeek](Surge/AI/DeepSeek.list)、[AI/Doubao](Surge/AI/Doubao.list) 等 |
| AI | China-Direct | 部分重叠 | 19 | [AI/CozeCN](Surge/AI/CozeCN.list)、[AI/DeepSeek](Surge/AI/DeepSeek.list)、[AI/Doubao](Surge/AI/Doubao.list) 等 |
| Streaming-CN | China-Direct | B 包含 A | 20 | [Media/AcFun](Surge/Media/AcFun.list)、[Media/Bilibili](Surge/Media/Bilibili.list)、[Media/CCTV](Surge/Media/CCTV.list) 等 |
| Game-CN | China-Direct | B 包含 A | 11 | [Game/HonorOfKings](Surge/Game/HonorOfKings.list)、[Game/LoLCN](Surge/Game/LoLCN.list)、[Game/MiHoYo](Surge/Game/MiHoYo.list) 等 |
| China-Direct | SpeedTest | 部分重叠 | 1 | [SpeedTest/SpeedtestCN](Surge/SpeedTest/SpeedtestCN.list) |
