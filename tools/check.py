"""在本地检查 Surge 规则及来源索引。仅使用 Python 标准库。"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LABEL = r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?"
RULE = re.compile(rf"(DOMAIN|DOMAIN-SUFFIX),((?:{LABEL}\.)+[a-z]{{2,63}})")


def load_rules():
    rules = {}
    for path in sorted((ROOT / "Surge").rglob("*.list")):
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


def check_sources(rules):
    documented = set()
    for line in (ROOT / "SOURCES.md").read_text(encoding="utf-8").splitlines():
        if not line.startswith("| ["):
            continue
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


if __name__ == "__main__":
    rules = load_rules()
    documented = check_sources(rules)
    print(f"{len({name for _, name in rules.values()})} 份文件，{len(rules)} 条规则，"
          f"{len(documented)} 条有出处，{len(rules) - len(documented)} 条待核对")
