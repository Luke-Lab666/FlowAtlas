"""Generate static GitHub Pages site (_site/) from FlowAtlas rules using Python stdlib only."""
import argparse
import json
import re
import shutil
import subprocess
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import quote

import bundles
import check
import exact
import regions

REPO_BLOB = "https://github.com/Luke-Lab666/FlowAtlas/blob/main/"
PAGES_LISTS_BASE = "https://luke-lab666.github.io/FlowAtlas/lists/"
SITE_ASSETS = ("index.html", "styles.css", "app.js", "favicon.svg", "og.png")
VERSION_RE = re.compile(r"^v\d+\.\d+\.\d+$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
RECOMMENDED_BUNDLES = (
    "AI-Global",
    "Streaming-Global",
    "China-Direct",
    "Developer",
    "Social-Global",
    "OpenAI",
    "Claude",
    "Telegram",
)


def pages_list_url(list_rel):
    if not list_rel.endswith(".list"):
        raise ValueError(f"规则文件路径必须以 .list 结尾: {list_rel}")
    return PAGES_LISTS_BASE + quote(list_rel)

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


def load_stale_dns_hosts(root):
    """Parse DNS-unresolvable official hosts directly from docs/audits/AUDIT-11.md."""
    audit_path = root / "docs/audits/AUDIT-11.md"
    if not audit_path.exists():
        raise ValueError(f"缺少未解析主机审计文件 {audit_path}")
    in_section = False
    found_section = False
    stale = {}
    for line in audit_path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            in_section = "未解析主机" in line
            if in_section:
                found_section = True
            continue
        if not in_section or not line.startswith("| "):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) != 3 or cells[0] in ("主机", "---") or set(cells[0]) <= {"-", " "}:
            continue
        note = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", cells[2]).strip()
        if not note:
            raise ValueError(f"AUDIT-11 未解析主机缺少依据说明: {line}")
        for host in re.split(r"[、,\s]+", cells[0]):
            host = host.strip("` ")
            if host:
                stale[host] = f"{note}（复核时 DNS 暂未返回地址，按官方资料保留。）"
    if not found_section or not stale:
        raise ValueError("未能从 docs/audits/AUDIT-11.md 解析出未解析主机记录")
    return stale


def find_latest_audit(root):
    """Discover the newest audit document under docs/audits/ automatically."""
    audits_dir = root / "docs/audits"
    if not audits_dir.is_dir():
        raise ValueError(f"缺少核验归档目录 {audits_dir}")
    candidates = []
    for path in sorted(audits_dir.glob("AUDIT*.md")):
        stem = path.stem
        if stem == "AUDIT":
            stage = 5
        else:
            m = re.fullmatch(r"AUDIT-(\d+)", stem)
            if not m:
                raise ValueError(f"无法识别审计文件名格式 {path.name}")
            stage = int(m.group(1))
        candidates.append((stage, path))
    if not candidates:
        raise ValueError("docs/audits/ 下未找到任何 AUDIT*.md 文件")
    _, latest = max(candidates, key=lambda item: item[0])
    heading = None
    for line in latest.read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            heading = line[2:].strip()
            break
    if not heading:
        raise ValueError(f"最新核验文件缺少一级标题 {latest.name}")
    rel = latest.relative_to(root).as_posix()
    return {
        "path": rel,
        "name": latest.name,
        "title": heading,
        "url": REPO_BLOB + quote(rel),
    }


