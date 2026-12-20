# 第十三阶段 · Surge 实战化重构与第一方补全

基线为 `v1.0.0`（[4bb4fb7](https://github.com/Luke-Lab666/FlowAtlas/tree/4bb4fb7)）。本轮围绕 Surge 日常真实分流体验做系统优化，所有新增规则均来自第一方官网、官方文档、官方 CIDR 清单或实测 HTTPS 跳转/响应，未引入任何第三方规则库。

## 1. 聚合规则包与 Surge 原生 `DOMAIN-SET`

- 新增声明式聚合清单 [tools/bundles.json](../../tools/bundles.json) 与编译器 [tools/bundles.py](../../tools/bundles.py)，从已补证主库自动编译生成 32 份 `Bundles/RuleSet/*.list`（14 份生态全家桶 + 18 份策略组聚合，实现主库全部 683 份文件 100% 覆盖）与 29 份纯域名 `Bundles/DomainSet/*.list`，目录见 [BUNDLES.md](../../BUNDLES.md)。
- 同一聚合包内自动去重、吸收被同包后缀覆盖的冗余主机、按类型稳定排序，并附加 `#` 头部摘要注释（规则数、来源文件数）。
- 包含服务 IP 规则的聚合包（`Telegram`、`Social-Global`、`Network-DNS`）仅输出 `RULE-SET`，防止误用 `DOMAIN-SET` 导致丢失 IP 规则。
- 在 `README.md` 增加最小可用的 Surge 配置示例，说明细分置顶顺序、`DOMAIN-SET` / `RULE-SET` 选用与 `no-resolve` 场景差异。

## 2. 服务级第一方官方 IP 规则

扩展 [tools/check.py](../../tools/check.py) 与 [tools/audit.py](../../tools/audit.py) 支持主库服务规则中的 `IP-CIDR` / `IP-CIDR6`，强制规范 CIDR、全球单播、跨文件零重叠，且**强制附加 `,no-resolve`**（避免排在配置前部的服务规则对无关域名触发多余本地 DNS 查询）。

| 文件 | 新增官方 IP（均附 `no-resolve`） | 第一方来源 |
| --- | --- | --- |
| [Social/Telegram](../../Surge/Social/Telegram.list) | 9 个 IPv4 网段 + 5 个 IPv6 网段 | [core.telegram.org/resources/cidr.txt](https://core.telegram.org/resources/cidr.txt) |
| [Network/CloudflareDNS](../../Surge/Network/CloudflareDNS.list) | `1.0.0.1/32`、`1.1.1.1/32`、`2606:4700:4700::1001/128`、`2606:4700:4700::1111/128`（另补 3 条官方 DoH 主机） | [developers.cloudflare.com](https://developers.cloudflare.com/1.1.1.1/ip-addresses/) |
| [Network/GoogleDNS](../../Surge/Network/GoogleDNS.list) | `8.8.4.4/32`、`8.8.8.8/32`、`2001:4860:4860::8844/128`、`2001:4860:4860::8888/128` | [developers.google.com](https://developers.google.com/speed/public-dns/docs/using) |
| [Network/AliDNS](../../Surge/Network/AliDNS.list) | `223.5.5.5/32`、`223.6.6.6/32`、`2400:3200::1/128`、`2400:3200:baba::1/128` | [www.alidns.com](https://www.alidns.com/) |
| [Network/Quad9](../../Surge/Network/Quad9.list) | `9.9.9.9/32`、`149.112.112.112/32`、`2620:fe::9/128`、`2620:fe::fe/128` | [www.quad9.net](https://www.quad9.net/service/service-addresses-and-features) |

新增同步工具 [tools/service_ips.py](../../tools/service_ips.py)（支持 `--latest` 在线比对、`--source` 离线校验与 `--write` 写入），并接入每周自动检查工作流。

## 3. 批量补齐 294 处裸域、63 处 `www` 入口与重点服务缺口

- 对主库全部 379 个缺少裸域的 `www.*` 精确规则执行实时 HTTPS 探测：仅收录 **294 个**经有效 TLS 证书直接返回 `3xx -> www.<apex>` / 同站入口或 `HTTP 200` 的裸域（严格跳过仅 HTTP 回退或跨站跳转条目）。
- 对主库全部 80 个缺少 `www.*` 的双标签裸域执行实时 HTTPS 探测：收录 **63 个**经有效 TLS 直接跳转至对应裸域或返回 `HTTP 200` 的 `www.*` 主机（如 `www.stripe.com`、`www.vercel.com`、`www.supabase.com`、`www.wise.com`、`www.copilot.com`、`www.proton.me`、`www.ollama.com`、`www.openrouter.ai`、`www.fast.com` 等）。
- 本轮全部 **371 个**新增域名均通过 Google DoH 核验（371/371 正常解析，0 异常），全部以 `DOMAIN` 精确规则或核验后缀写入对应文件并在 [SOURCES.md](../../SOURCES.md#第十三阶段) 逐项留档。
- 补齐经第一方实测核验的重点高频缺口：
  - [Shopping/JD](../../Surge/Shopping/JD.list)：官网首页实测引用 `img1`/`img10`–`img14`/`m`/`misc`/`static`/`storage.360buyimg.com`，主库放宽为 `DOMAIN-SUFFIX,360buyimg.com`，全部 10 个具体分片主机同步登记到 [tools/exact_hosts.csv](../../tools/exact_hosts.csv) 保持精确版完整。
  - [China/AlibabaCDN](../../Surge/China/AlibabaCDN.list)：新增共享静态资源文件 `DOMAIN-SUFFIX,alicdn.com`（依据淘宝首页直接引用 `g`/`gw`/`img`/`o.alicdn.com`，精确版同步收录这 4 个主机）。
  - [China/Meituan](../../Surge/China/Meituan.list) 与 [China/Dianping](../../Surge/China/Dianping.list)：依据美团/点评官网实测引用补齐 `DOMAIN-SUFFIX,meituan.net` 与 `DOMAIN,www.dpfile.com`。
  - [China/DiDi](../../Surge/China/DiDi.list)：依据滴滴官网实测引用补齐 `DOMAIN-SUFFIX,didistatic.com`。
  - [Cloud/AWS](../../Surge/Cloud/AWS.list) 与 [Cloud/OracleCloud](../../Surge/Cloud/OracleCloud.list)：依据 AWS Console 官方页与 OCI 区域文档，放宽 `DOMAIN-SUFFIX,console.aws.amazon.com` 并补齐 `DOMAIN-SUFFIX,oraclecloud.com`（精确版保留具体主机 `console.aws.amazon.com` 与 `login.oci.oraclecloud.com`）。
  - [AI/Gemini](../../Surge/AI/Gemini.list) 补齐 `ai.google.dev`；[AI/Claude](../../Surge/AI/Claude.list) 与 [AI/Anthropic](../../Surge/AI/Anthropic.list) 依据 Claude Code 官方网络文档补齐 `claude.com`、`www.claude.com`、`code.claude.com`、`sso.claude.com`、`support.claude.com`、`academy.claude.com`、`status.anthropic.com`、`trust.anthropic.com`；[Productivity/ProtonMail](../../Surge/Productivity/ProtonMail.list) 补齐 `proton.me` 与 `account.proton.me`；[Media/DisneyPlayback](../../Surge/Media/DisneyPlayback.list) 补齐 `vod-bgc-na-east-1.media.dssott.com`。

## 4. 地区 IP 合并版与工具链升级

- **地区 IP**：[tools/regions.py](../../tools/regions.py) 为 APNIC 8 地区在保留原有 16 份分协议文件的基础上，同步生成 8 份合并版 `Regions/APNIC/<CC>.list`（共 24 份文件），增加请求重试与 `User-Agent`，并扩展支持 `--registry arin|ripe` 本地解析。
- **工具链修复与提速**：
  - [tools/build.py](../../tools/build.py) 改用 `replace_once()` 杜绝静默模板漏替换、移除历史死正则，并以 `Surge-Bundles.zip` + `Surge-DomainSet.zip` 取代与主库 100% 重复的 `Surge-Sourced.zip`；[tools/exact.py](../../tools/exact.py) 对精确版文件稳定排序。
  - [tools/check.py](../../tools/check.py) 修复 `###` 子标题重置 `##` 节级来源链接的隐患。
  - [tools/dns_report.py](../../tools/dns_report.py) 新增 `--doh google|cloudflare` 模式（带超时与 `SOA` 活区判别）并自动排除 IP 规则。
  - [tools/verify_links.py](../../tools/verify_links.py) 纳入 `BUNDLES.md` 校验，并改为线程级持久 `HTTPSConnection` 长连接池以大幅提速。
  - [tools/surge_trace.py](../../tools/surge_trace.py) 新增本地离线 Surge 请求日志回放工具（支持 `/v1/requests/recent` JSON、JSONL、CSV、TXT），用于零第三方依赖的真机抓包闭环。
  - [.github/workflows/check.yml](../../.github/workflows/check.yml) 隔离离线构建与在线观测步骤，避免单点网络抖动阻断后续报告；[.github/workflows/draft.yml](../../.github/workflows/draft.yml) 同步更新为 7 份发布附件校验。

## 5. Surge 官方解析器与在线全量核验

1. 使用 Surge 官方配置校验服务（解析器版本 `6012000`）：反向用例 `INVALID-TYPE,example.com,DIRECT` 正常报错拦截；全部聚合包 `RULE-SET` / `DOMAIN-SET` 引用、合并地区 IP 引用、Telegram/公共 DNS 等服务文件及 7,513 行的 `Regions/APNIC/CN.list` 均返回 `valid: true`。
2. 在线全量核验（[FlowAtlas checks #50596393265](https://github.com/Luke-Lab666/FlowAtlas/actions/runs/50596393265)）：1,791 份 `raw` 订阅原文逐字节一致（0 异常）；全库 Google DoH 扫描 2,850 已解析、62 个后缀为活区无根域记录（48 个子域样本 100% 解析成功）、仅 4 个历史留档官方主机无记录、0 `NXDOMAIN`；Telegram 官方 CIDR 与 APNIC `20261220` 均无漂移。

## 限制与待办

- 尚未完成 iOS / Mac Surge 客户端实机流量冒烟测试，新增 5 项实战用例已列入 [MAINTENANCE.md](../../MAINTENANCE.md#surge-真机验证)。
- `Ookla` 的动态测速节点域因官方支持页受反爬拦截未取得第一方实测依据，按仓库原则暂未盲目收录，建议后续结合本机 `surge_trace.py` 实测抓包补全。
