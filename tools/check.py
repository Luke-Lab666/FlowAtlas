"""在本地检查 Surge 规则及来源索引。仅使用 Python 标准库。"""
import csv
import ipaddress as ip
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = "https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/"
LABEL = r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?"
RULE = re.compile(rf"(DOMAIN|DOMAIN-SUFFIX),((?:{LABEL}\.)+[a-z]{{2,63}})")
IP_RULE = re.compile(r"(IP-CIDR|IP-CIDR6),([^,\s]+),no-resolve")
DOMAIN_KINDS = ("DOMAIN", "DOMAIN-SUFFIX")
IP_KINDS = ("IP-CIDR", "IP-CIDR6")


def format_rule(kind, value):
    if kind in IP_KINDS:
        return f"{kind},{value},no-resolve"
    return f"{kind},{value}"


def parse_cidr(kind, cidr):
    net = ip.ip_network(cidr, strict=True)
    expected = "IP-CIDR" if net.version == 4 else "IP-CIDR6"
    if kind != expected or str(net) != cidr:
        raise ValueError(f"IP 规则格式或地址族不规范 {kind},{cidr}")
    if not net.is_global or net.is_multicast or net.prefixlen == 0:
        raise ValueError(f"非全球单播地址 {cidr}")
    return net


def load_rules(folder="Surge", *, root=None):
    base = ROOT if root is None else root
    rules = {}
    ip_entries = []
    allow_ip = folder in ("Surge", "Specific")
    for path in sorted((base / folder).rglob("*.list")):
        name = path.relative_to(base).as_posix()
        lines = path.read_text(encoding="utf-8").splitlines()
        if not lines:
            raise ValueError(f"{name} 为空")
        for number, line in enumerate(lines, 1):
            match = RULE.fullmatch(line)
            if match and len(match[2]) <= 253:
                kind, value = match.groups()
            elif allow_ip:
                ip_match = IP_RULE.fullmatch(line)
                if not ip_match:
                    raise ValueError(f"{name}:{number} 格式错误 {line!r}")
                kind, value = ip_match.groups()
                try:
                    net = parse_cidr(kind, value)
                except ValueError as exc:
                    raise ValueError(f"{name}:{number} {exc}") from exc
                ip_entries.append((net, name))
            else:
                raise ValueError(f"{name}:{number} 格式错误 {line!r}")
            if value in rules:
                raise ValueError(f"{name}:{number} 与 {rules[value][1]} 重复 {value}")
            rules[value] = (kind, name)
    if not rules:
        raise ValueError("未找到规则")
    for value, (kind, name) in rules.items():
        if kind not in DOMAIN_KINDS:
            continue
        parts = value.split(".")
        for i in range(1, len(parts)):
            parent = ".".join(parts[i:])
            if parent in rules and rules[parent][0] == "DOMAIN-SUFFIX":
                raise ValueError(f"{name} 的 {value} 被 {rules[parent][1]} 的 {parent} 覆盖")
    last = {}
    for net, name in sorted(ip_entries, key=lambda item: (item[0].version, item[0])):
        prev = last.get(net.version)
        if prev and prev[0].overlaps(net):
            raise ValueError(f"服务 IP 网段重叠 {prev[1]}:{prev[0]} / {name}:{net}")
        last[net.version] = (net, name)
    return rules


def check_specific(rules, documented, *, root=None):
    """A detail module must cleanly narrow one documented base file without copying pending rules."""
    base = ROOT if root is None else root
    details = load_rules("Specific", root=base)
    by_parent = defaultdict(set)
    parent_nets = defaultdict(list)
    for key, (kind, name) in rules.items():
        by_parent[name].add(key)
        if kind in IP_KINDS and key in documented:
            parent_nets[name].append(ip.ip_network(key, strict=True))
    by_file = defaultdict(list)
    for key, (kind, name) in details.items():
        by_file[name].append((kind, key))

    for line in (base / "SPECIFIC.md").read_text(encoding="utf-8").splitlines():
        if not line.startswith("| ["):
            continue
        paths = re.findall(r"\]\(((?:Specific|Surge)/[^)]+\.list)\)", line)
        if len(paths) != 2:
            raise ValueError(f"细分索引路径错误 {line}")
        name, parent = paths
        entries = by_file.pop(name, None)
        if not entries:
            raise ValueError(f"细分索引指向不存在的文件 {name}")
        parsed = []
        for token in re.findall(r"`([^`]+)`", line):
            if "/" in token:
                try:
                    net = ip.ip_network(token, strict=True)
                except ValueError as exc:
                    raise ValueError(f"细分索引 CIDR 格式错误 {name} {token}") from exc
                parsed.append(("IP-CIDR" if net.version == 4 else "IP-CIDR6", str(net)))
            elif token.startswith("*."):
                parsed.append(("DOMAIN-SUFFIX", token[2:]))
            else:
                parsed.append(("DOMAIN", token))
        if entries != parsed:
            raise ValueError(f"细分索引与规则不一致 {name}")
        if not line.endswith(f"| [原文]({RAW}{name}) |") or not re.search(
                r"\]\(https://[^)]+\).+\[原文\]", line):
            raise ValueError(f"细分索引缺少依据或原文链接错误 {name}")
        entry_keys = {key for _, key in entries}
        if parent not in by_parent or by_parent[parent].issubset(entry_keys):
            raise ValueError(f"{name} 未细分有效的原文件 {parent}")
        for kind, key in entries:
            if kind in IP_KINDS:
                if key in documented and rules.get(key) == (kind, parent):
                    continue
                net = ip.ip_network(key, strict=True)
                if not any(net.version == pnet.version and net.subnet_of(pnet) for pnet in parent_nets[parent]):
                    raise ValueError(f"{parent} 缺少覆盖 {name} 中 {key} 的已补证网段")
                continue
            if kind == "DOMAIN":
                if key in rules:
                    if rules[key] != ("DOMAIN", parent) or key not in documented:
                        raise ValueError(f"{name} 的 {key} 必须是 {parent} 中有依据的精确主机")
                    continue
                parts = key.split(".")
                suffixes = (".".join(parts[i:]) for i in range(1, len(parts)))
                if not any(suffix in documented and rules.get(suffix) == ("DOMAIN-SUFFIX", parent)
                           for suffix in suffixes):
                    raise ValueError(f"{parent} 缺少覆盖 {name} 中 {key} 的已补证后缀")
                continue
            if key in documented and rules.get(key) == ("DOMAIN-SUFFIX", parent):
                continue
            parts = key.split(".")
            suffixes = (".".join(parts[i:]) for i in range(1, len(parts)))
            if not any(suffix in documented and rules.get(suffix) == ("DOMAIN-SUFFIX", parent)
                       for suffix in suffixes):
                raise ValueError(f"{parent} 缺少覆盖 {name} 中 {key} 的已补证后缀")
    if by_file:
        raise ValueError(f"缺少细分索引 {sorted(by_file)}")
    return details


