# FlowAtlas

按服务划分的 Surge 域名规则库。每份 `.list` 只包含 `DOMAIN` 和 `DOMAIN-SUFFIX`，不含广告过滤、策略名称或连接建议。

**172 份文件 · 564 条规则**　[查看域名依据](SOURCES.md) · [下载 ZIP](https://github.com/Luke-Lab666/FlowAtlas/archive/refs/heads/main.zip)

| 分类 | 文件 | 规则 | 示例 |
| --- | ---: | ---: | --- |
| [AI](Surge/AI) | 20 | 56 | [ChatGPT](Surge/AI/ChatGPT.list)、[Claude](Surge/AI/Claude.list)、[GitHub Copilot](Surge/AI/GitHubCopilot.list) |
| [Apple](Surge/Apple) | 26 | 102 | [Apple Intelligence](Surge/Apple/AppleIntelligence.list)、[Siri](Surge/Apple/Siri.list)、[系统更新](Surge/Apple/SoftwareUpdate.list) |
| [Google](Surge/Google) | 18 | 67 | [Drive](Surge/Google/Drive.list)、[Meet](Surge/Google/Meet.list)、[FCM](Surge/Google/FCM.list) |
| [Microsoft](Surge/Microsoft) | 15 | 77 | [OneDrive](Surge/Microsoft/OneDrive.list)、[Teams](Surge/Microsoft/Teams.list)、[SharePoint](Surge/Microsoft/SharePoint.list) |
| [流媒体](Surge/Media) | 23 | 69 | [YouTube](Surge/Media/YouTube.list)、[Netflix](Surge/Media/Netflix.list) |
| [社交](Surge/Social) | 17 | 58 | [Discord](Surge/Social/Discord.list)、[Telegram](Surge/Social/Telegram.list) |
| [开发](Surge/Developer) | 19 | 55 | [GitHub](Surge/Developer/GitHub.list)、[Docker](Surge/Developer/Docker.list) |
| [游戏](Surge/Game) | 14 | 37 | [Steam 商店](Surge/Game/SteamStore.list)、[Steam 社区](Surge/Game/SteamCommunity.list) |
| [办公](Surge/Productivity) | 12 | 32 | [Notion](Surge/Productivity/Notion.list)、[Slack](Surge/Productivity/Slack.list) |
| [知识与教育](Surge/Knowledge) | 8 | 11 | [Wikipedia](Surge/Knowledge/Wikipedia.list)、[arXiv](Surge/Knowledge/Arxiv.list) |

## 匹配范围

- `DOMAIN` 只匹配指定主机。`DOMAIN-SUFFIX` 匹配指定域名本身及其所有层级的子域。
- 每份文件覆盖该服务的一组域名。登录、共享资源和第三方依赖可能分属其他文件或未收录。共用同一主机的不同 URL 路径无法用这两种规则区分。
- 例如，ChatGPT 客户端入口、OpenAI 身份认证和 API 分列在 [ChatGPT](Surge/AI/ChatGPT.list)、[OpenAI-Auth](Surge/AI/OpenAI-Auth.list) 和 [OpenAI-API](Surge/AI/OpenAI-API.list)。

## 来源与验证

首版依据模型已有知识整理，后续按服务商官方资料逐条核对。未导入或转换第三方分流规则库。当前 206 条规则有[官方资料依据](SOURCES.md)，另外 358 条首版规则仍待核对。尚未在 Surge 真机逐项验证。

在仓库根目录运行 `python3 tools/check.py` 可离线检查格式、重复项、父域覆盖和来源索引与文件的一致性。检查不访问网络，无法判断域名是否仍在使用。
