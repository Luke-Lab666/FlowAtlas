"""根据 decisions.py 生成分类表与例外清单，并做一致性自查。

python3 docs/redesign/gen_classification.py
只读取仓库现有规则，输出到 docs/redesign/，不改动任何规则文件。
"""
import csv
import fnmatch
import ipaddress
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(OUT))
import decisions as D  # noqa: E402


def notation(line):
    kind, value = line.split(",")[:2]
    if kind == "DOMAIN-SUFFIX":
        return "." + value
    if kind == "DOMAIN":
        return value
    return "#" + value


def read_rules(path):
    return [notation(l) for l in (ROOT / path).read_text().split("\n") if l]


# ------------------------------------------------------------------ 原始清单
surge_files = sorted(str(p.relative_to(ROOT)) for p in (ROOT / "Surge").glob("*/*.list"))
bundles = json.loads((ROOT / "sources/compat/bundles.json").read_text())


def members(spec):
    out = set()
    for pat in spec["includes"]:
        out |= {f for f in surge_files if fnmatch.fnmatch(f, pat)}
    for pat in spec.get("excludes") or []:
        out -= {f for f in surge_files if fnmatch.fnmatch(f, pat)}
    return out


china_direct = members(next(b for b in bundles if b["name"] == "China-Direct"))
cn_files = china_direct | D.EXTRA_CN
def _labels(root):
    """旧 SOURCES.md 中「服务 · 文件名」标题；迁移完成后 SOURCES.md 只作历史依据。"""
    import re as _re
    out = {}
    for label, path in _re.findall(r"^\| \[([^\]]+ · [^\]]+)\]\((Surge/[^)]+\.list)\)", (root / "SOURCES.md").read_text(encoding="utf-8"), _re.M):
        out[path] = label
    return out


labels = _labels(ROOT)


def file_id(f):
    parts = Path(f).parts
    return f"{parts[1]}/{Path(f).stem}"


# ------------------------------------------------------------------ 分配
assign = defaultdict(list)      # target -> [(value, source_file)]
origin = {}                     # target -> first source file
moves = []                      # (source_file, value, target)
errors = []

for f in surge_files:
    rules = read_rules(f)
    if len(rules) != len(set(rules)):
        errors.append(f"{f} 含重复行")
    if f in D.MERGE:
        targets = {v: D.MERGE[f] for v in rules}
    else:
        default = D.RENAME.get(f, file_id(f))
        targets = {}
        for target, values in D.SPLIT.get(f, {}).items():
            for v in values.split():
                if v not in rules:
                    errors.append(f"{f}: 拆分值 {v} 不在原文件")
                elif v in targets:
                    errors.append(f"{f}: {v} 被分配两次")
                else:
                    targets[v] = target
        for v in rules:
            if v not in targets:
                if default is None:
                    errors.append(f"{f}: {v} 未分配且原文件无剩余主库")
                targets[v] = default
    for (of, ov, nid, *_rest) in D.APPROVED_SPLITS:
        if of == f:
            if ov not in targets:
                errors.append(f"{f}: 批准拆分值 {ov} 不在原文件")
            targets[ov] = nid
    for v in rules:
        t = targets[v]
        assign[t].append((v, f))
        origin.setdefault(t, f)
        moves.append((f, v, t))

all_values = [v for vs in assign.values() for v, _ in vs]
dups = {v for v in all_values if all_values.count(v) > 1} if len(all_values) != len(set(all_values)) else set()
if dups:
    errors.append(f"重复归属：{sorted(dups)[:10]}")
total_rules = sum(len(read_rules(f)) for f in surge_files)
if len(all_values) != total_rules:
    errors.append(f"规则数不守恒：{len(all_values)} != {total_rules}")

for (_f, _v, nid, title, entry, cn) in D.APPROVED_SPLITS:
    D.NEW.setdefault(nid, (title, entry, cn))
for nid, cn in D.CN_OVERRIDE.items():
    D.NEW[nid] = D.NEW[nid][:2] + (cn,)
for nid in D.NEW:
    if nid not in assign:
        errors.append(f"NEW 中的 {nid} 没有任何规则")

if errors:
    print("\n".join(errors))
    sys.exit(1)

# ------------------------------------------------------------------ 服务元数据
shared_ids = {t for t in assign if t.startswith("@")}
main_ids = sorted(t for t in assign if not t.startswith("@"))


