# 第九阶段复核

基线为 [c86bfe3](https://github.com/Luke-Lab666/FlowAtlas/tree/c86bfe3)，对应[上轮在线检查](https://github.com/Luke-Lab666/FlowAtlas/actions/runs/50567116629)。本轮复核 15 条待补证规则，另查上轮解析异常的精确主机。两组按不同标准选取。

## 规则调整

| 原规则 | 处理 | 匹配范围 |
| --- | --- | --- |
| audio-ssl.itunes.apple.com | 补证 | Apple 歌曲查询列出试听地址，保留精确匹配。 |
| blzstatic.com | 补证 | 暴雪导航脚本按根域及子域识别图片 CDN，保留后缀。 |
| nflxvideo.net | 补证 | Netflix 多个页面的响应头显示该后缀下的不同中间节点。保留后缀，不能据此判断请求一定是视频分片。 |
| nflximg.com | 收窄 | 仅保留 cdn-0、cdn-1、cdn-2 三个图片主机。 |
| huluim.com | 收窄 | 仅保留 assets.huluim.com。另补登录页直接引用的 assetshuluimcom-a.akamaihd.net，其他 Akamai 客户域名不在此规则内。 |
| twitchcdn.net | 收窄 | 仅保留 jtvnw.twitchcdn.net。原来的 jtvnw.net 后缀继续覆盖网页直接请求的 static-cdn.jtvnw.net。 |

上述三处收窄后，根域和未列出的子域不再命中对应规则。另补 Google 翻译对不同网页生成的 translate.goog 子域，原站请求仍按原站域名匹配。所有变动都保留原文件路径。[核对依据](../../SOURCES.md#第九阶段复核)按规则文件列出。

[余下 9 条记录](../../REVIEW.md#待补证)保留待查状态。Apple 位置服务的 DNS 别名不能区分系统定位与地图。Google API 的服务标识也不能单独证明客户端会连接该地址。网页翻译的新跳转域无法为旧的 translate.googleusercontent.com 补证。

## 图标对照

从 [Netflix 首页](https://www.netflix.com/)和 [Hulu 登录页](https://auth.hulu.com/web/login)取得资源路径，比较同一路径在候选主机上的响应内容。Hulu 另对照了官网图标。运行 [verify_assets.py](../../tools/verify_assets.py) 可重做比对。

| 服务 | 内容相同的文件数 | 本次 SHA-256 |
| --- | ---: | --- |
| Netflix | 4 | `9c5f7722c5df8eb24dda20ecc01c9f73e3103e10052fd980da4e7d9f753a97d3` |
| Hulu | 3 | `d0f842712b25dfe7586fcc68ef05d080c88c74c3a5343e2a7825e02785bb4ced` |

图标可能更换。以上摘要用于记录本次观察，重新比对时以当时同组文件的内容为准。

## 精确主机解析

上轮工作区与 GitHub Actions 有 21 个精确主机的结果不同。本轮逐项通过 Google Public DNS 查询 A 和 AAAA，均取得至少一个地址。另有 4 个精确主机此前两处均未取得地址，本次公开 DNS 复查仍没有地址，保留原因如下。

| 主机 | 公开 DNS 结果 | 当前依据 |
| --- | --- | --- |
| desktop.chat.openai.com | [A](https://dns.google/resolve?name=desktop.chat.openai.com&type=A) 和 [AAAA](https://dns.google/resolve?name=desktop.chat.openai.com&type=AAAA) 均为 NXDOMAIN | [OpenAI 网络说明](https://help.openai.com/en/articles/9247338-network-recommendations-for-chatgpt-errors-on-web-and-apps)仍列出完整主机名。 |
| ebank.95559.com.cn | 无 A 或 AAAA 记录 | [交通银行官网](https://www.bankcomm.com/BankCommSite/default.shtml)仍链接到此主机下的 CEBS 页面。 |
| playground-assets-cdn.apple.com、playground-cdn.apple.com | 无 A 或 AAAA 记录 | [Apple 企业网络清单](https://support.apple.com/en-us/101555)仍列出两条 Swift Playgrounds 主机。 |

以上记录区分资料出处和可解析性。保留规则不代表目前可连接。后缀规则另看[子域样本](../../tools/dns_samples.csv)。本轮加入 LivePhotosKit、暴雪目录与 Google 网页翻译的样本。Hulu 资源主机已改为精确规则，移出样本表。未进行 Surge 真机验证。
