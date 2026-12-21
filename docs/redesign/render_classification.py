"""把 gen_classification.py 的输出渲染为 CLASSIFICATION.md（提交审核用）。"""
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[1]
sys.path.insert(0, str(OUT))
import decisions as D  # noqa: E402

rows = list(csv.DictReader(open(OUT / "classification.csv", encoding="utf-8")))
spec = list(csv.DictReader(open(OUT / "specific-review.csv", encoding="utf-8")))
summ = json.load(open(OUT / "summary.json", encoding="utf-8"))
checks = json.load(open(OUT / "checks.json", encoding="utf-8"))
moves = list(csv.DictReader(open(OUT / "domain-moves.csv", encoding="utf-8")))
S = summ["summary"]
fam = defaultdict(set)
for r in rows:
    for src in r["原文件来源"].split("；"):
        fam[src.split("/")[1]].add(r["主库"])
catn = defaultdict(int)
for r in rows:
    catn[r["主库"].split("/")[0]] += 1
moved_out = defaultdict(int)
for m in moves:
    moved_out[m["原文件"]] += 1
cn_total = sum(1 for r in rows if r["国内"] == "是")

CAT = {
    "AI": "AI", "Apple": "Apple", "Google": "Google", "Microsoft": "Microsoft", "Media": "流媒体",
    "Music": "音乐与音频", "Social": "社交", "Developer": "开发", "Game": "游戏", "Productivity": "办公",
    "Knowledge": "知识与教育", "China": "国内服务", "Finance": "金融与支付", "Shopping": "购物", "Cloud": "云计算",
    "SpeedTest": "网络测速", "Network": "DNS 与网络", "Transit": "公共交通与用车", "Airlines": "航空与航班",
    "Travel": "旅行与住宿", "Food": "餐饮与外卖", "Logistics": "快递与物流", "PublicService": "政务与公共服务",
}


def tp_short(s):
    items = s.split()
    return s if len(items) <= 3 else f"{len(items)} 条：" + " ".join(items[:2]) + " …"


def esc(s):
    return s.replace("|", "\\|")


L = []
w = L.append
w("# FlowAtlas 重做 · 分类表与例外清单（已批准）")
w("")
w("> 状态：**2026-12-21 已获批准（全部按建议方案），批复结果见第三节开头。** 本表是重做的依据；E-06 已按批复补拆地区版入口。")
w("")
w("数据文件：[classification.csv](classification.csv)（逐服务）· [domain-moves.csv](domain-moves.csv)（逐条移动）· "
  "[specific-review.csv](specific-review.csv)（细分核对）· 判定数据 [decisions.py](decisions.py) · 生成脚本 "
  "[gen_classification.py](gen_classification.py)。重跑：`python3 -B docs/redesign/gen_classification.py && python3 -B docs/redesign/render_classification.py`")
w("")
w("## 一、结果概览")
w("")
w("| 项目 | 现状 | 按标准核对后 |")
w("| --- | ---: | ---: |")
w(f"| 主库 | {S['old_main']} 份 | **{S['new_main']} 份**（其中 {S['platform']} 份系统级待批 E-02） |")
w(f"| 规则 | {S['old_rules']} 条 | {S['old_rules']} 条（无增删，{S['moved_rules']} 条改归属） |")
w(f"| 共享源文件（第 2 条③） | 0 | {S['shared']} 份 |")
w(f"| 细分 | 63 份 | 拆 {S['specific_split']} 份 · 待批 {S['specific_pending']} 份 · 不再单列 {S['specific_drop']} 份 |")
w(f"| 原文件处理 | — | 原样保留 {S['untouched']} · 拆分 {S['split_files']} · 整份并入 {S['merged_files']} · 新立主库 {S['new_services']} |")
w("")
w("主库数增加，主要因为第 1 条要求同一公司的独立产品各一份：Apple、Google、Microsoft 的综合文件，"
  "以及 Kakao、Amazon、PayPal、Expedia、暴雪、EA、Riot、Xbox 等的品牌合集，按独立入口拆开。规则总数没有变。")
