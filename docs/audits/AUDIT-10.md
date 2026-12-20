# 第十阶段复核

基线为 [d907c73](https://github.com/Luke-Lab666/FlowAtlas/tree/d907c73)。本轮检查 9 条待补证规则，核对托管平台的匹配范围，新增独立的[精确主机目录](../../EXACT.md)。主库、细分和地区 IP 的规则文件均未改动。

## 9 条待补证规则

| 域名 | 结论 | 核对结果 |
| --- | --- | --- |
| bilivideo.cn | 补证 | [哔哩哔哩下载中心](https://app.bilibili.com/)和[带参数的入口](https://app.bilibili.com/?p=client)响应头均在 Content-Security-Policy-Report-Only 的 default-src 列出 `*.bilivideo.cn`。该声明可以证明资源域关联，无法确认具体播放节点或实际请求。 |
| gitee.io | 待查 | [Gitee 官方博客](https://blog.gitee.com/2018/07/05/hexo_hugo/)有 Pages 的历史介绍。[当前帮助中心](https://help.gitee.com/)和 [API 文档](https://gitee.com/api/v5/swagger)未能确认当下的托管范围。 |
| gsp-ssl.ls.apple.com、gspe35-ssl.ls.apple.com | 待查 | [Apple 网络清单](https://support.apple.com/en-us/101555)、[地图](https://maps.apple.com/)及 [MapKit JS](https://cdn.apple-mapkit.com/mk/5.x.x/mapkit.js)未能将这两个主机明确归入地图业务。 |
| icloud.net | 待查 | [iCloud 主页](https://www.icloud.com/)和[邮件设置](https://support.apple.com/en-us/102525)未能确认使用该后缀的具体主机。 |
| drive.googleapis.com | 待查 | [Drive v3](https://developers.google.com/workspace/drive/api/reference/rest/v3)页面中的同名标识与实际请求地址要分开看，文档给出的服务端点为 www.googleapis.com。 |
| translate.googleusercontent.com | 待查 | [网页翻译帮助](https://support.google.com/translate/answer/2534559?hl=zh-CN)未列出该主机。网页翻译的 translate.goog 跳转不能证明这个旧主机仍在使用。 |
| zoomcdn.net | 待查 | [Zoom 网络说明](https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0060548)及[下载中心](https://zoom.us/download)未能确认该后缀的资源请求。 |
| discordcdn.com | 待查 | [Discord CDN 文档](https://docs.discord.com/developers/reference)与[用户资源说明](https://docs.discord.com/developers/resources/user)指向 cdn.discordapp.com 等主机，不能由此确认独立的 discordcdn.com 后缀。 |

以上 8 条待查规则保留在主库，精确版和有来源版均排除它们。已补证的 bilivideo.cn 目前也没有进入精确版，因为现有依据只指向通配域。

## 精确版构成

| 来源 | 去重后新增主机 | 处理方式 |
| --- | ---: | --- |
| [主库](../../CATALOG.md) | 1,594 | 只选有来源的 DOMAIN 规则 |
| [细分目录](../../SPECIFIC.md) | 181 | 还原到主库服务文件，去掉已列出的精确主机 |
| [补充主机表](../../tools/exact_hosts.csv) | 333 | 在已有来源的后缀内逐项选取根域或具体子域，保留查阅链接 |
| 合计 | 2,108 | 662 份文件，逐项检查所属服务 |

主库通过后缀涵盖整项服务。精确版只匹配列出的主机。同一请求可能命中两个版本，数量分开统计。补充主机来自官方入口、文档、页面资源、跳转和公开 DNS 核对。例如 [Apple 网络说明](https://support.apple.com/en-us/101555)列出 smoot.apple.com 通配域，[公开 DNS](https://dns.google/resolve?name=api.smoot.apple.com&type=A)可核对 api.smoot.apple.com 的 Apple 别名。这些依据无法证明主机当前一定可用或只供某一业务使用。

## 托管网站与动态节点

| 服务 | 官方资料举例 | 精确版的覆盖范围 |
| --- | --- | --- |
| [Bitbucket](../../Exact/Developer/Bitbucket.list) | [静态站点发布](https://support.atlassian.com/bitbucket-cloud/docs/publishing-a-website-on-bitbucket-cloud/) | 包含 api.bitbucket.org，不覆盖任意 bitbucket.io 站点 |
| [Notion](../../Exact/Productivity/Notion.list) | [Notion Sites](https://www.notion.com/help/notion-sites-availability-and-pricing) | 包含 api.notion.com 和 www.notion.so，不覆盖任意 notion.site 站点 |
| [Hugging Face](../../Exact/AI/HuggingFace.list) | [Spaces 嵌入说明](https://huggingface.co/docs/hub/spaces-embed) | 包含 api.hf.space，不覆盖其他未列出的空间 |
| [GitHub](../../Exact/Developer/GitHub.list) | [Codespaces 端口转发](https://docs.github.com/en/codespaces/developing-in-a-codespace/forwarding-ports-in-your-codespace) | 包含 github.dev，不覆盖动态生成的端口转发子域 |

[Steam 下载](../../Surge/Game/SteamDownload.list)只含 steamcontent.com 后缀。[Valve 内容服务器目录](https://api.steampowered.com/IContentServerDirectoryService/GetServersForSteamPipe/v1/)返回具有地区和负载信息的缓存节点。这里未固定一次查询返回的节点，精确版省略该文件。其他服务也可能依赖未列出的媒体、下载或租户域名。

检查覆盖文件内容、匹配边界、来源表和解析观测。未进行 Surge 真机测试。
