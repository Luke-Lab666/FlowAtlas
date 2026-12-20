# 维护与验证

在仓库根目录使用 Python 3.11 或更新版本，工具只依赖标准库。

## GitHub 自动检查

[FlowAtlas checks](https://github.com/Luke-Lab666/FlowAtlas/actions/workflows/check.yml) 在推送到 main 时运行离线测试、打包和文件摘要核对。每周一 UTC 04:17（北京时间 12:17）及手动触发时还会检查 DNS 和 APNIC 最新报告。在 main 分支手动触发还会逐份比对线上订阅文件。计划任务可能因 GitHub 排队延迟。

检查工作流仅读取公开仓库，无写入权限。打开相应运行日志中的 `Report DNS observations` 和 `Compare latest APNIC report` 可查看异常主机和发生变化的地区文件。流程成功表示检查完成，仍可能有需要人工核实的记录。不会自动修改仓库或发布版本。

### 发布草稿附件

[Package release draft](https://github.com/Luke-Lab666/FlowAtlas/actions/workflows/draft.yml) 是独立的手动工作流。先建立空的发布草稿，使用形如 `v1.0.0` 的标签，将目标设为 main 当前提交的完整 SHA。再从 main 手动运行，填入草稿的数字 ID。可以用 `gh api repos/Luke-Lab666/FlowAtlas/releases --jq '.[] | select(.draft) | [.id,.tag_name,.target_commitish]'` 核对。

该任务需要仓库内容写入权限，只有上传步骤显式使用临时令牌。任务重新运行测试和构建，核对草稿状态、目标提交和附件数量后，上传下列五个规则包及 SHA256SUMS。不会覆盖已有附件或发布草稿。发布前核对附件摘要与目标提交，并确认在线检查结果。

## 离线检查与打包

```sh
python3 -m unittest discover -s tools -v
python3 tools/build.py --output dist
python3 tools/audit.py --csv dist/coverage.csv
(cd dist && sha256sum --check SHA256SUMS)
```

打包前检查目录与原文链接是否一一对应、文件编码与换行、域名格式、重复与父域覆盖、来源索引、待补证清单、地区文件摘要、地址族及网段重叠。输出文件位于 `dist/`，附带 `SHA256SUMS`。每个压缩包都经过逐文件回读。

| 文件 | 内容 |
| --- | --- |
| Surge-Rules.zip | 主库域名规则 |
| Surge-Sourced.zip | 主库中有来源记录的域名规则 |
| Surge-Exact.zip | [精确版](EXACT.md)，按服务汇总已核对的具体主机，全部使用 DOMAIN |
| Surge-Specific.zip | 可选的精确主机规则，独立于上述两个包 |
| Surge-APNIC.zip | 分地区、分地址族的 IP 规则 |

覆盖表按域名列出主库、细分与精确版文件。细分或精确版列为空表示该版本没有单列这个主机。每个域名只计一次。边界测试和归属检查由单元测试同时执行，报告不访问网络。

修改主库时同步维护[来源索引](SOURCES.md)。核对链接放在对应表格行内，或放在该表所属的二级标题中。新增规则应有可核对的业务依据。仍待核实的候选可在[复核记录](REVIEW.md#待补证)保留说明，避免进入发布文件。运行 `python3 tools/build.py --refresh` 更新 README 数量和 [规则文件目录](CATALOG.md)。新增分类时先在 README 增加分类示例行。若来源表使用“服务名 · 文件名”作为链接文字，文件目录会沿用这个名称。文件名省略 .list，同一文件在各行使用相同名称。

新增细分文件时，同步更新 [细分目录](SPECIFIC.md)。每份文件在表中占一行，依次填写细分文件、主库原文件、按文件顺序列出的主机、官方依据和原文链接。每个主机必须是原文件中有来源记录的后缀下的具体子域，或该文件已在来源索引中登记的精确主机。禁止复制整份原文件、跨文件归类、重复收录同一细分主机、附加策略字段或写入后缀规则。资料内容和主机用途需要人工核对。

### 精确版维护

精确版沿用主库相对路径，单独放在 Exact 目录。生成器先收录主库已补证的精确主机，再合并细分主机和[补充主机表](tools/exact_hosts.csv)。不自动把后缀转换成根域，不生成空文件。

新增补充主机时填写主库文件路径、主机和 HTTPS 核对链接。主机必须落在该文件已有来源的后缀下，可以是根域本身。重复、未补证、跨文件或没有出处的输入会导致构建失败。如果主机已移到主库精确规则或细分目录，请移除对应的补充行。

运行 `python3 tools/build.py --refresh --output dist` 更新精确版、目录与规则包。直接编辑 Exact 下的文件会在下次生成时被覆盖。遇到不再生成的旧文件时，工具会提示核对，避免旧内容继续留在目录中。运行不带 `--refresh` 的构建命令可检查生成结果是否一致。

## 在线复核

```sh
mkdir -p dist
python3 tools/verify_links.py --online --csv dist/links.csv
python3 tools/dns_report.py --csv dns-report.csv --samples-csv dist/samples.csv
python3 tools/regions.py --latest
```

订阅核对只读取本仓库 main 分支的原文链接，不跟随跳转。HTTP 状态必须为 200，内容须与本地文件逐字节相同。连续三次未通过会记录异常，命令以非零状态结束。发布前请确认本地规则已推送到 main。遇到差异时，先核对提交是否相同，再排查缓存或网络错误。省略 `--online` 和 `--csv` 可只核对本地目录。

域名检查命令通过本机 DNS 解析器查询主库、细分文件和精确版的公开域名，不访问网站。同一域名只查询一次，报告依次优先保留主库、细分、精确版路径。细分目录列出对应关系。未取得地址时重试一次。结果只表示该解析器在检查时的观测。后缀根域没有地址时，子域仍可能有效。精确主机连续未解析时，请核实官方资料和业务请求，再决定是否变更。检查不会自动删除规则。

[子域样本表](tools/dns_samples.csv)每行记录一个主库后缀、一个具体子域和一个资料链接。每个后缀最多一个样本。工具会检查子域边界和引用格式，在线检查只查询 DNS，不访问链接。若样本已在可选规则中，会复用查询结果。样本本身不新增规则。同名主机若另有规则依据，可同时出现在精确版。日志中的“样本”行和单独的 CSV 会同时展示根域及子域的结果。

地区检查命令将 APNIC 最新报告生成的候选文件与仓库快照比较，不改动文件。更新时可以用以下命令下载并保留原始报告，然后从同一份报告生成规则。

```sh
mkdir -p dist
curl --fail --location https://ftp.apnic.net/stats/apnic/delegated-apnic-latest -o dist/delegated-apnic
python3 tools/regions.py --source dist/delegated-apnic --write
python3 tools/build.py --refresh --output dist
git diff --stat
```

复现现有版本时，使用 [清单](Regions/APNIC/manifest.json) 中记录的原始报告和 SHA-256 摘要。若源站调整归档目录，可按快照编号查找相应年份。发布前核对地区范围和变化量，在 [变更记录](CHANGELOG.md) 写明变动。回退时从对应历史提交恢复规则、清单和说明，再重新检查。

### 图标对照

运行 `python3 tools/verify_assets.py` 单独复查[第九阶段的 Hulu 和 Netflix 图标](AUDIT-9.md#图标对照)。脚本只下载表中对应的公开资源，拒绝跳转，检查文件头和大小，再逐字节比较同组文件。网络错误或差异会返回非零退出码，需重新核对原站引用。相同的资源只能证明主机关联，不能确认请求频率和整个后缀的用途。

## Surge 真机验证

[官方解析器检查和原文比对](AUDIT-12.md)无法验证客户端的实际行为。以下记录留待 Surge 客户端测试。记录平台、Surge 版本、命中的文件、覆盖冲突和测试日期。测试用例只说明匹配范围。

| 输入 | 预期匹配 | 真机结果 |
| --- | --- | --- |
| api.hf.space（仅精确版） | Exact/AI/HuggingFace.list | 未测 |
| tenant.hf.space（仅精确版） | 不命中 Hugging Face | 未测 |
| www.notion.so（仅精确版） | Exact/Productivity/Notion.list | 未测 |
| tenant.notion.site（仅精确版） | 不命中 Notion | 未测 |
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
| gamejoin.roblox.com（细分在前） | Specific/Game/RobloxJoin.list | 未测 |
| gamejoin.roblox.com（原文件在前） | Surge/Game/Roblox.list | 未测 |
| www.roblox.com（细分在前） | Surge/Game/Roblox.list | 未测 |
| osrecovery.apple.com（细分在前） | Specific/Apple/SystemRecovery.list | 未测 |
| drive.usercontent.google.com（细分在前） | Specific/Google/DriveDownload.list | 未测 |
| drive.usercontent.google.com（原文件在前） | Surge/Google/Drive.list | 未测 |
| drive-data-export.usercontent.google.com（细分在前） | Specific/Google/DriveExport.list | 未测 |
| msedge.b.dl.delivery.mp.microsoft.com（细分在前） | Specific/Microsoft/EdgeDelivery.list | 未测 |
| music.amazon.com | Music/AmazonMusic.list | 未测 |
| 1.0.1.1 | CN-IPv4.list | 未测 |
| 2001:250::1 | CN-IPv6.list | 未测 |