def title_of(sid):
    if sid in D.NEW:
        return D.NEW[sid][0]
    if sid in D.TITLE:
        return D.TITLE[sid]
    f = origin[sid]
    if f in labels:
        return labels[f].split(" · ")[0]
    return Path(f).stem


def is_cn(sid):
    if sid in D.NEW:
        return D.NEW[sid][2]
    return origin[sid] in cn_files


def entry_of(sid):
    if sid in D.NEW:
        return D.NEW[sid][1]
    if sid in D.ENTRY:
        return D.ENTRY[sid]
    vals = [v for v, _ in assign[sid] if not v.startswith("#")]
    if not vals:
        return "仅服务 IP"
    for v in vals:
        if v.startswith("."):
            return v[1:]
    for v in vals:
        if "api" not in v and "static" not in v:
            return v
    return vals[0]


def scene_of(sid):
    cat = sid.split("/")[0]
    if cat in D.SCENE_PENDING_CATEGORIES:
        return f"待批 {D.SCENE_PENDING_CATEGORIES[cat]}"
    if is_cn(sid):
        return "国内直连"
    if sid in D.SCENE_OVERRIDE:
        return D.SCENE_OVERRIDE[sid]
    return D.CATEGORY_SCENE.get(cat, "国外常用")


THIRD_PARTY = [
    (re.compile(r"(akamaized\.net|akamaihd\.net|akadns\.net|edgesuite\.net|edgekey\.net)$"), ()),
    (re.compile(r"fastly-edge\.com$"), ()),
    (re.compile(r"\.cloudflare\.com$"), ("Cloud/Cloudflare", "SpeedTest/Cloudflare", "Network/Cloudflare")),
    (re.compile(r"(\.blob\.core\.windows\.net|\.trafficmanager\.net|\.webpubsub\.azure\.com)$"), ("Microsoft/",)),
    (re.compile(r"\.s3\.amazonaws\.com$"), ("Cloud/AWS",)),
    (re.compile(r"\.storage\.googleapis\.com$"), ("Google/", "Cloud/Firebase")),
    (re.compile(r"\.myqcloud\.com$"), ("Cloud/TencentCloud",)),
    (re.compile(r"(^|\.)(quoracdn\.net|ksyun\.com)$"), ()),
]


def third_party(sid):
    out = []
    for v, _ in assign[sid]:
        h = v.lstrip(".#")
        for pat, owners in THIRD_PARTY:
            if pat.search(h) and not any(sid.startswith(o) for o in owners):
                out.append(v)
                break
    return out


def criteria(sid):
    src = sorted({f for _, f in assign[sid]})
    c = ["1"]
    if sid in D.NEW and len(src) == 1 and src[0] != f"Surge/{sid}.list":
        c.append("1 拆出")
    if len(src) > 1:
        c.append("1 并入")
    if third_party(sid):
        c.append("2②")
    c.append("4")
    return "、".join(dict.fromkeys(c))


# ------------------------------------------------------------------ 共享源
shared_rows = []
for sid in sorted(shared_ids):
    desc, users = D.SHARED[sid]
    resolved = sorted({m for m in main_ids for u in users if m == u or (u.endswith("/") and m.startswith(u)) or (u.endswith("*") and m.startswith(u[:-1]))})
    scenes = sorted({scene_of(m) for m in resolved})
    shared_rows.append((sid, desc, resolved, scenes))

# ------------------------------------------------------------------ 细分核对（第 3 条）
spec_md = (ROOT / "SPECIFIC.md").read_text()
spec_parent = {}
for line in spec_md.split("\n"):
    m = re.search(r"\((Specific/[^)]+\.list)\)", line)
    p = re.search(r"\((Surge/[^)]+\.list)\)", line)
    if m and p and line.startswith("| ["):
        spec_parent[m.group(1)] = p.group(1)

value_owner = {v: t for t, vs in assign.items() for v, _ in vs}


def covering(value):
    if value in value_owner:
        return value_owner[value]
    host = value.lstrip(".")
    labels_ = host.split(".")
    for i in range(1, len(labels_)):
        cand = "." + ".".join(labels_[i:])
        if cand in value_owner:
            return value_owner[cand]
    return None


