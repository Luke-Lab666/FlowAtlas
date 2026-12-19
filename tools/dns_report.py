"""Query the local resolver. A missing apex does not invalidate a suffix rule."""
import argparse
import csv
import socket
import sys
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

from check import load_rules, check_specific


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


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--csv", help="Write per-host results to this local file")
    args = parser.parse_args()
    stamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
    rules = load_rules()
    rules.update(check_specific(rules))
    with ThreadPoolExecutor(max_workers=6) as pool:
        rows = list(pool.map(lookup, sorted(rules.items())))
    if args.csv:
        with open(args.csv, "w", encoding="utf-8-sig", newline="") as stream:
            writer = csv.writer(stream)
            writer.writerow(["UTC", "文件", "类型", "域名", "结果"])
            writer.writerows((stamp, *row) for row in rows)
    counts = Counter(row[-1] for row in rows)
    print(stamp, dict(counts), flush=True)
    for path, _, host, status in rows:
        if status != "已解析":
            print(f"{status}  {host}  {path}")
    if not counts["已解析"]:
        sys.exit("无成功解析，请检查本地解析器")


if __name__ == "__main__":
    main()
