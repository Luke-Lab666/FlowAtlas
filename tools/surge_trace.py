"""Replay local Surge request logs against FlowAtlas rules (100% offline, stdlib only).

Supported input formats:
  1. Surge HTTP API `/v1/requests/recent` JSON (object with "requests" list or JSON array)
  2. JSONL (one request object per line)
  3. CSV (columns such as Host/Hostname/Domain/URL, Process/App, Rule, Policy)
  4. Plain text (one hostname or IP per line, ignoring # comments)
"""
import argparse
import csv
import ipaddress as ip
import json
import re
import subprocess
import shutil
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlsplit

import audit
import check
import regions


def _extract_host(raw_value):
    text = (raw_value or "").strip()
    if not text:
        return None
    if "://" in text:
        text = urlsplit(text).hostname or ""
    else:
        # Handle host:port or [ipv6]:port
        if text.startswith("[") and "]" in text:
            text = text[1:text.index("]")]
        elif text.count(":") == 1:
            host_part, port_part = text.rsplit(":", 1)
            if port_part.isdigit():
                text = host_part
    return text.rstrip(".").lower() or None


def _process_name(raw_process):
    text = (raw_process or "").strip()
    if not text:
        return "(unknown)"
    return Path(text).name if "/" in text or "\\" in text else text


def load_trace(path):
    """Return a list of (target_host_or_ip, process, observed_rule, observed_policy)."""
    raw = Path(path).read_text(encoding="utf-8-sig").strip()
    if not raw:
        return []
    suffix = Path(path).suffix.lower()
    records = []

    json_like = raw.startswith("{") or (raw.startswith("[") and raw[1:].lstrip().startswith(("{", "]")))
    if suffix in (".json", ".jsonl") or (suffix not in (".txt", ".csv") and json_like):
        items = []
        try:
            parsed = json.loads(raw)
            if isinstance(parsed, dict) and isinstance(parsed.get("requests"), list):
                items = parsed["requests"]
            elif isinstance(parsed, list):
                items = parsed
            elif isinstance(parsed, dict):
                items = [parsed]
        except json.JSONDecodeError:
            for line in raw.splitlines():
                line = line.strip()
                if line:
                    items.append(json.loads(line))
        for item in items:
            if not isinstance(item, dict):
                continue
            target = _extract_host(
                item.get("remoteHost")
                or item.get("host")
                or item.get("hostname")
                or item.get("domain")
                or item.get("URL")
                or item.get("url")
            )
            if not target:
                continue
            proc = _process_name(item.get("processPath") or item.get("process") or item.get("app"))
            rule = str(item.get("rule") or "")
            policy = str(item.get("policyName") or item.get("policy") or "")
            records.append((target, proc, rule, policy))
        return records

    if suffix == ".csv":
        rows = list(csv.DictReader(raw.splitlines()))
        for row in rows:
            lower = {k.strip().lower(): (v or "").strip() for k, v in row.items() if k}
            target = _extract_host(
                lower.get("remotehost")
                or lower.get("host")
                or lower.get("hostname")
                or lower.get("domain")
                or lower.get("url")
            )
            if not target:
                continue
            proc = _process_name(lower.get("processpath") or lower.get("process") or lower.get("app"))
            rule = lower.get("rule", "")
            policy = lower.get("policyname") or lower.get("policy", "")
            records.append((target, proc, rule, policy))
        return records

    recent = re.compile(r"^#\d+\s+\[.*?\]\s+<.*?>\s+\S+\s+(\S+)", re.M)
    if recent.search(raw):
        return [(host,"(unknown)","","") for value in recent.findall(raw)
                if (host := _extract_host(value))]
    aggregate = any(line.endswith(':') and not line[0].isspace() and not line.endswith('::')
                    for line in raw.splitlines() if line)
    for line in raw.splitlines():
        if aggregate and line[:1].isspace():
            continue
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split()
        value = parts[0]
        if value.endswith(":") and not value.endswith("::"):
            value = value[:-1]
        target = _extract_host(value)
        if target:
            proc = _process_name(parts[1]) if len(parts) > 1 else "(unknown)"
            records.append((target, proc, "", ""))
    return records


