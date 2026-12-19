# FlowAtlas

按服务划分的 Surge 域名规则库。每份 `.list` 只包含 `DOMAIN` 和 `DOMAIN-SUFFIX`，不含广告过滤、策略名称或连接建议。

**173 份文件 · 575 条规则**　[第一阶段核对记录](REVIEW.md) · [查看域名依据](SOURCES.md) · [下载 ZIP](https://github.com/Luke-Lab666/FlowAtlas/archive/refs/heads/main.zip)

| 分类 | 文件 | 规则 | 示例 |
| --- | ---: | ---: | --- |
| [AI](Surge/AI) | 20 | 56 | [ChatGPT](Surge/AI/ChatGPT.list)、[Claude](Surge/AI/Claude.list)、[GitHub Copilot](Surge/AI/GitHubCopilot.list) |
| [Apple](Surge/Apple) | 26 | 102 | [Apple Intelligence](Surge/Apple/AppleIntelligence.list)、[Siri](Surge/Apple/Siri.list)、[系统更新](Surge/Apple/SoftwareUpdate.list) |
| [Google](Surge/Google) | 18 | 67 | [Drive](Surge/Google/Drive.list)、[Meet](Surge/Google/Meet.list)、[FCM](Surge/Google/FCM.list) |
| [Microsoft](Surge/Microsoft) | 15 | 78 | [OneDrive](Surge/Microsoft/OneDrive.list)、[Teams](Surge/Microsoft/Teams.list)、[SharePoint](Surge/Microsoft/SharePoint.list) |
| [流媒体](Surge/Media) | 24 | 73 | [YouTube](Surge/Media/YouTube.list)、[Netflix](Surge/Media/Netflix.list) |
| [社交](Surge/Social) | 17 | 57 | [Discord](Surge/Social/Discord.list)、[Telegram](Surge/Social/Telegram.list) |
| [开发](Surge/Developer) | 19 | 55 | [GitHub](Surge/Developer/GitHub.list)、[Docker](Surge/Developer/Docker.list) |
| [游戏](Surge/Game) | 14 | 44 | [Steam 商店](Surge/Game/SteamStore.list)、[Steam 社区](Surge/Game/SteamCommunity.list) |
| [办公](Surge/Productivity) | 12 | 32 | [Notion](Surge/Productivity/Notion.list)、[Slack](Surge/Productivity/Slack.list) |
| [知识与教育](Surge/Knowledge) | 8 | 11 | [Wikipedia](Surge/Knowledge/Wikipedia.list)、[arXiv](Surge/Knowledge/Arxiv.list) |

## 匹配范围

- `DOMAIN` 只匹配指定主机。`DOMAIN-SUFFIX` 匹配指定域名本身及其所有层级的子域。
- 每份文件覆盖该服务的一组域名。登录、共享资源和第三方依赖可能分属其他文件或未收录。共用同一主机的不同 URL 路径无法用这两种规则区分。
- 例如，ChatGPT 客户端入口、OpenAI 身份认证和 API 分列在 [ChatGPT](Surge/AI/ChatGPT.list)、[OpenAI-Auth](Surge/AI/OpenAI-Auth.list) 和 [OpenAI-API](Surge/AI/OpenAI-API.list)。
- Hulu 也使用 `disney-plus.net`，该规则已从 DisneyPlus 移入 [DisneyShared](Surge/Media/DisneyShared.list)。其他范围变动详见[调整记录](REVIEW.md#原规则调整)。

## 来源与验证

首版依据模型已有知识整理，后续按服务商官方资料逐条核对。未导入或转换第三方分流规则库。当前 542 条规则有[来源记录](SOURCES.md)，包括官方文档、服务入口、页面引用和跳转。另有 [33 条待补证规则](REVIEW.md#待补证)仍保留在原文件中。来源能说明主机与服务有关，不能证明后缀下所有子域都属于同一业务。尚未在 Surge 真机逐项验证。

在仓库根目录运行 `python3 tools/check.py` 可离线检查格式、重复项、父域覆盖，以及来源索引、待补证清单与规则文件的一致性。检查不访问网络，无法判断域名是否仍在使用。
