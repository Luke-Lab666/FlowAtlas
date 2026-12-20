"""Query the local resolver. A missing apex does not invalidate a suffix rule."""
import argparse
import csv
import socket
import sys
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

import exact
from check import load_rules, check_sources, check_specific, load_samples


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
    extra = {h: ("DOMAIN", exact.target(path)) for h, path in hosts.items()}
    return extra | details | rules


def observe(rules, samples):
    # Reuse answers for samples already covered by an optional DOMAIN file.
    queries = rules.copy()
    for suffix, host in samples.items():
        queries.setdefault(host, ("DOMAIN", rules[suffix][1]))
    with ThreadPoolExecutor(max_workers=6) as pool:
        answers = {row[2]: row for row in pool.map(lookup, sorted(queries.items()))}
    rows = [answers[host] for host in sorted(rules)]
    probes = [(suffix, answers[suffix][-1], host, answers[host][-1])
              for suffix, host in sorted(samples.items())]
    return rows, probes


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--csv", help="Write per-host results to this local file")
    parser.add_argument("--samples-csv", help="Write separate suffix and sample observations")
    args = parser.parse_args()
    stamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
    rules = load_rules()
    samples = load_samples(rules)
    rows, probes = observe(query_rules(rules), samples)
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
