# FlowAtlas

按服务整理的 **Surge 分流规则**。一份主库对应一个能独立打开使用的 App 或网站，每条域名只归一份，并标注作用与收录依据。规则只提供复制引用，不做一键导入或模块。

[在线搜索与复制（Pages）](https://luke-lab666.github.io/FlowAtlas/) · [规则目录](RULES.md) · [组合订阅](ROUTES.md) · [分类表](docs/redesign/CLASSIFICATION.md) · [覆盖矩阵](docs/coverage/MATRIX.md) · [源文件说明](sources/README.md) · [维护](MAINTENANCE.md) · [变更记录](CHANGELOG.md)

---

## 怎么用

1. 打开 [Pages](https://luke-lab666.github.io/FlowAtlas/)，搜索服务名或域名（例如 `ChatGPT`、`哔哩哔哩`、`www.netflix.com`），点「复制引用」，粘进 Surge 配置的 `[Rule]`。
2. 第一次配置：打开 Pages 的「新手推荐」，整段复制。把 `Proxy` 换成你自己的策略名。
3. 发现有域名走了 FINAL：在 Pages 的「反馈」页丢入 Surge 请求记录，按次数列出没被命中的域名，并给出归属建议。全部在本机处理，不上传。

## 两种格式

| 格式 | 文件位置 | 内容 | 什么时候用 |
| --- | --- | --- | --- |
| `DOMAIN-SET` | `Rules/DomainSet/`、`Scenes/DomainSet/` | 纯域名，一行一条，`.` 开头表示包含子域 | 不含 IP 的规则，优先用它，更省内存 |
| `RULE-SET` | `Rules/RuleSet/`、`Scenes/RuleSet/`、`Regions/APNIC/` | 规则行：`DOMAIN`、`DOMAIN-SUFFIX`、带 `no-resolve` 的 `IP-CIDR` | 含 IP 时只能用它 |

同一个 URL 只对应一种格式。引用类型必须和 URL 对应：

```ini
[Rule]
DOMAIN-SET,https://luke-lab666.github.io/FlowAtlas/lists/Rules/DomainSet/AI/ChatGPT.list,Proxy
RULE-SET,https://luke-lab666.github.io/FlowAtlas/lists/Rules/RuleSet/Social/Telegram.list,Proxy
DOMAIN-SET,https://luke-lab666.github.io/FlowAtlas/lists/Scenes/DomainSet/China.list,DIRECT
# 地区 IP：单独一类，加 no-resolve，放在 [Rule] 末尾、FINAL 之前
RULE-SET,https://luke-lab666.github.io/FlowAtlas/lists/Regions/APNIC/CN.list,DIRECT,no-resolve
FINAL,Proxy,dns-failed
```

## 场景聚合

只有固定场景：AI 工具、流媒体、社交、游戏、开发工具、国外常用、国内直连、广告拦截、地区 IP。每份主库只归一个场景，场景之间不重叠，聚合内容等于其主库的并集。推荐引用顺序就是下表顺序，地区 IP 放最后。

<!-- atlas -->
**1060 份主库 · 22 份共享源 · 4324 条规则**。其中 27 份（DNS、NTP、测速、VPN）不进任何场景，只提供主库文件；广告拦截暂不提供。

| 场景 | 主库 | 规则 | RULE-SET | DOMAIN-SET |
| --- | ---: | ---: | --- | --- |
| AI 工具 | 76 | 178 | [AI](Scenes/RuleSet/AI.list) | [AI](Scenes/DomainSet/AI.list) |
| 流媒体 | 84 | 368 | [Streaming](Scenes/RuleSet/Streaming.list) | [Streaming](Scenes/DomainSet/Streaming.list) |
| 社交 | 41 | 227 | [Social](Scenes/RuleSet/Social.list) | 含 IP，只提供 RULE-SET |
| 游戏 | 92 | 256 | [Gaming](Scenes/RuleSet/Gaming.list) | [Gaming](Scenes/DomainSet/Gaming.list) |
| 开发工具 | 120 | 710 | [Developer](Scenes/RuleSet/Developer.list) | [Developer](Scenes/DomainSet/Developer.list) |
| 国外常用 | 346 | 1446 | [Global](Scenes/RuleSet/Global.list) | 含 IP，只提供 RULE-SET |
| 国内直连 | 274 | 931 | [China](Scenes/RuleSet/China.list) | [China](Scenes/DomainSet/China.list) |
<!-- /atlas -->

- 国内服务一律归「国内直连」，用途场景只收海外服务。
- 被多个场景共用的共享源（例如 Google、Apple 多产品共用的资源域）不进场景聚合，需要时单独引用，放在场景聚合前面。
- 细分（目前有 Amazon S3、阿里云 OSS）是主库的子集，要排在主库前面。

## 地区 IP

按 APNIC 官方分配报告每日生成，单独成类，不与域名规则混在一份。

<!-- regions -->
数据来自 [APNIC 分配报告 20261226](https://ftp.apnic.net/stats/apnic/delegated-apnic-20261226)。代码表示登记分配地区，不能据此确定服务器位置。

| 地区代码 | IPv4 网段 | IPv6 网段 | 合并版（v4+v6） |
| --- | ---: | ---: | ---: |
| CN | [5,497](Regions/APNIC/CN-IPv4.list) | [2,016](Regions/APNIC/CN-IPv6.list) | [7,513](Regions/APNIC/CN.list) |
| HK | [2,514](Regions/APNIC/HK-IPv4.list) | [719](Regions/APNIC/HK-IPv6.list) | [3,233](Regions/APNIC/HK.list) |
| MO | [30](Regions/APNIC/MO-IPv4.list) | [11](Regions/APNIC/MO-IPv6.list) | [41](Regions/APNIC/MO.list) |
| TW | [729](Regions/APNIC/TW-IPv4.list) | [311](Regions/APNIC/TW-IPv6.list) | [1,040](Regions/APNIC/TW.list) |
| JP | [3,149](Regions/APNIC/JP-IPv4.list) | [647](Regions/APNIC/JP-IPv6.list) | [3,796](Regions/APNIC/JP.list) |
| KR | [992](Regions/APNIC/KR-IPv4.list) | [137](Regions/APNIC/KR-IPv6.list) | [1,129](Regions/APNIC/KR.list) |
| SG | [1,642](Regions/APNIC/SG-IPv4.list) | [443](Regions/APNIC/SG-IPv6.list) | [2,085](Regions/APNIC/SG.list) |
| AU | [5,590](Regions/APNIC/AU-IPv4.list) | [1,653](Regions/APNIC/AU-IPv6.list) | [7,243](Regions/APNIC/AU.list) |
| 合计 | 20,143 | 5,937 | 26,080 |
<!-- /regions -->

## 旧地址

v3.0.0 及以前发布的 888 个地址（`Surge/`、`Specific/`、`Bundles/`、`Regions/`）全部保留，命中内容与 v3.0.0 一致，由新的源文件自动生成并在测试中逐个核对。旧目录见 [CATALOG.md](CATALOG.md)、[SPECIFIC.md](SPECIFIC.md)、[BUNDLES.md](BUNDLES.md)。新配置建议改用新地址。

## 数据从哪来

- 人只改 [sources/](sources/)：每个服务一份 JSON，每条规则写明作用、来源和 HTTPS 依据链接。所有 `.list`、两种格式和 Pages 数据都由 `tools/` 自动生成，禁止手改生成物。
- 上游覆盖对照：[blackmatrix7](https://github.com/blackmatrix7/ios_rule_script)（GPL-2.0）、[Loyalsoldier](https://github.com/Loyalsoldier/surge-rules)（GPL-3.0）、[ACL4SSR](https://github.com/ACL4SSR/ACL4SSR)（CC BY-SA 4.0）。只借鉴覆盖范围，不复制上游清单；补缺逐条写明第一方依据，拿不准的列在[待确认清单](sources/coverage/pending.json)。
- 官方 IP：APNIC、Telegram、Google、OpenAI 公布的数据，每日自动同步。

## 本地工具

```bash
python3 tools/atlas.py build                 # 由 sources/ 生成全部规则文件
python3 tools/build.py --refresh             # 生成旧版聚合与目录、README 统计
python3 -m unittest discover -s tools        # 全部测试
python3 tools/compat.py                      # 核对 888 个旧地址命中不变
python3 tools/coverage.py --fetch --write    # 拉取上游并生成覆盖矩阵
python3 tools/feedback.py requests.json      # 本地分析 Surge 请求记录
python3 tools/build_pages.py --output _site  # 构建 Pages
```

只用 Python 标准库。许可见 [LICENSE](LICENSE)。