w("")
w("### 各聚合场景（暂按例外清单中的建议方案计算）")
w("")
w("| 推荐顺序 | 聚合场景 | 主库数 | 规则数 | 说明 |")
w("| ---: | --- | ---: | ---: | --- |")
order = [("广告拦截", "现有数据为 0，见 E-08"), ("AI 工具", ""), ("流媒体", ""), ("社交", ""), ("游戏", ""), ("开发工具", "含云计算（E-04）"),
         ("国外常用", "海外服务兜底（E-04）"), ("国内直连", "国内服务优先归此（E-03）"), ("地区 IP", "24 份，引用带 no-resolve，放 [Rule] 末尾")]
sc = S["scenes"]
for i, (name, note) in enumerate(order, 1):
    n, r = sc.get(name, (0, 0))
    if name == "地区 IP":
        n, r = "—", "26,086 网段"
    w(f"| {i} | {name} | {n} | {r} | {note} |")
n, r = sc.get("待批 E-05", (0, 0))
w(f"| — | 待批 | {n} | {r} | DNS、NTP、测速、VPN 类（E-05） |")
w("")
w("顺序理由：广告拦截须先于一切放行规则；各用途聚合之间按第 4 条互不重叠，相对顺序只影响共享源与跨服务后缀；"
  "国外常用、国内直连作为兜底放在用途聚合之后；地区 IP 只按目标地址判断，放最后并带 no-resolve，之后接 FINAL。")
w("")

# ------------------------------------------------------------------ 执行细则
w("## 二、执行细则（从第 1、2 条推出的操作方法，请一并确认）")
w("")
w("| 编号 | 细则 | 依据 |")
w("| --- | --- | --- |")
w("| R1 | 独立入口 = 独立 App，或独立网址（自有域名，或主机名本身就是产品首页，如 drive.google.com）。只是某网站下的路径（如 bbc.co.uk/iplayer）不算独立网址 | 第 1 条 |")
w("| R2 | 公司官网、新闻、投资者、研究、招聘、活动、帮助中心等公司级站点，合并为一份「某公司官网/公司站」主库 | 第 1 条（公司站本身是独立网址）+ 第 2 条① |")
w("| R3 | 有独立管理网址的账号中心（account.apple.com、myaccount.google.com、account.microsoft.com、reg.163.com）各为一份主库；没有独立入口的登录域名（auth.openai.com、sso.claude.com）进该公司共享源 | 第 1 条 + 第 2 条③ |")
w("| R4 | 停运或并入他牌的旧品牌域名（vine.co、lynda.com、skype.com、origin.com、funimation.com、picasa.com 等）没有独立入口，并入现承接产品；无承接者的列入 E-12 失效待核 | 第 1 条 + 第 8 条 |")
w("| R5 | 第三方 CDN、托管存储、DNS 调度域名（akamaihd、edgesuite、blob.core.windows.net、s3.amazonaws.com 等）留在实际使用它的服务，表中「第三方」列逐条列出，重做时在源文件标注作用 | 第 2 条② |")
w("| R6 | 同一公司多产品共用的静态资源、短链、账号、遥测，进「@公司-Shared」共享源；仅一个产品使用的留在该产品 | 第 2 条③ |")
w("")

# ------------------------------------------------------------------ 例外清单
w("## 三、例外清单（2026-12-21 已批复）")
w("")
w("| 编号 | 批复 |")
w("| --- | --- |")
for _k, _v in D.APPROVED.items():
    w(f"| {_k} | {_v} |")
