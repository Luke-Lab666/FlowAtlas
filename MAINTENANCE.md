# 维护与验证

在仓库根目录使用 Python 3.9 或更新版本（推荐 3.11+），Python 工具只依赖标准库。网页 IP 搜索的回归测试使用 Node.js 内置模块，本地未安装时跳过该项，Pages 部署前会运行。

## GitHub 自动检查

[FlowAtlas checks](https://github.com/Luke-Lab666/FlowAtlas/actions/workflows/check.yml) 在推送或 PR 到 main 时运行离线测试、归属与边界检查、打包和文件摘要核对；手动触发时还会依次检查线上订阅文件、Telegram 官方 CIDR、DoH 解析观测与 APNIC 最新报告。该工作流仅读取公开仓库，无写入权限。

### 每日自动更新与上游巡检

[FlowAtlas auto-update](https://github.com/Luke-Lab666/FlowAtlas/actions/workflows/auto-update.yml) 每天 UTC 20:23（北京时间次日 04:23）自动运行，也支持手动触发：

1. **官方机器可读源自动同步**：自动拉取 APNIC 8 地区最新分配报告（`tools/regions.py --latest --write`）与 Telegram 官方 CIDR 清单（`tools/service_ips.py --service telegram --latest --write`，同步更新 `SOURCES.md`）。仅当有实质变动且完整通过 `build.py --refresh`、全部单元测试、`audit.py` 边界审计、压缩包 `SHA256SUMS` 与 `build_pages.py` 校验后，才提交到 `main`，并通过可复用工作流 `pages.yml`（`workflow_call`）自动重建、部署并逐字节核对全部 Pages 镜像。
2. **第一方上游变动监测**　每日核对 APNs、GitHub Actions 与 Antigravity 来源。周一或手动勾选 check_dns 时增加全库 DoH 检查。任一上游不可用时不覆盖或关闭跟踪提醒，完整复查没有差异时才自动关闭。精确主机未返回地址时应区分未解析、解析器故障与官方文档仍保留的入口。新增人工核对提示写入 tools/dns_review.json，恢复时移除对应记录。

### 发布草稿附件

[Package release draft](https://github.com/Luke-Lab666/FlowAtlas/actions/workflows/draft.yml) 是独立的手动工作流。先建立空的发布草稿，使用形如 `v1.1.0` 的标签，将目标设为 main 当前提交的完整 SHA。再从 main 手动运行，填入草稿的数字 ID。可以用 `gh api repos/Luke-Lab666/FlowAtlas/releases --jq '.[] | select(.draft) | [.id,.tag_name,.target_commitish]'` 核对。

该任务需要仓库内容写入权限，只有上传步骤显式使用临时令牌。任务重新运行测试、边界审计和构建，核对草稿状态、目标提交和附件数量后，上传下列五个规则包及 `SHA256SUMS`（共 6 个附件）。不会覆盖已有附件或发布草稿。发布前核对附件摘要与目标提交，并确认在线检查结果。

### GitHub Pages 站点构建

[Deploy FlowAtlas Pages](https://github.com/Luke-Lab666/FlowAtlas/actions/workflows/pages.yml) 在推送到 main 或手动触发时运行全量单元测试、边界检查、构建及摘要验证，再运行 `python3 tools/build_pages.py --output _site`，将静态检索页部署至 GitHub Pages（产物目录 `_site/` 已加入 `.gitignore`，不提交到仓库）。部署完成后逐份比对镜像内容。

构建器先写入临时目录。目标须为空、新路径或本工具生成且内容未更改的目录。旧版未标记的输出目录请先另行保存。仓库内仅允许输出到 `_site` 或 `dist/` 下的独立子目录。站点版本取自 CHANGELOG 首个版本标题，Git 提交单独显示。

本地预览命令如下。

```sh
python3 tools/build_pages.py --output _site
python3 -m http.server 8765 --bind 127.0.0.1 --directory _site
```

## 离线检查与打包

```sh
python3 -m unittest discover -s tools -v
python3 tools/build.py --output dist
python3 tools/audit.py --csv dist/coverage.csv
(cd dist && sha256sum --check SHA256SUMS)
```

打包前检查目录与原文链接是否一一对应、文件编码与换行、域名与服务 IP 格式、重复与父域/网段重叠、来源索引、待补证清单、聚合包一致性、地区文件摘要、地址族及网段重叠。输出文件位于 `dist/`，附带 `SHA256SUMS`。每个压缩包都经过逐文件回读。

| 文件 | 内容 |
| --- | --- |
| Surge-Rules.zip | 主库原子规则（域名与带 `no-resolve` 的第一方服务 IP） |
| Surge-Bundles.zip | [聚合版 RULE-SET](BUNDLES.md)（生态全家桶与业务聚合） |
| Surge-DomainSet.zip | [聚合版 DOMAIN-SET](BUNDLES.md)（纯域名聚合包的 Surge 原生高效格式） |
| Surge-Specific.zip | 可选业务细分规则，独立于上述规则包 |
| Surge-APNIC.zip | 分地区、分地址族及 v4+v6 合并版 IP 规则 |

覆盖表按域名列出主库与细分文件。细分列为空表示该版本没有单列这个主机。每个域名只计一次。边界测试、服务 IP 边界测试、聚合包一致性与归属检查由单元测试同时执行，报告不访问网络。

修改主库时同步维护[来源索引](SOURCES.md)。核对链接放在对应表格行内，或放在该表所属的二级标题中（`###` 子标题沿用所属 `##` 来源）。新增规则应有可核对的第一方依据。仍待核实的候选可在[复核记录](REVIEW.md#待补证)保留说明，避免进入发布文件。运行 `python3 tools/build.py --refresh` 同步更新 `README.md`、[规则文件目录](CATALOG.md)、[聚合规则目录](BUNDLES.md) 与 `Bundles/`。新增分类时先在 README 增加分类示例行。若来源表使用“服务名 · 文件名”作为链接文字，文件目录会沿用这个名称。文件名省略 .list，同一文件在各行使用相同名称。

新增细分文件时，同步更新 [细分目录](SPECIFIC.md)。每份文件在表中占一行，依次填写细分模块、所属主库原文件、按文件顺序列出的规则范围（支持精确主机、`*.后缀` 与服务 IP 网段）、官方依据和原文链接。每条规则必须被原文件中已补证的规则覆盖。禁止复制整份原文件、跨文件归类、重复收录同一细分规则或附加策略字段。资料内容和模块边界需要人工核对。

### 聚合规则包维护

聚合规则包由 [tools/bundles.json](tools/bundles.json) 声明，通过 `tools/bundles.py` 从主库已补证规则编译生成：

- 同一聚合包内自动去重、吸收已被同包后缀覆盖的冗余主机，并按规则类型稳定排序。
- 纯域名聚合包同时生成 `Bundles/RuleSet/<Name>.list` 与 `Bundles/DomainSet/<Name>.list`。
- 包含服务 IP 规则的聚合包（如 `Apple`、`Telegram`、`Social-Global`、`Network-DNS`）仅生成 `Bundles/RuleSet/<Name>.list`，避免在 Surge 中误用 `DOMAIN-SET` 导致丢失 IP 规则。
- 直接编辑 `Bundles/` 下的文件会在下次 `--refresh` 时被覆盖；调整聚合范围请修改 `tools/bundles.json`。

运行 `python3 tools/build.py --refresh --output dist` 更新聚合版、目录与规则包。运行不带 `--refresh` 的构建命令可检查生成结果是否一致。

## 在线复核

DoH 报告分别显示 NXDOMAIN、无地址记录及解析异常。后缀的活区标识须由对应名称的 SOA 应答确认。

```sh
mkdir -p dist
python3 tools/verify_links.py --online --csv dist/links.csv
python3 tools/verify_links.py --pages --csv dist/pages.csv
python3 tools/service_ips.py --service telegram --latest
python3 tools/dns_report.py --doh google --csv dns-report.csv --samples-csv dist/samples.csv
python3 tools/regions.py --latest
```

订阅核对读取本仓库 main 分支的原文链接或 Pages 镜像，遵循 HTTPS_PROXY 和 NO_PROXY 设置（直连时复用 HTTPS 长连接，所有请求均拒绝跳转）。HTTP 状态必须为 200，内容须与本地文件逐字节相同。连续三次未通过会记录异常，命令以非零状态结束。发布前请确认本地规则已推送到 main。不带参数运行可只核对本地目录。

官方服务 IP 核对命令直接读取第一方公布的 CIDR（如 `https://core.telegram.org/resources/cidr.txt`），与主库比对差异；确认变更后附加 `--write` 会同时写回目标文件并同步更新 `SOURCES.md`，再执行 `python3 tools/build.py --refresh`。

域名检查命令支持默认本机解析器或 `--doh google` / `--doh cloudflare`（DoH JSON API，规避本地 DNS 污染并区分后缀根域“活区无 A/AAAA”与 `NXDOMAIN`）。查询范围自动排除 IP 规则，同一域名只查询一次。结果只表示检查时的观测，不会自动删除规则。

[子域样本表](tools/dns_samples.csv)每行记录一个主库后缀、一个具体子域和一个资料链接。每个后缀最多一个样本。工具会检查子域边界和引用格式，在线检查只查询 DNS，不访问链接。

地区检查命令将 APNIC 最新报告生成的候选文件与仓库快照比较，不改动文件。更新时可以用以下命令下载并保留原始报告，然后从同一份报告生成分协议及合并规则：

```sh
mkdir -p dist
curl --fail --location https://ftp.apnic.net/stats/apnic/delegated-apnic-latest -o dist/delegated-apnic
python3 tools/regions.py --source dist/delegated-apnic --write
python3 tools/build.py --refresh --output dist
git diff --stat
```

ARIN 和 RIPE 的序列号原样保留，另记报告结束日期。以下命令使用独立输出目录。复现时可用 `--source` 指向保存的原始文件，并核对清单摘要。

```sh
python3 tools/regions.py --latest --registry arin --codes US,CA --output dist/ARIN --write
python3 tools/regions.py --latest --registry ripe --codes GB,DE,NL --output dist/RIPE --write
```

### 图标对照

运行 `python3 tools/verify_assets.py` 单独复查[第九阶段的 Hulu 和 Netflix 图标](docs/audits/AUDIT-9.md#图标对照)。脚本只下载表中对应的公开资源，拒绝跳转，检查文件头和大小，再逐字节比较同组文件。

## 本地 Surge 抓包回放（零第三方依赖）

在日常使用 Surge Mac / iOS 后，可从 Surge 导出最近请求记录（支持 Surge HTTP API `/v1/requests/recent` 的 JSON、JSONL、CSV 或纯文本主机列表），在本地完全离线回放分析（**切勿提交个人抓包日志到仓库**）：

```sh
python3 tools/surge_trace.py /path/to/recent.json --top 30 --csv dist/missed.csv
```

脚本会调用 `audit.py` 的匹配逻辑，输出：
1. 总体命中率与未命中高频目标（直接作为第一手补全候选）；
2. **同应用分裂告警**（同一进程内部分域名命中、部分漏网，便于核对缺失主机）；
3. 规则文件命中排行与 `--unused` 零命中统计。

回放结果分别统计服务、地区、本地或特殊地址和未命中请求。服务命中率按服务命中数除以总请求数计算。

## Surge 真机验证

[官方解析器检查和原文比对](docs/audits/AUDIT-12.md)无法验证客户端的实际行为。以下记录留待 Surge 客户端测试。记录平台、Surge 版本、命中的文件、覆盖冲突和测试日期。测试用例只说明匹配范围。

| 输入 | 预期匹配 | 真机结果 |
| --- | --- | --- |
| cdn-0.nflximg.com | Media/Netflix.list | 未测 |
| other.nflximg.com | 不命中 Netflix | 未测 |
| assets.huluim.com | Media/Hulu.list | 未测 |
| other.huluim.com | 不命中 Hulu | 未测 |
| jtvnw.twitchcdn.net | Media/Twitch.list | 未测 |
| other.twitchcdn.net | 不命中 Twitch | 未测 |
| www-apple-com.translate.goog | Google/Translate.list | 未测 |
| ws.chatgpt.com | AI/ChatGPT.list | 未测 |
| examplechatgpt.com | 不命中 ChatGPT | 未测 |
| prod-static.disney-plus.net | Media/DisneyShared.list | 未测 |
| gamejoin.roblox.com（细分在前） | Specific/Game/RobloxGameplay.list | 未测 |
| gamejoin.roblox.com（原文件在前） | Surge/Game/Roblox.list | 未测 |
| www.roblox.com（细分在前） | Surge/Game/Roblox.list | 未测 |
| osrecovery.apple.com（细分在前） | Specific/Apple/UpdateCatalog.list | 未测 |
| drive.usercontent.google.com（细分在前） | Specific/Google/DriveDownload.list | 未测 |
| drive.usercontent.google.com（原文件在前） | Surge/Google/Drive.list | 未测 |
| drive-data-export.usercontent.google.com（细分在前） | Specific/Google/DriveDownload.list | 未测 |
| msedge.b.dl.delivery.mp.microsoft.com（细分在前） | Specific/Microsoft/EdgeDelivery.list | 未测 |
| music.amazon.com | Music/AmazonMusic.list | 未测 |
| 1.0.1.1 | Regions/APNIC/CN.list | 未测 |
| 2001:250::1 | Regions/APNIC/CN.list | 未测 |
| 149.154.167.50（Telegram DC 裸 IP） | Bundles/RuleSet/Telegram.list | 未测 |
| ChatGPT / Claude 全流程（登出→登录→对话→上传） | Bundles/DomainSet/OpenAI.list、Claude.list | 未测 |
| Disney+ / Netflix / YouTube 起播与 CDN 命中 | Bundles/DomainSet/Streaming-Global.list | 未测 |
| 淘宝 / 京东 / 美团 / 12306 App 打开与下单页 | Bundles/DomainSet/China-Direct.list | 未测 |
| 裸域访问（google.com / airbnb.com / jd.com / 12306.cn / baidu.com） | 对应服务规则首跳命中 | 未测 |

## 编译范围与配置生成器

- 在 tools/bundles.json 的聚合定义中启用 `scoped` 时，构建会以相同 includes 和 excludes 生成同名精细版，不继承 promote_suffixes。可用 select_domains 从已有文件提取跨服务的已补证子集。选择项必须精确对应来源条目，禁止同时扩展根后缀。
- 编译后的覆盖关系按两个方向统计。A 在前时，B 中能被 A 单条规则完整包含的条目数记录在 bCovered。一个域名的精确规则不包含其同名后缀。网站按用户已选顺序再次计算第一条完全覆盖它的规则，数量不代表流量占比。
- 新增根后缀前应解释服务边界、举出正反样本，并检查在 BUNDLES.md 中新增的交叉覆盖。禁止直接把多租户平台的根域视作某一租户的独占资源。优先用具体主机或选择精细版。
- tools/test_planner.py 通过 Node 运行网站匹配与生成代码，遍历当前主库、细分与聚合条目。检查不同顺序、域名边界、CIDR、策略名及 URL 格式。变更 UI 时另在桌面与移动端试用四个组合，使用 Surge Mac 的 --check 验证片段所在配置的语法，并独立核查列表内容。
- 网站内的旧规则对照只读取可识别的精确域名、后缀、CIDR 及纯域名行，不请求远程订阅。按单条完整包含判断，无法将多个碎片拼为更大的网段。请保留未被确认覆盖的现有规则和其他类型规则。

## v3 版本对照与本地回放

- tools/history.py 读取本地 Git 树，按有效行做集合差异。完整检出提供 v2.2.0 的 APNIC 更新快照与 v2.1.1 两个网站基线。源码压缩包或浅克隆缺失历史时，网站保留当前目录，不生成虚构的差异。增加对照版本时更新 BASELINES 并核实完整提交。
- 在本机运行 `python3 tools/surge_trace.py recent.json --before a.conf --after b.conf --report local.json` 对比片段。指定 `--base` 可让旧规则使用本地 Git 历史。省略 --before 时比较日志的策略字段，实际节点名不一定等于策略组名。报告文件需为新文件，包含目标主机及策略，请勿提交。
- 每日流程从官方数据生成 Google 与 ChatGPT 语音的可选地址包。只有地址变化才更新快照。当两份 Google 清单不同批、地址不完整、语音地址变为网段或数量异常时停止自动写入。手动刷新可运行 `python3 tools/google_ip.py --write`、`python3 tools/voice_ip.py --write` 和 `python3 tools/build.py --refresh`。主库和纯域名包均不继承这些地址。
- 定期检查用 `python3 tools/boundaries.py --online` 比对官方 Google 搜索后缀和公共后缀。复核名单及边界说明在 tools/shared_domains.json。定期运行 `python3 tools/dns_report.py --doh google --confirm`，覆盖额外升格域名，异常时由 Cloudflare 复核。解析结果不一致不会自动删除规则。
- 生成器、命令行使用同一套模拟逻辑。支持域名、关键词、后缀、CIDR、已知 FlowAtlas 文件和普通 FINAL。未启用远程配置执行。缺少的自定义规则和附加条件只能作为未知项处理。尚未提供同一机器在网络、进程、脚本和策略组状态改变时的完整仿真。
