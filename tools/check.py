"""在本地检查 Surge 规则及来源索引。仅使用 Python 标准库。"""
import csv
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = "https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/"
LABEL = r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?"
RULE = re.compile(rf"(DOMAIN|DOMAIN-SUFFIX),((?:{LABEL}\.)+[a-z]{{2,63}})")


def load_rules(folder="Surge"):
    rules = {}
    for path in sorted((ROOT / folder).rglob("*.list")):
        name = path.relative_to(ROOT).as_posix()
        lines = path.read_text(encoding="utf-8").splitlines()
        if not lines:
            raise ValueError(f"{name} 为空")
        for number, line in enumerate(lines, 1):
            match = RULE.fullmatch(line)
            if not match or len(match[2]) > 253:
                raise ValueError(f"{name}:{number} 格式错误 {line!r}")
            kind, host = match.groups()
            if host in rules:
                raise ValueError(f"{name}:{number} 与 {rules[host][1]} 重复 {host}")
            rules[host] = (kind, name)
    if not rules:
        raise ValueError("未找到规则")
    for host, (_, name) in rules.items():
        parts = host.split(".")
        for i in range(1, len(parts)):
            parent = ".".join(parts[i:])
            if parent in rules and rules[parent][0] == "DOMAIN-SUFFIX":
                raise ValueError(f"{name} 的 {host} 被 {rules[parent][1]} 的 {parent} 覆盖")
    return rules


def check_specific(rules, documented):
    """A detail must narrow one base file without copying pending hosts."""
    details = load_rules("Specific")
    by_parent = defaultdict(set)
    for host, (_, name) in rules.items():
        by_parent[name].add(host)
    by_file = defaultdict(list)
    for host, (kind, name) in details.items():
        if kind != "DOMAIN":
            raise ValueError(f"{name} 只允许精确匹配 {host}")
        by_file[name].append(host)

    for line in (ROOT / "SPECIFIC.md").read_text(encoding="utf-8").splitlines():
        if not line.startswith("| ["):
            continue
        paths = re.findall(r"\]\(((?:Specific|Surge)/[^)]+\.list)\)", line)
        if len(paths) != 2:
            raise ValueError(f"细分索引路径错误 {line}")
        name, parent = paths
        hosts = by_file.pop(name, None)
        if not hosts or hosts != re.findall(r"`([^`]+)`", line):
            raise ValueError(f"细分索引与规则不一致 {name}")
        if not line.endswith(f"| [原文]({RAW}{name}) |") or not re.search(
                r"\]\(https://[^)]+\).+\[原文\]", line):
            raise ValueError(f"细分索引缺少依据或原文链接错误 {name}")
        if parent not in by_parent or by_parent[parent].issubset(hosts):
            raise ValueError(f"{name} 未细分有效的原文件 {parent}")
        for host in hosts:
            if host in rules:
                if rules[host] != ("DOMAIN", parent) or host not in documented:
                    raise ValueError(f"{name} 的 {host} 必须是 {parent} 中有依据的精确主机")
                continue
            parts = host.split(".")
            suffixes = (".".join(parts[i:]) for i in range(1, len(parts)))
            if not any(suffix in documented and rules.get(suffix) == ("DOMAIN-SUFFIX", parent)
                       for suffix in suffixes):
                raise ValueError(f"{parent} 缺少覆盖 {name} 中 {host} 的已补证后缀")
    if by_file:
        raise ValueError(f"缺少细分索引 {sorted(by_file)}")
    return details


def load_samples(rules):
    """Only probe documented, strict subdomains of base suffix rules."""
    samples = {}
    with (ROOT / "tools/dns_samples.csv").open(encoding="utf-8", newline="") as stream:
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


def check_sources(rules):
    documented = set()
    section_source = None
    reference = re.compile(r"\]\(https://[^/\s)]+(?:/[^\s)]*)?\)")
    for line in (ROOT / "SOURCES.md").read_text(encoding="utf-8").splitlines():
        if line.startswith("#"):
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
            suffix = pattern.startswith("*.")
            host = pattern[2:] if suffix else pattern
            kind = "DOMAIN-SUFFIX" if suffix else "DOMAIN"
            if rules.get(host) != (kind, link[1]):
                raise ValueError(f"来源与文件不一致 {link[1]} {pattern}")
            documented.add(host)
    if not documented:
        raise ValueError("来源索引为空")
    return documented


def check_pending(rules, documented):
    """每条未收录来源的规则都应有一条可追溯的复核记录。"""
    pending = set()
    review = (ROOT / "REVIEW.md").read_text(encoding="utf-8")
    for line in review.splitlines():
        if "`DOMAIN" not in line:
            continue
        link = re.search(r"\]\((Surge/[^)]+\.list)\)", line)
        entry = re.search(r"`(DOMAIN(?:-SUFFIX)?),([^`]+)`", line)
        if not link or not entry:
            raise ValueError(f"待补证记录格式错误 {line}")
        kind, host = entry.groups()
        if rules.get(host) != (kind, link[1]):
            raise ValueError(f"待补证记录与文件不一致 {link[1]} {host}")
        if host in documented or host in pending:
            raise ValueError(f"来源或待补证状态重复 {host}")
        pending.add(host)
    missing = rules.keys() - documented - pending
    if missing:
        raise ValueError(f"缺少来源或待补证记录 {sorted(missing)}")
    return pending


if __name__ == "__main__":
    rules = load_rules()
    documented = check_sources(rules)
    pending = check_pending(rules, documented)
    details = check_specific(rules, documented)
    print(f"{len(load_samples(rules))} 个 DNS 子域样本")
    print(f"{len({name for _, name in rules.values()})} 份文件，{len(rules)} 条规则，"
          f"{len(documented)} 条有出处，{len(pending)} 条待补证")
    print(f"另有 {len(details)} 条可选细分规则")
