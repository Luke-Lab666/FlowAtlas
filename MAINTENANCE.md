# 维护与校验

## 数据只改一处

人只改 [sources/](sources/)（格式见 [sources/README.md](sources/README.md)）。以下全部是生成物，禁止手改，测试会发现手改：

| 生成物 | 生成工具 |
| --- | --- |
| `Rules/`、`Scenes/`、`RULES.md` | `tools/atlas.py build` |
| 旧地址 `Surge/`、`Specific/`（逐字节保持 v3.0.0 内容） | `tools/atlas.py build`（按源文件里的 `legacy` 位置） |
| 旧聚合 `Bundles/`、`CATALOG.md`、`BUNDLES.md`、README 统计段落 | `tools/build.py --refresh`（旧聚合清单在 `sources/compat/bundles.json`） |
| `Regions/APNIC/` | `tools/regions.py --latest --write` |
| `docs/coverage/` | `tools/coverage.py --fetch --write` |
| Pages | `tools/build_pages.py --output _site` |

## 改规则的步骤

1. 在对应服务的源文件里增删规则，写明 `role`（固定词表）、`source` 与 HTTPS `url`。新服务新建一份源文件，按[分类表](docs/redesign/CLASSIFICATION.md)的标准判断：有独立入口才立份，每条域名只归一份，多个服务共用的放 `sources/shared/`。
2. 运行：

```bash
python3 tools/atlas.py fmt
python3 tools/build.py --refresh
python3 -m unittest discover -s tools
python3 tools/audit.py
python3 tools/compat.py
```

3. `compat.py` 报「旧 URL 命中改变」时，说明改动影响了旧地址。旧地址必须永久保持相同命中：要么改回，要么列清单请维护者批准后才能执行 `compat.py --freeze`。

## 自动化

| 工作流 | 触发 | 内容 |
| --- | --- | --- |
| `auto-update.yml` | 每天 UTC 20:23 | 同步 APNIC、Telegram、Google、ChatGPT 语音官方数据，拉取上游重建覆盖矩阵；有变化才跑全部测试、写 [CHANGELOG.md](CHANGELOG.md) 自动更新段、提交并发布 Pages；之后运行 watcher 对照第一方文档，有漂移开 Issue |
| `check.yml` | 推送与 PR | 测试、审计、旧地址核对、打包校验 |
| `pages.yml` | 推送到 main | 构建并部署 Pages，部署后在线核对全部 `.list` 镜像 |
| `draft.yml` | 手动 | 给空的 Release 草稿附上 8 个压缩包与 `SHA256SUMS` |

watcher（`tools/watch_upstream.py`）从 `sources/` 读取监测对象：Apple APNs 网段在 `Apple/Apple-System`，GitHub Actions 主机在 `Developer/GitHub`，Antigravity 在 `AI/Antigravity`；每周一另做全量 DNS 观测。

## 覆盖对照

`tools/coverage.py` 只比较覆盖范围。补缺流程：

1. `python3 tools/coverage.py --fetch --write` 生成矩阵与 [差异报告](docs/coverage/DIFF.md)。
2. `python3 tools/coverage.py --verify` 联网逐条核验（约 15 分钟）：DNS 失效、CNAME 目标、公共设施判为不收；官方入口页引用的列为可收录；其余待确认。结果写入 `sources/coverage/pending.json`。
3. 可收录的条目仍需人工按分类标准复核（独立产品要单独立份、地区版单独立份、共用域名进共享源），再写入源文件并注明依据。

## 反馈

`python3 tools/feedback.py requests.json --out 缺失清单.md`，或用 Pages 的「反馈」页。两者判断规则相同，全部本地处理。

## 可选组合订阅

在 `sources/routes.json` 中用 `include` 引用整张规则表，用 `select` 指定原表中必须存在的规则。选定条目消失时构建会停止，需先核对来源。仅用于组合的精确补充可放入 `extra`。运行 `python3 tools/build.py --refresh` 重建 Routes 与 ROUTES.md。Pages 通过 `lists/Routes/RuleSet/` 发布，已有主库和旧聚合包独立生成。