w("")
w("E-06 落实：" + "、".join(sorted({f'{n}（{t}）' for _f, _x, n, t, *_ in D.APPROVED_SPLITS})) + "。gs-loc-cn.apple.com 是 Apple 地图定位接口，无独立入口，留在 Apple 地图；一加、realme、vivo 海外站入口关系待核，列入 E-12。银联国际按国际版计场景。")
w("")
w("### A. 规则层面（影响多份主库，建议先定）")
w("")
w("| 编号 | 问题 | 涉及范围 | 表中暂用做法 | 可选方案 |")
w("| --- | --- | --- | --- | --- |")
w(f"| **E-01** | 第 1 条（同一公司独立产品各一份，举例 Google 的 YouTube/Gmail/Drive）与第 3 条示例冲突：第 3 条把 Apple Music、App Store 当作 Apple 的细分，把 ChatGPT/API/Auth 当作同一份 OpenAI。按第 1 条，Apple Music、App Store、ChatGPT、OpenAI 开发者平台都有独立入口，应各为一份主库。第 6 条要求同类粒度一致，两种口径不能并存 | 来自原 Apple 目录 14→{len(fam['Apple'])} 份、Google 22→{len(fam['Google'])} 份、Microsoft 18→{len(fam['Microsoft'])} 份，以及 OpenAI/Anthropic/Gemini 和各品牌合集 | 按第 1 条字面（产品级），并套用 R1–R6 | A. 维持产品级（本表）；B. 改为公司/品牌级：Apple、Google、Microsoft、OpenAI 等各一份，Apple Music 等改作细分，但与第 1 条的 Google 例矛盾，需你修改第 1 条 |")
w("| **E-02** | 系统级功能没有可打开的入口：推送（APNs、FCM 收件）、系统更新、证书吊销、联网检测、时间同步、设备注册、Siri/Apple Intelligence、Windows 更新与 SmartScreen、HMS、欢太。第 1 条要求并入「所属主库」，但所属的是操作系统，不是 App 或网站 | 5 份：Apple 系统服务、Windows 系统服务、Android（官网与系统服务）、华为终端系统服务、OPPO 系统与欢太服务 | 暂立为 5 份「系统服务」主库，场景随品牌（海外→国外常用，国内→国内直连） | A. 批准设「系统服务」主库；B. 并入各自公司官网主库；C. 单列一个「系统服务」聚合（需你增加第 4 条场景） |")
w(f"| **E-03** | 国内服务同时符合「国内直连」和用途场景（如哔哩哔哩=流媒体、Kimi=AI 工具、王者荣耀=游戏）。第 4 条要求只归一个 | 国内主库 {cn_total} 份（2 份在 E-05） | 国内服务一律归「国内直连」，用途场景只收海外服务（与现有 China-Direct/*-Global 分法一致）。国内判定沿用现有 China-Direct 编译清单，另补 AliDNS、Speedtest.cn | A. 国内直连优先（本表）；B. 用途优先：国内流媒体进「流媒体」等，国内直连只收剩余国内服务 |")
w(f"| **E-04** | 第 4 条没有对应用途的海外服务：办公、知识、金融、购物、出行、航空、旅行、餐饮、物流、政务、Apple/Google/Microsoft 大部分产品；云计算的主要用途不明确 | 国外常用 {sc['国外常用'][0]} 份；云计算 {catn['Cloud']} 份 | 「国外常用」作为海外兜底；云计算（AWS、Azure、Google Cloud、Cloudflare、Vercel 等）归「开发工具」 | A. 本表做法；B. 云计算归国外常用；C. 另定 |")
w("| **E-05** | 公共 DNS、NTP 授时、测速、WARP/AdGuard VPN 不属于任何用途场景，且多数没有面向用户的「使用」入口（如 time.nist.gov） | 27 份（Network、SpeedTest 分类及拆出的 WARP、AdGuard、AdGuard VPN） | 场景留空待批 | A. 归国外常用/国内直连（按地区）；B. 不进任何聚合，只保留主库；C. 新增场景（需修改第 4 条） |")
w("| **E-06** | 地区版本：第 1 条「一个产品不许拆多份」与「有独立入口就是一份」在国内版/国际版上冲突。现有 13 对已分开（Trae/TraeCN、WPS/WPSCN、Airbnb/AirbnbCN 等），本次按同一口径新拆出哔哩哔哩国际版、iQIYI 国际版、VooV、原神国际服/国服等 | 13 对已核；另有 15 条国内入口嵌在国际服务里未拆（见下表 E-06 明细） | 有独立入口的地区版各一份，场景分开（国内直连 / 对应用途） | A. 地区版各一份并补拆 15 条嵌入入口（iCloud 中国、Azure 中国等）；B. 地区版合并为一份（会出现一份主库跨两个场景，违反第 4 条） |")
w("| **E-07** | 细分第 3 条③(a)「地区/线路需求明显不同（如音乐、视频、商店、云存储这类）」是否包括下载分发和推送 | 5 份满足①②：Apple 系统更新下载、GitHub Release 下载、GitHub Packages、AWS ECR 镜像、FCM 推送通道 | 暂不拆，列为待批 | A. 包括，拆为细分；B. 不包括 |")
w("| **E-08** | 「广告拦截」场景与细分③(b) 目前没有数据：仓库按既有原则排除广告追踪域，主库里没有可归入的条目 | 广告拦截聚合 0 条；所有主库无 ③(b) 细分 | 聚合留空 | A. 在第 8 条覆盖对照时，从厂商第一方资料（如 Google Ads、Meta Pixel 官方文档）建立广告域并逐条留据；B. 暂不提供广告拦截 |")
w("| **E-09** | 第 4 条「聚合之间不重叠」与地区 IP 冲突：8 条服务 IP 落在 APNIC 地区网段内（AliDNS 在 CN、Cloudflare 1.1.1.1 在 AU、APNs 两段 IPv6 在 SG）。APNIC 数据不能删改 | 8 条（见 E-09 明细） | 保留重叠，靠顺序（服务在前、地区 IP 在末尾）解决 | A. 接受这 8 条重叠；B. 生成地区 IP 时扣除服务 IP（地区文件将不再等于 APNIC 原始分配） |")
w("| **E-10** | 共享源被多个场景的主库引用（如 @Google-Shared 同时服务 YouTube=流媒体、Gemini=AI 工具、Gmail=国外常用），而第 4 条要求聚合之间不重叠 | 10 份跨场景（见第四节） | 暂不分配 | A. 跨场景共享源只进「国外常用」/「国内直连」（按地区）；B. 进引用它的每个场景（会重叠，违反第 4 条）；C. 单独订阅，不进任何场景聚合 |")
w("| **E-11** | 第 12 条要求旧 URL 永久保持相同命中。重做后原文件内容会被拆分或合并；旧聚合包含 41 条 promote_suffixes 根后缀（Google、Microsoft、Apple 等），这些后缀不在任何主库中，与第 13 条「聚合 = 主库并集」冲突 | 888 个旧 URL；41 条根后缀 | 计划：旧 URL 全部作为兼容产物，由新源文件加 domain-moves 映射反向生成，逐字节等于原内容；41 条根后缀单独存入兼容源，只用于旧聚合 URL | A. 批准此兼容方案；B. 把 41 条根后缀补进对应主库（会扩大主库范围，需逐条依据） |")
w("| **E-13** | 子主机产品被父后缀覆盖：YouTube Music/Studio/TV 在 .youtube.com 内，企业微信在 .weixin.qq.com 内，Google 表格/幻灯片/表单的网页实际在 docs.google.com 下，iPlayer 在 bbc.co.uk 路径下等。按第 1 条应各一份，但第 2 条要求每条域名只归一份，无法按域名拆开 | 见下表 E-13 明细 | 留在父主库并标注；Google 表格等仅拆出跳转入口主机 | A. 留在父主库；B. 拆出子主机为 DOMAIN 规则，依赖顺序先于父后缀 |")
w(f"| **E-14** | 游戏粒度：现有数据有按游戏立份的（Fortnite、Rocket League、FF XIV），也有按发行商合集的（暴雪、EA、Riot、Xbox、HoYoverse、Ubisoft） | 游戏分类 51→{catn['Game']} 份 | 按第 1 条：每款独立游戏（有独立官网/App）一份；平台与启动器（Battle.net、EA app、Steam、Epic）各一份 | A. 按游戏（本表）；B. 按发行商/平台 |")
w("| **E-15** | 同一产品有多个独立网址：Steam 商店与 steamcommunity.com、GOG.com 与 GOG Galaxy | 2 份 | 按「一个产品不许拆多份」合并 | A. 合并（本表）；B. 按独立网址拆 |")
e16n = sum(1 for r in rows if "E-16" in r["例外"])
w(f"| **E-16** | 跨分类的同类服务场景不一致：翻译（DeepL=AI 工具，Google 翻译=国外常用）、视频会议（Zoom、Meet、Webex、Teams 等分散在办公/社交）、AI 编程工具与编辑器（Zed、Replit、StackBlitz） | {e16n} 份 | 暂按现有分类计算，已逐个标注 | 请指定：翻译→?；会议→社交 / 国外常用；编辑器→AI 工具 / 开发工具 |")
w("")

