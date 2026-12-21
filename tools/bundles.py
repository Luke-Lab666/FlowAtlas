"""Build declarative Surge RULE-SET and DOMAIN-SET bundles from atomic Surge rules."""
import fnmatch
import ipaddress as ip
import json
from itertools import combinations
import re
from collections import Counter, defaultdict
from urllib.parse import quote

import check
import google_ip
import voice_ip

NAME_PATTERN = re.compile(r"^[A-Za-z0-9][A-Za-z0-9-]*$")
LABEL_RE = re.compile(r"^[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?$")
DOMAIN_SET_KINDS = frozenset({"DOMAIN", "DOMAIN-SUFFIX"})
RULE_SET_ONLY_KINDS = frozenset({"DOMAIN-KEYWORD", "DOMAIN-WILDCARD", "IP-CIDR", "IP-CIDR6"})
FORBIDDEN_PROMOTE_ROOTS = frozenset({
    "amazonaws.com", "aliyuncs.com", "myqcloud.com", "windows.net",
    "trafficmanager.net", "blob.core.windows.net", "cloudfront.net",
    "akamaiedge.net", "akamaihd.net", "fastly.net", "azureedge.net",
    "azurewebsites.net", "github.io", "pages.dev", "workers.dev",
    "vercel.app", "netlify.app", "herokuapp.com", "gov.cn",
})
GROUPS = (
    ("ecosystem", "生态全家桶", "按同一厂商或产品生态合并入口、认证、API 与资源主机。"),
    ("policy", "业务聚合", "按业务类别组合多个服务。China-Direct 沿用历史文件名，不指定连接策略。"),
)


def load_manifest(root=None):
    base = root if root is not None else check.ROOT
    specs = json.loads((base / "sources/compat/bundles.json").read_text(encoding="utf-8"))
    if not isinstance(specs, list) or not specs:
        raise ValueError("bundles.json 为空或格式错误")
    seen = set()
    valid_groups = {key for key, _, _ in GROUPS}
    for item in specs:
        name = item.get("name", "")
        if not NAME_PATTERN.fullmatch(name) or name in seen:
            raise ValueError(f"聚合包名称非法或重复 {name!r}")
        if item.get("group") not in valid_groups:
            raise ValueError(f"聚合包分组非法 {name} {item.get('group')!r}")
        if not item.get("includes") or not item.get("title") or not item.get("description"):
            raise ValueError(f"聚合包缺少必要字段 {name}")
        promoted = item.get("promote_suffixes", [])
        if not isinstance(promoted, list) or any(
            not isinstance(suf, str)
            or not check.RULE.fullmatch(f"DOMAIN-SUFFIX,{suf}")
            or suf in FORBIDDEN_PROMOTE_ROOTS
            for suf in promoted
        ):
            raise ValueError(f"聚合包 promote_suffixes 非法或触及多租户根域 {name} {promoted!r}")
        seen.add(name)
    # A scoped variant shares the manifest, but never promotes a root suffix.
    for item in specs[:]:
        if not item.get("scoped"):
            continue
        name = item["name"] + "-Scoped"
        if name in seen or item["scoped"] is not True or not item.get("promote_suffixes"):
            raise ValueError(f"精细版配置不合法 {name}")
        seen.add(name)
        removed = "、".join(item["promote_suffixes"])
        specs.append({**item, "name": name, "variant_of": item["name"], "scoped": False,
                      "title": item["name"] + " 精细版",
                      "description": f"仅合并主库范围，保留原有后缀，不额外扩展 {removed}。与完整版二选一",
                      "promote_suffixes": []})
    return specs


def resolve_files(spec, available):
    matched = set()
    for pattern in spec["includes"]:
        hits = [path for path in available if fnmatch.fnmatchcase(path, pattern)]
        if not hits:
            raise ValueError(f"聚合包 {spec['name']} 的 includes 未匹配任何文件 {pattern}")
        matched.update(hits)
    for pattern in spec.get("excludes", []):
        hits = [path for path in available if fnmatch.fnmatchcase(path, pattern)]
        if not hits:
            raise ValueError(f"聚合包 {spec['name']} 的 excludes 未匹配任何文件 {pattern}")
        matched.difference_update(hits)
    if not matched:
        raise ValueError(f"聚合包 {spec['name']} 展开后为空")
    return sorted(matched)


