"""覆盖矩阵（第 8 条）：对照 blackmatrix7、Loyalsoldier、ACL4SSR，输出差异报告。

python3 tools/coverage.py --fetch            拉取三个上游到缓存目录（git 稀疏克隆，只读）
python3 tools/coverage.py --write            生成 docs/coverage/ 矩阵与差异报告

只借鉴覆盖范围：上游条目只用于比较，不会写入任何规则文件。补缺必须在 sources/
逐条写明依据；拿不准的进 sources/coverage/pending.json 待确认。
"""
import argparse
import json
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

import atlas

ROOT = atlas.ROOT
CACHE = Path(".cache/upstream")
OUT = ROOT / "docs/coverage"
MAP = ROOT / "sources/coverage/map.json"
PENDING = ROOT / "sources/coverage/pending.json"

UPSTREAMS = {
    "blackmatrix7": {
        "title": "blackmatrix7/ios_rule_script",
        "repo": "https://github.com/blackmatrix7/ios_rule_script.git",
        "branch": "master",
        "sparse": "rule/Surge",
        "license": "GPL-2.0",
        "web": "https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge",
    },
    "ACL4SSR": {
        "title": "ACL4SSR/ACL4SSR",
        "repo": "https://github.com/ACL4SSR/ACL4SSR.git",
        "branch": "master",
        "sparse": "Clash",
        "license": "CC-BY-SA-4.0",
        "web": "https://github.com/ACL4SSR/ACL4SSR/tree/master/Clash",
    },
    "Loyalsoldier": {
        "title": "Loyalsoldier/surge-rules",
        "repo": "https://github.com/Loyalsoldier/surge-rules.git",
        "branch": "release",
        "sparse": None,
        "license": "GPL-3.0",
        "web": "https://github.com/Loyalsoldier/surge-rules/tree/release",
    },
}
# Loyalsoldier 是分类级清单，按场景/家族比较
LOYALSOLDIER_SETS = {
    "apple.txt": "Apple 家族", "icloud.txt": "iCloud", "google.txt": "Google 家族",
    "telegramcidr.txt": "Telegram IP", "proxy.txt": "代理（海外）", "direct.txt": "直连（国内）",
    "gfw.txt": "GFW 列表",
}
SKIP_KINDS = {"DOMAIN-KEYWORD", "DOMAIN-WILDCARD", "USER-AGENT", "PROCESS-NAME", "URL-REGEX", "IP-ASN",
              "GEOIP", "DEST-PORT", "SRC-IP", "AND", "OR", "NOT", "IP-CIDR", "IP-CIDR6", "IP6-CIDR"}
HOST = re.compile(r"(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}")


# ------------------------------------------------------------------ 拉取
def fetch(cache=CACHE):
    cache.mkdir(parents=True, exist_ok=True)
    for key, up in UPSTREAMS.items():
        target = cache / key
        if target.exists():
            subprocess.run(["git", "-C", str(target), "fetch", "-q", "--depth", "1", "origin", up["branch"]], check=True)
            subprocess.run(["git", "-C", str(target), "reset", "-q", "--hard", "FETCH_HEAD"], check=True)
            continue
        cmd = ["git", "clone", "-q", "--depth", "1", "-b", up["branch"]]
        if up["sparse"]:
            cmd += ["--filter=blob:none", "--sparse"]
        subprocess.run(cmd + [up["repo"], str(target)], check=True)
        if up["sparse"]:
            subprocess.run(["git", "-C", str(target), "sparse-checkout", "set", up["sparse"]], check=True)


def revision(path):
    out = subprocess.run(["git", "-C", str(path), "log", "-1", "--format=%h %cs"], capture_output=True, text=True)
    return out.stdout.strip() or "未知"


