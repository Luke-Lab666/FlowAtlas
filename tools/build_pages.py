"""Generate static GitHub Pages site (_site/) from FlowAtlas rules using Python stdlib only."""
import argparse
import json
import re
import shutil
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import quote

import bundles
import check
import exact
import regions

REPO_BLOB = "https://github.com/Luke-Lab666/FlowAtlas/blob/main/"


def load_stale_dns_hosts(root):
    """Parse DNS-unresolvable official hosts directly from AUDIT-11.md."""
    audit_path = root / "docs/audits/AUDIT-11.md"
    if not audit_path.exists():
        return {}
    in_section = False
    stale = {}
    for line in audit_path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            in_section = "未解析主机" in line
            continue
        if not in_section or not line.startswith("| "):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) != 3 or cells[0] in ("主机", "---") or set(cells[0]) <= {"-", " "}:
            continue
        note = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", cells[2]).strip()
        for host in re.split(r"[、,\s]+", cells[0]):
            host = host.strip("` ")
            if host:
                stale[host] = f"{note}（复核时 DNS 暂未返回地址，按官方资料保留。）"
    return stale
REGION_NAMES = {
    "CN": "中国大陆",
    "HK": "中国香港",
    "MO": "中国澳门",
    "TW": "中国台湾",
    "JP": "日本",
    "KR": "韩国",
    "SG": "新加坡",
    "AU": "澳大利亚",
}
SPECIFIC_GROUPS = {
    "game": "游戏细分",
    "media": "流媒体细分",
    "developer": "开发细分",
    "social": "社交通讯细分",
    "ai": "AI 细分",
    "music": "音乐与音频细分",
    "life": "生活服务细分",
    "apple": "Apple 细分",
    "google": "Google 细分",
    "microsoft": "Microsoft 细分",
}
DIRECT_CATEGORIES = {
    "China", "PublicService", "Transit", "Airlines", "Food", "Logistics", "Travel",
}
CN_DIRECT_BUNDLES = {"AI-CN", "Streaming-CN", "Game-CN", "China-Direct", "WeChat", "Alibaba"}


def load_category_titles(root):
    readme = (root / "README.md").read_text(encoding="utf-8")
    return dict(re.findall(r"\[([^\]]+)\]\(Surge/(\w+)\) \|", readme))


def load_service_labels(root):
    sources = (root / "SOURCES.md").read_text(encoding="utf-8")
    labels = {}
    for label, path in re.findall(r"^\| \[([^\]]+ · [^\]]+)\]\((Surge/[^)]+\.list)\)", sources, re.M):
        labels[path] = label
    return labels


def load_specific_meta(root):
    meta = {}
    for line in (root / "SPECIFIC.md").read_text(encoding="utf-8").splitlines():
        if not line.startswith("| ["):
            continue
        m = re.match(
            r"\| \[([^]]+)\]\((Specific/[^)]+\.list)\) \| \[([^]]+)\]\((Surge/[^)]+\.list)\)",
            line,
        )
        if m:
            label, spath, parent_label, parent_path = m.groups()
            meta[spath] = {
                "title": label,
                "parentLabel": parent_label,
                "parentPath": parent_path,
            }
    return meta


def parse_rule_lines(text, stale_hosts):
    lines = []
    counts = Counter()
    stale = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        lines.append(line)
        parts = line.split(",")
        kind = parts[0]
        value = parts[1] if len(parts) > 1 else ""
        counts[kind] += 1
        if value in stale_hosts:
            stale.append(value)
    return lines, dict(counts), sorted(set(stale))


def sample_input_for(lines):
    for line in lines:
        parts = line.split(",")
        if len(parts) < 2:
            continue
        kind, val = parts[0], parts[1]
        if kind == "DOMAIN":
            return val
        if kind == "DOMAIN-SUFFIX":
            return f"www.{val}"
        if kind == "IP-CIDR":
            return val.split("/")[0]
        if kind == "IP-CIDR6":
            return val.split("/")[0]
    return ""


def make_policy(view, category, name):
    if view == "bundles":
        return "DIRECT" if name in CN_DIRECT_BUNDLES else "PROXY"
    if view == "regions":
        return "DIRECT" if name.startswith("CN") else "PROXY"
    if category in DIRECT_CATEGORIES:
        return "DIRECT"
    return "PROXY"


