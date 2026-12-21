"""Watch official first-party upstream docs/APIs for rule drift without blindly mutating domains.

Only stdlib (Python 3.9+). Intended for scheduled CI monitoring to open/update a tracking Issue
whenever an official vendor source adds or removes documented endpoints or IP blocks.
"""
import argparse
import ipaddress as ip
import json
import os
import re
import time
import urllib.request
from pathlib import Path

import atlas
import boundaries
import check
import dns_report

USER_AGENT = "FlowAtlas/4.0 (+https://github.com/Luke-Lab666/FlowAtlas)"
APPLE_APNS_URL = "https://support.apple.com/en-us/102266"
GITHUB_META_URL = "https://api.github.com/meta"
ANTIGRAVITY_NET_URL = "https://antigravity.google/docs/business/networking/"

CIDR_RE = re.compile(r"\b(?:\d{1,3}(?:\.\d{1,3}){3}/\d{1,2}|[0-9a-fA-F:]*:[0-9a-fA-F:]+/\d{1,3})\b")
GH_STORAGE_RE = re.compile(r"^productionresultssa\d+\.blob\.core\.windows\.net$")
GH_COMPUTE_RE = re.compile(r"^hosted-compute-request-orchestrator-[a-z0-9-]+\.githubapp\.com$")
ANTIGRAVITY_HOST_RE = re.compile(
    r"\b(?:"
    r"antigravity\.google(?:\.com)?"
    r"|antigravity-[a-z0-9-]+\.[a-z0-9-]+\.run\.app"
    r"|[a-z0-9-]*aicode(?:\.[a-z0-9-]+)*\.googleapis\.com"
    r"|[a-z0-9-]*cloudcode-pa\.googleapis\.com"
    r")\b",
    re.I,
)



def load_stale_dns_hosts(root):
    """Parse DNS-unresolvable official hosts directly from docs/audits/AUDIT-11.md."""
    audit_path = root / "docs/audits/AUDIT-11.md"
    if not audit_path.exists():
        raise ValueError(f"缺少未解析主机审计文件 {audit_path}")
    in_section = False
    found_section = False
    stale = {}
    for line in audit_path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            in_section = "未解析主机" in line
            if in_section:
                found_section = True
            continue
        if not in_section or not line.startswith("| "):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) != 3 or cells[0] in ("主机", "---") or set(cells[0]) <= {"-", " "}:
            continue
        note = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", cells[2]).strip()
        if not note:
            raise ValueError(f"AUDIT-11 未解析主机缺少依据说明: {line}")
        for host in re.split(r"[、,\s]+", cells[0]):
            host = host.strip("` ")
            if host:
                stale[host] = f"{note}（复核时 DNS 暂未返回地址，按官方资料保留。）"
    if not found_section or not stale:
        raise ValueError("未能从 docs/audits/AUDIT-11.md 解析出未解析主机记录")
    # The historical audit remains immutable. New observations stay separate.
    recent = root / "tools" / "dns_review.json"
    if recent.exists():
        for host, note in json.loads(recent.read_text(encoding="utf-8")).items():
            if not check.RULE.fullmatch("DOMAIN," + host) or not isinstance(note, str) or not note.strip():
                raise ValueError(f"DNS 复查标记无效 {host}")
            stale[host] = note
    return stale




def service_lines(base, sid):
    """监测对象从 sources/ 读取：迁移后 APNs 网段在 Apple 系统服务，Actions 主机在 GitHub。"""
    path = base / atlas.SOURCES / "services" / f"{sid}.json"
    return [r["rule"] for r in json.loads(path.read_text(encoding="utf-8"))["rules"]]


def atlas_rules(base):
    """全部主库与共享源规则，形如 check.load_rules 的 {值: (类型, 来源文件)}。"""
    a = atlas.Atlas(base)
    return {v: (k, f"sources/{'shared/' + s[1:] if s.startswith('@') else 'services/' + s}.json")
            for v, (k, s) in a.owner.items()}

def fetch_text(url, *, headers=None, timeout=20):
    req_headers = {"User-Agent": USER_AGENT}
    if headers:
        req_headers.update(headers)
    last_error = None
    for delay in (0, 2, 5):
        if delay:
            time.sleep(delay)
        req = urllib.request.Request(url, headers=req_headers)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as response:
                if response.status != 200:
                    raise OSError(f"HTTP {response.status}")
                return response.read().decode("utf-8", errors="replace")
        except OSError as exc:
            last_error = exc
    raise last_error