# E-06 / E-09 / E-13 明细
w("### B. E-06 明细：国际服务中嵌入的国内入口（暂未拆）")
w("")
w("| 主库 | 规则 |")
w("| --- | --- |")
for sid, v in summ["cn_in_global"]:
    w(f"| {sid} | `{v}` |")
w("")
w("国内主库中的国际入口同样待批：`didiglobal.com`（滴滴）、`vivoglobal.com/.cn`（vivo）、`.alibabacloud.com` 与 `dashscope-intl.aliyuncs.com`（阿里云）、一加与 realme 海外站、银联国际。")
w("")
w("### C. E-09 明细：服务 IP 与地区 IP 重叠")
w("")
w("| 主库 | 服务 IP | 地区 | APNIC 网段 |")
w("| --- | --- | --- | --- |")
for sid, ip, cc, rn in summ["ip_overlaps"]:
    w(f"| {sid} | `{ip}` | {cc} | `{rn}` |")
w("")
w("### D. E-12：单项归属待核（不改变当前归属，只列出）")
w("")
w("这些条目需要联网核实跳转、停运或实际用途后才能定归属。我不会自行决定，核实结果交你批准。")
w("")
w("| 对象 | 问题 |")
w("| --- | --- |")
for sid, flags in sorted(D.SERVICE_FLAGS.items()):
    for f in flags:
        if f.startswith("E-12"):
            w(f"| 主库 {sid} | {esc(f[5:])} |")