def deduplicate_and_sort(entries):
    """Deduplicate, absorb hosts covered by a suffix in the same bundle, and sort canonically."""
    domains = set()
    suffixes = set()
    ipv4 = set()
    ipv6 = set()
    for kind, value in entries:
        if kind == "DOMAIN":
            domains.add(value)
        elif kind == "DOMAIN-SUFFIX":
            suffixes.add(value)
        elif kind == "IP-CIDR":
            ipv4.add(ip.IPv4Network(value, strict=True))
        elif kind == "IP-CIDR6":
            ipv6.add(ip.IPv6Network(value, strict=True))
        else:
            raise ValueError(f"未知规则类型 {kind}")

    # Absorb narrower suffixes covered by broader suffixes in the same bundle.
    kept_suffixes = set()
    for suf in suffixes:
        parts = suf.split(".")
        if not any(".".join(parts[i:]) in suffixes for i in range(1, len(parts))):
            kept_suffixes.add(suf)

    kept_domains = set()
    for host in domains:
        parts = host.split(".")
        if not any(".".join(parts[i:]) in kept_suffixes for i in range(len(parts))):
            kept_domains.add(host)

    ordered = (
        [("DOMAIN", host) for host in sorted(kept_domains)]
        + [("DOMAIN-SUFFIX", suf) for suf in sorted(kept_suffixes)]
        + [("IP-CIDR", str(net)) for net in ip.collapse_addresses(ipv4)]
        + [("IP-CIDR6", str(net)) for net in ip.collapse_addresses(ipv6)]
    )
    return ordered


def render_ruleset(name, ordered, source_count):
    counts = Counter(kind for kind, _ in ordered)
    parts = [f"{k}: {counts[k]}" for k in ("DOMAIN", "DOMAIN-SUFFIX", "IP-CIDR", "IP-CIDR6") if counts[k]]
    header = [
        f"# FlowAtlas Bundle: {name} (RULE-SET)",
        f"# Rules: {len(ordered)} ({', '.join(parts)})",
        f"# Sources: {source_count} {'file' if source_count == 1 else 'files'}",
    ]
    body = [check.format_rule(kind, value) for kind, value in ordered]
    return "\n".join(header + body) + "\n"


def is_valid_domainset_line(line):
    """Return True iff line is a valid Surge DOMAIN-SET pure domain or .suffix entry."""
    if not line or line != line.strip() or "," in line or line.startswith(".."):
        return False
    host = line[1:] if line.startswith(".") else line
    if len(host) > 253 or "." not in host:
        return False
    labels = host.split(".")
    if any(not LABEL_RE.fullmatch(lbl) for lbl in labels):
        return False
    if labels[-1].isdigit():
        return False
    return True


def can_generate_domainset(ordered):
    """Only pure DOMAIN / DOMAIN-SUFFIX rule sets may generate DOMAIN-SET files."""
    return bool(ordered) and all(kind in DOMAIN_SET_KINDS for kind, _ in ordered)


def render_domainset(name, ordered, source_count):
    if not can_generate_domainset(ordered):
        bad = sorted({kind for kind, _ in ordered if kind not in DOMAIN_SET_KINDS})
        raise ValueError(f"包含非纯域名规则类型，禁止生成 DOMAIN-SET ({name}): {bad}")
    counts = Counter(kind for kind, _ in ordered)
    parts = [f"{k}: {counts[k]}" for k in ("DOMAIN", "DOMAIN-SUFFIX") if counts[k]]
    header = [
        f"# FlowAtlas Bundle: {name} (DOMAIN-SET)",
        f"# Rules: {len(ordered)} ({', '.join(parts)})",
        f"# Sources: {source_count} {'file' if source_count == 1 else 'files'}",
    ]
    body = []
    for kind, value in ordered:
        line = value if kind == "DOMAIN" else f".{value}"
        if not is_valid_domainset_line(line):
            raise ValueError(f"非法的 DOMAIN-SET 行 ({name}): {line!r}")
        body.append(line)
    return "\n".join(header + body) + "\n"