def detect_release_meta(root, fallback_serial):
    """Read latest semantic version tag and commit date; fail if unparseable."""
    version = None
    updated_date = None
    if (root / ".git").exists():
        try:
            tags = subprocess.check_output(
                ["git", "tag", "--list", "v*", "--sort=-v:refname"],
                cwd=root,
                stderr=subprocess.DEVNULL,
            ).decode("utf-8").splitlines()
            for tag in tags:
                if VERSION_RE.fullmatch(tag.strip()):
                    version = tag.strip()
                    break
        except (OSError, subprocess.CalledProcessError):
            version = None
        try:
            date_out = subprocess.check_output(
                ["git", "log", "-1", "--format=%cs"],
                cwd=root,
                stderr=subprocess.DEVNULL,
            ).decode("utf-8").strip()
            if DATE_RE.fullmatch(date_out):
                updated_date = date_out
        except (OSError, subprocess.CalledProcessError):
            updated_date = None

    if not version:
        changelog = root / "CHANGELOG.md"
        if not changelog.exists():
            raise ValueError("缺少 CHANGELOG.md 且无 Git 版本标签，无法确定版本号")
        m = re.search(r"^##\s+(v\d+\.\d+\.\d+)\b", changelog.read_text(encoding="utf-8"), re.M)
        if not m:
            raise ValueError("未能从 Git 标签或 CHANGELOG.md 解析出有效版本号（形如 v1.1.0）")
        version = m.group(1)

    if not updated_date:
        if not re.fullmatch(r"\d{8}", str(fallback_serial)):
            raise ValueError(f"无法确定更新日期，APNIC 快照号异常: {fallback_serial!r}")
        s = str(fallback_serial)
        updated_date = f"{s[:4]}-{s[4:6]}-{s[6:8]}"

    if not VERSION_RE.fullmatch(version) or not DATE_RE.fullmatch(updated_date):
        raise ValueError(f"版本号或更新日期格式异常: {version!r} / {updated_date!r}")
    return version, updated_date


def load_category_titles(root, required_categories):
    readme_path = root / "README.md"
    if not readme_path.exists():
        raise ValueError("缺少 README.md，无法解析分类名称")
    titles = {
        key: title
        for title, key in re.findall(r"\[([^\]]+)\]\(Surge/(\w+)\) \|", readme_path.read_text(encoding="utf-8"))
    }
    missing = set(required_categories) - set(titles)
    if not titles or missing:
        raise ValueError(f"README.md 分类表解析失败或缺少分类: {sorted(missing)}")
    return titles


def load_service_labels(root):
    sources_path = root / "SOURCES.md"
    if not sources_path.exists():
        raise ValueError("缺少 SOURCES.md，无法解析服务中文名称")
    sources = sources_path.read_text(encoding="utf-8")
    labels = {}
    for label, path in re.findall(r"^\| \[([^\]]+ · [^\]]+)\]\((Surge/[^)]+\.list)\)", sources, re.M):
        labels[path] = label
    if not labels:
        raise ValueError("未能从 SOURCES.md 解析出服务名称映射")
    return labels