S3_CLASS = {
    "Cloud/AWSS3.list": ("✓", "云存储（第 3 条 a 明列）"),
    "Cloud/AliyunOSS.list": ("✓", "云存储（第 3 条 a 明列）"),
    "Apple/UpdateDownload.list": ("?", "系统更新下载"),
    "Developer/GitHubDownloads.list": ("?", "Release 与大文件下载"),
    "Developer/GitHubPackages.list": ("?", "软件包分发"),
    "Cloud/AWSECR.list": ("?", "容器镜像分发"),
    "Google/FCMDelivery.list": ("?", "推送通道"),
    "Apple/APNsPush.list": ("?", "推送通道"),
}
S3_NO = {
    "API": "接口端点（同第 3 条 OpenAI API 例）", "Auth": "登录认证（同第 3 条 OpenAI Auth 例）",
}


def s3_of(rel):
    if rel in S3_CLASS:
        return S3_CLASS[rel]
    name = Path(rel).stem
    if re.search(r"API|Platform|Console|Compute|Credentials|Bedrock", name):
        return ("✗", "接口/控制台/计算端点，与第 3 条 OpenAI API 例同类")
    if re.search(r"Login|Account|SignIn|Auth|Verification|OCSP|Exchange|Personal", name):
        return ("✗", "登录、认证或基础功能，与第 3 条 OpenAI Auth 例同类")
    return ("✗", "不属于 a 类地区/线路需求或 b 类广告追踪")


specific_rows = []
for p in sorted((ROOT / "Specific").glob("*/*.list")):
    rel = str(p.relative_to(ROOT))
    short = rel[len("Specific/"):]
    vals = read_rules(rel)
    owners = {covering(v) for v in vals}
    parent_new = sorted(o for o in owners if o)
    c1 = "✓" if len(parent_new) == 1 and not parent_new[0].startswith("@") else "✗"
    c2 = "✓" if len(vals) >= 5 else "✗"
    s3, why = s3_of(short)
    became_main = [o for o in parent_new if o in D.NEW and Path(short).stem.lower() in o.lower()]
    if c1 == c2 == s3 == "✓":
        verdict = "拆"
    elif c1 == "✓" and c2 == "✓" and s3 == "?":
        verdict = "待批 E-07"
    else:
        verdict = "不拆"
    specific_rows.append(dict(file=rel, n=len(vals), parent_old=spec_parent.get(rel, "?"),
                              parent_new="、".join(parent_new), c1=c1, c2=c2, c3=s3, why=why, verdict=verdict,
                              note=("已作为独立主库" if became_main else "")))

# ------------------------------------------------------------------ E-09 地区 IP 与服务 IP 重叠
region_nets = []
for p in sorted((ROOT / "Regions/APNIC").glob("??.list")):
    for l in p.read_text().split("\n"):
        if l:
            region_nets.append((p.stem, ipaddress.ip_network(l.split(",")[1])))
ip_overlaps = []
for sid in main_ids:
    for v, _ in assign[sid]:
        if v.startswith("#"):
            net = ipaddress.ip_network(v[1:])
            for cc, rn in region_nets:
                if rn.version == net.version and rn.overlaps(net):
                    ip_overlaps.append((sid, v[1:], cc, str(rn)))

# ------------------------------------------------------------------ E-06 国际服务中的国内入口
cn_in_global = []
for sid in main_ids:
    if is_cn(sid):
        continue
    for v, _ in assign[sid]:
        h = v.lstrip(".#")
        if re.search(r"(\.cn$|\.com\.cn$|^cn\.|-cn\.|\.google\.cn$)", h):
            cn_in_global.append((sid, v))