def build_data(root=check.ROOT):
    rules = check.load_rules()
    docs = check.check_sources(rules)
    check.check_pending(rules, docs)
    details = check.check_specific(rules, docs)
    meta_regions = regions.check()
    compiled_bundles, bundle_outputs = bundles.compile_bundles(rules, docs)
    exact_hosts = exact.collect(rules, docs, details)
    exact_files = exact.files(exact_hosts)

    cat_titles = {key: title for title, key in re.findall(
        r"\[([^\]]+)\]\(Surge/(\w+)\) \|", (root / "README.md").read_text(encoding="utf-8")
    )}
    service_labels = load_service_labels(root)
    specific_meta = load_specific_meta(root)
    stale_hosts = load_stale_dns_hosts(root)

    # 1. Bundles
    bundle_items = []
    for item in compiled_bundles:
        spec = item["spec"]
        rs_path = item["ruleset"]
        ds_path = item["domainset"]
        lines, counts, stale = parse_rule_lines(bundle_outputs[rs_path], stale_hosts)
        policy = make_policy("bundles", spec["group"], spec["name"])
        rs_url = check.RAW + quote(rs_path)
        ds_url = (check.RAW + quote(ds_path)) if ds_path else None
        if ds_url:
            example = (
                f"# 推荐：纯域名聚合包优先使用更省内存的 DOMAIN-SET\n"
                f"DOMAIN-SET,{ds_url},{policy}\n"
                f"# 或使用 RULE-SET\n"
                f"RULE-SET,{rs_url},{policy}"
            )
        else:
            example = (
                f"# 含第一方官方服务 IP（文件内已附 no-resolve），请使用 RULE-SET\n"
                f"RULE-SET,{rs_url},{policy}"
            )
        group_label = "生态全家桶" if spec["group"] == "ecosystem" else "策略组聚合"
        bundle_items.append({
            "id": rs_path,
            "view": "bundles",
            "category": spec["group"],
            "categoryLabel": group_label,
            "title": spec["title"],
            "name": spec["name"],
            "subtitle": rs_path,
            "scenario": f"{spec['description']}。合并 {len(item['sources'])} 份主库文件，自动去重与吸收冗余规则。",
            "format": "RULE-SET" if item["has_ip"] else "DOMAIN-SET / RULE-SET",
            "hasIp": item["has_ip"],
            "staleHosts": stale,
            "count": len(lines),
            "breakdown": counts,
            "rules": lines,
            "sourceCount": len(item["sources"]),
            "domainSetUrl": ds_url,
            "domainSetGithubUrl": (REPO_BLOB + quote(ds_path)) if ds_path else None,
            "rawUrl": rs_url,
            "githubUrl": REPO_BLOB + quote(rs_path),
            "example": example,
            "matchSample": sample_input_for(lines),
        })

    # 2. Surge atomic files
    surge_by_file = defaultdict(list)
    for p in sorted((root / "Surge").rglob("*.list")):
        rel = p.relative_to(root).as_posix()
        surge_by_file[rel] = p.read_text(encoding="utf-8")

    surge_items = []
    for rel, text in sorted(surge_by_file.items()):
        cat = rel.split("/")[1]
        stem = Path(rel).stem
        cat_label = cat_titles.get(cat, cat)
        title = service_labels.get(rel, stem)
        lines, counts, stale = parse_rule_lines(text, stale_hosts)
        has_ip = bool(counts.get("IP-CIDR") or counts.get("IP-CIDR6"))
        policy = make_policy("surge", cat, stem)
        raw_url = check.RAW + quote(rel)
        parts = []
        if counts.get("DOMAIN"):
            parts.append(f"{counts['DOMAIN']} 条精确主机")
        if counts.get("DOMAIN-SUFFIX"):
            parts.append(f"{counts['DOMAIN-SUFFIX']} 条域名后缀")
        if has_ip:
            ip_total = counts.get("IP-CIDR", 0) + counts.get("IP-CIDR6", 0)
            parts.append(f"{ip_total} 条官方服务 IP（no-resolve）")
        scenario = f"归属「{cat_label}」分类，包含{'、'.join(parts)}。适合单独挑选该服务分流，或直接订阅对应聚合包。"
        if stem == "SteamDownload":
            scenario += " Steam 下载节点动态分配，仅保留主库后缀匹配。"
        surge_items.append({
            "id": rel,
            "view": "surge",
            "category": cat,
            "categoryLabel": cat_label,
            "title": title,
            "name": stem,
            "subtitle": rel,
            "scenario": scenario,
            "format": "RULE-SET",
            "hasIp": has_ip,
            "staleHosts": stale,
            "count": len(lines),
            "breakdown": counts,
            "rules": lines,
            "rawUrl": raw_url,
            "githubUrl": REPO_BLOB + quote(rel),
            "example": f"RULE-SET,{raw_url},{policy}",
            "matchSample": sample_input_for(lines),
        })

    # 3. Regions APNIC
    region_items = []
    for name, info in meta_regions["files"].items():
        rel = f"Regions/APNIC/{name}"
        cc = name.split("-")[0].split(".")[0]
        cc_label = REGION_NAMES.get(cc, cc)
        if name.endswith("-IPv4.list"):
            proto = "IPv4"
            kind_desc = "仅 IPv4 网段（IP-CIDR）"
            breakdown = {"IP-CIDR": info["prefixes"]}
        elif name.endswith("-IPv6.list"):
            proto = "IPv6"
            kind_desc = "仅 IPv6 网段（IP-CIDR6）"
            breakdown = {"IP-CIDR6": info["prefixes"]}
        else:
            proto = "合并版 IPv4 + IPv6"
            kind_desc = "IPv4 与 IPv6 合并单文件（推荐）"
            breakdown = {
                "IP-CIDR": meta_regions["files"][f"{cc}-IPv4.list"]["prefixes"],
                "IP-CIDR6": meta_regions["files"][f"{cc}-IPv6.list"]["prefixes"],
            }
        all_lines = (root / rel).read_text(encoding="ascii").splitlines()
        preview = all_lines[:40]
        raw_url = check.RAW + quote(rel)
        if cc == "CN":
            example = (
                f"# 放于域名规则之后：允许本地 DNS 判定国内 IP 直连\n"
                f"RULE-SET,{raw_url},DIRECT\n"
                f"# 如不希望触发本地 DNS 解析，可追加 no-resolve\n"
                f"RULE-SET,{raw_url},DIRECT,no-resolve"
            )
        else:
            example = (
                f"# 境外地区 IP 推荐追加 no-resolve，避免对未解析域名触发本地 DNS 查询\n"
                f"RULE-SET,{raw_url},PROXY,no-resolve"
            )
        region_items.append({
            "id": rel,
            "view": "regions",
            "category": cc,
            "categoryLabel": f"{cc} · {cc_label}",
            "title": f"{cc_label} · {proto}",
            "name": name[:-5],
            "subtitle": rel,
            "scenario": f"APNIC 快照 {meta_regions['serial']} 登记分配给 {cc_label}（{cc}）的地址段，{kind_desc}。仅表示登记分配地区，不代表物理机房位置。",
            "format": "RULE-SET",
            "hasIp": True,
            "staleHosts": [],
            "count": info["prefixes"],
            "breakdown": breakdown,
            "rules": preview,
            "truncated": len(all_lines) > len(preview),
            "rawUrl": raw_url,
            "githubUrl": REPO_BLOB + quote(rel),
            "example": example,
            "matchSample": sample_input_for(preview),
        })

    # 4. Exact host-only view (lazy loaded in extra.json)
    exact_items = []
    for surge_rel, content in sorted(exact_files.items()):
        rel = exact.target(surge_rel)
        cat = rel.split("/")[1]
        stem = Path(rel).stem
        cat_label = cat_titles.get(cat, cat)
        title = service_labels.get(surge_rel, stem)
        lines, counts, stale = parse_rule_lines(content, stale_hosts)
        raw_url = check.RAW + quote(rel)
        policy = make_policy("exact", cat, stem)
        exact_items.append({
            "id": rel,
            "view": "exact",
            "category": cat,
            "categoryLabel": cat_label,
            "title": title,
            "name": stem,
            "subtitle": rel,
            "scenario": f"「{cat_label}」严格单主机精确版（仅 DOMAIN）。不会匹配未列出的子域、托管租户站点或动态节点。",
            "format": "RULE-SET",
            "hasIp": False,
            "staleHosts": stale,
            "count": len(lines),
            "breakdown": counts,
            "rules": lines,
            "rawUrl": raw_url,
            "githubUrl": REPO_BLOB + quote(rel),
            "example": f"RULE-SET,{raw_url},{policy}",
            "matchSample": sample_input_for(lines),
        })

    # 5. Specific sub-service view (lazy loaded in extra.json)
    specific_items = []
    for p in sorted((root / "Specific").rglob("*.list")):
        rel = p.relative_to(root).as_posix()
        cat_raw = rel.split("/")[1]
        cat_key = cat_raw.lower()
        cat_label = SPECIFIC_GROUPS.get(cat_key, cat_raw)
        stem = Path(rel).stem
        info = specific_meta.get(rel, {})
        title = info.get("title", stem)
        parent = info.get("parentPath", "")
        parent_label = info.get("parentLabel", "")
        lines, counts, stale = parse_rule_lines(p.read_text(encoding="utf-8"), stale_hosts)
        raw_url = check.RAW + quote(rel)
        specific_items.append({
            "id": rel,
            "view": "specific",
            "category": cat_key,
            "categoryLabel": cat_label,
            "title": title,
            "name": stem,
            "subtitle": rel,
            "scenario": f"从主库「{parent_label}」（{parent}）提取的单一业务精确主机。在 Surge 中须置于对应主库/聚合包之前方可单独生效。",
            "format": "RULE-SET",
            "hasIp": False,
            "staleHosts": stale,
            "count": len(lines),
            "breakdown": counts,
            "rules": lines,
            "rawUrl": raw_url,
            "githubUrl": REPO_BLOB + quote(rel),
            "example": (
                f"# 须排在对应主库或聚合包之前\n"
                f"RULE-SET,{raw_url},PROXY"
            ),
            "matchSample": sample_input_for(lines),
        })

    summary = {
        "bundleRuleSetCount": len(bundle_items),
        "bundleDomainSetCount": sum(b["domainSetUrl"] is not None for b in bundle_items),
        "surgeFileCount": len(surge_items),
        "surgeRuleCount": len(rules),
        "serviceIpCount": sum(kind in check.IP_KINDS for kind, _ in rules.values()),
        "exactFileCount": len(exact_items),
        "exactHostCount": len(exact_hosts),
        "specificFileCount": len(specific_items),
        "specificRuleCount": len(details),
        "regionFileCount": len(region_items),
        "apnicSerial": meta_regions["serial"],
        "staleHosts": stale_hosts,
    }

    primary = {
        "summary": summary,
        "bundles": bundle_items,
        "surge": surge_items,
        "regions": region_items,
    }
    extra = {
        "exact": exact_items,
        "specific": specific_items,
    }
    return primary, extra