def load_region_networks(region_root=regions.ROOT):
    nets = {4: [], 6: []}
    if not region_root.exists():
        return nets
    for cc in regions.CODES:
        for version in (4, 6):
            path = region_root / f"{cc}-IPv{version}.list"
            if not path.exists():
                continue
            label = f"Regions/APNIC/{path.name}"
            for line in path.read_text(encoding="ascii").splitlines():
                _, cidr = line.split(",")
                nets[version].append((ip.ip_network(cidr, strict=True), label))
    return nets


def match_target(target, rules, region_nets=None):
    try:
        addr = ip.ip_address(target)
    except ValueError:
        addr = None

    if addr is not None:
        if not addr.is_global:
            return "LAN/LOCAL"
        hits = list(audit.matches_ip(addr, rules))
        if hits:
            return hits[0]
        if region_nets:
            for net, label in region_nets[addr.version]:
                if addr in net:
                    return label
        return None

    hits = list(audit.matches(target, rules))
    return hits[0] if hits else None


def analyze(records, rules, *, include_regions=True, region_root=regions.ROOT):
    region_nets = load_region_networks(region_root) if include_regions else None
    matched = []
    missed = []
    hits_by_file = Counter()
    missed_hosts = Counter()
    app_matched = defaultdict(Counter)
    app_missed = defaultdict(Counter)
    cache = {}

    for target, proc, obs_rule, obs_policy in records:
        if target not in cache:
            cache[target] = match_target(target, rules, region_nets)
        hit = cache[target]
        if hit:
            matched.append((target, proc, hit, obs_rule, obs_policy))
            hits_by_file[hit] += 1
            app_matched[proc][target] += 1
        else:
            missed.append((target, proc, obs_rule, obs_policy))
            missed_hosts[target] += 1
            app_missed[proc][target] += 1

    split_apps = []
    for proc in sorted(set(app_matched) & set(app_missed)):
        if proc == "(unknown)":
            continue
        split_apps.append({
            "process": proc,
            "matched_count": sum(app_matched[proc].values()),
            "missed_count": sum(app_missed[proc].values()),
            "top_missed": app_missed[proc].most_common(10),
        })
    split_apps.sort(key=lambda item: item["missed_count"], reverse=True)

    all_files = sorted({path for _, path in rules.values()})
    unused_files = [path for path in all_files if path not in hits_by_file]

    local = hits_by_file["LAN/LOCAL"]
    regional = sum(n for path, n in hits_by_file.items() if path.startswith("Regions/"))
    return {
        "total": len(records),
        "coverage": {"service": len(matched) - local - regional, "region": regional,
                     "local": local, "missed": len(missed)},
        "matched": matched,
        "missed": missed,
        "hits_by_file": hits_by_file,
        "missed_hosts": missed_hosts,
        "split_apps": split_apps,
        "unused_files": unused_files,
    }


def replay_policies(records, before, after, *, base=None):
    """Use the browser's matcher. No credentials, requests or URLs are sent to a service."""
    import build_pages
    import history
    node = shutil.which("node")
    if not node:
        raise ValueError("策略对比需要 Node.js")
    primary, extra, mirrors = build_pages.build_data()
    for item in primary["regions"]:
        item["fullRules"] = mirrors[item["id"]].decode("ascii").splitlines()
    versions = history.site_history(check.ROOT, mirrors)
    if base and not any(base in (v["version"], v["commit"]) for v in versions):
        try:
            sha, files = history.read_version(check.ROOT, base)
        except subprocess.CalledProcessError as error:
            raise ValueError("本地仓库缺少指定的旧版本") from error
        versions.append(dict(commit=sha,version=base,changes=history.changes(files,mirrors)))
    payload = {
        "commit": primary["summary"]["commit"], "history": versions, "base": base,
        "items": primary["surge"] + primary["bundles"] + primary["regions"] + extra["specific"],
        "log": [[host,policy] for host, _, _, policy in records], "before":before, "after":after,
    }
    proc = subprocess.run([node, str(check.ROOT / "tools/replay.cjs")], text=True,
                          input=json.dumps(payload), capture_output=True, timeout=120)
    if proc.returncode:
        raise ValueError("策略回放失败，请检查规则格式和本地版本")
    return json.loads(proc.stdout)