for dom, why in sorted(D.DOMAIN_FLAGS.items()):
    if dom == "quoracdn.net":
        continue
    w(f"| `{dom}` | {esc(why[5:])} |")
w("")
w("### E. E-13 / E-15 / E-16 已标注的主库")
w("")
w("| 主库 | 标注 |")
w("| --- | --- |")
for sid, flags in sorted(D.SERVICE_FLAGS.items()):
    for f in flags:
        if f[:4] in ("E-13", "E-15", "E-16", "E-02"):
            w(f"| {sid} | {esc(f)} |")
w("")

# ------------------------------------------------------------------ 共享源
w("## 四、共享源文件（第 2 条③）")
w("")
w("| 共享源 | 内容 | 规则数 | 引用主库数 | 引用方所在场景 | 待批 |")
w("| --- | --- | ---: | ---: | --- | --- |")
shared_counts = defaultdict(int)
for m in moves:
    if m["新归属"].startswith("@"):
        shared_counts[m["新归属"]] += 1
for sid, desc, users, scenes in summ["shared"]:
    w(f"| {sid} | {desc} | {shared_counts[sid]} | {len(users)} | {'、'.join(scenes)} | {'E-10' if len(scenes) > 1 else ''} |")
w("")

# ------------------------------------------------------------------ 细分
w("## 五、细分核对（第 3 条，三项全满足才拆）")
w("")
w("| 现有细分 | 规则数 | 新所属主库 | ① 可干净分开 | ② ≥5 条 | ③ a/b | ③ 说明 | 结论 |")
w("| --- | ---: | --- | :---: | :---: | :---: | --- | --- |")
for r in spec:
    verdict = r["结论"] + ("（已作为独立主库）" if r["备注"] else "")
    w(f"| {r['细分文件'][9:-5]} | {r['规则数']} | {r['新所属主库']} | {r['①可干净分开']} | {r['②≥5']} | {r['③a/b']} | {r['③说明']} | **{verdict}** |")
