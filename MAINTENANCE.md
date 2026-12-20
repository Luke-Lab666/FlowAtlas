# 维护与验证

在仓库根目录使用 Python 3.11 或更新版本，工具只依赖标准库。

## GitHub 自动检查

[FlowAtlas checks](https://github.com/Luke-Lab666/FlowAtlas/actions/workflows/check.yml) 在推送到 main 时运行离线测试、打包和文件摘要核对。每周一 UTC 04:17（北京时间 12:17）及手动触发时还会检查 DNS 和 APNIC 最新报告。计划任务可能因 GitHub 排队延迟。

工作流仅读取公开仓库，无写入权限。打开相应运行日志中的 `Report DNS observations` 和 `Compare latest APNIC report` 可查看异常主机和发生变化的地区文件。流程成功表示检查完成，仍可能有需要人工核实的记录。不会自动修改仓库或发布版本。

## 离线检查与打包

```sh
python3 -m unittest discover -s tools -v
python3 tools/build.py --output dist
```

打包前检查域名格式、重复与父域覆盖、来源索引、待补证清单、地区文件摘要、地址族及网段重叠。输出文件位于 `dist/`，附带 `SHA256SUMS`。每个压缩包都经过逐文件回读。

| 文件 | 内容 |
| --- | --- |
| Surge-Rules.zip | 主库域名规则，含待补证项 |
| Surge-Sourced.zip | 主库中有来源记录的域名规则 |
| Surge-Specific.zip | 可选的精确主机规则，独立于上述两个包 |
| Surge-APNIC.zip | 分地区、分地址族的 IP 规则 |

修改域名规则时，同步维护 [来源索引](SOURCES.md) 或 [待补证清单](REVIEW.md#待补证)。运行 `python3 tools/build.py --refresh` 更新 README 数量和 [规则文件目录](CATALOG.md)。新增分类时先在 README 增加分类示例行。若来源表使用“服务名 · 文件名”作为链接文字，文件目录会沿用这个名称。文件名省略 .list，同一文件在各行使用相同名称。

新增细分文件时，同步更新 [细分目录](SPECIFIC.md)。每份文件在表中占一行，依次填写细分文件、主库原文件、按文件顺序列出的主机、官方依据和原文链接。每个主机必须是原文件中有来源记录的后缀下的具体子域，或该文件已在来源索引中登记的精确主机。禁止复制整份原文件、跨文件归类、重复收录同一细分主机、附加策略字段或写入后缀规则。资料内容和主机用途需要人工核对。

## 在线复核

```sh
mkdir -p dist
python3 tools/dns_report.py --csv dns-report.csv --samples-csv dist/samples.csv
python3 tools/regions.py --latest
```

域名检查命令通过本机 DNS 解析器查询主库和细分文件中的公开域名，不访问网站。两处相同的精确主机只查询一次，报告保留主库路径。细分目录列出对应关系。未取得地址时重试一次。结果只表示该解析器在检查时的观测。后缀根域没有地址时，子域仍可能有效。精确主机连续未解析时，请核实官方资料和业务请求，再决定是否变更。检查不会自动删除规则。

[子域样本表](tools/dns_samples.csv)每行记录一个主库后缀、一个具体子域和一个资料链接。每个后缀最多一个样本。工具会检查子域边界和引用格式，在线检查只查询 DNS，不访问链接。若样本已在可选规则中，会复用查询结果。样本不计入主库、细分规则和规则包。日志中的“样本”行和单独的 CSV 会同时展示根域及子域的结果。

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

当前仅完成离线检查和 DNS 查询。以下记录留待 Surge 客户端测试。记录平台、Surge 版本、命中的文件、覆盖冲突和测试日期。测试用例只说明匹配范围。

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