def compile_bundles(rules, documented, *, root=None):
    by_file = defaultdict(list)
    for value, (kind, path) in rules.items():
        if value in documented:
            by_file[path].append((kind, value))
    available = sorted(by_file)
    specs = load_manifest(root)
    results = []
    outputs = {}
    for spec in specs:
        sources = resolve_files(spec, available)
        entries = [item for path in sources for item in by_file[path]]
        if spec.get("ip_only"):
            entries = [(k,v) for k,v in entries if k in check.IP_KINDS]
            if not entries or spec.get("promote_suffixes") or spec.get("select_domains"):
                raise ValueError(f"IP 专用包来源异常 {spec['name']}")
        if "select_domains" in spec:
            # Cross-service views can only reuse an existing, documented scope.
            selected = spec["select_domains"]
            if not isinstance(selected, list) or not selected or spec.get("promote_suffixes"):
                raise ValueError(f"无法选择聚合子集 {spec['name']}")
            entries = [(k, v) for k, v in entries if k in check.DOMAIN_KINDS and v in selected]
            if {v for _, v in entries} != set(selected) or len(entries) != len(selected):
                raise ValueError(f"聚合子集有未补证、重复或来源外域名 {spec['name']}")
            sources = sorted({rules[value][1] for _, value in entries})
        for suf in spec.get("promote_suffixes", []):
            if not any(
                kind in check.DOMAIN_KINDS and (val == suf or val.endswith("." + suf))
                for kind, val in entries
            ):
                raise ValueError(f"聚合包 {spec['name']} 声明升格的根域 {suf} 在其来源主库中无依据")
            entries.append(("DOMAIN-SUFFIX", suf))
        ordered = deduplicate_and_sort(entries)
        has_ip = any(kind in check.IP_KINDS for kind, _ in ordered)
        rs_path = f"Bundles/RuleSet/{spec['name']}.list"
        outputs[rs_path] = render_ruleset(spec["name"], ordered, len(sources))
        ds_path = None
        if can_generate_domainset(ordered):
            ds_path = f"Bundles/DomainSet/{spec['name']}.list"
            outputs[ds_path] = render_domainset(spec["name"], ordered, len(sources))
        results.append({
            "spec": spec,
            "sources": sources,
            "ordered": ordered,
            "has_ip": has_ip,
            "ruleset": rs_path,
            "domainset": ds_path,
        })
    # The Google feed is an optional IP-only view. No other bundle inherits it.
    base = root if root is not None else check.ROOT
    if (base / 'tools/google_ip.json').exists():
        data = google_ip.read(base)
        ordered = google_ip.calculate(data)
        spec = {"name": "Google-IP", "group": "ecosystem", "title": "Google 服务 IP",
                "description": "Google 官方 goog.json 减去 cloud.json。涵盖多个产品和公共 DNS，不能判断具体服务。请放在专用服务和 DNS 之后"}
        path = "Bundles/RuleSet/Google-IP.list"
        if path in outputs:
            raise ValueError("Google-IP 名称由官方地址生成器保留")
        outputs[path] = render_ruleset("Google-IP", ordered, 2).replace(
            "# Sources: 2 files", "# Sources: www.gstatic.com/ipranges/goog.json minus cloud.json")
        results.append(dict(spec=spec, sources=[], ordered=ordered, has_ip=True,
                            ruleset=path, domainset=None, feed=data["time"]))
    if (base / 'tools/voice_ip.json').exists():
        stamp, voice = voice_ip.load(base)
        ordered = deduplicate_and_sort(voice)
        spec = {"name": "ChatGPT-Voice-IP", "group": "ecosystem", "title": "ChatGPT 语音 IP",
                "description": "来自 OpenAI 官方语音地址。主要用于 UDP 3478，单独订阅按地址匹配所有端口，无法仅凭 IP 确认产品"}
        path = "Bundles/RuleSet/ChatGPT-Voice-IP.list"
        if path in outputs:
            raise ValueError("ChatGPT-Voice-IP 为保留名称")
        outputs[path] = render_ruleset(spec["name"], ordered, 1).replace(
            "# Sources: 1 file", "# Sources: " + voice_ip.URL)
        results.append(dict(spec=spec, sources=[], ordered=ordered, has_ip=True,
                            ruleset=path, domainset=None, feed=stamp))
    return results, outputs


def _coverage_index(entries):
    by_kind = defaultdict(set)
    nets = []
    for kind, value in entries:
        by_kind[kind].add(value)
        if kind in check.IP_KINDS:
            nets.append(ip.ip_network(value))
    return by_kind, nets


def _covers(index, rule):
    kind, value = rule
    kinds, nets = index
    if value in kinds[kind]:
        return True
    if kind in check.IP_KINDS:
        if not nets:
            return False
        net = ip.ip_network(value)
        return any(n.version == net.version and net.subnet_of(n) for n in nets)
    labels = value.split(".")
    return any(".".join(labels[i:]) in kinds["DOMAIN-SUFFIX"] for i in range(len(labels)))


def overlaps(compiled):
    """Compute both directions on compiled ranges, including promotions and IP subnets."""
    indexed = [(item, _coverage_index(item["ordered"])) for item in compiled]
    for (a, ai), (b, bi) in combinations(indexed, 2):
        ab = [r for r in a["ordered"] if _covers(bi, r)]
        ba = [r for r in b["ordered"] if _covers(ai, r)]
        if not (ab or ba):
            continue
        a_all = len(ab) == len(a["ordered"])
        b_all = len(ba) == len(b["ordered"])
        relation = ("匹配范围相同" if a_all and b_all else "A 包含 B" if b_all
                    else "B 包含 A" if a_all else "部分重叠")
        yield {"a": a["spec"]["name"], "b": b["spec"]["name"], "relation": relation,
               "files": sorted(set(a["sources"]) & set(b["sources"])),
               "aCovered": len(ab), "bCovered": len(ba),
               "aTotal": len(a["ordered"]), "bTotal": len(b["ordered"]),
               "examples": [v for _, v in (ab or ba)[:3]]}