w("")
w("另外检查了主库中有没有满足三项、但目前未单列的子功能：存储类域名段只有 AWS S3、阿里云 OSS 两组达到 5 条，已在上表；"
  "视频、音乐 CDN 段均不足 5 条，或与主服务共用（如 googlevideo.com 同时服务 Drive 视频）。"
  "不再单列的 56 份细分，其规则仍完整保留在主库中；旧 URL 按 E-11 兼容方案继续生成。")
w("")

# ------------------------------------------------------------------ 主库分类表
w("## 六、主库分类表（全量）")
w("")
w("列说明：**条号**＝命中的标准（1＝独立入口；1 拆出＝从原文件按第 1 条拆出；1 并入＝合并了无独立入口的原文件；2②＝含第三方域名需标注；3＝有细分；4＝场景归属）。"
  "**来源/变更**只列有变化的主库；未写的表示原文件原样成为一份主库。")
w("")
by_cat = defaultdict(list)
for r in rows:
    by_cat[r["主库"].split("/")[0]].append(r)
for cat in CAT:
    items = by_cat.get(cat, [])
    if not items:
        continue
    w(f"### {CAT[cat]}（{len(items)} 份）")
    w("")
    w("| 主库 | 名称 | 独立入口 | 聚合 | 细分 | 规则 | 条号 | 来源/变更 | 第三方（2②） | 例外 |")
    w("| --- | --- | --- | --- | --- | ---: | --- | --- | --- | --- |")
    for r in items:
        sid = r["主库"]
        src = r["原文件来源"].split("；")
        default_src = f"Surge/{sid}.list"
        change = "" if src == [default_src] else "、".join(s.replace("Surge/", "").replace(".list", "") for s in src)
        if sid in D.NEW and src == [default_src]:
            change = "改名"
        if moved_out.get(default_src):
            change = (change + "；" if change else "") + f"移出 {moved_out[default_src]} 条"
        flags = r["例外"].replace("；", "<br>")
        w(f"| {sid.split('/', 1)[1]} | {esc(r['名称'])} | {esc(r['独立入口'])} | {r['所在聚合']} | {r['细分']} | {r['规则数']} | {r['命中条号']} | {esc(change)} | {esc(tp_short(r['第三方域名（2②标注）']))} | {esc(flags[:120])} |")
    w("")

# ------------------------------------------------------------------ 自查
w("## 七、一致性自查（第 6 条）")
w("")
w("| 检查 | 结果 | 说明 |")
w("| --- | :---: | --- |")
for name, ok, detail in checks:
    w(f"| {name} | {'通过' if ok else '未通过'} | {detail} |")
w("")
w("未通过的两项都对应例外：共享源跨场景见 E-10，场景待批见 E-05。另做了人工粒度核对：")
w("同一公司的独立产品已全部拆开（Apple/Google/Microsoft/字节/腾讯/百度/阿里/京东/Kakao/Amazon/PayPal/Expedia/Booking/Proton/Wikimedia 等）；"
  "同一产品的无入口组件已全部并入（GitHub Actions 三份、Steam 五份、GOG 三份、虎牙直播流、Disney 播放、Warframe 下载）；"
  "游戏统一为按游戏立份（E-14）；国内/国际版统一为各一份（E-06，13 对校验通过）。")
w("")
w("## 八、你确认之后的步骤（本轮不执行）")
w("")
w("1. 按批准后的分类生成结构化源文件（每服务一份，逐条标注作用与来源），由生成器产出全部 .list、两种格式和 Pages 数据。")
w("2. 按 E-11 生成旧 URL 兼容产物并逐字节核对。")
w("3. 第 8 条覆盖矩阵（blackmatrix7、Loyalsoldier、ACL4SSR）与差异报告；新增域名逐条留据，拿不准的列待确认。")
w("4. 第 9 条反馈工具、第 10/11 条格式与 Pages、第 12 条自动更新迁移、第 13 条验证。每块单独提交推送。")
w("")

(OUT / "CLASSIFICATION.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print("CLASSIFICATION.md", len(L), "lines")