def parse_apple_apns_cidrs(html):
    """Extract dedicated APNs IPv4/IPv6 CIDRs from Apple's official APNs support page."""
    found = set()
    for token in CIDR_RE.findall(html):
        try:
            net = ip.ip_network(token, strict=True)
        except ValueError:
            continue
        if not net.is_global or net.is_multicast or net.prefixlen == 0:
            continue
        # Exclude the Apple-wide 17.0.0.0/8 block; only track dedicated APNs ranges.
        if str(net) == "17.0.0.0/8":
            continue
        if (net.version == 4 and net.subnet_of(ip.IPv4Network("17.0.0.0/8"))) or net.version == 6:
            found.add(str(net))
    if len(found) < 3:
        raise ValueError(f"Apple APNs 页面仅提取到 {len(found)} 条网段，可能页面改版或抓取受限")
    return sorted(found)


def check_apple_apns(html, *, root=None):
    base = check.ROOT if root is None else root
    upstream = set(parse_apple_apns_cidrs(html))
    local_lines = service_lines(base, "Apple/Apple-System")
    local = {l.split(",")[1] for l in local_lines if l.startswith("IP-CIDR")}
    return sorted(upstream - local), sorted(local - upstream)


def parse_github_actions_hosts(meta_json):
    data = json.loads(meta_json) if isinstance(meta_json, str) else meta_json
    domains = data.get("domains") or {}
    pool = set()
    for key in ("actions",):
        vals = domains.get(key) or []
        if isinstance(vals, list):
            pool.update(str(v).lower() for v in vals)
    inbound = domains.get("actions_inbound") or {}
    for key in ("full_domains",):
        vals = inbound.get(key) or []
        if isinstance(vals, list):
            pool.update(str(v).lower() for v in vals)
    storage = sorted(h for h in pool if GH_STORAGE_RE.fullmatch(h))
    compute = sorted(h for h in pool if GH_COMPUTE_RE.fullmatch(h))
    if not storage:
        raise ValueError("GitHub /meta 未返回预期的 Actions 存储主机，跳过比对")
    return storage, compute


def check_github_meta(meta_json, *, root=None):
    base = check.ROOT if root is None else root
    up_storage, up_compute = parse_github_actions_hosts(meta_json)
    hosts = {l.split(",")[1] for l in service_lines(base, "Developer/GitHub") if l.startswith("DOMAIN,")}
    loc_storage = {h for h in hosts if GH_STORAGE_RE.fullmatch(h)}
    loc_compute = {h for h in hosts if GH_COMPUTE_RE.fullmatch(h)}
    added = sorted((set(up_storage) - loc_storage) | (set(up_compute) - loc_compute))
    removed = sorted((loc_storage - set(up_storage)) | (loc_compute - set(up_compute)))
    return added, removed


def parse_antigravity_hosts(html):
    found = {m.group(0).lower() for m in ANTIGRAVITY_HOST_RE.finditer(html)}
    if "antigravity.google" not in found:
        raise ValueError("Antigravity 官方网络文档未能解析出核心域名，跳过比对")
    return sorted(found)


def check_antigravity(html, *, root=None):
    base = check.ROOT if root is None else root
    upstream = set(parse_antigravity_hosts(html))
    local_lines = service_lines(base, "AI/Antigravity")
    local_exact = {l.split(",")[1] for l in local_lines if l.startswith("DOMAIN,")}
    local_suffixes = {l.split(",")[1] for l in local_lines if l.startswith("DOMAIN-SUFFIX,")}

    def covered(host):
        if host in local_exact or host in local_suffixes:
            return True
        return any(host.endswith("." + s) for s in local_suffixes)

    added = sorted(h for h in upstream if not covered(h))
    removed = sorted(h for h in local_exact if h not in upstream)
    return added, removed


def check_dns_anomalies(*, root=None, provider="google"):
    base = check.ROOT if root is None else root
    legacy = check.load_rules(root=base)
    rules = atlas_rules(base)
    samples = check.load_samples(legacy, root=base)
    stale = set(load_stale_dns_hosts(base))
    targets = dns_report.query_rules(legacy, promoted=True)
    targets.update(rules)  # 新结构全部规则（含覆盖补缺），旧细分与根后缀保留
    rows, probes = dns_report.observe(targets, samples, doh=provider)
    if not any(row[-1] == "已解析" for row in rows):
        raise ValueError("未取得有效的 DNS 响应")
    rows, probes, _ = dns_report.confirm(rows, probes, provider)
    # A partial observation cannot prove that existing alerts have cleared.
    unknown = sum(row[-1] == "解析异常" for row in rows + probes)
    if not rows or unknown or not any(row[-1] == "已解析" for row in rows):
        raise ValueError(f"DNS 观测不完整，解析异常 {unknown} 项，保留现有提醒")
    new_nx = sorted(
        f"`{host}`（{path} · {status}）"
        for path, _, host, status in rows
        if status in ("主机NXDOMAIN", "后缀NXDOMAIN", "主机无记录", "解析器结果不一致") and host not in stale
    )
    bad_samples = sorted(
        f"`{host}`（后缀 `{suffix}` · {result}）"
        for suffix, _, host, result in probes
        if result != "已解析"
    )
    return new_nx, bad_samples