# ------------------------------------------------------------------ 输出 CSV
with open(OUT / "classification.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["主库", "名称", "独立入口", "国内", "所在聚合", "规则数", "细分", "命中条号", "原文件来源", "第三方域名（2②标注）", "例外"])
    for sid in main_ids:
        src = sorted({f for _, f in assign[sid]})
        subs = [r["file"] for r in specific_rows if r["verdict"] == "拆" and r["parent_new"] == sid]
        w.writerow([sid, title_of(sid), entry_of(sid), "是" if is_cn(sid) else "", scene_of(sid), len(assign[sid]),
                    "、".join(Path(s).stem for s in subs), criteria(sid) + ("、3" if subs else ""),
                    "；".join(src), " ".join(third_party(sid)), "；".join(D.SERVICE_FLAGS.get(sid, []))])

with open(OUT / "domain-moves.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["原文件", "规则", "新归属"])
    for f, v, t in moves:
        if t != file_id(f):
            w.writerow([f, v, t])

with open(OUT / "specific-review.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["细分文件", "规则数", "原所属主库", "新所属主库", "①可干净分开", "②≥5", "③a/b", "③说明", "结论", "备注"])
    for r in specific_rows:
        w.writerow([r["file"], r["n"], r["parent_old"], r["parent_new"], r["c1"], r["c2"], r["c3"], r["why"], r["verdict"], r["note"]])

# ------------------------------------------------------------------ 统计
scene_count = defaultdict(int)
scene_rules = defaultdict(int)
for sid in main_ids:
    scene_count[scene_of(sid)] += 1
    scene_rules[scene_of(sid)] += len(assign[sid])
split_files = [f for f in D.SPLIT]
untouched = [f for f in surge_files if f not in D.SPLIT and f not in D.MERGE and f not in D.RENAME]
summary = dict(
    old_main=len(surge_files), old_rules=total_rules, new_main=len(main_ids), shared=len(shared_ids),
    platform=len([s for s in main_ids if s.endswith("-System") or s == "Google/Android"]),
    new_services=len(D.NEW), split_files=len(split_files), merged_files=len(D.MERGE), untouched=len(untouched),
    moved_rules=sum(1 for f, v, t in moves if t != file_id(f)),
    specific_split=sum(1 for r in specific_rows if r["verdict"] == "拆"),
    specific_pending=sum(1 for r in specific_rows if r["verdict"].startswith("待批")),
    specific_drop=sum(1 for r in specific_rows if r["verdict"] == "不拆"),
    scenes={k: (scene_count[k], scene_rules[k]) for k in sorted(scene_count)},
    ip_overlaps=len(ip_overlaps), cn_in_global=len(cn_in_global),
)
json.dump(dict(summary=summary, shared=[(s, d, u, sc) for s, d, u, sc in shared_rows],
               ip_overlaps=ip_overlaps, cn_in_global=cn_in_global),
          open(OUT / "summary.json", "w"), ensure_ascii=False, indent=1)

# ------------------------------------------------------------------ 一致性自查
checks = []
checks.append(("每条原规则恰好归属一处", len(all_values) == total_rules and not dups, f"{total_rules} 条，0 重复"))
empty = [s for s in main_ids if not assign[s]]
checks.append(("无空主库", not empty, f"{len(main_ids)} 份主库均有规则"))
lonely = [s for s, d, u, sc in shared_rows if len(u) < 2]
checks.append(("共享源被 ≥2 份主库引用", not lonely, "未满足：" + "、".join(lonely) if lonely else "全部满足"))
cross = [(s, sc) for s, d, u, sc in shared_rows if len(sc) > 1]
checks.append(("共享源只落在一个聚合场景", not cross, f"{len(cross)} 份跨场景（E-10）"))
noscene = [s for s in main_ids if scene_of(s).startswith("待批")]
checks.append(("每份主库有且只有一个场景", not noscene, f"{len(noscene)} 份场景待批（E-05）"))
pairs = [("AI/Trae", "AI/TraeCN"), ("AI/Coze", "AI/CozeCN"), ("AI/Kling", "AI/KlingCN"), ("AI/MiniMax", "AI/MiniMaxCN"),
         ("AI/SiliconFlow", "AI/SiliconFlowCN"), ("Productivity/WPS", "Productivity/WPSCN"), ("Game/TapTap", "Game/TapTapCN"),
         ("Travel/Airbnb", "Travel/AirbnbCN"), ("Travel/Hilton", "Travel/HiltonCN"), ("Media/Bilibili", "Media/BilibiliIntl"),
         ("Media/IQIYI", "Media/iQIYIIntl"), ("Game/GenshinImpact", "Game/YuanshenCN"), ("Productivity/TencentMeeting", "Productivity/VooV")]
bad_pairs = [p for p in pairs if not (is_cn(p[1]) != is_cn(p[0]) and scene_of(p[0]) != scene_of(p[1]))]
checks.append(("国内/国际版成对且场景不同", not bad_pairs, f"{len(pairs)} 对核对" + (f"，异常 {bad_pairs}" if bad_pairs else "")))
json.dump(checks, open(OUT / "checks.json", "w"), ensure_ascii=False, indent=1)

print(json.dumps(summary, ensure_ascii=False, indent=1))
for name, ok, detail in checks:
    print(("✓ " if ok else "✗ ") + name + "：" + detail)