def main():
    parser = argparse.ArgumentParser(description="Replay local Surge request logs against FlowAtlas rules.")
    parser.add_argument("log", type=Path, help="Exported Surge log file (JSON / JSONL / CSV / TXT)")
    parser.add_argument("--folder", default="Surge", choices=("Surge", "Specific"),
                        help="Rule view to evaluate (default: Surge)")
    parser.add_argument("--no-regions", action="store_true", help="Do not match IP literals against Regions/APNIC")
    parser.add_argument("--top", type=int, default=30, help="Number of top missed hosts / hit files to display")
    parser.add_argument("--unused", action="store_true", help="Print rule files with zero hits in this trace")
    parser.add_argument("--csv", type=Path, help="Export missed hosts summary to CSV")
    parser.add_argument("--before", type=Path, help="旧 [Rule]，省略时比较日志中的 policy 字段")
    parser.add_argument("--after", type=Path, help="新 [Rule] 或生成器片段，启用本地策略回放")
    parser.add_argument("--base", help="旧版本 Git 引用，对 --before 生效")
    parser.add_argument("--report", type=Path, help="写入本地对比明细 JSON，包含主机和策略名")
    args = parser.parse_args()
    if args.after:
        if args.base and not args.before:
            parser.error("--base 需要 --before")
        try:
            report = replay_policies(load_trace(args.log),
                args.before.read_text(encoding="utf-8-sig") if args.before else None,
                args.after.read_text(encoding="utf-8-sig"), base=args.base)
        except (ValueError, subprocess.TimeoutExpired) as error:
            parser.error(str(error))
        print(f"请求 {report['total']}，不同目标 {report['distinct']}，无法读取 {report['unreadable']}")
        print(json.dumps(report["counts"], ensure_ascii=False))
        print("未模拟的规则行数", {k:len(v) for k,v in report["unmodeled"].items()})
        if args.report:
            with args.report.open("x", encoding="utf-8") as f:
                json.dump(report, f, ensure_ascii=False, indent=2)
        return
    if args.base or args.before or args.report:
        parser.error("策略对比参数需要 --after")

    rules = check.load_rules(args.folder)
    records = load_trace(args.log)
    report = analyze(records, rules, include_regions=not args.no_regions)

    total = report["total"]
    counts = report["coverage"]
    m_cnt = counts["service"]
    u_cnt = len(report["missed"])
    rate = (m_cnt * 100.0 / total) if total else 0.0
    print(f"回放视图: {args.folder} | 总请求: {total} | 服务命中: {m_cnt} ({rate:.1f}%)"
          f" | 地区命中: {counts['region']} | 局域网或特殊地址: {counts['local']} | 未命中: {u_cnt}")

    if report["split_apps"]:
        print(f"\n[同应用分裂告警] {len(report['split_apps'])} 个进程存在部分命中、部分漏网：")
        for item in report["split_apps"][:args.top]:
            sample = ", ".join(f"{h}({c})" for h, c in item["top_missed"][:5])
            print(f"  {item['process']}: 命中 {item['matched_count']} / 未命中 {item['missed_count']} -> {sample}")

    if report["missed_hosts"]:
        print(f"\n[未命中高频目标 Top {args.top}]（共 {len(report['missed_hosts'])} 个唯一目标）")
        for host, count in report["missed_hosts"].most_common(args.top):
            print(f"  {count:5d}  {host}")

    if report["hits_by_file"]:
        print(f"\n[命中规则文件 Top {args.top}]（共命中 {len(report['hits_by_file'])} 份文件）")
        for path, count in report["hits_by_file"].most_common(args.top):
            print(f"  {count:5d}  {path}")

    if args.unused:
        print(f"\n[零命中规则文件] 共 {len(report['unused_files'])} 份")
        for path in report["unused_files"]:
            print(f"  {path}")

    if args.csv:
        with args.csv.open("w", encoding="utf-8-sig", newline="") as stream:
            writer = csv.writer(stream)
            writer.writerow(["目标", "未命中次数"])
            writer.writerows(report["missed_hosts"].most_common())


if __name__ == "__main__":
    main()