# ------------------------------------------------------------------ 解析
def parse_lines(text, domainset=False):
    """返回 (可比较条目 [(kind, value)], 不可比较条数)。"""
    items, skipped = [], 0
    for raw in text.splitlines():
        line = raw.split("#")[0].split("//")[0].strip()
        if not line or line.startswith(("payload", "[", ";")):
            continue
        if line.startswith("- "):
            line = line[2:].strip().strip("'\"")
        if domainset or "," not in line:
            host = line.lstrip("+.").lower()
            if HOST.fullmatch(host):
                items.append(("DOMAIN-SUFFIX" if line.startswith((".", "+.")) else "DOMAIN", host))
            else:
                skipped += 1
            continue
        kind, value = [p.strip() for p in line.split(",")[:2]]
        kind = kind.upper()
        if kind in ("DOMAIN", "DOMAIN-SUFFIX") and HOST.fullmatch(value.lower()):
            items.append((kind, value.lower()))
        else:
            skipped += 1
    return items, skipped


def load_upstreams(cache=CACHE):
    lists = {}  # (upstream, name) -> {"items":..., "skipped":..., "path":...}
    bm = cache / "blackmatrix7/rule/Surge"
    for folder in sorted(p for p in bm.iterdir() if p.is_dir()) if bm.exists() else []:
        path = folder / f"{folder.name}.list"
        if path.exists():
            items, skipped = parse_lines(path.read_text(encoding="utf-8", errors="replace"))
            lists[("blackmatrix7", folder.name)] = {"items": items, "skipped": skipped,
                                                   "path": f"rule/Surge/{folder.name}/{folder.name}.list"}
    acl = cache / "ACL4SSR/Clash"
    for path in sorted([*acl.glob("Ruleset/*.list"), *acl.glob("*.list")]) if acl.exists() else []:
        items, skipped = parse_lines(path.read_text(encoding="utf-8", errors="replace"))
        lists[("ACL4SSR", path.stem)] = {"items": items, "skipped": skipped,
                                        "path": path.relative_to(cache / "ACL4SSR").as_posix()}
    ls = cache / "Loyalsoldier"
    for name in LOYALSOLDIER_SETS:
        path = ls / name
        if path.exists():
            items, skipped = parse_lines(path.read_text(encoding="utf-8", errors="replace"),
                                         domainset=not name.endswith("cidr.txt"))
            lists[("Loyalsoldier", name)] = {"items": items, "skipped": skipped, "path": name}
    return lists


# ------------------------------------------------------------------ 本库匹配
class Matcher:
    def __init__(self, a):
        self.exact, self.suffix = {}, {}
        for sid, data in {**a.services, **a.shared}.items():
            for r in data["rules"]:
                kind, value = r["rule"].split(",")[:2]
                if kind == "DOMAIN":
                    self.exact[value] = sid
                elif kind == "DOMAIN-SUFFIX":
                    self.suffix[value] = sid

    def owner(self, host):
        if host in self.exact:
            return self.exact[host]
        parts = host.split(".")
        for i in range(len(parts) - 1):
            s = ".".join(parts[i:])
            if s in self.suffix:
                return self.suffix[s]
        return None

    def cover(self, kind, value):
        """上游条目被本库哪份文件覆盖；DOMAIN-SUFFIX 只有在本库后缀同样宽或更宽时才算覆盖。"""
        if kind == "DOMAIN":
            return self.owner(value)
        parts = value.split(".")
        for i in range(len(parts) - 1):
            s = ".".join(parts[i:])
            if s in self.suffix:
                return self.suffix[s]
        return None


def norm(text):
    return re.sub(r"[^a-z0-9]", "", text.lower())


