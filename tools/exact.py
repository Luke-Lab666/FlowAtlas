"""Build a host-only view of documented rules, grouped by original service."""
import csv
from collections import defaultdict
from urllib.parse import urlsplit

import check


def owner(host, rules, documented):
    """Return the service covering a host, including a suffix's apex."""
    labels = host.split(".")
    for i in range(len(labels) - 1):
        key = ".".join(labels[i:])
        if key in documented:
            kind, path = rules[key]
            if kind in check.DOMAIN_KINDS and (i == 0 or kind == "DOMAIN-SUFFIX"):
                return path
    raise ValueError(f"精确主机缺少已补证的主库规则 {host}")


def collect(rules, documented, details, *, root=None):
    base = check.ROOT if root is None else root
    by_host = {h: path for h, (kind, path) in rules.items()
               if kind == "DOMAIN" and h in documented}
    for h in details:
        by_host[h] = owner(h, rules, documented)
    with (base / "tools/exact_hosts.csv").open(encoding="utf-8", newline="") as f:
        rows = csv.reader(f)
        if next(rows, None) != ["file", "host", "reference"]:
            raise ValueError("精确主机表头错误")
        for line, (path, host, ref) in enumerate(rows, 2):
            if (len(host) > 253 or not check.RULE.fullmatch("DOMAIN," + host)
                    or host in by_host or owner(host, rules, documented) != path):
                raise ValueError(f"精确主机表第 {line} 行格式、唯一性或归属错误 {host}")
            url = urlsplit(ref)
            if (not ref.startswith("https://") or not url.hostname or url.username is not None
                    or any(c.isspace() for c in ref)):
                raise ValueError(f"精确主机表第 {line} 行缺少有效依据 {host}")
            by_host[host] = path
    return by_host


def files(by_host):
    grouped = defaultdict(list)
    for host, path in by_host.items():
        grouped[path].append(host)
    return {
        path: "".join("DOMAIN," + host + "\n" for host in sorted(hosts))
        for path, hosts in grouped.items()
    }


def target(path):
    return "Exact/" + path.removeprefix("Surge/")