def format_diff_section(title, source_url, added, removed):
    if not added and not removed:
        return None
    lines = [f"### {title}", f"官方来源：{source_url}", ""]
    if added:
        lines.append(f"- **上游新增（{len(added)}）**：" + "、".join(f"`{x}`" for x in added[:30]) + (" 等" if len(added) > 30 else ""))
    if removed:
        lines.append(f"- **上游移除（{len(removed)}）**：" + "、".join(f"`{x}`" for x in removed[:30]) + (" 等" if len(removed) > 30 else ""))
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Watch official first-party upstream sources for FlowAtlas rule drift.")
    parser.add_argument("--report", type=Path, help="Write Markdown drift report here only if drift is detected")
    parser.add_argument("--dns", action="store_true", help="Also run full DoH NXDOMAIN & sample check")
    args = parser.parse_args()

    sections = []
    warnings = []

    gh_headers = {"Accept": "application/vnd.github+json"}
    gh_token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if gh_token:
        gh_headers["Authorization"] = f"Bearer {gh_token}"

    checks = (
        ("Apple APNs 官方 IP 网段（sources/services/Apple/Apple-System.json）", APPLE_APNS_URL, {}, check_apple_apns),
        ("GitHub Actions 官方主机清单（sources/services/Developer/GitHub.json）", GITHUB_META_URL, gh_headers, check_github_meta),
        ("Google Antigravity 官方网络清单（sources/services/AI/Antigravity.json）", ANTIGRAVITY_NET_URL, {}, check_antigravity),
    )
    for title, url, headers, checker in checks:
        try:
            body = fetch_text(url, headers=headers)
            added, removed = checker(body)
            sec = format_diff_section(title, url, added, removed)
            if sec:
                sections.append(sec)
                print(f"[DRIFT] {title}: +{len(added)} / -{len(removed)}")
            else:
                print(f"[OK] {title}: 无变化")
        except (OSError, ValueError) as exc:
            warnings.append(f"- {title}：{exc}")
            print(f"[WARN] {title}: {exc}")

    if args.dns:
        try:
            boundaries.check_scope(suffix_text=boundaries.fetch(boundaries.PSL))
            new_search = boundaries.supported(boundaries.fetch(boundaries.GOOGLE))
            if new_search:
                sections.append("### Google 官方搜索后缀待核验\n" + "、".join(new_search))
            new_nx, bad_samples = check_dns_anomalies()
            if new_nx or bad_samples:
                lines = ["### 全库 DoH 解析异常（排除已知未解析主机）", ""]
                if new_nx:
                    lines.append(f"- **新增待核验目标（{len(new_nx)}）**：" + "、".join(new_nx[:30]) + (" 等" if len(new_nx) > 30 else ""))
                if bad_samples:
                    lines.append(f"- **子域样本异常（{len(bad_samples)}）**：" + "、".join(bad_samples[:30]) + (" 等" if len(bad_samples) > 30 else ""))
                sections.append("\n".join(lines))
                print(f"[DRIFT] DoH: review={len(new_nx)}, bad_samples={len(bad_samples)}")
            else:
                print("[OK] 两家 DoH 复查无新增待核验目标")
        except (OSError, ValueError) as exc:
            warnings.append(f"- DoH 观测：{exc}")
            print(f"[WARN] DoH 观测: {exc}")

    if args.report:
        # Stop before the workflow edits or closes an existing issue.
        if warnings:
            raise SystemExit("上游巡检不完整，本次不更新跟踪提醒。请检查日志并重试。")
        if sections:
            body = [
                "自动巡检检测到第一方官方上游存在以下变动，请人工核对后按需更新主库并执行 `python3 tools/build.py --refresh`：",
                "",
                "\n\n".join(sections),
            ]
            args.report.write_text("\n".join(body) + "\n", encoding="utf-8")
        elif args.report.exists():
            args.report.unlink()


if __name__ == "__main__":
    main()