def load_specific_meta(root, required_paths):
    spec_path = root / "SPECIFIC.md"
    if not spec_path.exists():
        raise ValueError("缺少 SPECIFIC.md，无法解析细分规则说明")
    meta = {}
    for number, line in enumerate(spec_path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.startswith("| ["):
            continue
        m = re.match(
            r"\| \[([^]]+)\]\((Specific/[^)]+\.list)\) \| \[([^]]+)\]\((Surge/[^)]+\.list)\)",
            line,
        )
        if not m:
            raise ValueError(f"SPECIFIC.md:{number} 细分索引行解析失败: {line}")
        label, spath, parent_label, parent_path = m.groups()
        meta[spath] = {
            "title": label,
            "parentLabel": parent_label,
            "parentPath": parent_path,
        }
    missing = set(required_paths) - set(meta)
    if missing:
        raise ValueError(f"SPECIFIC.md 缺少细分文件记录: {sorted(missing)}")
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
    if not lines:
        raise ValueError("规则文件解析结果为空")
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
        if kind in ("IP-CIDR", "IP-CIDR6"):
            return val.split("/")[0]
    raise ValueError("未能从规则中生成示例命中目标")


def make_policy(view, category, name):
    if view == "bundles":
        return "DIRECT" if name in CN_DIRECT_BUNDLES else "PROXY"
    if view == "regions":
        return "DIRECT" if name.startswith("CN") else "PROXY"
    if category in DIRECT_CATEGORIES:
        return "DIRECT"
    return "PROXY"


def assert_format_invariants(all_items, list_mirrors):
    """Hard build-time guard: DOMAIN-SET and RULE-SET URLs must be disjoint and match actual file syntax."""
    ds_urls = set()
    rs_urls = set()

    for item in all_items:
        item_id = item["id"]
        rule_kinds = {line.split(",")[0] for line in item["rules"] if "," in line}
        has_non_ds_kind = bool(rule_kinds & bundles.RULE_SET_ONLY_KINDS) or bool(
            rule_kinds - bundles.DOMAIN_SET_KINDS
        )

        rs_urls.add(item["mirrorUrl"])
        rs_urls.add(item["rawUrl"])

        if has_non_ds_kind:
            if item["format"] == "DOMAIN-SET" or item.get("hasDomainSet"):
                raise ValueError(f"含非纯域名规则 {sorted(rule_kinds)}，禁止标为 DOMAIN-SET: {item_id}")
            if item.get("domainSetMirrorUrl") or item.get("domainSetUrl"):
                raise ValueError(f"含非纯域名规则，禁止提供 DOMAIN-SET 链接: {item_id}")

        if item["format"] == "DOMAIN-SET" or item.get("hasDomainSet"):
            ds_mirror = item.get("domainSetMirrorUrl")
            ds_raw = item.get("domainSetUrl")
            if not ds_mirror or not ds_raw:
                raise ValueError(f"标注 DOMAIN-SET 但缺少独立 DOMAIN-SET 文件地址: {item_id}")
            if ds_mirror == item["mirrorUrl"] or ds_raw == item["rawUrl"]:
                raise ValueError(f"禁止复用 RULE-SET 地址冒充 DOMAIN-SET: {item_id}")
            ds_urls.add(ds_mirror)
            ds_urls.add(ds_raw)
            ds_rel = ds_mirror[len(PAGES_LISTS_BASE):]
            if ds_rel not in list_mirrors:
                raise ValueError(f"DOMAIN-SET 镜像文件缺失: {ds_rel}")
            for line in list_mirrors[ds_rel].decode("utf-8").splitlines():
                s = line.strip()
                if not s or s.startswith("#"):
                    continue
                if not bundles.is_valid_domainset_line(s):
                    raise ValueError(f"DOMAIN-SET 文件含非法纯域名行 {ds_rel}: {s!r}")

        for raw_line in item["example"].splitlines():
            s = raw_line.strip()
            if not s or s.startswith("#"):
                continue
            parts = s.split(",")
            if len(parts) < 2:
                continue
            prefix, url = parts[0], parts[1]
            if prefix == "DOMAIN-SET":
                if has_non_ds_kind:
                    raise ValueError(f"含非纯域名规则的示例出现 DOMAIN-SET: {item_id}")
                ds_urls.add(url)
            elif prefix == "RULE-SET":
                rs_urls.add(url)

    overlap = ds_urls & rs_urls
    if overlap:
        raise ValueError(f"同一 URL 不得同时作为 DOMAIN-SET 和 RULE-SET 提供: {sorted(overlap)}")


def build_data(root=check.ROOT):
    rules = check.load_rules()
    docs = check.check_sources(rules)
    check.check_pending(rules, docs)
    details = check.check_specific(rules, docs)
    meta_regions = regions.check()
    compiled_bundles, bundle_outputs = bundles.compile_bundles(rules, docs, root=root)
    exact_hosts = exact.collect(rules, docs, details)
    exact_files = exact.files(exact_hosts)

    surge_paths = sorted(p.relative_to(root).as_posix() for p in (root / "Surge").rglob("*.list"))
    specific_paths = sorted(p.relative_to(root).as_posix() for p in (root / "Specific").rglob("*.list"))
    surge_categories = {p.split("/")[1] for p in surge_paths}

    cat_titles = load_category_titles(root, surge_categories)
    service_labels = load_service_labels(root)
    specific_meta = load_specific_meta(root, specific_paths)
    stale_hosts = load_stale_dns_hosts(root)
    latest_audit = find_latest_audit(root)
    version, updated_date = detect_release_meta(root, meta_regions["serial"])

    # 1. Bundles
    bundle_items = []
    for item in compiled_bundles:
        spec = item["spec"]
        rs_path = item["ruleset"]
        ds_path = item["domainset"]
        lines, counts, stale = parse_rule_lines(bundle_outputs[rs_path], stale_hosts)
        policy = make_policy("bundles", spec["group"], spec["name"])
        rs_url = check.RAW + quote(rs_path)
        rs_mirror = pages_list_url(rs_path)
        ds_url = (check.RAW + quote(ds_path)) if ds_path else None
        ds_mirror = pages_list_url(ds_path) if ds_path else None
        if ds_url and ds_mirror:
            example = (
                f"# 推荐：纯域名聚合包使用 DOMAIN-SET（省内存，默认 Pages 镜像；策略名请改为你的策略组）\n"
                f"DOMAIN-SET,{ds_mirror},{policy}\n"
                f"# 备选：DOMAIN-SET 的 GitHub Raw 地址\n"
                f"DOMAIN-SET,{ds_url},{policy}\n"
                f"# 如需 RULE-SET 格式（与 DOMAIN-SET 不可混用链接）\n"
                f"RULE-SET,{rs_mirror},{policy}"
            )
        else:
            example = (
                f"# 含第一方官方服务 IP（文件内已附 no-resolve），仅限 RULE-SET（默认 Pages 镜像；策略名请改为你的策略组）\n"
                f"RULE-SET,{rs_mirror},{policy}\n"
                f"# 备选：GitHub Raw 地址\n"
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
            "subtitle": ds_path if ds_path else rs_path,
            "scenario": f"{spec['description']}。合并 {len(item['sources'])} 份主库文件，自动去重、吸收冗余并折叠相邻 IP 网段。",
            "shortDesc": spec["description"],
            "format": "RULE-SET" if item["has_ip"] else "DOMAIN-SET",
            "hasDomainSet": bool(ds_path and not item["has_ip"]),
            "hasRuleSet": True,
            "hasIp": item["has_ip"],
            "staleHosts": stale,
            "count": len(lines),
            "breakdown": counts,
            "rules": lines,
            "sourceCount": len(item["sources"]),
            "domainSetMirrorUrl": ds_mirror,
            "domainSetUrl": ds_url,
            "domainSetGithubUrl": (REPO_BLOB + quote(ds_path)) if ds_path else None,
            "mirrorUrl": rs_mirror,
            "rawUrl": rs_url,
            "githubUrl": REPO_BLOB + quote(rs_path),
            "example": example,
            "matchSample": sample_input_for(lines),
        })

    # 2. Surge atomic files
    surge_items = []
    for rel in surge_paths:
        text = (root / rel).read_text(encoding="utf-8")
        cat = rel.split("/")[1]
        stem = Path(rel).stem
        cat_label = cat_titles[cat]
        title = service_labels.get(rel, stem)
        lines, counts, stale = parse_rule_lines(text, stale_hosts)
        has_ip = bool(counts.get("IP-CIDR") or counts.get("IP-CIDR6"))
        policy = make_policy("surge", cat, stem)
        raw_url = check.RAW + quote(rel)
        mirror_url = pages_list_url(rel)
        parts = []
        if counts.get("DOMAIN"):
            parts.append(f"{counts['DOMAIN']} 条精确主机")
        if counts.get("DOMAIN-SUFFIX"):
            parts.append(f"{counts['DOMAIN-SUFFIX']} 条域名后缀")
        if has_ip:
            ip_total = counts.get("IP-CIDR", 0) + counts.get("IP-CIDR6", 0)
            parts.append(f"{ip_total} 条官方服务 IP（no-resolve）")
        scenario = f"归属「{cat_label}」分类，包含{'、'.join(parts)}。适合单独挑选该服务写入主配置 [Rule]，或直接订阅对应聚合包。"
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
            "hasDomainSet": False,
            "hasRuleSet": True,
            "hasIp": has_ip,
            "staleHosts": stale,
            "count": len(lines),
            "breakdown": counts,
            "rules": lines,
            "mirrorUrl": mirror_url,
            "rawUrl": raw_url,
            "githubUrl": REPO_BLOB + quote(rel),
            "example": (
                f"# 写入主配置 [Rule]（默认 Pages 镜像；策略名请改为你的策略组）\n"
                f"RULE-SET,{mirror_url},{policy}\n"
                f"# 备选：GitHub Raw 地址\n"
                f"RULE-SET,{raw_url},{policy}"
            ),
            "matchSample": sample_input_for(lines),
        })

    # 3. Regions APNIC
    region_items = []
    for name, info in meta_regions["files"].items():
        rel = f"Regions/APNIC/{name}"
        cc = name.split("-")[0].split(".")[0]
        if cc not in REGION_NAMES:
            raise ValueError(f"未知地区代码 {cc}")
        cc_label = REGION_NAMES[cc]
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
        if not all_lines:
            raise ValueError(f"地区文件为空 {rel}")
        preview = all_lines[:40]
        raw_url = check.RAW + quote(rel)
        mirror_url = pages_list_url(rel)
        policy = make_policy("regions", cc, name[:-5])
        if cc == "CN":
            example = (
                f"# 放于主配置 [Rule] 末尾做兜底（带 no-resolve，默认 Pages 镜像；如需对未解析域名触发本地 DNS 判定国内 IP，可去掉 ,no-resolve）\n"
                f"RULE-SET,{mirror_url},{policy},no-resolve\n"
                f"# 备选：GitHub Raw 地址\n"
                f"RULE-SET,{raw_url},{policy},no-resolve"
            )
        else:
            example = (
                f"# 放于主配置 [Rule] 末尾做兜底（带 no-resolve 避免对未解析域名触发本地 DNS 查询，默认 Pages 镜像）\n"
                f"RULE-SET,{mirror_url},{policy},no-resolve\n"
                f"# 备选：GitHub Raw 地址\n"
                f"RULE-SET,{raw_url},{policy},no-resolve"
            )
        region_items.append({
            "id": rel,
            "view": "regions",
            "category": cc,
            "categoryLabel": f"{cc} · {cc_label}",
            "title": f"{cc_label} · {proto}",
            "name": name[:-5],
            "subtitle": rel,
            "scenario": (
                f"APNIC 快照 {meta_regions['serial']} 登记分配给 {cc_label}（{cc}）的地址段，{kind_desc}。"
                "仅表示登记分配地区，不代表物理机房位置。请放于主配置 [Rule] 末尾做兜底并附带 no-resolve。"
            ),
            "format": "RULE-SET",
            "hasDomainSet": False,
            "hasRuleSet": True,
            "hasIp": True,
            "staleHosts": [],
            "count": info["prefixes"],
            "breakdown": breakdown,
            "rules": preview,
            "truncated": len(all_lines) > len(preview),
            "mirrorUrl": mirror_url,
            "rawUrl": raw_url,
            "githubUrl": REPO_BLOB + quote(rel),
            "example": example,
            "matchSample": sample_input_for(preview),
        })

    # 4. Exact host-only view
    exact_items = []
    for surge_rel, content in sorted(exact_files.items()):
        rel = exact.target(surge_rel)
        cat = rel.split("/")[1]
        stem = Path(rel).stem
        cat_label = cat_titles[cat]
        title = service_labels.get(surge_rel, stem)
        lines, counts, stale = parse_rule_lines(content, stale_hosts)
        raw_url = check.RAW + quote(rel)
        mirror_url = pages_list_url(rel)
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
            "hasDomainSet": False,
            "hasRuleSet": True,
            "hasIp": False,
            "staleHosts": stale,
            "count": len(lines),
            "breakdown": counts,
            "rules": lines,
            "mirrorUrl": mirror_url,
            "rawUrl": raw_url,
            "githubUrl": REPO_BLOB + quote(rel),
            "example": (
                f"# 写入主配置 [Rule]（默认 Pages 镜像；策略名请改为你的策略组）\n"
                f"RULE-SET,{mirror_url},{policy}\n"
                f"# 备选：GitHub Raw 地址\n"
                f"RULE-SET,{raw_url},{policy}"
            ),
            "matchSample": sample_input_for(lines),
        })

    # 5. Specific sub-service view
    specific_items = []
    for rel in specific_paths:
        cat_raw = rel.split("/")[1]
        cat_key = cat_raw.lower()
        cat_label = SPECIFIC_GROUPS.get(cat_key, cat_raw)
        stem = Path(rel).stem
        info = specific_meta[rel]
        lines, counts, stale = parse_rule_lines((root / rel).read_text(encoding="utf-8"), stale_hosts)
        raw_url = check.RAW + quote(rel)
        mirror_url = pages_list_url(rel)
        specific_items.append({
            "id": rel,
            "view": "specific",
            "category": cat_key,
            "categoryLabel": cat_label,
            "title": info["title"],
            "name": stem,
            "subtitle": rel,
            "scenario": f"从主库「{info['parentLabel']}」（{info['parentPath']}）提取的单一业务精确主机。在 Surge 中须置于对应主库/聚合包之前方可单独生效。",
            "format": "RULE-SET",
            "hasDomainSet": False,
            "hasRuleSet": True,
            "hasIp": False,
            "staleHosts": stale,
            "count": len(lines),
            "breakdown": counts,
            "rules": lines,
            "mirrorUrl": mirror_url,
            "rawUrl": raw_url,
            "githubUrl": REPO_BLOB + quote(rel),
            "example": (
                f"# 须排在对应主库或聚合包之前（默认 Pages 镜像；策略名请改为你的策略组）\n"
                f"RULE-SET,{mirror_url},PROXY\n"
                f"# 备选：GitHub Raw 地址\n"
                f"RULE-SET,{raw_url},PROXY"
            ),
            "matchSample": sample_input_for(lines),
        })

    bundle_by_name = {b["name"]: b["id"] for b in bundle_items}
    missing_recommended = [name for name in RECOMMENDED_BUNDLES if name not in bundle_by_name]
    if missing_recommended:
        raise ValueError(f"推荐聚合包不存在: {missing_recommended}")
    recommended_ids = [bundle_by_name[name] for name in RECOMMENDED_BUNDLES]

    for label, group in (
        ("bundles", bundle_items),
        ("surge", surge_items),
        ("regions", region_items),
        ("exact", exact_items),
        ("specific", specific_items),
    ):
        if not group:
            raise ValueError(f"视图 {label} 生成结果为空")

    # Collect every published .list file to mirror directly from repository sources into _site/lists/
    list_mirrors = {}
    for rel, content in bundle_outputs.items():
        disk_path = root / rel
        if not disk_path.is_file() or disk_path.read_text(encoding="utf-8") != content:
            raise ValueError(f"聚合文件缺失或过期 {rel}，请执行 python3 tools/build.py --refresh")
        list_mirrors[rel] = content.encode("utf-8")
    for rel in surge_paths:
        list_mirrors[rel] = (root / rel).read_bytes()
    for surge_rel, content in sorted(exact_files.items()):
        rel = exact.target(surge_rel)
        disk_path = root / rel
        if not disk_path.is_file() or disk_path.read_text(encoding="utf-8") != content:
            raise ValueError(f"精确文件缺失或过期 {rel}，请执行 python3 tools/build.py --refresh")
        list_mirrors[rel] = content.encode("utf-8")
    for rel in specific_paths:
        list_mirrors[rel] = (root / rel).read_bytes()
    for name in meta_regions["files"]:
        rel = f"Regions/APNIC/{name}"
        list_mirrors[rel] = (root / rel).read_bytes()

    all_items = bundle_items + surge_items + region_items + exact_items + specific_items
    assert_format_invariants(all_items, list_mirrors)

    summary = {
        "version": version,
        "updatedDate": updated_date,
        "latestAudit": latest_audit,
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
        "listMirrorCount": len(list_mirrors),
        "listMirrorBase": PAGES_LISTS_BASE,
        "recommendedIds": recommended_ids,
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
    return primary, extra, list_mirrors


def build_site(output, root=check.ROOT):
    site_src = root / "site"
    missing_assets = [asset for asset in SITE_ASSETS if not (site_src / asset).is_file()]
    if missing_assets:
        raise ValueError(f"site/ 缺少必需资源文件: {missing_assets}")

    primary, extra, list_mirrors = build_data(root)
    out = Path(output)
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True, exist_ok=True)
    for asset in SITE_ASSETS:
        shutil.copyfile(site_src / asset, out / asset)
    (out / ".nojekyll").write_text("", encoding="ascii")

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

    for rel, raw_bytes in list_mirrors.items():
        dest = out / "lists" / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(raw_bytes)

    return primary["summary"]


def main():
    parser = argparse.ArgumentParser(description="Build static GitHub Pages bundle for FlowAtlas.")
    parser.add_argument("--output", type=Path, default=check.ROOT / "_site", help="Output directory")
    args = parser.parse_args()
    summary = build_site(args.output)
    idx_kb = (args.output / "data/index.json").stat().st_size / 1024
    ext_kb = (args.output / "data/extra.json").stat().st_size / 1024
    print(
        f"Pages 构建完成 ({summary['version']} · {summary['updatedDate']}) -> {args.output} | "
        f"最新核验 {summary['latestAudit']['name']} | "
        f"镜像列表 {summary['listMirrorCount']} | "
        f"聚合包 {summary['bundleRuleSetCount']} / 主库 {summary['surgeFileCount']} / "
        f"精确版 {summary['exactFileCount']} / 细分版 {summary['specificFileCount']} / "
        f"地区 IP {summary['regionFileCount']} | "
        f"index.json {idx_kb:.1f} KiB, extra.json {ext_kb:.1f} KiB"
    )


if __name__ == "__main__":
    main()
