# v1.0.0 发布核验

本版沿用[第十一阶段](AUDIT-11.md)的规则内容与订阅路径。以下数据只对应本次发布。主库、精确版和细分版有重叠，分开计数。

| 目录 | 文件 | 文件内条目 | 匹配类型 |
| --- | ---: | ---: | --- |
| [主库](CATALOG.md) | 682 | 2,067 | DOMAIN、DOMAIN-SUFFIX |
| [精确版](EXACT.md) | 681 | 2,359 | DOMAIN |
| [细分版](SPECIFIC.md) | 355 | 505 | DOMAIN |
| [地区 IP](CATALOG.md#apnic) | 16 | 26,086 | IP-CIDR、IP-CIDR6 |

## Surge 语法

根据 [Surge 规则集手册](https://manual.nssurge.com/rules/ruleset.html)，外部规则集与内联规则集共用逐行语法。每份文件都是纯文本，每行仅含类型和匹配值。仓库不提供策略或完整配置。

本次使用 [Surge 官方配置校验服务](https://manual.nssurge.com/tools/profile-validation.html)，校验前后返回的解析器版本均为 `6012000`。仅使用已公开的规则和临时测试配置，未提交用户配置。

1. 先用不存在的规则类型 `INVALID-TYPE` 验证错误能被检出。服务返回无效，并定位到对应行。
2. 将每个文件原文放入独立的内联规则集，在临时配置中逐一引用。受单次请求大小限制，按 500、192、500、500、42 份分批提交。5 批均返回有效，共 31,017 行，包含各版本间的重复项。
3. 单独校验所有 1,734 条外部规则集 URL 引用，结果有效。官方服务只检查引用语法，不会下载外部文件。

## 订阅与匹配

从三个目录逐行核对文件名与原文链接，逐一下载 main 分支的 1,734 份原文。全部直接返回 HTTP 200，内容与本地文件逐字节一致。后续 main 可能更新，固定版本见[发布页](https://github.com/Luke-Lab666/FlowAtlas/releases/tag/v1.0.0)。

依据 [域名匹配语义](https://manual.nssurge.com/rules/domain.html) 在本地模拟自身、大写、末尾根点、一层和多层子域、缺少分隔点及追加其他后缀的输入，34,517 项边界检查通过。另测了主库与细分的先后顺序，以及 [IP 规则](https://manual.nssurge.com/rules/ip.html) 的 IPv4、IPv6 命中与未命中样例。五个规则包均逐文件回读并生成 SHA-256 摘要。

## 已知限制

- 尚未在 Surge iOS 或 Mac 客户端验证外部规则集导入、更新或实际流量命中。[真机测试表](MAINTENANCE.md#surge-真机验证)保留未测状态。
- [四个有官方依据的主机](AUDIT-11.md#仍在官方资料中的未解析主机)在复核时未取得 DNS 地址，继续保留。订阅文件可下载不能证明每个业务主机都可用。
- 主库全部规则均有来源记录，因此本版 Surge-Sourced.zip 和 Surge-Rules.zip 内容相同。Steam 下载节点使用动态子域，精确版未列该文件。
- APNIC 文件记录地址分配地区，不能确定实际服务器位置。详见[数据说明](Regions/README.md)。
