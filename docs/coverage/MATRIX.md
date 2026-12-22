# 覆盖矩阵

对照上游：[blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge)（GPL-2.0，0b6897d 2026-10-27）、[ACL4SSR/ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/tree/master/Clash)（CC-BY-SA-4.0，5ff7653 2026-12-19）、[Loyalsoldier/surge-rules](https://github.com/Loyalsoldier/surge-rules/tree/release)（GPL-3.0，eeca96b 2026-12-21）。只比较覆盖范围，上游条目不写入本库；补缺须在 `sources/` 逐条写明依据。

**覆盖率**＝上游可比较条目（DOMAIN / DOMAIN-SUFFIX）中已被本库任一主库或共享源命中的比例。DOMAIN-KEYWORD、进程名、IP 等无法逐条比较，单列为「不可比」。

## 一、按上游汇总

| 上游 | 清单数 | 已映射到本库服务 | 可比条目 | 已覆盖 | 未覆盖 | 不可比 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| blackmatrix7 | 665 | 187 | 22035 | 2604 | 19431 | 60164 |
| ACL4SSR | 173 | 82 | 99544 | 2754 | 96790 | 13026 |
| Loyalsoldier | 7 | 0 | 139761 | 2473 | 137288 | 178 |

## 二、Loyalsoldier 分类级对照

| 清单 | 含义 | 可比条目 | 本库已覆盖 | 覆盖率 | 主要落在 |
| --- | --- | ---: | ---: | ---: | --- |
| apple.txt | Apple 家族 | 165 | 59 | 35.8% | @Apple-Shared（25）、Apple/AppleMaps（23）、Apple/Apple-System（6） |
| icloud.txt | iCloud | 53 | 6 | 11.3% | Apple/iCloud（4）、Apple/iCloud-CN（2） |
| google.txt | Google 家族 | 112 | 27 | 24.1% | @Google-Shared（21）、Google/Flights（2）、Cloud/Firebase（2） |
| telegramcidr.txt | Telegram IP | 0 | 0 | — |  |
| proxy.txt | 代理（海外） | 26786 | 1369 | 5.1% | Google/Search（187）、Media/Disney（45）、Shopping/eBay（24） |
| direct.txt | 直连（国内） | 108153 | 536 | 0.5% | @ByteDance-CN-Shared（21）、Media/IQIYI（13）、China/Kuaishou（11） |
| gfw.txt | GFW 列表 | 4492 | 476 | 10.6% | Google/Search（184）、Social/Pinterest（18）、@Google-Shared（12） |

`direct.txt`、`proxy.txt`、`gfw.txt` 是数万条的整体名单，本库按服务收录，不追求整包覆盖，只作参考。

## 三、按本库服务

共 196 份主库与上游服务清单对上；下表列出覆盖率和未覆盖条数（明细见 [DIFF.md](DIFF.md)）。

| 本库主库 | 场景 | 上游清单 | 可比条目 | 同服务覆盖 | 归在本库其他文件 | 未覆盖 | 覆盖率 |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| AI/AIStudio | AI 工具 | blackmatrix7:BardAI | 10 | 5 | 0 | 5 | 50.0% |
| AI/Anthropic | AI 工具 | blackmatrix7:Anthropic | 3 | 0 | 1 | 2 | 33.3% |
| AI/Civitai | AI 工具 | blackmatrix7:Civitai | 1 | 1 | 0 | 0 | 100.0% |
| AI/DeepMind | AI 工具 | blackmatrix7:BardAI | 10 | 5 | 0 | 5 | 50.0% |
| AI/Gemini | AI 工具 | blackmatrix7:Gemini | 10 | 0 | 4 | 6 | 40.0% |
| AI/Gemini | AI 工具 | ACL4SSR:Gemini | 10 | 0 | 4 | 6 | 40.0% |
| AI/Spark | 国内直连 | blackmatrix7:Spark | 5 | 0 | 0 | 5 | 0.0% |
| AI/Spark | 国内直连 | ACL4SSR:Spark | 5 | 0 | 0 | 5 | 0.0% |
| Airlines/AirChina | 国内直连 | blackmatrix7:AirChina | 2 | 1 | 0 | 1 | 50.0% |
| Apple/AppStore | 国外常用 | blackmatrix7:AppStore | 2 | 2 | 0 | 0 | 100.0% |
| Apple/Apple-System | 国外常用 | blackmatrix7:iCloudPrivateRelay | 6 | 6 | 0 | 0 | 100.0% |
| Apple/AppleAccount | 国外常用 | blackmatrix7:AppleID | 4 | 4 | 0 | 0 | 100.0% |
| Apple/AppleMusic | 流媒体 | blackmatrix7:AppleMusic | 9 | 5 | 0 | 4 | 55.6% |
| Apple/AppleNews | 国外常用 | blackmatrix7:AppleNews | 2 | 0 | 1 | 1 | 50.0% |
| Apple/AppleNews | 国外常用 | ACL4SSR:AppleNews | 1 | 0 | 1 | 0 | 100.0% |
| Apple/AppleTV | 流媒体 | blackmatrix7:AppleTV | 7 | 5 | 0 | 2 | 71.4% |
| Apple/AppleTV | 流媒体 | ACL4SSR:AppleTV | 3 | 2 | 0 | 1 | 66.7% |
| Apple/Beats | 国外常用 | blackmatrix7:Beats | 714 | 1 | 0 | 713 | 0.1% |
| Apple/Developer | 开发工具 | blackmatrix7:Developer | 70 | 1 | 14 | 55 | 21.4% |
| Apple/Developer | 开发工具 | ACL4SSR:Developer | 25 | 0 | 12 | 13 | 48.0% |
| Apple/FindMy | 国外常用 | blackmatrix7:FindMy | 3 | 0 | 3 | 0 | 100.0% |
| Apple/TestFlight | 国外常用 | blackmatrix7:TestFlight | 2 | 1 | 1 | 0 | 100.0% |
| Apple/iCloud | 国外常用 | blackmatrix7:iCloudPrivateRelay | 6 | 6 | 0 | 0 | 100.0% |
| China/Baidu | 国内直连 | blackmatrix7:Baidu | 251 | 9 | 8 | 234 | 6.8% |
| China/Baidu | 国内直连 | ACL4SSR:Baidu | 12 | 4 | 3 | 5 | 58.3% |
| China/BaiduTieba | 国内直连 | blackmatrix7:BaiDuTieBa | 32 | 12 | 3 | 17 | 46.9% |
| China/ByteDance | 国内直连 | blackmatrix7:ByteDance | 370 | 1 | 44 | 325 | 12.2% |
| China/ByteDance | 国内直连 | ACL4SSR:ByteDance | 44 | 1 | 29 | 14 | 68.2% |
| China/Cainiao | 国内直连 | blackmatrix7:CaiNiao | 9 | 4 | 0 | 5 | 44.4% |
| China/ChinaMobile | 国内直连 | blackmatrix7:ChinaMobile | 37 | 3 | 5 | 29 | 21.6% |
| China/ChinaRail | 国内直连 | blackmatrix7:12306 | 15 | 1 | 2 | 12 | 20.0% |
| China/ChinaTelecom | 国内直连 | blackmatrix7:ChinaTelecom | 83 | 5 | 0 | 78 | 6.0% |
| China/ChinaUnicom | 国内直连 | blackmatrix7:ChinaUnicom | 33 | 7 | 0 | 26 | 21.2% |
| China/DiDi | 国内直连 | ACL4SSR:DiDi | 3 | 3 | 0 | 0 | 100.0% |
| China/Douban | 国内直连 | blackmatrix7:DouBan | 3 | 3 | 0 | 0 | 100.0% |
| China/Eleme | 国内直连 | blackmatrix7:Eleme | 13 | 3 | 0 | 10 | 23.1% |
| China/Huawei | 国内直连 | blackmatrix7:Huawei | 160 | 7 | 16 | 137 | 14.4% |
| China/Huawei | 国内直连 | ACL4SSR:HuaWei | 10 | 1 | 6 | 3 | 70.0% |
| China/Kuaishou | 国内直连 | blackmatrix7:KuaiShou | 678 | 8 | 2 | 668 | 1.5% |
| China/Kuaishou | 国内直连 | ACL4SSR:Kuaishou | 2 | 1 | 0 | 1 | 50.0% |
| China/Meituan | 国内直连 | blackmatrix7:MeiTuan | 7 | 5 | 2 | 0 | 100.0% |
| China/OPPO | 国内直连 | blackmatrix7:OPPO | 56 | 6 | 8 | 42 | 25.0% |
| China/OPPO-System | 国内直连 | ACL4SSR:Heytap | 12 | 9 | 2 | 1 | 91.7% |
| China/OnePlus | 国内直连 | blackmatrix7:OnePlus | 7 | 4 | 0 | 3 | 57.1% |
| China/SFExpress | 国内直连 | blackmatrix7:SFExpress | 20 | 1 | 3 | 16 | 20.0% |
| China/Tencent | 国内直连 | blackmatrix7:Tencent | 0 | 0 | 0 | 0 | —（上游只有关键词或 IP） |
| China/Tencent | 国内直连 | ACL4SSR:Tencent | 20 | 2 | 9 | 9 | 55.0% |
| China/Vivo | 国内直连 | blackmatrix7:Vivo | 14 | 4 | 1 | 9 | 35.7% |
| China/Xiaomi | 国内直连 | blackmatrix7:MIUIPrivacy | 29 | 21 | 1 | 7 | 75.9% |
| China/Xiaomi | 国内直连 | blackmatrix7:XiaoMi | 148 | 14 | 4 | 130 | 12.2% |
| China/Xiaomi | 国内直连 | ACL4SSR:MI | 7 | 6 | 1 | 0 | 100.0% |
| China/Xiaomi | 国内直连 | ACL4SSR:MIUIPrivacy | 37 | 24 | 1 | 12 | 67.6% |
| China/Xunlei | 国内直连 | blackmatrix7:PikPak | 6 | 6 | 0 | 0 | 100.0% |
| China/Xunlei | 国内直连 | blackmatrix7:Xunlei | 31 | 6 | 0 | 25 | 19.4% |
| China/Xunlei | 国内直连 | ACL4SSR:Xunlei | 8 | 4 | 0 | 4 | 50.0% |
| Cloud/DigitalOcean | 开发工具 | blackmatrix7:DigitalOcean | 4 | 2 | 0 | 2 | 50.0% |
| Cloud/Heroku | 开发工具 | blackmatrix7:Heroku | 12 | 2 | 0 | 10 | 16.7% |
| Cloud/Oracle | 开发工具 | blackmatrix7:Oracle | 23 | 3 | 3 | 17 | 26.1% |
| Cloud/Upyun | 国内直连 | blackmatrix7:UPYun | 16 | 1 | 0 | 15 | 6.2% |
| Cloud/Vercel | 开发工具 | blackmatrix7:Vercel | 27 | 6 | 1 | 20 | 25.9% |
| Developer/AMP | 开发工具 | blackmatrix7:AMP | 5 | 3 | 0 | 2 | 60.0% |
| Developer/Docker | 开发工具 | blackmatrix7:Docker | 7 | 2 | 1 | 4 | 42.9% |
| Developer/Docker | 开发工具 | ACL4SSR:Docker | 7 | 2 | 1 | 4 | 42.9% |
| Developer/GitHub | 开发工具 | blackmatrix7:GitHub | 30 | 14 | 4 | 12 | 60.0% |
| Developer/GitHub | 开发工具 | ACL4SSR:Github | 5 | 2 | 0 | 3 | 40.0% |
| Developer/GitLab | 开发工具 | blackmatrix7:GitLab | 6 | 3 | 1 | 2 | 66.7% |
| Developer/Gitee | 国内直连 | blackmatrix7:Gitee | 2 | 1 | 0 | 1 | 50.0% |
| Developer/JetBrains | 开发工具 | blackmatrix7:Jetbrains | 14 | 3 | 1 | 10 | 28.6% |
| Developer/JetBrains | 开发工具 | ACL4SSR:JetBrains | 14 | 4 | 1 | 9 | 35.7% |
| Developer/LinuxKernel | 开发工具 | blackmatrix7:Linux | 1 | 0 | 0 | 1 | 0.0% |
| Developer/Mozilla | 开发工具 | blackmatrix7:Mozilla | 21 | 4 | 7 | 10 | 52.4% |
| Developer/NPM | 开发工具 | blackmatrix7:Npmjs | 3 | 3 | 0 | 0 | 100.0% |
| Developer/Python | 开发工具 | blackmatrix7:Python | 6 | 0 | 2 | 4 | 33.3% |
| Developer/Unity | 开发工具 | blackmatrix7:Unity | 9 | 2 | 0 | 7 | 22.2% |
| Finance/ABC | 国内直连 | blackmatrix7:ABC | 6 | 2 | 0 | 4 | 33.3% |
| Finance/ABC | 国内直连 | ACL4SSR:ABC | 2 | 0 | 1 | 1 | 50.0% |
| Finance/Alipay | 国内直连 | blackmatrix7:AliPay | 20 | 7 | 2 | 11 | 45.0% |
| Finance/CCB | 国内直连 | blackmatrix7:CCB | 18 | 3 | 0 | 15 | 16.7% |
| Finance/ICBC | 国内直连 | blackmatrix7:ICBC | 57 | 4 | 2 | 51 | 10.5% |
| Finance/PSBC | 国内直连 | blackmatrix7:PSBC | 3 | 1 | 0 | 2 | 33.3% |
| Finance/PayPal | 国外常用 | blackmatrix7:PayPal | 246 | 4 | 4 | 238 | 3.3% |
| Finance/Stripe | 国外常用 | blackmatrix7:Stripe | 0 | 0 | 0 | 0 | —（上游只有关键词或 IP） |
| Finance/Stripe | 国外常用 | ACL4SSR:Stripe | 9 | 7 | 1 | 1 | 88.9% |
| Finance/UnionPay | 国内直连 | blackmatrix7:UnionPay | 16 | 4 | 1 | 11 | 31.2% |
| Food/Hema | 国内直连 | blackmatrix7:HeMa | 12 | 1 | 0 | 11 | 8.3% |
| Food/McDonalds | 国外常用 | blackmatrix7:McDonalds | 25 | 4 | 1 | 20 | 20.0% |
| Food/Starbucks | 国外常用 | blackmatrix7:Starbucks | 32 | 5 | 1 | 26 | 18.8% |
| Game/2K | 游戏 | blackmatrix7:2KGames | 4 | 2 | 0 | 2 | 50.0% |
| Game/Blizzard | 游戏 | blackmatrix7:Blizzard | 39 | 3 | 9 | 27 | 30.8% |
| Game/Blizzard | 游戏 | blackmatrix7:Classic | 4 | 4 | 0 | 0 | 100.0% |
| Game/Blizzard | 游戏 | ACL4SSR:Blizzard | 3 | 2 | 0 | 1 | 66.7% |
| Game/Duowan | 国内直连 | blackmatrix7:DuoWan | 27 | 1 | 2 | 24 | 11.1% |
| Game/EA | 游戏 | blackmatrix7:EA | 165 | 9 | 6 | 150 | 9.1% |
| Game/EA | 游戏 | blackmatrix7:Origin | 7 | 4 | 0 | 3 | 57.1% |
| Game/EA | 游戏 | ACL4SSR:Origin | 7 | 4 | 0 | 3 | 57.1% |
| Game/EpicGames | 游戏 | ACL4SSR:Epic | 6 | 3 | 1 | 2 | 66.7% |
| Game/GOG | 游戏 | blackmatrix7:Gog | 4 | 0 | 0 | 4 | 0.0% |
| Game/Hearthstone | 游戏 | blackmatrix7:Hearthstone | 0 | 0 | 0 | 0 | —（上游只有关键词或 IP） |
| Game/HeroesOfTheStorm | 游戏 | blackmatrix7:HeroesoftheStorm | 0 | 0 | 0 | 0 | —（上游只有关键词或 IP） |
| Game/HoYoverse | 游戏 | blackmatrix7:HoYoverse | 11 | 2 | 6 | 3 | 72.7% |
| Game/Nintendo | 游戏 | blackmatrix7:Nintendo | 125 | 24 | 1 | 100 | 20.0% |
| Game/Nintendo | 游戏 | ACL4SSR:Nintendo | 15 | 14 | 0 | 1 | 93.3% |
| Game/Overwatch | 游戏 | blackmatrix7:Overwatch | 0 | 0 | 0 | 0 | —（上游只有关键词或 IP） |
| Game/PlayStation | 游戏 | blackmatrix7:PlayStation | 4 | 3 | 0 | 1 | 75.0% |
| Game/PlayStation | 游戏 | ACL4SSR:Sony | 5 | 3 | 0 | 2 | 60.0% |
| Game/RiotGames | 游戏 | blackmatrix7:WildRift | 3 | 3 | 0 | 0 | 100.0% |
| Game/RiotGames | 游戏 | ACL4SSR:TencentLolm | 3 | 3 | 0 | 0 | 100.0% |
| Game/Rockstar | 游戏 | blackmatrix7:Rockstar | 5 | 3 | 0 | 2 | 60.0% |
| Game/Steam | 游戏 | blackmatrix7:Steam | 54 | 4 | 9 | 41 | 24.1% |
| Game/Steam | 游戏 | ACL4SSR:Steam | 17 | 2 | 3 | 12 | 29.4% |
| Game/Steam | 游戏 | ACL4SSR:SteamRegionCheck | 17 | 17 | 0 | 0 | 100.0% |
| Game/TakeTwo | 游戏 | blackmatrix7:2KGames | 4 | 2 | 0 | 2 | 50.0% |
| Game/Ubisoft | 游戏 | blackmatrix7:UBI | 5 | 3 | 0 | 2 | 60.0% |
| Game/Ubisoft | 游戏 | blackmatrix7:Ubisoft | 1 | 1 | 0 | 0 | 100.0% |
| Game/WorldOfWarcraft | 游戏 | blackmatrix7:WorldofWarcraft | 0 | 0 | 0 | 0 | —（上游只有关键词或 IP） |
| Game/Xbox | 游戏 | blackmatrix7:Xbox | 42 | 11 | 9 | 22 | 47.6% |
| Game/Xbox | 游戏 | ACL4SSR:Xbox | 7 | 6 | 0 | 1 | 85.7% |
| Google/Android | 国外常用 | blackmatrix7:GoogleFCM | 15 | 14 | 1 | 0 | 100.0% |
| Google/Android | 国外常用 | ACL4SSR:GoogleFCM | 18 | 9 | 0 | 9 | 50.0% |
| Google/Gmail | 国外常用 | blackmatrix7:Mail | 12 | 8 | 0 | 4 | 66.7% |
| Google/Keep | 国外常用 | blackmatrix7:Keep | 5 | 0 | 0 | 5 | 0.0% |
| Google/Scholar | 国外常用 | blackmatrix7:Scholar | 230 | 1 | 1 | 228 | 0.9% |
| Google/Scholar | 国外常用 | ACL4SSR:Scholar | 83 | 0 | 0 | 83 | 0.0% |
| Knowledge/Duolingo | 国外常用 | blackmatrix7:Duolingo | 2 | 1 | 0 | 1 | 50.0% |
| Knowledge/SlideShare | 国外常用 | blackmatrix7:SlideShare | 3 | 2 | 0 | 1 | 66.7% |
| Knowledge/StackExchange | 国外常用 | blackmatrix7:Stackexchange | 20 | 3 | 7 | 10 | 50.0% |
| Knowledge/Wikimedia | 国外常用 | blackmatrix7:Wikimedia | 20 | 2 | 11 | 7 | 65.0% |
| Knowledge/Wikipedia | 国外常用 | blackmatrix7:Wikipedia | 12 | 1 | 10 | 1 | 91.7% |
| Knowledge/Wikipedia | 国外常用 | ACL4SSR:Wikipedia | 12 | 1 | 10 | 1 | 91.7% |
| Logistics/Kuaidi100 | 国内直连 | blackmatrix7:KuaiDi100 | 6 | 1 | 0 | 5 | 16.7% |
| Media/Abema | 流媒体 | blackmatrix7:Abema | 20 | 5 | 3 | 12 | 40.0% |
| Media/Abema | 流媒体 | ACL4SSR:AbemaTV | 4 | 3 | 0 | 1 | 75.0% |
| Media/AcFun | 国内直连 | blackmatrix7:AcFun | 4 | 2 | 0 | 2 | 50.0% |
| Media/BBCiPlayer | 流媒体 | ACL4SSR:BBCiPlayer | 12 | 5 | 0 | 7 | 41.7% |
| Media/Bilibili | 国内直连 | blackmatrix7:AsianMedia | 23 | 17 | 3 | 3 | 87.0% |
| Media/Bilibili | 国内直连 | blackmatrix7:BiliBili | 115 | 14 | 6 | 95 | 17.4% |
| Media/Bilibili | 国内直连 | ACL4SSR:ChinaMedia | 31 | 17 | 6 | 8 | 74.2% |
| Media/Bilibili | 国内直连 | ACL4SSR:Bilibili | 21 | 10 | 3 | 8 | 61.9% |
| Media/Bilibili | 国内直连 | ACL4SSR:BilibiliHMT | 8 | 4 | 0 | 4 | 50.0% |
| Media/BilibiliIntl | 流媒体 | blackmatrix7:BiliBiliIntl | 1 | 1 | 0 | 0 | 100.0% |
| Media/BilibiliIntl | 流媒体 | ACL4SSR:BilibiliHMT | 8 | 4 | 0 | 4 | 50.0% |
| Media/CBS | 流媒体 | blackmatrix7:CBS | 34 | 7 | 8 | 19 | 44.1% |
| Media/CCTV | 国内直连 | blackmatrix7:CCTV | 35 | 5 | 0 | 30 | 14.3% |
| Media/CCTV | 国内直连 | ACL4SSR:CCTV | 3 | 2 | 0 | 1 | 66.7% |
| Media/DAZN | 流媒体 | blackmatrix7:DAZN | 17 | 5 | 1 | 11 | 35.3% |
| Media/DAZN | 流媒体 | ACL4SSR:DAZN | 10 | 5 | 1 | 4 | 60.0% |
| Media/Dailymotion | 流媒体 | blackmatrix7:Dailymotion | 5 | 4 | 0 | 1 | 80.0% |
| Media/Deezer | 流媒体 | blackmatrix7:Deezer | 2 | 2 | 0 | 0 | 100.0% |
| Media/Deezer | 流媒体 | ACL4SSR:Deezer | 2 | 2 | 0 | 0 | 100.0% |
| Media/DiscoveryPlus | 流媒体 | blackmatrix7:DiscoveryPlus | 14 | 6 | 0 | 8 | 42.9% |
| Media/DiscoveryPlus | 流媒体 | ACL4SSR:DiscoveryPlus | 3 | 2 | 0 | 1 | 66.7% |
| Media/Disney | 流媒体 | blackmatrix7:Disney | 172 | 45 | 17 | 110 | 36.0% |
| Media/DisneyPlus | 流媒体 | ACL4SSR:DisneyPlus | 20 | 5 | 3 | 12 | 40.0% |
| Media/Douyin | 国内直连 | blackmatrix7:DouYin | 13 | 9 | 3 | 1 | 92.3% |
| Media/Douyu | 国内直连 | blackmatrix7:Douyu | 13 | 7 | 0 | 6 | 53.8% |
| Media/Douyu | 国内直连 | ACL4SSR:Douyu | 7 | 6 | 0 | 1 | 85.7% |
| Media/ESPN | 流媒体 | blackmatrix7:Espn | 11 | 3 | 1 | 7 | 36.4% |
| Media/Emby | 流媒体 | blackmatrix7:Emby | 48 | 0 | 0 | 48 | 0.0% |
| Media/HBO | 流媒体 | blackmatrix7:HBO | 47 | 11 | 0 | 36 | 23.4% |
| Media/HBO | 流媒体 | blackmatrix7:HBOUSA | 10 | 8 | 0 | 2 | 80.0% |
| Media/HBO | 流媒体 | ACL4SSR:HBO | 5 | 5 | 0 | 0 | 100.0% |
| Media/Hulu | 流媒体 | blackmatrix7:Hulu | 58 | 8 | 6 | 44 | 24.1% |
| Media/Hulu | 流媒体 | ACL4SSR:Hulu | 7 | 2 | 0 | 5 | 28.6% |
| Media/HuluJP | 流媒体 | blackmatrix7:HuluJP | 5 | 4 | 0 | 1 | 80.0% |
| Media/HuluJP | 流媒体 | ACL4SSR:HuluJapan | 6 | 5 | 0 | 1 | 83.3% |
| Media/Huya | 国内直连 | blackmatrix7:HuYa | 4 | 1 | 0 | 3 | 25.0% |
| Media/IMDb | 流媒体 | blackmatrix7:IMDB | 4 | 1 | 0 | 3 | 25.0% |
| Media/IQIYI | 国内直连 | blackmatrix7:AsianMedia | 23 | 17 | 3 | 3 | 87.0% |
| Media/IQIYI | 国内直连 | ACL4SSR:ChinaMedia | 31 | 17 | 6 | 8 | 74.2% |
| Media/IQIYI | 国内直连 | ACL4SSR:Iqiyi | 16 | 15 | 1 | 0 | 100.0% |
| Media/ITVX | 流媒体 | blackmatrix7:ITV | 3 | 2 | 0 | 1 | 66.7% |
| Media/ITVX | 流媒体 | ACL4SSR:ITV | 3 | 2 | 0 | 1 | 66.7% |
| Media/LineTV | 流媒体 | blackmatrix7:LineTV | 8 | 2 | 2 | 4 | 50.0% |
| Media/LineTV | 流媒体 | ACL4SSR:LineTV | 4 | 1 | 1 | 2 | 50.0% |
| Media/MangoTV | 国内直连 | blackmatrix7:HunanTV | 7 | 5 | 0 | 2 | 71.4% |
| Media/MangoTV | 国内直连 | ACL4SSR:MGTVTV | 3 | 3 | 0 | 0 | 100.0% |
| Media/MyTVSuper | 流媒体 | blackmatrix7:myTVSUPER | 4 | 1 | 1 | 2 | 50.0% |
| Media/MyTVSuper | 流媒体 | ACL4SSR:MyTVSuper | 4 | 1 | 1 | 2 | 50.0% |
| Media/NBC | 流媒体 | blackmatrix7:NBC | 22 | 2 | 2 | 18 | 18.2% |
| Media/NetEaseMusic | 国内直连 | blackmatrix7:NetEaseMusic | 10 | 3 | 1 | 6 | 40.0% |
| Media/NetEaseMusic | 国内直连 | ACL4SSR:NetEaseMusic | 6 | 2 | 0 | 4 | 33.3% |
| Media/Netflix | 流媒体 | blackmatrix7:Netflix | 33 | 11 | 1 | 21 | 36.4% |
| Media/Netflix | 流媒体 | ACL4SSR:Netflix | 19 | 6 | 1 | 12 | 36.8% |
| Media/Niconico | 流媒体 | blackmatrix7:Niconico | 9 | 6 | 0 | 3 | 66.7% |
| Media/Niconico | 流媒体 | ACL4SSR:Niconico | 3 | 3 | 0 | 0 | 100.0% |
| Media/ParamountPlus | 流媒体 | blackmatrix7:ParamountPlus | 9 | 5 | 0 | 4 | 55.6% |
| Media/Peacock | 流媒体 | blackmatrix7:Peacock | 1 | 1 | 0 | 0 | 100.0% |
| Media/PrimeVideo | 流媒体 | blackmatrix7:PrimeVideo | 15 | 8 | 1 | 6 | 60.0% |
| Media/SlingTV | 流媒体 | blackmatrix7:Sling | 5 | 3 | 0 | 2 | 60.0% |
| Media/SoundCloud | 流媒体 | blackmatrix7:SoundCloud | 3 | 2 | 1 | 0 | 100.0% |
| Media/SoundCloud | 流媒体 | ACL4SSR:SoundCloud | 4 | 2 | 1 | 1 | 75.0% |
| Media/Spotify | 流媒体 | blackmatrix7:Spotify | 26 | 14 | 0 | 12 | 53.8% |
| Media/Spotify | 流媒体 | ACL4SSR:Spotify | 6 | 6 | 0 | 0 | 100.0% |
| Media/TVB | 流媒体 | blackmatrix7:TVB | 21 | 3 | 2 | 16 | 23.8% |
| Media/TVer | 流媒体 | blackmatrix7:TVer | 6 | 3 | 0 | 3 | 50.0% |
| Media/TencentVideo | 国内直连 | blackmatrix7:TencentVideo | 19 | 5 | 2 | 12 | 36.8% |
| Media/TencentVideo | 国内直连 | ACL4SSR:TencentVideo | 2 | 1 | 0 | 1 | 50.0% |
| Media/Tidal | 流媒体 | blackmatrix7:TIDAL | 4 | 2 | 0 | 2 | 50.0% |
| Media/Tidal | 流媒体 | ACL4SSR:TIDAL | 3 | 2 | 0 | 1 | 66.7% |
| Media/TikTok | 流媒体 | blackmatrix7:TikTok | 32 | 16 | 2 | 14 | 56.2% |
| Media/TikTok | 流媒体 | ACL4SSR:TikTok | 9 | 9 | 0 | 0 | 100.0% |
| Media/Twitch | 流媒体 | blackmatrix7:Twitch | 8 | 6 | 0 | 2 | 75.0% |
| Media/Twitch | 流媒体 | ACL4SSR:Twitch | 6 | 4 | 0 | 2 | 66.7% |
| Media/Viki | 流媒体 | blackmatrix7:Viki | 8 | 3 | 0 | 5 | 37.5% |
| Media/Vimeo | 流媒体 | blackmatrix7:Vimeo | 16 | 4 | 0 | 12 | 25.0% |
| Media/YouTube | 流媒体 | blackmatrix7:YouTube | 178 | 15 | 1 | 162 | 9.0% |
| Media/YouTube | 流媒体 | ACL4SSR:YouTube | 13 | 12 | 1 | 0 | 100.0% |
| Media/Youku | 国内直连 | blackmatrix7:Youku | 34 | 4 | 3 | 27 | 20.6% |
| Media/Youku | 国内直连 | ACL4SSR:Youku | 1 | 1 | 0 | 0 | 100.0% |
| Media/iQIYIIntl | 流媒体 | blackmatrix7:iQIYIIntl | 6 | 1 | 5 | 0 | 100.0% |
| Microsoft/Bing | 国外常用 | blackmatrix7:Bing | 9 | 1 | 1 | 7 | 22.2% |
| Microsoft/Bing | 国外常用 | ACL4SSR:Bing | 2 | 0 | 0 | 2 | 0.0% |
| Microsoft/Copilot | AI 工具 | blackmatrix7:Copilot | 46 | 2 | 12 | 32 | 30.4% |
| Microsoft/Edge | 国外常用 | blackmatrix7:MicrosoftEdge | 4 | 3 | 0 | 1 | 75.0% |
| Microsoft/OneDrive | 国外常用 | blackmatrix7:OneDrive | 13 | 4 | 4 | 5 | 61.5% |
| Microsoft/OneDrive | 国外常用 | ACL4SSR:OneDrive | 12 | 3 | 4 | 5 | 58.3% |
| Microsoft/Outlook | 国外常用 | blackmatrix7:Mail | 12 | 8 | 0 | 4 | 66.7% |
| Microsoft/Teams | 社交 | blackmatrix7:Teams | 4 | 3 | 0 | 1 | 75.0% |
| Microsoft/Windows-System | 国外常用 | blackmatrix7:MicrosoftEdge | 4 | 3 | 0 | 1 | 75.0% |
| Music/Joox | 流媒体 | blackmatrix7:JOOX | 3 | 2 | 0 | 1 | 66.7% |
| Music/Joox | 流媒体 | ACL4SSR:JOOX | 1 | 1 | 0 | 0 | 100.0% |
| Music/Migu | 国内直连 | blackmatrix7:Migu | 3 | 1 | 2 | 0 | 100.0% |
| Music/Pandora | 流媒体 | blackmatrix7:Pandora | 2 | 2 | 0 | 0 | 100.0% |
| Music/Pandora | 流媒体 | ACL4SSR:Pandora | 1 | 1 | 0 | 0 | 100.0% |
| Music/Qobuz | 流媒体 | blackmatrix7:Qobuz | 31 | 1 | 0 | 30 | 3.2% |
| Music/Qobuz | 流媒体 | ACL4SSR:Qobuz | 1 | 1 | 0 | 0 | 100.0% |
| Music/Ximalaya | 国内直连 | ACL4SSR:Ximalaya | 2 | 2 | 0 | 0 | 100.0% |
| Productivity/Atlassian | 国外常用 | blackmatrix7:Atlassian | 5 | 1 | 4 | 0 | 100.0% |
| Productivity/DingTalk | 国内直连 | blackmatrix7:DingTalk | 11 | 7 | 0 | 4 | 63.6% |
| Productivity/Dropbox | 国外常用 | blackmatrix7:Dropbox | 17 | 16 | 0 | 1 | 94.1% |
| Productivity/Figma | 国外常用 | blackmatrix7:Figma | 1 | 1 | 0 | 0 | 100.0% |
| Productivity/Kingsoft | 国内直连 | blackmatrix7:Kingsoft | 256 | 1 | 8 | 247 | 3.5% |
| Productivity/Kingsoft | 国内直连 | ACL4SSR:Kingsoft | 3 | 0 | 1 | 2 | 33.3% |
| Productivity/Notion | 国外常用 | blackmatrix7:Notion | 6 | 5 | 0 | 1 | 83.3% |
| Productivity/ProtonMail | 国外常用 | blackmatrix7:Protonmail | 5 | 3 | 1 | 1 | 80.0% |
| Productivity/Slack | 国外常用 | blackmatrix7:Slack | 11 | 11 | 0 | 0 | 100.0% |
| Productivity/Zoom | 国外常用 | ACL4SSR:Zoom | 2 | 2 | 0 | 0 | 100.0% |
| PublicService/GovCN | 国内直连 | blackmatrix7:GovCN | 16 | 0 | 0 | 16 | 0.0% |
| Shopping/BestBuy | 国外常用 | blackmatrix7:Bestbuy | 82 | 5 | 0 | 77 | 6.1% |
| Shopping/Dangdang | 国内直连 | blackmatrix7:DangDang | 2 | 2 | 0 | 0 | 100.0% |
| Shopping/JD | 国内直连 | ACL4SSR:JD | 8 | 4 | 3 | 1 | 87.5% |
| Shopping/Pinduoduo | 国内直连 | blackmatrix7:Pinduoduo | 3 | 3 | 0 | 0 | 100.0% |
| Shopping/SMZDM | 国内直连 | blackmatrix7:SMZDM | 9 | 3 | 0 | 6 | 33.3% |
| Shopping/Suning | 国内直连 | blackmatrix7:SuNing | 31 | 4 | 0 | 27 | 12.9% |
| Shopping/Vipshop | 国内直连 | blackmatrix7:VipShop | 4 | 4 | 0 | 0 | 100.0% |
| Shopping/Vipshop | 国内直连 | ACL4SSR:Vip | 4 | 4 | 0 | 0 | 100.0% |
| Shopping/Xianyu | 国内直连 | blackmatrix7:XianYu | 16 | 0 | 0 | 16 | 0.0% |
| Shopping/eBay | 国外常用 | blackmatrix7:eBay | 44 | 23 | 0 | 21 | 52.3% |
| Social/Ameba | 社交 | ACL4SSR:AbemaTV | 4 | 3 | 0 | 1 | 75.0% |
| Social/Daum | 社交 | blackmatrix7:KakaoTalk | 9 | 6 | 0 | 3 | 66.7% |
| Social/Discord | 社交 | blackmatrix7:Discord | 29 | 19 | 0 | 10 | 65.5% |
| Social/Discord | 社交 | ACL4SSR:Discord | 6 | 6 | 0 | 0 | 100.0% |
| Social/Facebook | 社交 | blackmatrix7:Facebook | 544 | 10 | 17 | 517 | 5.0% |
| Social/Facebook | 社交 | ACL4SSR:Facebook | 5 | 5 | 0 | 0 | 100.0% |
| Social/Instagram | 社交 | blackmatrix7:Instagram | 3 | 3 | 0 | 0 | 100.0% |
| Social/Instagram | 社交 | ACL4SSR:Instagram | 3 | 3 | 0 | 0 | 100.0% |
| Social/Kakao | 社交 | blackmatrix7:KakaoTalk | 9 | 6 | 0 | 3 | 66.7% |
| Social/Kakao | 社交 | ACL4SSR:KakaoTalk | 3 | 3 | 0 | 0 | 100.0% |
| Social/LINE | 社交 | blackmatrix7:Line | 8 | 5 | 0 | 3 | 62.5% |
| Social/LINE | 社交 | ACL4SSR:Line | 7 | 5 | 0 | 2 | 71.4% |
| Social/LinkedIn | 社交 | blackmatrix7:LinkedIn | 12 | 4 | 0 | 8 | 33.3% |
| Social/Pinterest | 社交 | blackmatrix7:Pinterest | 23 | 22 | 0 | 1 | 95.7% |
| Social/Reddit | 社交 | blackmatrix7:Reddit | 8 | 6 | 1 | 1 | 87.5% |
| Social/Reddit | 社交 | ACL4SSR:Reddit | 4 | 4 | 0 | 0 | 100.0% |
| Social/Snapchat | 社交 | blackmatrix7:Snap | 6 | 4 | 0 | 2 | 66.7% |
| Social/Telegram | 社交 | blackmatrix7:Telegram | 24 | 12 | 4 | 8 | 66.7% |
| Social/Telegram | 社交 | ACL4SSR:Telegram | 6 | 5 | 1 | 0 | 100.0% |
| Social/Threads | 社交 | blackmatrix7:Threads | 1 | 1 | 0 | 0 | 100.0% |
| Social/WeChat | 国内直连 | blackmatrix7:WeChat | 29 | 13 | 3 | 13 | 55.2% |
| Social/WeChat | 国内直连 | ACL4SSR:Wechat | 12 | 8 | 1 | 3 | 75.0% |
| Social/Weibo | 国内直连 | blackmatrix7:Weibo | 3 | 3 | 0 | 0 | 100.0% |
| Social/WhatsApp | 社交 | blackmatrix7:Whatsapp | 5 | 3 | 1 | 1 | 80.0% |
| Social/WhatsApp | 社交 | ACL4SSR:Whatsapp | 0 | 0 | 0 | 0 | —（上游只有关键词或 IP） |
| Social/X | 社交 | blackmatrix7:Twitter | 26 | 19 | 1 | 6 | 76.9% |
| Social/X | 社交 | ACL4SSR:Twitter | 11 | 9 | 0 | 2 | 81.8% |
| Social/Xiaohongshu | 国内直连 | blackmatrix7:XiaoHongShu | 4 | 3 | 0 | 1 | 75.0% |
| Social/Zhihu | 国内直连 | blackmatrix7:Zhihu | 2 | 2 | 0 | 0 | 100.0% |
| Social/Zhihu | 国内直连 | blackmatrix7:ZhihuAds | 3 | 3 | 0 | 0 | 100.0% |
| Travel/DiDi-Global | 国外常用 | ACL4SSR:DiDi | 3 | 3 | 0 | 0 | 100.0% |
| Travel/Tongcheng | 国内直连 | blackmatrix7:TongCheng | 8 | 6 | 0 | 2 | 75.0% |

## 四、上游有、本库没有对应服务的清单

共 569 份。表中「已覆盖」说明这些域名已在本库其他服务中。

| 上游清单 | 可比条目 | 已覆盖 | 覆盖率 |
| --- | ---: | ---: | ---: |
| ACL4SSR:360 | 8 | 0 | 0.0% |
| ACL4SSR:4399 | 4 | 0 | 0.0% |
| ACL4SSR:58 | 1 | 0 | 0.0% |
| ACL4SSR:AccelerateDirectSites | 251 | 52 | 20.7% |
| ACL4SSR:Adobe | 33 | 1 | 3.0% |
| ACL4SSR:AI | 51 | 24 | 47.1% |
| ACL4SSR:Alibaba | 41 | 26 | 63.4% |
| ACL4SSR:All4 | 2 | 2 | 100.0% |
| ACL4SSR:Amazon | 24 | 9 | 37.5% |
| ACL4SSR:AmazonIp | 0 | 0 | — |
| ACL4SSR:Apple | 19 | 15 | 78.9% |
| ACL4SSR:Bahamut | 5 | 0 | 0.0% |
| ACL4SSR:BanAD | 565 | 2 | 0.4% |
| ACL4SSR:BanEasyList | 44059 | 15 | 0.0% |
| ACL4SSR:BanEasyListChina | 5571 | 25 | 0.4% |
| ACL4SSR:BanEasyPrivacy | 40342 | 637 | 1.6% |
| ACL4SSR:BanProgramAD | 995 | 351 | 35.3% |
| ACL4SSR:BBC | 2 | 1 | 50.0% |
| ACL4SSR:Binance | 9 | 0 | 0.0% |
| ACL4SSR:ChinaAPP | 0 | 0 | — |
| ACL4SSR:ChinaCompanyIp | 0 | 0 | — |
| ACL4SSR:ChinaDNS | 3 | 1 | 33.3% |
| ACL4SSR:ChinaDomain | 614 | 236 | 38.4% |
| ACL4SSR:ChinaIp | 0 | 0 | — |
| ACL4SSR:ChinaIpV6 | 0 | 0 | — |
| ACL4SSR:ChinaNet | 1 | 1 | 100.0% |
| ACL4SSR:ChinaOneKeyLogin | 16 | 8 | 50.0% |
| ACL4SSR:Claude | 2 | 1 | 50.0% |
| ACL4SSR:ClaudeAI | 2 | 1 | 50.0% |
| ACL4SSR:CN | 0 | 0 | — |
| ACL4SSR:Crypto | 253 | 1 | 0.4% |
| ACL4SSR:Dmm | 14 | 0 | 0.0% |
| ACL4SSR:Download | 0 | 0 | — |
| ACL4SSR:Dubox | 2 | 0 | 0.0% |
| ACL4SSR:EHGallery | 6 | 0 | 0.0% |
| ACL4SSR:EncoreTVB | 5 | 0 | 0.0% |
| ACL4SSR:F1 | 39 | 0 | 0.0% |
| ACL4SSR:FoxNow | 3 | 0 | 0.0% |
| ACL4SSR:GameDownload | 20 | 14 | 70.0% |
| ACL4SSR:Google | 21 | 11 | 52.4% |
| ACL4SSR:GoogleCN | 48 | 10 | 20.8% |
| ACL4SSR:GoogleCNProxyIP | 0 | 0 | — |
| ACL4SSR:GoogleEarth | 16 | 0 | 0.0% |
| ACL4SSR:HBO_GO_HKG | 18 | 2 | 11.1% |
| ACL4SSR:HWTV | 2 | 0 | 0.0% |
| ACL4SSR:Iflytek | 3 | 0 | 0.0% |
| ACL4SSR:IqiyiHMT | 2 | 2 | 100.0% |
| ACL4SSR:Iwara | 1 | 0 | 0.0% |
| ACL4SSR:Japonx | 8 | 0 | 0.0% |
| ACL4SSR:KKBOX | 3 | 0 | 0.0% |
| ACL4SSR:KKTV | 4 | 0 | 0.0% |
| ACL4SSR:LeTV | 1 | 0 | 0.0% |
| ACL4SSR:LiTV | 2 | 0 | 0.0% |
| ACL4SSR:LocalAreaNetwork | 18 | 1 | 5.6% |
| ACL4SSR:Marketing | 56 | 0 | 0.0% |
| ACL4SSR:Meitu | 4 | 0 | 0.0% |
| ACL4SSR:Microsoft | 77 | 44 | 57.1% |
| ACL4SSR:MOO | 0 | 0 | — |
| ACL4SSR:My5 | 3 | 0 | 0.0% |
| ACL4SSR:NaSDDNS | 34 | 2 | 5.9% |
| ACL4SSR:NetEase | 9 | 2 | 22.2% |
| ACL4SSR:NetflixIP | 0 | 0 | — |
| ACL4SSR:NivodTV | 10 | 0 | 0.0% |
| ACL4SSR:Olevod | 8 | 0 | 0.0% |
| ACL4SSR:OpenAi | 16 | 6 | 37.5% |
| ACL4SSR:PBS | 1 | 0 | 0.0% |
| ACL4SSR:PDD | 2 | 2 | 100.0% |
| ACL4SSR:Pixiv | 3 | 0 | 0.0% |
| ACL4SSR:Porn | 22 | 0 | 0.0% |
| ACL4SSR:Pornhub | 4 | 0 | 0.0% |
| ACL4SSR:PPTVPPLive | 2 | 0 | 0.0% |
| ACL4SSR:PrivateTracker | 119 | 0 | 0.0% |
| ACL4SSR:ProxyGFWlist | 4415 | 473 | 10.7% |
| ACL4SSR:ProxyLite | 377 | 152 | 40.3% |
| ACL4SSR:ProxyMedia | 267 | 113 | 42.3% |
| ACL4SSR:PublicDirectCDN | 5 | 0 | 0.0% |
| ACL4SSR:RemoteDesktop | 0 | 0 | — |
| ACL4SSR:Samsung | 20 | 0 | 0.0% |
| ACL4SSR:Sina | 14 | 5 | 35.7% |
| ACL4SSR:SohuSogo | 10 | 2 | 20.0% |
| ACL4SSR:SteamCN | 17 | 4 | 23.5% |
| ACL4SSR:TaiWanGood | 2 | 0 | 0.0% |
| ACL4SSR:TapTap | 2 | 0 | 0.0% |
| ACL4SSR:TeamViewer | 1 | 0 | 0.0% |
| ACL4SSR:TeraBox | 2 | 0 | 0.0% |
| ACL4SSR:TopBlockedSites | 109 | 32 | 29.4% |
| ACL4SSR:UnBan | 31 | 5 | 16.1% |
| ACL4SSR:VikACG | 2 | 0 | 0.0% |
| ACL4SSR:ViuTV | 12 | 2 | 16.7% |
| ACL4SSR:YouTubeMusic | 1 | 1 | 100.0% |
| ACL4SSR:YYeTs | 15 | 0 | 0.0% |
| blackmatrix7:115 | 10 | 0 | 0.0% |
| blackmatrix7:1337x | 10 | 0 | 0.0% |
| blackmatrix7:17173 | 57 | 0 | 0.0% |
| blackmatrix7:178 | 22 | 0 | 0.0% |
| blackmatrix7:17zuoye | 33 | 0 | 0.0% |
| blackmatrix7:360 | 259 | 0 | 0.0% |
| blackmatrix7:36kr | 4 | 0 | 0.0% |
| blackmatrix7:3dm | 1 | 0 | 0.0% |
| blackmatrix7:3Type | 1 | 0 | 0.0% |
| blackmatrix7:4399 | 13 | 0 | 0.0% |
| blackmatrix7:4chan | 3 | 0 | 0.0% |
| blackmatrix7:4Paradigm | 1 | 0 | 0.0% |
| blackmatrix7:51Job | 19 | 0 | 0.0% |
| blackmatrix7:51nod | 1 | 0 | 0.0% |
| blackmatrix7:56 | 10 | 0 | 0.0% |
| blackmatrix7:58TongCheng | 61 | 0 | 0.0% |
| blackmatrix7:6JianFang | 19 | 0 | 0.0% |
| blackmatrix7:6park | 4 | 0 | 0.0% |
| blackmatrix7:8btc | 5 | 0 | 0.0% |
| blackmatrix7:9News | 14 | 0 | 0.0% |
| blackmatrix7:9to5 | 7 | 0 | 0.0% |
| blackmatrix7:AbemaTV | 22 | 6 | 27.3% |
| blackmatrix7:Accuweather | 1 | 0 | 0.0% |
| blackmatrix7:Acer | 5 | 0 | 0.0% |
| blackmatrix7:Acplay | 2 | 0 | 0.0% |
| blackmatrix7:Actalis | 2 | 0 | 0.0% |
| blackmatrix7:AdColony | 1 | 0 | 0.0% |
| blackmatrix7:Addthis | 3 | 0 | 0.0% |
| blackmatrix7:AddToAny | 1 | 0 | 0.0% |
| blackmatrix7:Adidas | 19 | 0 | 0.0% |
| blackmatrix7:Adobe | 136 | 0 | 0.0% |
| blackmatrix7:AdobeActivation | 88 | 0 | 0.0% |
| blackmatrix7:Advertising | 0 | 0 | — |
| blackmatrix7:AdvertisingLite | 0 | 0 | — |
| blackmatrix7:AdvertisingMiTV | 165 | 91 | 55.2% |
| blackmatrix7:AdvertisingTest | 0 | 0 | — |
| blackmatrix7:Aerogard | 3 | 0 | 0.0% |
| blackmatrix7:Afdian | 2 | 0 | 0.0% |
| blackmatrix7:AFP | 2 | 0 | 0.0% |
| blackmatrix7:Agora | 3 | 0 | 0.0% |
| blackmatrix7:AiQiCha | 1 | 0 | 0.0% |
| blackmatrix7:AirWick | 40 | 0 | 0.0% |
| blackmatrix7:aiXcoder | 2 | 0 | 0.0% |
| blackmatrix7:Akamai | 6 | 0 | 0.0% |
| blackmatrix7:Ali213 | 1 | 0 | 0.0% |
| blackmatrix7:Alibaba | 0 | 0 | — |
| blackmatrix7:ALJazeera | 7 | 0 | 0.0% |
| blackmatrix7:All4 | 2 | 2 | 100.0% |
| blackmatrix7:Amazon | 178 | 31 | 17.4% |
| blackmatrix7:AmazonCN | 47 | 0 | 0.0% |
| blackmatrix7:AmazonIP | 0 | 0 | — |
| blackmatrix7:AmazonPrimeVideo | 24 | 6 | 25.0% |
| blackmatrix7:AmazonTrust | 3 | 0 | 0.0% |
| blackmatrix7:AMD | 4 | 0 | 0.0% |
| blackmatrix7:Americasvoice | 1 | 0 | 0.0% |
| blackmatrix7:Anaconda | 4 | 0 | 0.0% |
| blackmatrix7:AnandTech | 1 | 0 | 0.0% |
| blackmatrix7:Android | 1 | 0 | 0.0% |
| blackmatrix7:Anime | 13 | 3 | 23.1% |
| blackmatrix7:Anjuke | 7 | 0 | 0.0% |
| blackmatrix7:Anonv | 2 | 0 | 0.0% |
| blackmatrix7:AnTianKeJi | 11 | 0 | 0.0% |
| blackmatrix7:Antutu | 1 | 0 | 0.0% |
| blackmatrix7:AOL | 4 | 0 | 0.0% |
| blackmatrix7:Apifox | 2 | 0 | 0.0% |
| blackmatrix7:APKCombo | 1 | 0 | 0.0% |
| blackmatrix7:Apkpure | 4 | 0 | 0.0% |
| blackmatrix7:Apple | 0 | 0 | — |
| blackmatrix7:AppleDaily | 32 | 0 | 0.0% |
| blackmatrix7:AppleDev | 40 | 5 | 12.5% |
| blackmatrix7:AppleFirmware | 174 | 11 | 6.3% |
| blackmatrix7:AppleHardware | 226 | 0 | 0.0% |
| blackmatrix7:AppleMail | 2 | 2 | 100.0% |
| blackmatrix7:AppleMedia | 52 | 1 | 1.9% |
| blackmatrix7:AppleProxy | 39 | 23 | 59.0% |
| blackmatrix7:AppLovin | 2 | 0 | 0.0% |
| blackmatrix7:Arphic | 4 | 0 | 0.0% |
| blackmatrix7:Asahi | 7 | 0 | 0.0% |
| blackmatrix7:Atomdata | 3 | 0 | 0.0% |
| blackmatrix7:ATTWatchTV | 6 | 0 | 0.0% |
| blackmatrix7:Bahamut | 7 | 1 | 14.3% |
| blackmatrix7:BaiFenDian | 10 | 0 | 0.0% |
| blackmatrix7:BaiShanYunKeJi | 59 | 0 | 0.0% |
| blackmatrix7:BaoFengYingYin | 8 | 0 | 0.0% |
| blackmatrix7:Battle | 8 | 3 | 37.5% |
| blackmatrix7:BBC | 25 | 7 | 28.0% |
| blackmatrix7:BeStore | 3 | 0 | 0.0% |
| blackmatrix7:BesTV | 7 | 0 | 0.0% |
| blackmatrix7:BianFeng | 100 | 0 | 0.0% |
| blackmatrix7:Binance | 12 | 0 | 0.0% |
| blackmatrix7:BlockHttpDNS | 22 | 10 | 45.5% |
| blackmatrix7:Bloomberg | 22 | 0 | 0.0% |
| blackmatrix7:Blued | 33 | 0 | 0.0% |
| blackmatrix7:BMW | 727 | 0 | 0.0% |
| blackmatrix7:BOC | 22 | 4 | 18.2% |
| blackmatrix7:BOCOM | 6 | 1 | 16.7% |
| blackmatrix7:Bootcss | 3 | 0 | 0.0% |
| blackmatrix7:BoXun | 2 | 0 | 0.0% |
| blackmatrix7:BrightCove | 14 | 0 | 0.0% |
| blackmatrix7:BritboxUK | 8 | 4 | 50.0% |
| blackmatrix7:Buypass | 5 | 0 | 0.0% |
| blackmatrix7:CableTV | 2 | 0 | 0.0% |
| blackmatrix7:CaiXinChuanMei | 24 | 0 | 0.0% |
| blackmatrix7:Cake | 7 | 0 | 0.0% |
| blackmatrix7:Camera360 | 8 | 0 | 0.0% |
| blackmatrix7:Canon | 70 | 0 | 0.0% |
| blackmatrix7:CAS | 43 | 0 | 0.0% |
| blackmatrix7:CEB | 15 | 0 | 0.0% |
| blackmatrix7:CETV | 3 | 0 | 0.0% |
| blackmatrix7:CGB | 4 | 0 | 0.0% |
| blackmatrix7:ChengTongWangPan | 4 | 0 | 0.0% |
| blackmatrix7:China | 0 | 0 | — |
| blackmatrix7:ChinaASN | 0 | 0 | — |
| blackmatrix7:ChinaDNS | 3 | 1 | 33.3% |
| blackmatrix7:ChinaIPs | 0 | 0 | — |
| blackmatrix7:ChinaIPsBGP | 0 | 0 | — |
| blackmatrix7:ChinaMax | 0 | 0 | — |
| blackmatrix7:ChinaMaxNoIP | 0 | 0 | — |
| blackmatrix7:ChinaMaxNoMedia | 0 | 0 | — |
| blackmatrix7:ChinaMedia | 317 | 79 | 24.9% |
| blackmatrix7:ChinaNews | 4 | 0 | 0.0% |
| blackmatrix7:ChinaNoMedia | 0 | 0 | — |
| blackmatrix7:ChinaTest | 0 | 0 | — |
| blackmatrix7:Chromecast | 0 | 0 | — |
| blackmatrix7:CHT | 7 | 0 | 0.0% |
| blackmatrix7:ChuangKeTie | 5 | 0 | 0.0% |
| blackmatrix7:ChunYou | 40 | 0 | 0.0% |
| blackmatrix7:CIBN | 71 | 1 | 1.4% |
| blackmatrix7:Cisco | 117 | 1 | 0.9% |
| blackmatrix7:CKJR | 13 | 0 | 0.0% |
| blackmatrix7:Claude | 3 | 1 | 33.3% |
| blackmatrix7:Cloudflare | 43 | 11 | 25.6% |
| blackmatrix7:Cloudflarecn | 14 | 0 | 0.0% |
| blackmatrix7:Clubhouse | 5 | 0 | 0.0% |
| blackmatrix7:ClubhouseIP | 4 | 0 | 0.0% |
| blackmatrix7:CMB | 38 | 4 | 10.5% |
| blackmatrix7:Cnet | 1 | 0 | 0.0% |
| blackmatrix7:CNKI | 17 | 0 | 0.0% |
| blackmatrix7:CNN | 6 | 0 | 0.0% |
| blackmatrix7:CNNIC | 33 | 0 | 0.0% |
| blackmatrix7:Collabora | 4 | 0 | 0.0% |
| blackmatrix7:Comodo | 5 | 0 | 0.0% |
| blackmatrix7:Contentful | 2 | 0 | 0.0% |
| blackmatrix7:Coolapk | 3 | 0 | 0.0% |
| blackmatrix7:Crypto | 197 | 2 | 1.0% |
| blackmatrix7:Cryptocurrency | 43 | 0 | 0.0% |
| blackmatrix7:CSDN | 22 | 0 | 0.0% |
| blackmatrix7:CWSeed | 5 | 0 | 0.0% |
| blackmatrix7:CyberTrust | 2 | 0 | 0.0% |
| blackmatrix7:Dailymail | 17 | 0 | 0.0% |
| blackmatrix7:DaMai | 11 | 0 | 0.0% |
| blackmatrix7:Dandanplay | 3 | 0 | 0.0% |
| blackmatrix7:DanDanZan | 7 | 0 | 0.0% |
| blackmatrix7:Dedao | 8 | 0 | 0.0% |
| blackmatrix7:Deepin | 7 | 0 | 0.0% |
| blackmatrix7:Dell | 118 | 0 | 0.0% |
| blackmatrix7:DiabloIII | 0 | 0 | — |
| blackmatrix7:DianCeWangKe | 8 | 0 | 0.0% |
| blackmatrix7:DiDi | 25 | 8 | 32.0% |
| blackmatrix7:DigiCert | 14 | 0 | 0.0% |
| blackmatrix7:DiLianWangLuo | 14 | 0 | 0.0% |
| blackmatrix7:DingXiangYuan | 16 | 0 | 0.0% |
| blackmatrix7:Direct | 195 | 27 | 13.8% |
| blackmatrix7:DiSiFanShi | 4 | 0 | 0.0% |
| blackmatrix7:Disqus | 3 | 0 | 0.0% |
| blackmatrix7:DMM | 18 | 0 | 0.0% |
| blackmatrix7:DNS | 93 | 20 | 21.5% |
| blackmatrix7:Domob | 26 | 0 | 0.0% |
| blackmatrix7:Dood | 3 | 0 | 0.0% |
| blackmatrix7:Download | 1 | 0 | 0.0% |
| blackmatrix7:DtDNS | 17 | 0 | 0.0% |
| blackmatrix7:Dubox | 2 | 0 | 0.0% |
| blackmatrix7:Duckduckgo | 43 | 0 | 0.0% |
| blackmatrix7:DynDNS | 8 | 0 | 0.0% |
| blackmatrix7:Dynu | 3 | 0 | 0.0% |
| blackmatrix7:EastMoney | 33 | 0 | 0.0% |
| blackmatrix7:EHGallery | 6 | 0 | 0.0% |
| blackmatrix7:Electron | 1 | 0 | 0.0% |
| blackmatrix7:Embl | 7 | 0 | 0.0% |
| blackmatrix7:Emojipedia | 3 | 0 | 0.0% |
| blackmatrix7:EncoreTVB | 5 | 0 | 0.0% |
| blackmatrix7:Entrust | 7 | 0 | 0.0% |
| blackmatrix7:Epic | 15 | 6 | 40.0% |
| blackmatrix7:FanFou | 4 | 0 | 0.0% |
| blackmatrix7:FangZhengDianZi | 19 | 0 | 0.0% |
| blackmatrix7:Faronics | 18 | 0 | 0.0% |
| blackmatrix7:FeiZhu | 20 | 5 | 25.0% |
| blackmatrix7:FengHuangWang | 9 | 0 | 0.0% |
| blackmatrix7:FengXiaWangLuo | 8 | 0 | 0.0% |
| blackmatrix7:Fiio | 4 | 0 | 0.0% |
| blackmatrix7:FitnessPlus | 2 | 0 | 0.0% |
| blackmatrix7:FlipBoard | 2 | 0 | 0.0% |
| blackmatrix7:Flurry | 1 | 0 | 0.0% |
| blackmatrix7:Fox | 255 | 0 | 0.0% |
| blackmatrix7:FOXNOW | 3 | 0 | 0.0% |
| blackmatrix7:FOXPlus | 7 | 0 | 0.0% |
| blackmatrix7:FreeCodeCamp | 1 | 0 | 0.0% |
| blackmatrix7:friDay | 2 | 0 | 0.0% |
| blackmatrix7:FuboTV | 2 | 1 | 50.0% |
| blackmatrix7:Funshion | 10 | 0 | 0.0% |
| blackmatrix7:Game | 550 | 111 | 20.2% |
| blackmatrix7:GaoDe | 9 | 4 | 44.4% |
| blackmatrix7:Garena | 15 | 0 | 0.0% |
| blackmatrix7:Geely | 50 | 1 | 2.0% |
| blackmatrix7:Gettyimages | 25 | 0 | 0.0% |
| blackmatrix7:Gigabyte | 7 | 0 | 0.0% |
| blackmatrix7:GitBook | 3 | 0 | 0.0% |
| blackmatrix7:Global | 0 | 0 | — |
| blackmatrix7:GlobalMedia | 0 | 0 | — |
| blackmatrix7:GlobalScholar | 229 | 2 | 0.9% |
| blackmatrix7:GlobalSign | 13 | 0 | 0.0% |
| blackmatrix7:Google | 684 | 275 | 40.2% |
| blackmatrix7:GoogleDrive | 5 | 2 | 40.0% |
| blackmatrix7:GoogleEarth | 16 | 0 | 0.0% |
| blackmatrix7:GoogleSearch | 0 | 0 | — |
| blackmatrix7:GoogleVoice | 1 | 0 | 0.0% |
| blackmatrix7:Gucci | 6 | 0 | 0.0% |
| blackmatrix7:GuiGuDongLi | 11 | 0 | 0.0% |
| blackmatrix7:HaiNanHangKong | 5 | 2 | 40.0% |
| blackmatrix7:HamiVideo | 3 | 0 | 0.0% |
| blackmatrix7:HanYi | 9 | 0 | 0.0% |
| blackmatrix7:HashiCorp | 8 | 0 | 0.0% |
| blackmatrix7:Haveibeenpwned | 2 | 0 | 0.0% |
| blackmatrix7:HBOAsia | 18 | 3 | 16.7% |
| blackmatrix7:HBOHK | 24 | 5 | 20.8% |
| blackmatrix7:HibyMusic | 3 | 0 | 0.0% |
| blackmatrix7:Hijacking | 186 | 0 | 0.0% |
| blackmatrix7:Himalaya | 17 | 2 | 11.8% |
| blackmatrix7:HKBN | 6 | 0 | 0.0% |
| blackmatrix7:HKedcity | 3 | 0 | 0.0% |
| blackmatrix7:Hkgolden | 2 | 0 | 0.0% |
| blackmatrix7:HKOpenTV | 2 | 0 | 0.0% |
| blackmatrix7:HP | 4 | 0 | 0.0% |
| blackmatrix7:Hpplay | 5 | 0 | 0.0% |
| blackmatrix7:HuanJu | 20 | 3 | 15.0% |
| blackmatrix7:HuaShuTV | 6 | 0 | 0.0% |
| blackmatrix7:Huffpost | 18 | 0 | 0.0% |
| blackmatrix7:HuluUSA | 52 | 10 | 19.2% |
| blackmatrix7:Hupu | 12 | 0 | 0.0% |
| blackmatrix7:HWTV | 2 | 0 | 0.0% |
| blackmatrix7:IBM | 10 | 0 | 0.0% |
| blackmatrix7:iCloud | 60 | 12 | 20.0% |
| blackmatrix7:Identrust | 3 | 0 | 0.0% |
| blackmatrix7:ifanr | 34 | 0 | 0.0% |
| blackmatrix7:iFlytek | 151 | 1 | 0.7% |
| blackmatrix7:IKEA | 95 | 0 | 0.0% |
| blackmatrix7:Imgur | 2 | 0 | 0.0% |
| blackmatrix7:Intel | 261 | 0 | 0.0% |
| blackmatrix7:Intercom | 4 | 0 | 0.0% |
| blackmatrix7:IPTVMainland | 990 | 46 | 4.6% |
| blackmatrix7:IPTVOther | 0 | 0 | — |
| blackmatrix7:iQIYI | 34 | 16 | 47.1% |
| blackmatrix7:iTalkBB | 3 | 0 | 0.0% |
| blackmatrix7:Japonx | 8 | 0 | 0.0% |
| blackmatrix7:Jfrog | 3 | 0 | 0.0% |
| blackmatrix7:JianGuoYun | 5 | 0 | 0.0% |
| blackmatrix7:JianShu | 5 | 0 | 0.0% |
| blackmatrix7:JiGuangTuiSong | 18 | 0 | 0.0% |
| blackmatrix7:JingDong | 249 | 22 | 8.8% |
| blackmatrix7:JinJiangWenXue | 7 | 0 | 0.0% |
| blackmatrix7:Jquery | 3 | 0 | 0.0% |
| blackmatrix7:Jsdelivr | 3 | 0 | 0.0% |
| blackmatrix7:JueJin | 12 | 9 | 75.0% |
| blackmatrix7:Jwplayer | 5 | 0 | 0.0% |
| blackmatrix7:Kantv | 1 | 0 | 0.0% |
| blackmatrix7:KingSmith | 4 | 0 | 0.0% |
| blackmatrix7:KKBOX | 9 | 0 | 0.0% |
| blackmatrix7:KKTV | 4 | 0 | 0.0% |
| blackmatrix7:KouDaiShiShang | 22 | 0 | 0.0% |
| blackmatrix7:Ku6 | 11 | 0 | 0.0% |
| blackmatrix7:KuangShi | 23 | 0 | 0.0% |
| blackmatrix7:KugouKuwo | 19 | 5 | 26.3% |
| blackmatrix7:KuKeMusic | 3 | 0 | 0.0% |
| blackmatrix7:Lan | 124 | 4 | 3.2% |
| blackmatrix7:LanZouYun | 36 | 0 | 0.0% |
| blackmatrix7:LastFM | 31 | 0 | 0.0% |
| blackmatrix7:LastPass | 1 | 0 | 0.0% |
| blackmatrix7:LeJu | 20 | 0 | 0.0% |
| blackmatrix7:Lenovo | 32 | 0 | 0.0% |
| blackmatrix7:LeTV | 13 | 0 | 0.0% |
| blackmatrix7:LG | 4 | 0 | 0.0% |
| blackmatrix7:LianMeng | 13 | 0 | 0.0% |
| blackmatrix7:Limelight | 8 | 0 | 0.0% |
| blackmatrix7:Linguee | 2 | 1 | 50.0% |
| blackmatrix7:LiTV | 2 | 0 | 0.0% |
| blackmatrix7:LivePerson | 3 | 0 | 0.0% |
| blackmatrix7:Logitech | 9 | 0 | 0.0% |
| blackmatrix7:LondonReal | 2 | 0 | 0.0% |
| blackmatrix7:LuDaShi | 17 | 0 | 0.0% |
| blackmatrix7:LvMiLianChuang | 6 | 0 | 0.0% |
| blackmatrix7:Mailru | 3 | 0 | 0.0% |
| blackmatrix7:Majsoul | 11 | 0 | 0.0% |
| blackmatrix7:Manorama | 12 | 0 | 0.0% |
| blackmatrix7:Maocloud | 3 | 0 | 0.0% |
| blackmatrix7:Marketing | 56 | 0 | 0.0% |
| blackmatrix7:MEGA | 3 | 0 | 0.0% |
| blackmatrix7:MeiTu | 4 | 0 | 0.0% |
| blackmatrix7:MeiZu | 15 | 0 | 0.0% |
| blackmatrix7:MeWatch | 1 | 0 | 0.0% |
| blackmatrix7:Microsoft | 657 | 83 | 12.6% |
| blackmatrix7:MingLueZhaoHui | 18 | 0 | 0.0% |
| blackmatrix7:MiWu | 3 | 0 | 0.0% |
| blackmatrix7:Mogujie | 10 | 0 | 0.0% |
| blackmatrix7:Mojitianqi | 7 | 0 | 0.0% |
| blackmatrix7:MOMOShop | 4 | 0 | 0.0% |
| blackmatrix7:MOOMusic | 0 | 0 | — |
| blackmatrix7:MOOV | 2 | 0 | 0.0% |
| blackmatrix7:Movefree | 7 | 0 | 0.0% |
| blackmatrix7:My5 | 3 | 0 | 0.0% |
| blackmatrix7:NaSDDNS | 32 | 2 | 6.2% |
| blackmatrix7:Naver | 26 | 9 | 34.6% |
| blackmatrix7:NaverTV | 2 | 0 | 0.0% |
| blackmatrix7:NetEase | 118 | 5 | 4.2% |
| blackmatrix7:NGA | 4 | 0 | 0.0% |
| blackmatrix7:NGAA | 29 | 0 | 0.0% |
| blackmatrix7:Nike | 11 | 0 | 0.0% |
| blackmatrix7:Nikkei | 3 | 0 | 0.0% |
| blackmatrix7:NivodTV | 7 | 0 | 0.0% |
| blackmatrix7:NowE | 2 | 0 | 0.0% |
| blackmatrix7:NTPService | 82 | 11 | 13.4% |
| blackmatrix7:Nvidia | 62 | 13 | 21.0% |
| blackmatrix7:NYPost | 3 | 0 | 0.0% |
| blackmatrix7:NYTimes | 16 | 0 | 0.0% |
| blackmatrix7:OKX | 3 | 0 | 0.0% |
| blackmatrix7:Olevod | 4 | 0 | 0.0% |
| blackmatrix7:OP | 2 | 0 | 0.0% |
| blackmatrix7:OpenAI | 31 | 6 | 19.4% |
| blackmatrix7:Opera | 14 | 0 | 0.0% |
| blackmatrix7:Oreilly | 6 | 0 | 0.0% |
| blackmatrix7:OuPeng | 9 | 0 | 0.0% |
| blackmatrix7:Overcast | 1 | 0 | 0.0% |
| blackmatrix7:PandoraTV | 2 | 0 | 0.0% |
| blackmatrix7:Patreon | 4 | 0 | 0.0% |
| blackmatrix7:PBS | 1 | 0 | 0.0% |
| blackmatrix7:PCCW | 25 | 1 | 4.0% |
| blackmatrix7:PChome | 5 | 0 | 0.0% |
| blackmatrix7:PChomeTW | 5 | 0 | 0.0% |
| blackmatrix7:Picacg | 10 | 0 | 0.0% |
| blackmatrix7:Picsee | 6 | 0 | 0.0% |
| blackmatrix7:PingAn | 27 | 0 | 0.0% |
| blackmatrix7:Pixiv | 8 | 0 | 0.0% |
| blackmatrix7:Pixnet | 9 | 0 | 0.0% |
| blackmatrix7:PotatoChat | 0 | 0 | — |
| blackmatrix7:PPTV | 19 | 0 | 0.0% |
| blackmatrix7:Privacy | 0 | 0 | — |
| blackmatrix7:PrivateTracker | 241 | 2 | 0.8% |
| blackmatrix7:Proxy | 0 | 0 | — |
| blackmatrix7:ProxyLite | 884 | 147 | 16.6% |
| blackmatrix7:Pubmatic | 1 | 0 | 0.0% |
| blackmatrix7:Purikonejp | 3 | 0 | 0.0% |
| blackmatrix7:QingCloud | 12 | 0 | 0.0% |
| blackmatrix7:QiNiuYun | 53 | 4 | 7.5% |
| blackmatrix7:Qualcomm | 45 | 0 | 0.0% |
| blackmatrix7:QuickConnect | 6 | 0 | 0.0% |
| blackmatrix7:Qyyjt | 1 | 0 | 0.0% |
| blackmatrix7:Rakuten | 18 | 5 | 27.8% |
| blackmatrix7:Rarbg | 22 | 0 | 0.0% |
| blackmatrix7:Razer | 2 | 0 | 0.0% |
| blackmatrix7:Reabble | 2 | 0 | 0.0% |
| blackmatrix7:Riot | 55 | 10 | 18.2% |
| blackmatrix7:RTHK | 13 | 0 | 0.0% |
| blackmatrix7:RuanMei | 22 | 3 | 13.6% |
| blackmatrix7:Salesforce | 13 | 2 | 15.4% |
| blackmatrix7:Samsung | 13 | 0 | 0.0% |
| blackmatrix7:Scaleflex | 3 | 0 | 0.0% |
| blackmatrix7:Sectigo | 7 | 0 | 0.0% |
| blackmatrix7:ShangHaiJuXiao | 5 | 0 | 0.0% |
| blackmatrix7:Shanling | 2 | 0 | 0.0% |
| blackmatrix7:Sharethis | 1 | 0 | 0.0% |
| blackmatrix7:ShenMa | 13 | 0 | 0.0% |
| blackmatrix7:ShiJiChaoXing | 33 | 0 | 0.0% |
| blackmatrix7:ShiNongZhiKe | 3 | 0 | 0.0% |
| blackmatrix7:Shopee | 21 | 0 | 0.0% |
| blackmatrix7:Shopify | 8 | 0 | 0.0% |
| blackmatrix7:Sina | 107 | 10 | 9.3% |
| blackmatrix7:Siri | 1 | 1 | 100.0% |
| blackmatrix7:SkyGO | 13 | 0 | 0.0% |
| blackmatrix7:SmarTone | 15 | 0 | 0.0% |
| blackmatrix7:SMG | 4 | 0 | 0.0% |
| blackmatrix7:Sohu | 53 | 3 | 5.7% |
| blackmatrix7:Sony | 116 | 3 | 2.6% |
| blackmatrix7:SouFang | 10 | 0 | 0.0% |
| blackmatrix7:SourceForge | 4 | 0 | 0.0% |
| blackmatrix7:Speedtest | 7 | 4 | 57.1% |
| blackmatrix7:StarCraftII | 0 | 0 | — |
| blackmatrix7:SteamCN | 17 | 5 | 29.4% |
| blackmatrix7:STUN | 350 | 4 | 1.1% |
| blackmatrix7:SublimeText | 4 | 0 | 0.0% |
| blackmatrix7:SuiShiChuanMei | 14 | 0 | 0.0% |
| blackmatrix7:Supercell | 2 | 0 | 0.0% |
| blackmatrix7:Synology | 18 | 0 | 0.0% |
| blackmatrix7:SystemOTA | 78 | 25 | 32.1% |
| blackmatrix7:TaiheMusic | 8 | 0 | 0.0% |
| blackmatrix7:TaiKang | 38 | 0 | 0.0% |
| blackmatrix7:TaiWanGood | 2 | 0 | 0.0% |
| blackmatrix7:TapTap | 2 | 0 | 0.0% |
| blackmatrix7:TCL | 7 | 0 | 0.0% |
| blackmatrix7:Teambition | 10 | 0 | 0.0% |
| blackmatrix7:TeamViewer | 1 | 0 | 0.0% |
| blackmatrix7:TelegramNL | 0 | 0 | — |
| blackmatrix7:TelegramSG | 0 | 0 | — |
| blackmatrix7:TelegramUS | 0 | 0 | — |
| blackmatrix7:TeraBox | 2 | 0 | 0.0% |
| blackmatrix7:Tesla | 12 | 0 | 0.0% |
| blackmatrix7:ThomsonReuters | 31 | 0 | 0.0% |
| blackmatrix7:TianTianKanKan | 4 | 0 | 0.0% |
| blackmatrix7:TianWeiChengXin | 23 | 0 | 0.0% |
| blackmatrix7:TianYaForum | 13 | 0 | 0.0% |
| blackmatrix7:TigerFintech | 19 | 0 | 0.0% |
| blackmatrix7:Tmdb | 2 | 0 | 0.0% |
| blackmatrix7:TrustWave | 1 | 0 | 0.0% |
| blackmatrix7:TruthSocial | 2 | 0 | 0.0% |
| blackmatrix7:Tumblr | 3 | 0 | 0.0% |
| blackmatrix7:U17 | 3 | 0 | 0.0% |
| blackmatrix7:Ubuntu | 54 | 3 | 5.6% |
| blackmatrix7:UC | 38 | 0 | 0.0% |
| blackmatrix7:UCloud | 37 | 0 | 0.0% |
| blackmatrix7:Udacity | 1 | 0 | 0.0% |
| blackmatrix7:UKMedia | 27 | 13 | 48.1% |
| blackmatrix7:USMedia | 97 | 28 | 28.9% |
| blackmatrix7:Vancl | 3 | 0 | 0.0% |
| blackmatrix7:Verisign | 33 | 0 | 0.0% |
| blackmatrix7:Verizon | 183 | 0 | 0.0% |
| blackmatrix7:VidolTV | 1 | 0 | 0.0% |
| blackmatrix7:VikACG | 2 | 0 | 0.0% |
| blackmatrix7:VISA | 99 | 11 | 11.1% |
| blackmatrix7:ViuTV | 8 | 2 | 25.0% |
| blackmatrix7:VK | 7 | 0 | 0.0% |
| blackmatrix7:VOA | 51 | 0 | 0.0% |
| blackmatrix7:Voxmedia | 16 | 0 | 0.0% |
| blackmatrix7:W3schools | 1 | 0 | 0.0% |
| blackmatrix7:Wanfang | 2 | 0 | 0.0% |
| blackmatrix7:WangSuKeJi | 189 | 0 | 0.0% |
| blackmatrix7:WangXinKeJi | 26 | 3 | 11.5% |
| blackmatrix7:WanKaHuanJu | 29 | 0 | 0.0% |
| blackmatrix7:WanMeiShiJie | 11 | 1 | 9.1% |
| blackmatrix7:WeiZhiYunDong | 4 | 0 | 0.0% |
| blackmatrix7:WenJuanXing | 4 | 0 | 0.0% |
| blackmatrix7:Westerndigital | 23 | 0 | 0.0% |
| blackmatrix7:WeTV | 6 | 1 | 16.7% |
| blackmatrix7:WeType | 1 | 1 | 100.0% |
| blackmatrix7:WiFiMaster | 62 | 0 | 0.0% |
| blackmatrix7:WIX | 9 | 0 | 0.0% |
| blackmatrix7:WoLai | 5 | 0 | 0.0% |
| blackmatrix7:Wordpress | 8 | 0 | 0.0% |
| blackmatrix7:Wteam | 1 | 0 | 0.0% |
| blackmatrix7:XiamiMusic | 3 | 0 | 0.0% |
| blackmatrix7:XiaoGouKeJi | 17 | 0 | 0.0% |
| blackmatrix7:XiaoYuanKeJi | 5 | 0 | 0.0% |
| blackmatrix7:XieCheng | 29 | 11 | 37.9% |
| blackmatrix7:XingKongWuXian | 19 | 0 | 0.0% |
| blackmatrix7:XueErSi | 3 | 0 | 0.0% |
| blackmatrix7:XueQiu | 11 | 0 | 0.0% |
| blackmatrix7:Yandex | 32 | 0 | 0.0% |
| blackmatrix7:YiChe | 5 | 0 | 0.0% |
| blackmatrix7:YiXiaKeJi | 14 | 0 | 0.0% |
| blackmatrix7:YiZhiBo | 5 | 0 | 0.0% |
| blackmatrix7:YouMengChuangXiang | 21 | 0 | 0.0% |
| blackmatrix7:YouTubeMusic | 1 | 1 | 100.0% |
| blackmatrix7:YouZan | 3 | 0 | 0.0% |
| blackmatrix7:YuanFuDao | 86 | 0 | 0.0% |
| blackmatrix7:YunFanJiaSu | 32 | 0 | 0.0% |
| blackmatrix7:YYeTs | 21 | 0 | 0.0% |
| blackmatrix7:Zalo | 2 | 0 | 0.0% |
| blackmatrix7:ZDNS | 12 | 0 | 0.0% |
| blackmatrix7:Zee | 22 | 0 | 0.0% |
| blackmatrix7:ZeeTV | 9 | 0 | 0.0% |
| blackmatrix7:Zendesk | 6 | 0 | 0.0% |
| blackmatrix7:ZhangYue | 26 | 0 | 0.0% |
| blackmatrix7:zhanqi | 1 | 0 | 0.0% |
| blackmatrix7:ZhiYinManKe | 17 | 0 | 0.0% |
| blackmatrix7:ZhiYunZhong | 8 | 0 | 0.0% |
| blackmatrix7:ZhongGuoShiHua | 5 | 0 | 0.0% |
| blackmatrix7:ZhongWeiShiJi | 17 | 0 | 0.0% |
| blackmatrix7:ZhongXingTongXun | 20 | 0 | 0.0% |
| blackmatrix7:ZhongYuanYiShang | 9 | 0 | 0.0% |
| blackmatrix7:ZhuanZhuan | 4 | 0 | 0.0% |
| blackmatrix7:Zoho | 13 | 0 | 0.0% |