def load_samples(rules, *, root=None):
    """Only probe documented, strict subdomains of base suffix rules."""
    base = ROOT if root is None else root
    samples = {}
    with (base / "tools/dns_samples.csv").open(encoding="utf-8", newline="") as stream:
        rows = csv.reader(stream)
        if next(rows, None) != ["suffix", "sample", "reference"]:
            raise ValueError("DNS 样本表头错误")
        for suffix, host, ref in rows:
            if (suffix in samples or rules.get(suffix, (None,))[0] != "DOMAIN-SUFFIX"
                    or not host.endswith("." + suffix) or len(host) > 253
                    or not RULE.fullmatch("DOMAIN," + host)
                    or not re.fullmatch(r"https://[^/\s]+(?:/\S*)?", ref)):
                raise ValueError(f"DNS 样本重复、引用缺失或归属错误 {suffix} {host}")
            samples[suffix] = host
    if not samples:
        raise ValueError("DNS 样本为空")
    return samples


def check_sources(rules, *, root=None):
    base = ROOT if root is None else root
    documented = set()
    section_source = None
    reference = re.compile(r"\]\(https://[^/\s)]+(?:/[^\s)]*)?\)")
    for line in (base / "SOURCES.md").read_text(encoding="utf-8").splitlines():
        if line.startswith("# ") or line.startswith("## "):
            section_source = reference.search(line) if line.startswith("## [") else None
        if not line.startswith("| ["):
            continue
        if not section_source and not reference.search(line):
            raise ValueError(f"来源索引缺少 HTTPS 核对链接 {line}")
        link = re.search(r"\]\((Surge/[^)]+\.list)\)", line)
        names = re.findall(r"`([^`]+)`", line)
        if not link or not names:
            raise ValueError(f"来源索引格式错误 {line}")
        for pattern in names:
            if "/" in pattern:
                try:
                    net = ip.ip_network(pattern, strict=True)
                except ValueError as exc:
                    raise ValueError(f"来源 CIDR 格式错误 {link[1]} {pattern}") from exc
                key = str(net)
                kind = "IP-CIDR" if net.version == 4 else "IP-CIDR6"
            elif pattern.startswith("*."):
                key = pattern[2:]
                kind = "DOMAIN-SUFFIX"
            else:
                key = pattern
                kind = "DOMAIN"
            if rules.get(key) != (kind, link[1]):
                raise ValueError(f"来源与文件不一致 {link[1]} {pattern}")
            documented.add(key)
    if not documented:
        raise ValueError("来源索引为空")
    return documented


def check_pending(rules, documented, *, root=None):
    """每条未收录来源的规则都应有一条可追溯的复核记录。"""
    base = ROOT if root is None else root
    pending = set()
    review = (base / "REVIEW.md").read_text(encoding="utf-8")
    for line in review.splitlines():
        if "`DOMAIN" not in line and "`IP-CIDR" not in line:
            continue
        link = re.search(r"\]\((Surge/[^)]+\.list)\)", line)
        entry = re.search(r"`(DOMAIN(?:-SUFFIX)?|IP-CIDR6?),([^,`]+)(?:,no-resolve)?`", line)
        if not link or not entry:
            raise ValueError(f"待补证记录格式错误 {line}")
        kind, value = entry.groups()
        if rules.get(value) != (kind, link[1]):
            raise ValueError(f"待补证记录与文件不一致 {link[1]} {value}")
        if value in documented or value in pending:
            raise ValueError(f"来源或待补证状态重复 {value}")
        pending.add(value)
    missing = rules.keys() - documented - pending
    if missing:
        raise ValueError(f"缺少来源或待补证记录 {sorted(missing)}")
    return pending


if __name__ == "__main__":
    rules = load_rules()
    documented = check_sources(rules)
    pending = check_pending(rules, documented)
    details = check_specific(rules, documented)
    ip_count = sum(kind in IP_KINDS for kind, _ in rules.values())
    print(f"{len(load_samples(rules))} 个 DNS 子域样本")
    print(f"{len({name for _, name in rules.values()})} 份文件，{len(rules)} 条规则"
          f"（含 {ip_count} 条服务 IP），{len(documented)} 条有出处，{len(pending)} 条待补证")
    print(f"另有 {len(details)} 条可选细分规则")
