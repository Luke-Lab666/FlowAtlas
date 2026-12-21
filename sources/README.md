# sources/ · 唯一人工维护的数据

所有 `.list`（`Rules/`、`Scenes/`、兼容用的 `Surge/`、`Specific/`、`Bundles/`）和 Pages 数据都由工具从这里生成，**禁止手改生成物**。改完源文件后执行：

```bash
python3 tools/atlas.py fmt && python3 tools/atlas.py build && python3 -m unittest discover -s tools
```

分类依据见 [docs/redesign/CLASSIFICATION.md](../docs/redesign/CLASSIFICATION.md)（已批准的分类表与例外清单）。

## 目录

| 路径 | 内容 |
| --- | --- |
| `services/<分类>/<名称>.json` | 每个服务一份主库（第 1 条：一个能独立打开使用的 App 或网站） |
| `shared/<名称>.json` | 多个服务共用的公共域名（第 2 条③），由 `users` 列出使用者 |
| `compat/specific-extra.json` | 只用于旧 `Specific/` URL 的条目（比主库后缀更窄，主库已覆盖） |

## 服务源文件字段

| 字段 | 说明 |
| --- | --- |
| `id` | 与文件路径一致，如 `AI/ChatGPT` |
| `name` | 中文显示名 |
| `entry` | 独立入口（网址或 App）；系统级服务为 `null`（E-02） |
| `region` | `cn` 或 `global`；`cn` 的场景必须是「国内直连」（E-03） |
| `scene` | 第 4 条固定场景之一；`null` 只允许用于 E-05 批复的 DNS/NTP/测速/VPN 类 |
| `shared` | 引用的共享源，必须同时出现在共享源的 `users` 中 |
| `notes` | 例外与待核标注 |
| `rules` | 规则，每行一条 |
| `subsets` | 细分（第 3 条），必须是主库子集且不少于 5 条 |

每条规则：

| 字段 | 说明 |
| --- | --- |
| `rule` | Surge 规则行：`DOMAIN`、`DOMAIN-SUFFIX`、`IP-CIDR(6),…,no-resolve`；不收 `DOMAIN-KEYWORD` |
| `role` | 作用，固定词表：入口、官方域名（含子域）、业务主机、接口、账号登录、推送、下载更新、统计遥测、静态资源/CDN、服务 IP；第三方域名以「第三方 CDN/托管」开头并写明实际使用者（第 2 条②） |
| `source` / `url` | 收录依据与 HTTPS 核对链接 |
| `note` | 核对说明（可选） |
| `legacy` | 该规则在旧 URL 中的位置（`文件:行号`），用于逐字节生成旧 URL；新增规则可不填 |

迁移时的作用标注按主机名和入口机械推导（见 `docs/redesign/migrate.py` 的 `role_of`），可直接在源文件中改正。
