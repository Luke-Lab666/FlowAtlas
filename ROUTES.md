# Surge 组合订阅

适用于多个服务使用同一策略的配置。使用 RULE-SET 引用，按需添加 extended-matching。IP 行均带 no-resolve。各表由 [组合清单](sources/routes.json) 随主库重新生成。

| 文件 | 规则数 | 范围与顺序 | 链接 |
| --- | ---: | --- | --- |
| [Apple-Store](Routes/RuleSet/Apple-Store.list) | 17 | App Store 与学校作业。TestFlight 仍可独立分流。 | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Routes/RuleSet/Apple-Store.list) |
| [Apple-TV-News](Routes/RuleSet/Apple-TV-News.list) | 13 | Apple TV 与 Apple News，不含音乐专表。 | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Routes/RuleSet/Apple-TV-News.list) |
| [Apple-Services](Routes/RuleSet/Apple-Services.list) | 230 | Apple 精细表、Beats 及四个 DigiCert 证书检查主机。DigiCert 也服务其他厂商。请先匹配推送、商店和媒体专表。 | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Routes/RuleSet/Apple-Services.list) |
| [Apple-Fallback](Routes/RuleSet/Apple-Fallback.list) | 2 | 仅覆盖 apple.com 和 cdn-apple.com 两个后缀，放在专用规则之后。 | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Routes/RuleSet/Apple-Fallback.list) |
| [Google-YouTube](Routes/RuleSet/Google-YouTube.list) | 345 | Google、YouTube、Google DNS、Go、TensorFlow 和 Google Fiber 的 .net 后缀，另含两个指定 IPv4 网段。会匹配公共 DNS 地址。 | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Routes/RuleSet/Google-YouTube.list) |
| [Telegram-Extra](Routes/RuleSet/Telegram-Extra.list) | 13 | Telegram 官方 IP 与 contest.com、stel.com 两个后缀。搭配独立的 Telegram 域名表使用。 | [原文](https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/Routes/RuleSet/Telegram-Extra.list) |
