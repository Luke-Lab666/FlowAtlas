"""Sync first-party service CIDR lists (e.g. Telegram) without third-party rules."""
import argparse
import ipaddress as ip
import re
import time
import urllib.request
from pathlib import Path

import check

SOURCES = {
    "telegram": {
        "url": "https://core.telegram.org/resources/cidr.txt",
        "target": "Surge/Social/Telegram.list",
    },
}
USER_AGENT = "FlowAtlas/1.1 (+https://github.com/Luke-Lab666/FlowAtlas)"


def parse_cidrs(raw):
    v4, v6 = [], []
    for line in raw.decode("ascii").splitlines():
        token = line.strip()
        if not token or token.startswith("#"):
            continue
        net = ip.ip_network(token, strict=True)
        if not net.is_global or net.is_multicast or net.prefixlen == 0:
            raise ValueError(f"非全球单播地址 {token}")
        (v4 if net.version == 4 else v6).append(net)
    if not v4 and not v6:
        raise ValueError("官方 CIDR 列表为空")
    # Preserve exact published ranges sorted canonically; reject overlaps.
    for group in (v4, v6):
        ordered = sorted(group)
        for prev, curr in zip(ordered, ordered[1:]):
            if prev.overlaps(curr):
                raise ValueError(f"官方 CIDR 存在重叠 {prev} / {curr}")
    return [f"IP-CIDR,{n},no-resolve" for n in sorted(v4)] + [f"IP-CIDR6,{n},no-resolve" for n in sorted(v6)]


def fetch(url):
    last_error = None
    for delay in (0, 2, 5):
        if delay:
            time.sleep(delay)
        req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
        try:
            with urllib.request.urlopen(req, timeout=30) as response:
                return response.read()
        except OSError as exc:
            last_error = exc
    raise last_error


def merge_domain_and_ips(path, ip_lines):
    existing = path.read_text(encoding="utf-8").splitlines()
    # Do not turn an ordering difference into a service address change.
    current_ips = [line for line in existing if line.startswith("IP-CIDR")]
    if sorted(current_ips) == sorted(ip_lines):
        return path.read_text(encoding="utf-8")
    domain_lines = [line for line in existing if not line.startswith("IP-CIDR")]
    return "\n".join(domain_lines + ip_lines) + "\n"


def sync_sources_text(sources_text, target_rel, source_url, ip_lines):
    """Update the matching official CIDR table row in SOURCES.md while preserving all other text."""
    cidrs = [line.split(",")[1] for line in ip_lines]
    joined = "、".join(f"`{c}`" for c in cidrs)
    pattern = re.compile(
        rf"^(\| \[[^\]]+\]\({re.escape(target_rel)}\) \| )([^|]+)( \| \[[^\]]+\]\({re.escape(source_url)}\) \|.*)$",
        re.M,
    )
    updated, count = pattern.subn(rf"\g<1>{joined}\g<3>", sources_text)
    if count != 1:
        raise ValueError(f"未能唯一定位 SOURCES.md 中的官方 CIDR 行 ({target_rel}, 匹配 {count} 次)")
    return updated


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--service", choices=sorted(SOURCES), default="telegram")
    origin = parser.add_mutually_exclusive_group()
    origin.add_argument("--source", type=Path, help="Read official CIDR text from a local file")
    origin.add_argument("--latest", action="store_true", help="Fetch latest official CIDR text")
    parser.add_argument("--write", action="store_true", help="Update the target Surge rule file")
    args = parser.parse_args()
    spec = SOURCES[args.service]
    target = check.ROOT / spec["target"]
    if args.source:
        raw = args.source.read_bytes()
    elif args.latest:
        raw = fetch(spec["url"])
    else:
        parser.error("请指定 --source 或 --latest")
    ip_lines = parse_cidrs(raw)
    updated = merge_domain_and_ips(target, ip_lines)
    current = target.read_text(encoding="utf-8")
    if args.write:
        sources_path = check.ROOT / "SOURCES.md"
        sources_current = sources_path.read_text(encoding="utf-8")
        sources_updated = sync_sources_text(sources_current, spec["target"], spec["url"], ip_lines)
        target.write_text(updated, encoding="utf-8")
        if sources_updated != sources_current:
            sources_path.write_text(sources_updated, encoding="utf-8")
        print(f"已更新 {spec['target']} 并同步 SOURCES.md，共 {len(ip_lines)} 条官方 CIDR")
    else:
        if current == updated:
            print(f"{args.service} 官方 CIDR 无变化（共 {len(ip_lines)} 条）")
        else:
            old_ips = [l for l in current.splitlines() if l.startswith("IP-CIDR")]
            added = sorted(set(ip_lines) - set(old_ips))
            removed = sorted(set(old_ips) - set(ip_lines))
            print(f"{args.service} 官方 CIDR 有变化：新增 {len(added)} 条，移除 {len(removed)} 条")
            for line in added:
                print("  +", line)
            for line in removed:
                print("  -", line)


if __name__ == "__main__":
    main()