def build_site(output, root=check.ROOT):
    out = Path(output)
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True, exist_ok=True)
    site_src = root / "site"
    for asset in ("index.html", "styles.css", "app.js"):
        shutil.copyfile(site_src / asset, out / asset)
    (out / ".nojekyll").write_text("", encoding="ascii")

    primary, extra = build_data(root)
    data_dir = out / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    (data_dir / "index.json").write_text(
        json.dumps(primary, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8",
    )
    (data_dir / "extra.json").write_text(
        json.dumps(extra, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8",
    )
    return primary["summary"]


def main():
    parser = argparse.ArgumentParser(description="Build static GitHub Pages bundle for FlowAtlas.")
    parser.add_argument("--output", type=Path, default=check.ROOT / "_site", help="Output directory")
    args = parser.parse_args()
    summary = build_site(args.output)
    idx_kb = (args.output / "data/index.json").stat().st_size / 1024
    ext_kb = (args.output / "data/extra.json").stat().st_size / 1024
    print(
        f"Pages 构建完成 -> {args.output} | "
        f"聚合包 {summary['bundleRuleSetCount']} / 主库 {summary['surgeFileCount']} / "
        f"精确版 {summary['exactFileCount']} / 细分版 {summary['specificFileCount']} / "
        f"地区 IP {summary['regionFileCount']} | "
        f"index.json {idx_kb:.1f} KiB, extra.json {ext_kb:.1f} KiB"
    )


if __name__ == "__main__":
    main()