def auto_map(a, lists, manual):
    """上游清单 -> 本库服务：先用人工映射，再按规范化名称精确匹配。"""
    by_name = defaultdict(set)
    for sid, data in a.services.items():
        by_name[norm(sid.split("/")[1])].add(sid)
        by_name[norm(data["name"])].add(sid)
    mapping = {}
    for (up, name) in lists:
        key = f"{up}:{name}"
        if key in manual:
            mapping[(up, name)] = manual[key]
        elif up != "Loyalsoldier" and len(by_name.get(norm(name), ())) == 1:
            mapping[(up, name)] = sorted(by_name[norm(name)])
    # 名称对不上的，按重合推断：本库某几份主库覆盖了该清单过半条目，且每份至少占 20%
    m = Matcher(a)
    for (up, name), data in lists.items():
        if (up, name) in mapping or up == "Loyalsoldier" or len(data["items"]) < 3 or len(data["items"]) > 3000:
            continue
        counts = defaultdict(int)
        for kind, value in data["items"]:
            owner = m.cover(kind, value)
            if owner and not owner.startswith("@"):
                counts[owner] += 1
        total = len(data["items"])
        picked = [s for s, n in sorted(counts.items(), key=lambda x: -x[1]) if n >= 0.2 * total][:5]
        if picked and sum(counts[s] for s in picked) >= 0.5 * total:
            mapping[(up, name)] = sorted(picked)
            INFERRED.add((up, name))
    return mapping


INFERRED = set()


# ------------------------------------------------------------------ 矩阵
def analyse(a, lists, mapping):
    m = Matcher(a)
    families = {}
    for sid in a.services:
        families.setdefault(sid.split("/")[0], set()).add(sid)
    rows = []
    for (up, name), data in lists.items():
        targets = mapping.get((up, name), [])
        same, other, gaps = 0, defaultdict(int), []
        for kind, value in data["items"]:
            owner = m.cover(kind, value)
            if owner is None:
                gaps.append(f"{'.' if kind == 'DOMAIN-SUFFIX' else ''}{value}")
            elif owner in targets or (owner.startswith("@") and any(t in a.shared[owner]["users"] for t in targets)):
                same += 1
            else:
                other[owner] += 1
        total = len(data["items"])
        rows.append({
            "upstream": up, "list": name, "path": data["path"], "targets": targets,
            "total": total, "skipped": data["skipped"], "same": same,
            "elsewhere": sum(other.values()), "elsewhere_top": sorted(other.items(), key=lambda x: -x[1])[:5],
            "gaps": gaps, "covered": round(100 * (total - len(gaps)) / total, 1) if total else None,
        })
    by_service = defaultdict(list)
    for r in rows:
        for t in r["targets"]:
            by_service[t].append(r)
    return rows, by_service


