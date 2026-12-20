# 第十一阶段全库复核

本轮以 [5750ca9](https://github.com/Luke-Lab666/FlowAtlas/tree/5750ca9) 为基线。复核了 8 条待补证规则、4 个持续未解析主机，并对照 Apple、GitHub、Microsoft 等服务商资料检查遗漏。原有订阅路径不变，7 份主库文件的匹配范围因移出规则而缩小。

## 移出主库的规则

下表保留原规则和上个版本的文件。8 条规则均缺少足够的业务证据，其中 6 个名称能取得 IP 地址。移出依据是业务归属仍不明确，不能推断这些域名已经停用。以后若出现官方主机清单、直接资源引用或经过授权的请求记录，可按实际范围重新收录。

| 原规则 | 原文件 | 复核结果 |
| --- | --- | --- |
| `DOMAIN-SUFFIX,gitee.io` | [Gitee](https://github.com/Luke-Lab666/FlowAtlas/blob/5750ca9/Surge/Developer/Gitee.list) | [历史公告](https://blog.gitee.com/2018/07/05/hexo_hugo/)确认 Pages 产品。[帮助中心](https://help.gitee.com/)与 [API 文档](https://gitee.com/api/v5/swagger_doc.json)不足以确认目前该后缀的托管范围。保留 gitee.com。 |
| `DOMAIN,gsp-ssl.ls.apple.com` | [AppleMaps](https://github.com/Luke-Lab666/FlowAtlas/blob/5750ca9/Surge/Apple/AppleMaps.list) | [地图网页版](https://maps.apple.com/)与 [MapKit JS](https://cdn.apple-mapkit.com/mk/5.x.x/mapkit.js)未能将该主机和一般定位服务区分开。 |
| `DOMAIN,gspe35-ssl.ls.apple.com` | [AppleMaps](https://github.com/Luke-Lab666/FlowAtlas/blob/5750ca9/Surge/Apple/AppleMaps.list) | [Apple 企业网络清单](https://support.apple.com/en-us/101555)与[地图文档](https://developer.apple.com/maps/web/)未确认它的具体地图业务。保留 maps.apple.com 和 apple-mapkit.com。 |
| `DOMAIN-SUFFIX,icloud.net` | [iCloud](https://github.com/Luke-Lab666/FlowAtlas/blob/5750ca9/Surge/Apple/iCloud.list) | [iCloud 入口](https://www.icloud.com/)和[邮件设置](https://support.apple.com/en-us/102525)未列出对应业务主机。域名管理信息不足以确认整域用途。 |
| `DOMAIN,drive.googleapis.com` | [Drive](https://github.com/Luke-Lab666/FlowAtlas/blob/5750ca9/Surge/Google/Drive.list) | [Drive v3 参考](https://developers.google.com/workspace/drive/api/reference/rest/v3)使用这个名称作服务标识。[发现文档](https://www.googleapis.com/discovery/v1/apis/drive/v3/rest)指向共享的 www.googleapis.com，未将该共享地址划给 Drive。 |
| `DOMAIN,translate.googleusercontent.com` | [Translate](https://github.com/Luke-Lab666/FlowAtlas/blob/5750ca9/Surge/Google/Translate.list) | [翻译请求](https://translate.google.com/translate?sl=auto&tl=zh-CN&u=https%3A%2F%2Fdevelopers.google.com%2F)跳转到 translate.goog 下的子域。其他网站脚本中对旧 URL 的判断不足以证明当前使用。 |
| `DOMAIN-SUFFIX,zoomcdn.net` | [Zoom](https://github.com/Luke-Lab666/FlowAtlas/blob/5750ca9/Surge/Productivity/Zoom.list) | [网络说明](https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0060548)和[下载中心](https://zoom.us/download)未能确认该后缀当前承载的资源。保留 zoom.us、zoom.com。 |
| `DOMAIN-SUFFIX,discordcdn.com` | [Discord](https://github.com/Luke-Lab666/FlowAtlas/blob/5750ca9/Surge/Social/Discord.list) | [Discord 文档](https://docs.discord.com/developers/reference)列出的 cdn.discordapp.com 和 media.discordapp.net 已有规则，无法据此确认独立的 discordcdn.com。 |

## 仍在官方资料中的未解析主机

再次使用 Google Public DNS 复查 A 和 AAAA。以下 4 个主机目前仍有官方依据，主库与精确版均保留。复核结果只反映查询时的情况。

| 主机 | DNS 复查 | 依据 |
| --- | --- | --- |
| desktop.chat.openai.com | [A](https://dns.google/resolve?name=desktop.chat.openai.com&type=A) 和 [AAAA](https://dns.google/resolve?name=desktop.chat.openai.com&type=AAAA) 返回 NXDOMAIN | [OpenAI 网络清单](https://help.openai.com/en/articles/9247338-network-recommendations-for-chatgpt-errors-on-web-and-apps)仍列出主机名。 |
| ebank.95559.com.cn | 没有地址记录 | [交通银行官网](https://www.bankcomm.com/BankCommSite/default.shtml)仍链接到该主机下的 CEBS 页面。 |
| playground-assets-cdn.apple.com、playground-cdn.apple.com | 没有地址记录 | [Apple 企业网络清单](https://support.apple.com/en-us/101555)仍列出两个 Swift Playgrounds 主机。 |

## 漏项与归属

[新增依据](../../SOURCES.md#第十一阶段)逐项列出 199 个精确主机。主库净增 191 条。20 份新增细分文件覆盖 71 个主机，其中 11 个原已在精确版的补充表中，改由细分文件提供。

- GitHub Actions 的 [140 个存储主机](../../Surge/Developer/GitHubActionsStorage.list)同时出现在 [GitHub Meta API](https://api.github.com/meta) 的 actions 和 actions_inbound.full_domains 中。清单内编号为 0 至 19、30 至 49 和 100 至 199。未补齐空号，未扩展到整个 blob.core.windows.net。另列 [6 个调度主机](../../Surge/Developer/GitHubActionsCompute.list)和[工作流细分](../../SPECIFIC.md#developer)。
- [Apple 共享服务](../../Surge/Apple/SharedServices.list)保留设备设置与更新共用的 gs.apple.com、设置与身份验证等场景共用的 humb.apple.com、商店内容与运营商更新共用的 itunes.apple.com。专用的课堂、应用管理、RCS 与设备收款主机各自归类。
- [Google Chat](../../Surge/Google/Chat.list)收录聊天网页和接口。Microsoft 365 管理、安全和设备注册分开处理。新规则没有覆盖整个 googleapis.com 或 microsoft.com。
- [微信支付入口](../../Specific/Social/WeChatPay.list)、[企业微信](../../Specific/Social/WeChatWork.list)、[公众平台](../../Specific/Social/WeChatPublic.list)、[开放平台](../../Specific/Social/WeChatOpen.list)均在原微信后缀内。pay.wechatpay.cn 仍归[微信支付](../../Surge/Finance/WeChatPay.list)。细分与主库之间有意保留覆盖关系。

## 离线检查

运行 `python3 tools/audit.py` 可复查主库、细分和精确版。对每条规则检查自身、一级和多级子域、缺失点分隔符的相似名称、追加其他后缀的名称。本版共 24,655 项边界检查，涉及 2,529 个不同域名。每个细分与精确主机都必须唯一对应一份主库文件，精确版文件还须与生成结果一致。

全库自动检查验证语法、来源链接是否登记、归属与匹配边界。人工核对集中在上表和本轮新增规则。没有逐一验证所有服务的实际请求，也未进行 Surge 真机测试。
