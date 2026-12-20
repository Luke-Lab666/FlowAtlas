"""Offline checks of rule boundaries and service ownership across three lists."""
import argparse
import csv
from collections import Counter
from pathlib import Path

import check
import exact


def matches(host, rules):
    labels = host.removesuffix(".").lower().split(".")
    for i in range(len(labels) - 1):
        item = rules.get(".".join(labels[i:]))
        if item and (not i or item[0] == "DOMAIN-SUFFIX"):
            yield item[1]


def verify_boundaries(rules):
    count = 0
    for host, (kind, path) in rules.items():
        expected = [path] if kind == "DOMAIN-SUFFIX" else []
        for query, result in ((host, [path]), (host.upper(), [path]),
                              (host + ".", [path]), ("probe." + host, expected),
                              ("probe.nested." + host, expected),
                              ("probe" + host, []), (host + ".invalid", [])):
            # A separately listed subdomain can be valid under an exact host.
            if query != host and query in rules:
                continue
            if len(query) > 253 or len(query.split(".")[0]) > 63:
                continue
            found = list(matches(query, rules))
            if found != result:
                raise ValueError(f"{query} 预期 {result}，实际 {found}")
            count += 1
    return count


def review():
    main = check.load_rules()
    docs = check.check_sources(main)
    check.check_pending(main, docs)
    details = check.check_specific(main, docs)
    strict = check.load_rules("Exact")
    generated = exact.collect(main, docs, details)
    if set(generated) != set(strict):
        raise ValueError("精确版存在缺失或多余主机")
    for host, owner in generated.items():
        if strict[host] != ("DOMAIN", exact.target(owner)) or list(matches(host, main)) != [owner]:
            raise ValueError(f"精确版归属不一致 {host}")
    counts = {name: verify_boundaries(rules) for name, rules in
              (("主库", main), ("细分", details), ("精确版", strict))}
    rows = []
    for host in sorted(main.keys() | strict.keys() | details.keys()):
        owners = list(matches(host, main))
        if len(owners) != 1:
            raise ValueError(f"主库归属异常 {host} {owners}")
        owner = owners[0]
        pattern = main[host][0] if host in main else "子域"
        status = "待补证" if host in main and host not in docs else "有出处"
        rows.append((host, pattern, owner, details.get(host, ("", ""))[1],
                     strict.get(host, ("", ""))[1], status))
    return counts, rows


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--csv", type=Path, help="Write the per-host coverage table")
    args = parser.parse_args()
    counts, rows = review()
    print(f"边界检查 {sum(counts.values())} 项 {counts}")
    print(f"归属检查 {len(rows)} 个域名 {dict(Counter(r[-1] for r in rows))}")
    if args.csv:
        with args.csv.open("w", newline="", encoding="utf-8-sig") as stream:
            writer = csv.writer(stream)
            writer.writerow(["域名", "主库匹配类型", "主库文件", "细分文件", "精确版文件", "来源状态"])
            writer.writerows(rows)


if __name__ == "__main__":
    main()
