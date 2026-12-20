"""Query local resolver or DoH. A missing apex does not invalidate a suffix rule."""
import argparse
import csv
import json
import socket
import sys
import time
import urllib.parse
import urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

import check
import exact
from check import load_rules, check_sources, check_specific, load_samples

DOH_ENDPOINTS = {
    "google": "https://dns.google/resolve",
    "cloudflare": "https://cloudflare-dns.com/dns-query",
}
USER_AGENT = "FlowAtlas/1.1 (+https://github.com/Luke-Lab666/FlowAtlas)"


def doh_query(endpoint, host, qtype, timeout=8):
    url = f"{endpoint}?name={urllib.parse.quote(host)}&type={qtype}"
    req = urllib.request.Request(
        url,
        headers={"Accept": "application/dns-json", "User-Agent": USER_AGENT},
    )
    with urllib.request.urlopen(req, timeout=timeout) as response:
        if response.status != 200:
            raise OSError(f"HTTP {response.status}")
        return json.loads(response.read().decode("utf-8"))


def lookup_doh(item, provider="google", timeout=8):
    host, (kind, path) = item
    endpoint = DOH_ENDPOINTS[provider]
    result = "解析异常"
    for attempt in range(2):
        try:
            statuses = []
            for qtype in ("A", "AAAA"):
                payload = doh_query(endpoint, host, qtype, timeout=timeout)
                status = payload.get("Status")
                if status not in (0, 3):
                    raise ValueError("DNS 查询失败")
                statuses.append(status)
                if status == 0 and any(a.get("type") in (1, 28) for a in payload.get("Answer", [])):
                    return path, kind, host, "已解析"
            suffix = kind == "DOMAIN-SUFFIX"
            if statuses == [3, 3]:
                result = "后缀NXDOMAIN" if suffix else "主机NXDOMAIN"
            elif statuses != [0, 0]:
                raise ValueError("DNS 响应不一致")
            elif suffix:
                soa = doh_query(endpoint, host, "SOA", timeout=timeout)
                if soa.get("Status") != 0:
                    raise ValueError("SOA 查询失败")
                active = any(a.get("type") == 6 and a.get("name", "").rstrip(".").lower() == host
                             for a in soa.get("Answer", []))
                result = "根域无记录(活区)" if active else "根域无记录"
            else:
                result = "主机无记录"
            break
        except (OSError, ValueError):
            result = "解析异常"
        if not attempt:
            time.sleep(0.5)
    return path, kind, host, result


def lookup(item):
    host, (kind, path) = item
    for attempt in range(2):
        try:
            socket.getaddrinfo(host + ".", None, type=socket.SOCK_STREAM)
            result = "已解析"
            break
        except socket.gaierror as exc:
            if exc.errno in (socket.EAI_NONAME, getattr(socket, "EAI_NODATA", None)):
                result = "根域无记录" if kind == "DOMAIN-SUFFIX" else "主机无记录"
            else:
                result = "解析异常"
            if not attempt:
                time.sleep(0.5)
    return path, kind, host, result


def query_rules(rules):
    """Query shared exact hosts once and keep the base file in the report."""
    documented = check_sources(rules)
    details = check_specific(rules, documented)
    hosts = exact.collect(rules, documented, details)
    domain_base = {h: v for h, v in rules.items() if v[0] in check.DOMAIN_KINDS}
    extra = {h: ("DOMAIN", exact.target(path)) for h, path in hosts.items()}
    return extra | details | domain_base


def observe(rules, samples, *, doh=None, timeout=8):
    # Reuse answers for samples already covered by an optional DOMAIN file.
    queries = rules.copy()
    for suffix, host in samples.items():
        queries.setdefault(host, ("DOMAIN", rules[suffix][1]))
    worker = (lambda item: lookup_doh(item, provider=doh, timeout=timeout)) if doh else lookup
    with ThreadPoolExecutor(max_workers=8 if doh else 6) as pool:
        answers = {row[2]: row for row in pool.map(worker, sorted(queries.items()))}
    rows = [answers[host] for host in sorted(rules)]
    probes = [(suffix, answers[suffix][-1], host, answers[host][-1])
              for suffix, host in sorted(samples.items())]
    return rows, probes


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--csv", help="Write per-host results to this local file")
    parser.add_argument("--samples-csv", help="Write separate suffix and sample observations")
    parser.add_argument("--doh", choices=sorted(DOH_ENDPOINTS),
                        help="Query via DNS-over-HTTPS instead of local OS resolver")
    parser.add_argument("--timeout", type=int, default=8, help="Per-request timeout for DoH mode")
    args = parser.parse_args()
    stamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
    rules = load_rules()
    samples = load_samples(rules)
    rows, probes = observe(query_rules(rules), samples, doh=args.doh, timeout=args.timeout)
    if args.csv:
        with open(args.csv, "w", encoding="utf-8-sig", newline="") as stream:
            writer = csv.writer(stream)
            writer.writerow(["UTC", "文件", "类型", "域名", "结果"])
            writer.writerows((stamp, *row) for row in rows)
    if args.samples_csv:
        with open(args.samples_csv, "w", encoding="utf-8-sig", newline="") as stream:
            writer = csv.writer(stream)
            writer.writerow(["UTC", "后缀", "根域结果", "样本主机", "样本结果"])
            writer.writerows((stamp, *row) for row in probes)
    counts = Counter(row[-1] for row in rows)
    print(stamp, dict(counts), flush=True)
    for path, _, host, status in rows:
        if status != "已解析":
            print(f"{status}  {host}  {path}")
    print(f"子域样本 {len(probes)} 个，单独计数")
    for suffix, apex, host, result in probes:
        print(f"样本  {suffix}  {apex}  {host}  {result}")
    if not counts["已解析"]:
        sys.exit("无成功解析，请检查本地解析器")


if __name__ == "__main__":
    main()
