# Surge 检索、规则组合与订阅兼容性复查

复查日期为 2026-12-21。对照基线为 [v2.1.1](https://github.com/Luke-Lab666/FlowAtlas/tree/e7f82636a3)。所有测试使用公开规则与合成输入。

## 覆盖和顺序

基线共 32 个聚合包。仅计算共同来源能找到 28 对交集。按发布规则重新计算后有 41 对，额外 13 对由根后缀等引入。加入五个精细版和 Apple-CDN 后有 38 个包、58 对交集。完整表见 [BUNDLES.md](../../BUNDLES.md#聚合包交集)。

| 在前的包 | 在后的包 | 后者被覆盖 | 用于试排的输入 |
| --- | --- | ---: | --- |
| Google | Gemini | 16/23 | gemini.google.com |
| Google | YouTube | 10/23 | youtubei.googleapis.com |
| GitHub | AI-Global | 2/144 | copilot-proxy.githubusercontent.com |
| Microsoft | AI-Global | 7/144 | production-copilot-host.webpubsub.azure.com |

按 [Surge 默认规则顺序](https://manual.nssurge.com/rules/overview.html)，首次匹配决定策略。不同策略时优先放置专用规则。精细版不在主库之外扩大根后缀，仍可能存在共同来源和主库已有的共享平台后缀。

## 检索与迁移

审计版页面将子串结果显示为命中。对基线中 4,265 个不同域名值回归，发现 865 项文件误命中和 188 项行选择错误。修复后同一回归集未发现这两类错误。当前测试从构建目录动态抽取所有域名做匹配检查，不使用固定白名单。

模拟仅涉及已选目标域名和 IP，不含模块、HTTP Host、TLS SNI、GEOIP、进程、DNS 和策略组解析。即使规则行通过语法检查，也应验证外部文件是否成功更新，并结合真实服务复测。

## Apple 与 DNS

Apple 五个新增主机为 testflight 的 beta.itunes.apple.com、news-assets.apple.com、findmy.apple.com 与两个 Apple Pay 网关，来源记录在 [SOURCES.md](../../SOURCES.md)。Apple-CDN 只抽取三项现有静态资源，避免接管账户和更新。Apple 的 [企业网络清单](https://support.apple.com/zh-cn/101555) 将 cls-iosclient 与 cls-ingest 列为课业服务，主库维持该分类。APNs 细分只有域名，如需专用网段请使用 [Push](../../Surge/Apple/Push.list)。

基线主库和细分去重后检查了 4,247 个 DNS 目标、116 个公开子域样本，并复查聚合独有的 18 个域名值。对于 mtyun.com，解析器的地址结果不一致，同名 SOA 仍存在，保留后缀。另将六个双解析器复核未取到地址的精确主机加入状态标注。无地址不等于服务停用，DNS 查询也不能证明全部子域的归属。后续复查应参考厂商文档和真实业务请求。