def write_reports(a, lists, mapping, rows, by_service, cache=CACHE):
    OUT.mkdir(parents=True, exist_ok=True)
    revs = {k: revision(cache / k) for k in UPSTREAMS}
    pending = json.loads(PENDING.read_text(encoding="utf-8")) if PENDING.exists() else {"items": []}
    pend = {p["value"]: p for p in pending["items"]}
    lic = "、".join(f"[{u['title']}]({u['web']})（{u['license']}，{revs[k]}）" for k, u in UPSTREAMS.items())
    mapped = [r for r in rows if r["targets"]]
    gaps_mapped = sorted({g for r in mapped for g in r["gaps"]})
    lines = ["# 覆盖矩阵", "",
             f"对照上游：{lic}。只比较覆盖范围，上游条目不写入本库；补缺须在 `sources/` 逐条写明依据。", "",
             "**覆盖率**＝上游可比较条目（DOMAIN / DOMAIN-SUFFIX）中已被本库任一主库或共享源命中的比例。"
             "DOMAIN-KEYWORD、进程名、IP 等无法逐条比较，单列为「不可比」。", "",
             "## 一、按上游汇总", "",
             "| 上游 | 清单数 | 已映射到本库服务 | 可比条目 | 已覆盖 | 未覆盖 | 不可比 |",
             "| --- | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for up in UPSTREAMS:
        rs = [r for r in rows if r["upstream"] == up]
        tot = sum(r["total"] for r in rs)
        gap = sum(len(r["gaps"]) for r in rs)
        lines.append(f"| {up} | {len(rs)} | {sum(1 for r in rs if r['targets'])} | {tot} | {tot - gap} | {gap} | "
                     f"{sum(r['skipped'] for r in rs)} |")
    lines += ["", "## 二、Loyalsoldier 分类级对照", "",
              "| 清单 | 含义 | 可比条目 | 本库已覆盖 | 覆盖率 | 主要落在 |", "| --- | --- | ---: | ---: | ---: | --- |"]
    for r in rows:
        if r["upstream"] != "Loyalsoldier":
            continue
        top = "、".join(f"{s}（{n}）" for s, n in r["elsewhere_top"][:3])
        lines.append(f"| {r['list']} | {LOYALSOLDIER_SETS[r['list']]} | {r['total']} | {r['total'] - len(r['gaps'])} | "
                     f"{r['covered'] if r['covered'] is not None else '—'}{'%' if r['covered'] is not None else ''} | {top} |")
    lines += ["", "`direct.txt`、`proxy.txt`、`gfw.txt` 是数万条的整体名单，本库按服务收录，不追求整包覆盖，只作参考。", "",
              "## 三、按本库服务", "",
              f"共 {len(by_service)} 份主库与上游服务清单对上；下表列出覆盖率和未覆盖条数（明细见 [DIFF.md](DIFF.md)）。", "",
              "| 本库主库 | 场景 | 上游清单 | 可比条目 | 同服务覆盖 | 归在本库其他文件 | 未覆盖 | 覆盖率 |",
              "| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |"]
    for sid in sorted(by_service):
        for r in by_service[sid]:
            lines.append(f"| {sid} | {a.services[sid].get('scene') or '—'} | {r['upstream']}:{r['list']} | {r['total']} | "
                         f"{r['same']} | {r['elsewhere']} | {len(r['gaps'])} | {str(r['covered']) + '%' if r['covered'] is not None else '—（上游只有关键词或 IP）'} |")
    unmapped = [r for r in rows if not r["targets"] and r["upstream"] != "Loyalsoldier"]
    lines += ["", "## 四、上游有、本库没有对应服务的清单", "",
              f"共 {len(unmapped)} 份。表中「已覆盖」说明这些域名已在本库其他服务中。", "",
              "| 上游清单 | 可比条目 | 已覆盖 | 覆盖率 |", "| --- | ---: | ---: | ---: |"]
    for r in sorted(unmapped, key=lambda r: (r["upstream"], r["list"].lower())):
        lines.append(f"| {r['upstream']}:{r['list']} | {r['total']} | {r['total'] - len(r['gaps'])} | "
                     f"{str(r['covered']) + '%' if r['covered'] is not None else '—'} |")
    (OUT / "MATRIX.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    diff = ["# 覆盖差异报告", "",
            "列出已映射服务中，上游收录而本库未覆盖的条目。处理方式：有第一方依据的写入 `sources/` 并标注依据；"
            "拿不准的记入 [待确认清单](../../sources/coverage/pending.json)；失效或非该服务专属的不收。", "",
            f"未覆盖条目共 {len(gaps_mapped)} 个（去重），其中已判定 {sum(1 for g in gaps_mapped if g in pend)} 个。", "",
            "| 本库主库 | 上游清单 | 未覆盖条目 | 处理 |", "| --- | --- | --- | --- |"]
    for sid in sorted(by_service):
        for r in by_service[sid]:
            for g in r["gaps"]:
                p = pend.get(g)
                status = f"{p['status']}：{p['reason']}" if p else "未判定"
                diff.append(f"| {sid} | {r['upstream']}:{r['list']} | `{g}` | {status} |")
    (OUT / "DIFF.md").write_text("\n".join(diff) + "\n", encoding="utf-8")
    data = {"upstreams": {k: {**{x: u[x] for x in ("title", "license", "web")}, "revision": revs[k]}
                          for k, u in UPSTREAMS.items()},
            "services": {sid: [{k: r[k] for k in ("upstream", "list", "total", "same", "elsewhere", "covered")}
                               | {"gaps": len(r["gaps"])} for r in rs] for sid, rs in sorted(by_service.items())}}
    (OUT / "coverage.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return gaps_mapped


def save_pending(cands):
    items = sorted(cands.values(), key=lambda c: (c["service"], c["status"], c["value"]))
    PENDING.parent.mkdir(parents=True, exist_ok=True)
    PENDING.write_text(json.dumps({
        "note": "覆盖差异逐条判定：收录（有第一方依据，已写入 sources/）、不收（失效、CNAME、非专属）、待确认（缺依据）。",
        "items": items}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    from collections import Counter
    print("判定：", dict(Counter(c["status"] for c in items)))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--fetch", action="store_true")
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--cache", type=Path, default=CACHE)
    parser.add_argument("--verify", action="store_true", help="联网核验未覆盖条目，写入 sources/coverage/pending.json")
    args = parser.parse_args()
    if args.fetch:
        fetch(args.cache)
    a = atlas.Atlas()
    lists = load_upstreams(args.cache)
    if not lists:
        print("缓存中没有上游数据，请先执行 --fetch", file=sys.stderr)
        return 1
    manual = json.loads(MAP.read_text(encoding="utf-8"))["map"] if MAP.exists() else {}
    mapping = auto_map(a, lists, manual)
    rows, by_service = analyse(a, lists, mapping)
    total = sum(r["total"] for r in rows)
    gaps = sum(len(r["gaps"]) for r in rows)
    print(f"上游清单 {len(lists)} 份，已映射 {len(mapping)} 份，对上本库主库 {len(by_service)} 份；"
          f"可比条目 {total}，未覆盖 {gaps}")
    if args.verify:
        cands = verify_candidates(a, candidates(a, rows))
        save_pending(cands)
    if args.write:
        g = write_reports(a, lists, mapping, rows, by_service, args.cache)
        print(f"已写入 docs/coverage/（已映射服务的未覆盖条目 {len(g)} 个）")
    return 0



# ------------------------------------------------------------------ 补缺核验（联网，只读）
import concurrent.futures as cf  # noqa: E402
import urllib.parse  # noqa: E402
import urllib.request  # noqa: E402

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15"
CNAME_TARGET = re.compile(r"(akamaiedge\.net|akamai\.net|edgesuite\.net|edgekey\.net|akadns\.net|cloudfront\.net|"
                          r"fastly\.net|fastlylb\.net|azureedge\.net|trafficmanager\.net|cdn\.cloudflare\.net|"
                          r"elb\.amazonaws\.com|l\.google\.com|online-metrix\.net|chinacache\.net|wscdns\.com|"
                          r"kunlun[a-z]*\.com|cdngslb\.com|alikunlun\.com|tbcache\.com|ourwebcdn\.com)$")
PUBLIC_INFRA = re.compile(r"^(cookielaw\.org|onetrust\.com|googletagmanager\.com|google-analytics\.com|"
                          r"doubleclick\.net|amazonaws\.com|cloudfront\.net|akamaihd\.net|akamaized\.net|"
                          r"jsdelivr\.net|unpkg\.com|cloudflare\.com|gstatic\.com|googleapis\.com|recaptcha\.net)$")


def doh(name):
    url = "https://dns.google/resolve?" + urllib.parse.urlencode({"name": name, "type": "A"})
    for _ in range(2):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=10) as r:
                data = json.loads(r.read())
            return data.get("Status")  # 0 NOERROR, 3 NXDOMAIN
        except (OSError, ValueError):
            continue
    return None


def page_hosts(url):
    """抓取官方入口页及其前 6 个同站脚本，提取其中出现的主机名。"""
    hosts, final = set(), None
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en-US,en;q=0.8"})
        with urllib.request.urlopen(req, timeout=15) as r:
            final = r.geturl()
            html = r.read(3_000_000).decode("utf-8", errors="replace")
    except (OSError, ValueError):
        return hosts, final
    texts = [html]
    scripts = re.findall(r"<script[^>]+src=[\"']([^\"']+)", html)[:6]
    for src in scripts:
        js = urllib.parse.urljoin(final, src)
        try:
            with urllib.request.urlopen(urllib.request.Request(js, headers={"User-Agent": UA}), timeout=15) as r:
                texts.append(r.read(5_000_000).decode("utf-8", errors="replace"))
        except (OSError, ValueError):
            continue
    for t in texts:
        hosts.update(h.lower() for h in re.findall(r"(?<![a-z0-9-])((?:[a-z0-9-]+\.)+[a-z]{2,63})(?![a-z0-9-])", t, re.I))
    return hosts, final


def candidates(a, rows):
    """已映射单一服务的未覆盖条目，先做离线分类。"""
    m = Matcher(a)
    owned = {**{v: s for v, s in m.exact.items()}, **{v: s for v, s in m.suffix.items()}}
    out = {}
    for r in rows:
        if len(r["targets"]) != 1 or r["upstream"] == "Loyalsoldier":
            continue
        target = r["targets"][0]
        for g in r["gaps"]:
            kind = "DOMAIN-SUFFIX" if g.startswith(".") else "DOMAIN"
            value = g.lstrip(".")
            item = out.setdefault(value, {"value": g, "kind": kind, "service": target, "lists": []})
            item["lists"].append(f"{r['upstream']}:{r['list']}")
            if item["service"] != target:
                item["status"], item["reason"] = "待确认", f"多个上游映射到不同服务（{item['service']} / {target}）"
            elif CNAME_TARGET.search(value):
                item["status"], item["reason"] = "不收", "CNAME 目标主机：Surge 按请求主机名匹配，不会命中"
            elif PUBLIC_INFRA.match(value) or any(value.endswith("." + p) for p in ("amazonaws.com", "googleapis.com")):
                item["status"], item["reason"] = "不收", "公共基础设施，非该服务专属"
            elif kind == "DOMAIN-SUFFIX" and any(o.endswith("." + value) and s != target for o, s in owned.items()):
                item["status"], item["reason"] = "待确认", "后缀会覆盖本库其他服务的规则"
    return out


def verify_candidates(a, cands, workers=24):
    todo = [c for c in cands.values() if "status" not in c]
    services = sorted({c["service"] for c in todo})
    pages = {}

    def load(sid):
        entry = a.services[sid].get("entry")
        if not entry or "/" in entry or "." not in entry:
            return sid, (set(), None)
        return sid, page_hosts(f"https://{entry}/")

    with cf.ThreadPoolExecutor(workers) as ex:
        for sid, res in ex.map(load, services):
            pages[sid] = res
        status = dict(zip([c["value"] for c in todo], ex.map(lambda c: doh(c["value"].lstrip(".")), todo)))
    for c in todo:
        value = c["value"].lstrip(".")
        st = status[c["value"]]
        hosts, final = pages.get(c["service"], (set(), None))
        hit = sorted(h for h in hosts if h == value or (c["kind"] == "DOMAIN-SUFFIX" and h.endswith("." + value)))
        if st == 3 and not hit:
            if c["kind"] == "DOMAIN-SUFFIX" and doh("www." + value) == 0:
                st = 0
            else:
                c["status"], c["reason"] = "不收", "DNS 返回 NXDOMAIN（失效）"
                continue
        if hit and final:
            c["status"], c["reason"] = "收录", f"官方入口页引用 {hit[0]}"
            c["evidence"] = final
        elif st is None:
            c["status"], c["reason"] = "待确认", "DNS 查询失败，未能核验"
        else:
            c["status"], c["reason"] = "待确认", "官方入口页未引用，缺少第一方依据"
    return cands


if __name__ == "__main__":
    sys.exit(main())
