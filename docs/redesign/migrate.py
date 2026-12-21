"""一次性迁移：按已批准的分类表，把旧 Surge/Specific 规则与 SOURCES.md 依据迁成 sources/ 结构化源文件。

python3 -B docs/redesign/migrate.py
迁移完成后 sources/ 是唯一人工维护的数据；本脚本只用于留档和复现，不参与日常构建。
"""
import json
import re
import runpy
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import atlas  # noqa: E402

G = runpy.run_path(str(Path(__file__).with_name("gen_classification.py")), run_name="classification")
D = G["D"]
assign, main_ids = G["assign"], G["main_ids"]


def key_of(line):
    kind, value = line.split(",")[:2]
    return kind, value


# ------------------------------------------------------------------ 旧文件逐行位置（兼容层的唯一依据）
legacy_pos = defaultdict(list)          # (kind, value) -> ["Surge/x.list:3", ...]
surge_line = {}                         # (old_file, notation) -> rule line
for folder in ("Surge", "Specific"):
    for path in sorted((ROOT / folder).rglob("*.list")):
        rel = path.relative_to(ROOT).as_posix()
        for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            legacy_pos[key_of(line)].append(f"{rel}:{n}")
            if folder == "Surge":
                surge_line[(rel, G["notation"](line))] = line


# ------------------------------------------------------------------ SOURCES.md 依据
LINK = re.compile(r"\[([^\]]*)\]\((https://[^)\s]+)\)")


def plain(text):
    return re.sub(r"\s+", " ", LINK.sub(r"\1", text).replace("`", "")).strip()


evidence = {}                           # (old_file, kind, value) -> dict
section = sub = None
section_link = None
for line in (ROOT / "SOURCES.md").read_text(encoding="utf-8").splitlines():
    if line.startswith("## "):
        m = LINK.match(line[3:])
        section_link = (m[1], m[2]) if m else None
        section, sub = (m[1] if m else line[3:].strip()), None
        continue
    if line.startswith("### "):
        sub = line[4:].strip()
        continue
    if not line.startswith("| ["):
        continue
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    old = re.search(r"\]\((Surge/[^)]+\.list)\)", cells[0])[1]
    links = [m for c in cells[1:] for m in LINK.finditer(c)]
    if links:
        label, url = links[0][1], links[0][2]
        source = f"{section} · {label}" if section_link is None else f"{section_link[0]} · {label}"
    else:
        label, url = section_link
        source = label
    note = plain(" ".join(cells[2:])) if len(cells) > 2 else ""
    if links and note.startswith(plain(links[0][0])):
        note = note[len(plain(links[0][0])):].strip()
    for token in re.findall(r"`([^`]+)`", line):
        if "/" in token:
            kind = "IP-CIDR" if ":" not in token else "IP-CIDR6"
            value = token
        elif token.startswith("*."):
            kind, value = "DOMAIN-SUFFIX", token[2:]
        else:
            kind, value = "DOMAIN", token
        item = {"source": source, "url": url}
        if note:
            item["note"] = note
        evidence[(old, kind, value)] = item


# ------------------------------------------------------------------ 作用标注
def role_of(sid, kind, value, entry, third):
    if kind.startswith("IP-CIDR"):
        return "服务 IP"
    host = value
    if third:
        return f"第三方 CDN/托管：由{G['title_of'](sid) if not sid.startswith('@') else '共用产品'}实际使用（2②）"
    if entry and (host == entry or host == "www." + entry or entry.startswith(host + "/")):
        return "入口"
    first = host.split(".")[0]
    words = re.split(r"[-\d]+", first)
    has = lambda *ws: any(w in words for w in ws) or first in ws
    if has("api", "apis", "gateway", "graphql", "rpc"):
        return "接口"
    if has("auth", "login", "account", "accounts", "sso", "id", "passport", "oauth", "signin", "idp", "idmsa"):
        return "账号登录"
    if has("push", "mtalk", "notify", "notifications", "fcm"):
        return "推送"
    if has("download", "downloads", "dl", "update", "updates", "swcdn", "release", "releases", "mirror"):
        return "下载更新"
    if has("telemetry", "analytics", "stats", "stat", "log", "logs", "metrics", "collector", "beacon", "tracking"):
        return "统计遥测"
    if has("cdn", "static", "assets", "asset", "img", "image", "images", "media", "video", "videos", "pic", "pics",
           "s", "st", "res", "resource", "resources", "upload", "uploads", "files", "content"):
        return "静态资源/CDN"
    if re.search(r"(cdn|static|img|assets|usercontent|media)", host.split(".")[-2] if "." in host else host):
        return "静态资源/CDN"
    if kind == "DOMAIN-SUFFIX":
        return "官方域名（含子域）"
    return "业务主机"


