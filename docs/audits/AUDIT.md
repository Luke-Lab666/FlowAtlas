# 第五阶段复核

基线为 [fd4c86a](https://github.com/Luke-Lab666/FlowAtlas/tree/fd4c86a)，包括 1,218 条主库规则和 58 条可选规则。按规则来源、精确主机解析、后缀下的实际子域三方面核对。各组有交集，不能相加。基线的在线检查见 [GitHub Actions](https://github.com/Luke-Lab666/FlowAtlas/actions/runs/50538175492)。

## 30 条来源缺口

| 处理 | 条数 | 结果 |
| --- | ---: | --- |
| 保留原匹配并补充依据 | 11 | Steam 4 条、YouTube 2 条、抖音 2 条、哔哩哔哩 1 条、百度网盘 1 条、Google 搜索建议 1 条 |
| 收窄为精确主机 | 2 | slack-imgs.com、qqmusic.qq.com 继续匹配，其他子域不再由这两条规则覆盖 |
| 移出 | 2 | accounts.google.cn 和 figmausercontent.com，核对过程见下表 |
| 保留待查 | 15 | [逐项记录及缺少的依据](../../REVIEW.md#待补证) |

[13 条新增依据](../../SOURCES.md#第五阶段复核)逐项列出了网页、播放器脚本、公开 DNS 记录或资源对照链接。原有文件路径均保留。可选细分规则、地区 IP 规则没有变化。

## 5 个在两处都未取得地址的精确主机

| 主机 | 处理 | 核对结果 |
| --- | --- | --- |
| accounts.google.cn | 移出 | [A](https://dns.google/resolve?name=accounts.google.cn&type=A) 和 [AAAA](https://dns.google/resolve?name=accounts.google.cn&type=AAAA) 均返回 NXDOMAIN。[中文 OAuth 文档](https://developers.google.cn/identity/protocols/oauth2/web-server?hl=zh-cn)和[服务发现文档](https://accounts.google.com/.well-known/openid-configuration)指向仍在库中的 accounts.google.com。 |
| desktop.chat.openai.com | 保留 | 虽然本次未取得地址，[OpenAI 网络清单](https://help.openai.com/en/articles/9247338-network-recommendations-for-chatgpt-errors-on-web-and-apps)仍明确列出。 |
| ebank.95559.com.cn | 保留 | [交通银行官网](https://www.bankcomm.com/BankCommSite/default.shtml)仍链接到该主机的 CEBS 页面。 |
| playground-assets-cdn.apple.com、playground-cdn.apple.com | 保留 | [Apple 企业网络清单](https://support.apple.com/en-us/101555)仍列出两条 Swift Playgrounds 主机。 |

## 9 个解析结果不同的主机

通过 Google Public DNS 复查，以下 9 个主机均取得 IPv4 地址。保留现有精确规则。

- [GitHub Meta API](https://api.github.com/meta) 和 [Copilot 清单](https://docs.github.com/en/copilot/reference/copilot-allowlist-reference)列出了 [GitHubCopilot.list](../../Surge/AI/GitHubCopilot.list) 中本轮结果不同的六个 webpubsub.azure.com 主机，分别是默认、centralus、centralus-02、eastasia、westus 和 westus3。
- 京东的 api.m.jd.com、jr.jd.com 与百度网盘的 d.pcs.baidu.com 均可沿别名链解析。百度网盘另有[开放平台](https://yun.baidu.com/union/)页面引用。

## 67 个根域未取得地址的后缀

| 处理 | 个数 | 依据 |
| --- | ---: | --- |
| 有可解析的子域样本 | 46 | [样本表](../../tools/dns_samples.csv)列出每个后缀的一个子域和查阅链接。复核时通过 Google Public DNS 取得 A 或 AAAA 记录。 |
| 保留，缺少可复查的具体子域 | 20 | 分组见下文。通配清单、资源许可和域名管理记录的证明范围各不相同。 |
| 移出 figmausercontent.com | 1 | [SOA](https://dns.google/resolve?name=figmausercontent.com&type=SOA) 和 [NS](https://dns.google/resolve?name=figmausercontent.com&type=NS) 均返回 NXDOMAIN，权威区为 .com。[Verisign 注册查询](https://rdap.verisign.com/com/v1/domain/figmausercontent.com)返回 404，且没有找到 Figma 官方使用依据。保留 figma.com 后缀。 |

### 缺少子域样本的 20 个后缀

- [Apple 清单](https://support.apple.com/en-us/101555)覆盖 apple-livephotoskit.com、apzones.com、icloud.apple.com、iwork.apple.com、smoot.apple.com。
- [Microsoft 365 端点](https://endpoints.office.com/endpoints/worldwide?clientrequestid=88c53538-3fd9-4be0-8793-445f9811d311)和 [OneDrive 文档](https://learn.microsoft.com/en-us/sharepoint/required-urls-and-ports)覆盖 auth.microsoft.com、files.1drv.com、msauthimages.net、msftauthimages.net、msftidentity.com、online.office.com、outlookmobile.com。
- 抖音直播的内容安全策略列出 douyincdn.com、douyinvod.com。[Steam 支持文档](https://help.steampowered.com/en/faqs/view/2EA8-4D75-DA21-31EB)列出 steamcontent.com。
- bilivideo.cn、blzstatic.com、icloud.net、twitchcdn.net、zoomcdn.net 仍待补证。另有 huluim.com 虽然能解析到子域，仍缺少当前业务引用，也保留在待补证清单中。

查询结果随地区、时间和解析器变化。根域无地址时，子域仍可能有地址。样本仅用于观测，不能证明整个后缀的业务归属，也不能确认 Surge 真机命中。后续[在线检查](../../MAINTENANCE.md#在线复核)对规则和样本分别计数。
