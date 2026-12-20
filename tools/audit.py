"""Offline checks of rule boundaries, IP CIDRs, bundles, and ownership across views."""
import argparse
import csv
import ipaddress as ip
from collections import Counter
from pathlib import Path

import bundles
import check
import exact


def matches(host, rules):
    labels = host.removesuffix(".").lower().split(".")
    for i in range(len(labels) - 1):
        item = rules.get(".".join(labels[i:]))
        if item and item[0] in check.DOMAIN_KINDS and (not i or item[0] == "DOMAIN-SUFFIX"):
            yield item[1]


def matches_ip(address, rules):
    addr = ip.ip_address(address) if isinstance(address, str) else address
    expected = "IP-CIDR" if addr.version == 4 else "IP-CIDR6"
    for cidr, (kind, path) in rules.items():
        if kind == expected and addr in ip.ip_network(cidr, strict=True):
            yield path


def verify_boundaries(rules):
    count = 0
    for value, (kind, path) in rules.items():
        if kind in check.IP_KINDS:
            net = ip.ip_network(value, strict=True)
            probes = [net.network_address, net.broadcast_address]
            for addr in probes:
                found = list(matches_ip(addr, rules))
                if found != [path]:
                    raise ValueError(f"{addr} 预期 {[path]}，实际 {found}")
                count += 1
            for adj_int in (int(net.network_address) - 1, int(net.broadcast_address) + 1):
                if adj_int < 0 or adj_int > (2**net.max_prefixlen - 1):
                    continue
                adj = ip.ip_address(adj_int)
                if path in list(matches_ip(adj, rules)):
                    # Another CIDR in the same service file can legitimately be adjacent.
                    continue
                count += 1
            continue
        expected = [path] if kind == "DOMAIN-SUFFIX" else []
        for query, result in ((value, [path]), (value.upper(), [path]),
                              (value + ".", [path]), ("probe." + value, expected),
                              ("probe.nested." + value, expected),
                              ("probe" + value, []), (value + ".invalid", [])):
            # A separately listed subdomain can be valid under an exact host.
            if query != value and query in rules:
                continue
            if len(query) > 253 or len(query.split(".")[0]) > 63:
                continue
            found = list(matches(query, rules))
            if found != result:
                raise ValueError(f"{query} 预期 {result}，实际 {found}")
            count += 1
    return count


def verify_bundles(main, docs):
    compiled, outputs = bundles.compile_bundles(main, docs)
    actual_paths = {
        p.relative_to(check.ROOT).as_posix()
        for sub in ("Bundles/RuleSet", "Bundles/DomainSet")
        if (check.ROOT / sub).exists()
        for p in (check.ROOT / sub).rglob("*.list")
    }
    if actual_paths != set(outputs):
        raise ValueError("聚合包文件与 bundles.json 不一致，请执行 python3 tools/build.py --refresh")
    for rel, expected in outputs.items():
        if (check.ROOT / rel).read_text(encoding="utf-8") != expected:
            raise ValueError(f"聚合包内容已过期 {rel}，请执行 python3 tools/build.py --refresh")
    return len(compiled)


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
    verify_bundles(main, docs)
    counts = {name: verify_boundaries(rules) for name, rules in
              (("主库", main), ("细分", details), ("精确版", strict))}
    rows = []
    domain_keys = {k for k, (kind, _) in main.items() if kind in check.DOMAIN_KINDS}
    for host in sorted(domain_keys | strict.keys() | details.keys()):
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