# ------------------------------------------------------------------ 组装
def rule_items(sid, entry):
    third = set(G["third_party"](sid)) if not sid.startswith("@") else set()
    if sid.startswith("@"):
        third = {v for v, _ in assign[sid] if any(p.search(v.lstrip(".#")) for p, _o in G["THIRD_PARTY"])}
    rows = []
    for v, old in assign[sid]:
        line = surge_line[(old, v)]
        kind, value = key_of(line)
        ev = evidence.get((old, kind, value))
        if ev is None:
            raise SystemExit(f"缺少依据 {old} {line}")
        item = {"rule": line, "role": role_of(sid, kind, value, entry, v in third)}
        item.update(ev)
        item["legacy"] = legacy_pos[(kind, value)]
        rows.append(item)
    rows.sort(key=lambda r: (r["legacy"][0].split(":")[0], int(r["legacy"][0].split(":")[1])))
    return rows


shared_users = {sid: users for sid, _desc, users, _sc in G["shared_rows"]}
uses = defaultdict(list)
for sid, users in shared_users.items():
    for u in users:
        uses[u].append(sid)

SUBSETS = {"Cloud/AWS": ("Specific/Cloud/AWSS3.list", "Cloud/AWS-S3", "Amazon S3"),
           "Cloud/Aliyun": ("Specific/Cloud/AliyunOSS.list", "Cloud/Aliyun-OSS", "阿里云 OSS")}

out = ROOT / "sources"
written = set()
claimed_specific = set()
for sid in main_ids:
    entry = G["entry_of"](sid)
    scene = G["scene_of"](sid)
    flags = [f for f in D.SERVICE_FLAGS.get(sid, [])]
    for v, _ in assign[sid]:
        flags += [f"{v}：{x}" for x in D.DOMAIN_FLAGS.get(v, [])]
    data = {
        "id": sid,
        "name": G["title_of"](sid),
        "entry": entry if entry not in ("无（系统级）", "仅服务 IP") else None,
        "region": "cn" if G["is_cn"](sid) else "global",
        "scene": None if scene.startswith("待批") else scene,
        "shared": sorted(uses.get(sid, [])),
        "notes": flags,
        "rules": rule_items(sid, entry),
    }
    if data["scene"] is None:
        data["notes"].insert(0, "E-05 批复 B：不进任何场景聚合，只提供主库")
    if sid in D.NEW and D.NEW[sid][1].startswith("无"):
        data["entry"] = None
    if sid in SUBSETS:
        spec, subid, subname = SUBSETS[sid]
        lines = (ROOT / spec).read_text(encoding="utf-8").splitlines()
        data["subsets"] = [{"id": subid, "name": subname, "criteria": "3 ①②③(a)", "rules": lines}]
        claimed_specific.add(spec)
    path = out / "services" / f"{sid}.json"
    atlas.write_json(path, data)
    written.add(path)

for sid, desc, users, scenes in G["shared_rows"]:
    data = {"id": sid, "name": desc, "users": users, "rules": rule_items(sid, None)}
    atlas.write_json(out / "shared" / f"{sid[1:]}.json", data)

# 旧细分文件里比主库更窄、不在任何主库中的条目，只用于旧 URL
owned = {key_of(item_line) for item_line in surge_line.values()}
extra = []
seen = set()
for path in sorted((ROOT / "Specific").rglob("*.list")):
    for line in path.read_text(encoding="utf-8").splitlines():
        k = key_of(line)
        if k not in owned and k not in seen:
            seen.add(k)
            extra.append({"rule": line, "legacy": legacy_pos[k]})
atlas.write_json(out / "compat" / "specific-extra.json", {
    "note": "旧细分 URL 中比主库更窄的条目（如 AWS S3 各地区主机），被主库后缀覆盖；只用于生成旧 Specific/ 文件。",
    "rules": extra})
print(f"{len(written)} 份主库，{len(G['shared_rows'])} 份共享源，{len(extra)} 条兼容专用细分条目")