def catalog(compiled):
    rs_count = len(compiled)
    ds_count = sum(item["domainset"] is not None for item in compiled)
    lines = [
        "# 聚合规则目录",
        "",
        f"根据 [兼容聚合清单](sources/compat/bundles.json) 和 [官方 IP 数据](tools/google_ip.json) 自动编译，包含 **{rs_count} 份 `RULE-SET`** 与 **{ds_count} 份纯域名 `DOMAIN-SET`**。"
        "同一聚合包内自动去重、吸收被后缀覆盖的冗余主机并按类型稳定排序。",
        "",
        "- 纯域名聚合包同时提供 `RULE-SET` 与更省内存的 Surge 原生 `DOMAIN-SET`（精确域写 `host`，后缀写 `.suffix`）。",
        "- 生态全家桶（如 `Google`、`Apple`、`Microsoft`、`OpenAI`、`Claude`、`Steam`、`GitHub`）在编译时会将拆散在多个主库文件中的自有第一方根域自动升格为完整 `DOMAIN-SUFFIX`（可能覆盖共享服务），避免遗漏子域；如需把 `YouTube`、`Gemini` 等拆出单独策略，在 Surge `[Rule]` 中排在 `Google` 之前即可。",
        "- `Google-IP`、`ChatGPT-Voice-IP`、`APNs-IP`、`Telegram-IP` 可独立选择。地址覆盖多种业务，建议先匹配服务域名、专用 DNS 和推送，再按需加入地址规则。",
        "- 名称带 `-Scoped` 的精细版只合并已有主库规则，不额外扩展根后缀。请与完整版二选一。",
        "- 包含官方服务 IP 的聚合包（包括 `Apple`、`Telegram`、`Social-Global`、`Network-DNS` 和独立 IP 包）仅提供 `RULE-SET`，并统一在 IP 行附加 `no-resolve`，避免误用 `DOMAIN-SET` 导致丢规则或触发多余 DNS 解析。",
        "",
        " · ".join(f"[{title}](#{title})" for _, title, _ in GROUPS),
    ]
    for key, title, intro in GROUPS:
        lines += [
            "",
            f"## {title}",
            "",
            intro,
            "",
            "| 聚合包 | 来源文件 | 规则数 | 类型 | RULE-SET | DOMAIN-SET |",
            "| --- | ---: | ---: | --- | --- | --- |",
        ]
        for item in compiled:
            spec = item["spec"]
            if spec["group"] != key:
                continue
            kind_label = "含 IP" if item["has_ip"] else "纯域名"
            rs = quote(item["ruleset"])
            rs_cell = f"[{spec['name']}]({rs}) · [原文]({check.RAW}{rs})"
            if item["domainset"]:
                ds = quote(item["domainset"])
                ds_cell = f"[{spec['name']}]({ds}) · [原文]({check.RAW}{ds})"
            else:
                ds_cell = "含 IP，请用 RULE-SET"
            source_count = "官方地址表" if item.get("feed") else str(len(item["sources"]))
            lines.append(
                f"| **{spec['title']}**（{spec['description']}） | {source_count} | "
                f"{len(item['ordered'])} | {kind_label} | {rs_cell} | {ds_cell} |"
            )
    pairs = list(overlaps(compiled))
    hidden = sum(not p["files"] for p in pairs)
    lines += ["", "## 聚合包交集", "",
              f"按编译后的域名和网段计算，共 {len(pairs)} 对，其中 {hidden} 对无共同来源文件。"
              "A 在前时，表中第一列比例表示 B 被 A 完整覆盖的规则条数及 B 总条数。比例不代表流量。",
              "", "| A | B | A 遮盖 B | B 遮盖 A | 共同来源文件数 | 交集示例 |",
              "| --- | --- | ---: | ---: | ---: | --- |"]
    for pair in pairs:
        examples = "、".join(f"`{v}`" for v in pair["examples"])
        lines.append(f"| {pair['a']} | {pair['b']} | {pair['bCovered']}/{pair['bTotal']} | "
                     f"{pair['aCovered']}/{pair['aTotal']} | {len(pair['files'])} | {examples} |")
    return "\n".join(lines) + "\n"
