# 第十四阶段 · 全库服务覆盖复查

以 [a070f68](https://github.com/Luke-Lab666/FlowAtlas/tree/a070f68) 为基线，对 23 个分类的 730 份原主库文件逐一检查规则格式、来源、主机归属、解析记录和派生文件。333 份原服务新增覆盖，397 份保留原范围，另增 43 份服务。可在 [逐服务对照表](AUDIT-14-services.csv) 中筛选每份文件的变化、来源访问情况和待复查主机。

| 范围 | 原有 | 现有 | 新增 |
| --- | ---: | ---: | ---: |
| 主库规则 | 2,585 | 3,814 | 1,229 |
| 精确主机 | 2,950 | 4,718 | 1,768 |
| 细分规则 | 505 | 825 | 320 |

三个视图存在重叠。主库新增 1,227 个精确主机和 2 个 Apple 专用后缀。精确版还补入原有后缀已覆盖的 541 个主机。细分版增加 55 份文件，并扩充原有 Edge 下载文件。服务 IP 与地区 IP 范围保持不变。

## 按分类核对

下表按主库归属统计。细分版中跨业务分类的条目也计入对应主库服务。原服务变化包括只补充精确主机的情况。

| 分类 | 现有服务 | 原服务变化 | 新服务 | 主库增加 | 精确增加 | 细分增加 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [AI](../../Surge/AI) | 90 | 43 | 0 | 61 | 85 | 7 |
| [Airlines](../../Surge/Airlines) | 35 | 7 | 0 | 15 | 15 | 0 |
| [Apple](../../Surge/Apple) | 39 | 11 | 2 | 19 | 31 | 5 |
| [China](../../Surge/China) | 38 | 13 | 9 | 141 | 142 | 4 |
| [Cloud](../../Surge/Cloud) | 22 | 18 | 0 | 263 | 263 | 195 |
| [Developer](../../Surge/Developer) | 48 | 15 | 18 | 72 | 120 | 14 |
| [Finance](../../Surge/Finance) | 27 | 18 | 0 | 32 | 32 | 0 |
| [Food](../../Surge/Food) | 25 | 5 | 0 | 8 | 8 | 0 |
| [Game](../../Surge/Game) | 54 | 21 | 0 | 31 | 105 | 4 |
| [Google](../../Surge/Google) | 30 | 15 | 6 | 207 | 207 | 55 |
| [Knowledge](../../Surge/Knowledge) | 8 | 6 | 0 | 7 | 209 | 0 |
| [Logistics](../../Surge/Logistics) | 29 | 12 | 0 | 22 | 22 | 0 |
| [Media](../../Surge/Media) | 68 | 42 | 0 | 91 | 173 | 9 |
| [Microsoft](../../Surge/Microsoft) | 29 | 12 | 7 | 79 | 100 | 23 |
| [Music](../../Surge/Music) | 20 | 11 | 0 | 20 | 20 | 0 |
| [Network](../../Surge/Network) | 13 | 4 | 0 | 17 | 17 | 0 |
| [Productivity](../../Surge/Productivity) | 22 | 8 | 1 | 9 | 40 | 0 |
| [PublicService](../../Surge/PublicService) | 36 | 15 | 0 | 20 | 20 | 0 |
| [Shopping](../../Surge/Shopping) | 24 | 13 | 0 | 52 | 56 | 1 |
| [Social](../../Surge/Social) | 27 | 20 | 0 | 17 | 57 | 2 |
| [SpeedTest](../../Surge/SpeedTest) | 12 | 3 | 0 | 5 | 5 | 0 |
| [Transit](../../Surge/Transit) | 50 | 12 | 0 | 18 | 18 | 0 |
| [Travel](../../Surge/Travel) | 27 | 9 | 0 | 23 | 23 | 1 |

## 收录依据和匹配范围

- [主库来源](../../SOURCES.md#服务覆盖复查)、[精确主机表](../../tools/exact_hosts.csv) 和 [细分目录](../../SPECIFIC.md) 分别记录新增条目的依据。使用官方网络清单、接口文档、官网页面引用和跳转，部分页面沿用本项目此前保存的第一方响应。没有导入其他规则仓库。
- [Google 地图](../../Surge/Google/Maps.list) 增加图块、街景和路线接口。跨产品使用的图片和下载主机归入 [Google 共享服务](../../Surge/Google/SharedServices.list)。[Edge 浏览器下载](../../Specific/Microsoft/EdgeDelivery.list) 与 [扩展下载](../../Specific/Microsoft/EdgeExtensions.list) 仍由 Windows 更新的主库后缀覆盖。
- [云服务细分](../../SPECIFIC.md#cloud) 只列明确的服务端点。以 AWS S3 为例，s3.eu-west-1.amazonaws.com 不匹配其下的任意存储桶。[Steam 下载](../../Surge/Game/SteamDownload.list) 的缓存节点会随地区与负载变化，继续只在主库提供后缀规则。
- 本次来源请求中有 428 个地址返回 HTTP 503。对照表按每份原服务关联的来源分别统计，同一文档可能被多份文件引用。跳转和 HTTP 200 只说明访问结果，不能单独证明服务范围。未取得充分依据的候选主机没有收录。

## 解析复查

本次使用系统解析器检查公网地址，并重试失败项。1,768 个新增精确主机均曾返回公网地址。下列 13 个既有精确主机在本环境未取得公网地址，保留原规则与来源供后续复核。后缀根域没有记录时，其子域仍可能可用。例如 Apple [官方清单](https://support.apple.com/en-us/101555) 列出 *.apps-marketplace.apple.com，根域本次未解析，只按后缀收录。

| 归属 | 既有主机 | 本次观察 |
| --- | --- | --- |
| [AI/ChatGPT](../../Surge/AI/ChatGPT.list) | `desktop.chat.openai.com` | 未返回地址 |
| [AI/GitHubCopilot](../../Surge/AI/GitHubCopilot.list) | `production-copilot-host-austriaeast.webpubsub.azure.com`、`production-copilot-host-centralus-02.webpubsub.azure.com`、`production-copilot-host-centralus.webpubsub.azure.com`、`production-copilot-host-eastasia.webpubsub.azure.com`、`production-copilot-host-westus.webpubsub.azure.com`、`production-copilot-host-westus3.webpubsub.azure.com`、`production-copilot-host.webpubsub.azure.com` | 未返回地址 |
| [Apple/Developer](../../Surge/Apple/Developer.list) | `playground-assets-cdn.apple.com`、`playground-cdn.apple.com` | 未返回地址 |
| [Finance/BankOfCommunications](../../Surge/Finance/BankOfCommunications.list) | `ebank.95559.com.cn` | 未返回地址 |
| [Travel/Hilton](../../Surge/Travel/Hilton.list) | `cms.hilton.com` | 仅私网地址 |
| [Travel/Tujia](../../Surge/Travel/Tujia.list) | `order.tujia.com` | 仅私网地址 |

## 验证边界

运行 [离线边界审计](../../tools/audit.py)、[新增覆盖回归测试](../../tools/test_service_coverage.py)、全套单元测试、归档校验与 Pages 构建。核对原有主库规则、精确主机及细分条目的归属均未丢失。DNS 结果只反映核对时的网络环境。未在 Surge 客户端逐个执行登录、下载或播放流程，动态媒体节点、地区差异和登录后才出现的主机仍可能有遗漏。
