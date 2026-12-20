"""Build Surge IP rules from unmodified RIR delegated statistics files."""
import argparse
import hashlib
import ipaddress as ip
import json
import re
import time
import urllib.request
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "Regions" / "APNIC"
URL = "https://ftp.apnic.net/stats/apnic/delegated-apnic-"
REGISTRIES = {
    "apnic": ("apnic", URL),
    "arin": ("arin", "https://ftp.arin.net/pub/stats/arin/delegated-arin-extended-"),
    "ripe": ("ripencc", "https://ftp.ripe.net/ripe/stats/delegated-ripencc-"),
}
CODES = ("CN", "HK", "MO", "TW", "JP", "KR", "SG", "AU")
TYPES = {4: "IP-CIDR", 6: "IP-CIDR6"}
USER_AGENT = "FlowAtlas/1.1 (+https://github.com/Luke-Lab666/FlowAtlas)"


def ranges(family, start, value):
    if family == "ipv4":
        first = ip.IPv4Address(start)
        last = first + (int(value) - 1)
        return list(ip.summarize_address_range(first, last))
    if family == "ipv6":
        return [ip.IPv6Network(f"{start}/{int(value)}")]
    raise ValueError(family)


def check_networks(entries):
    last = {}
    for net, code in sorted(entries, key=lambda e: (e[0].version, e[0])):
        if not net.is_global or net.is_multicast or net.prefixlen == 0:
            raise ValueError(f"非全球单播地址 {net}")
        prev = last.get(net.version)
        if prev and prev[0].overlaps(net):
            raise ValueError(f"网段重叠 {prev} / {net} {code}")
        last[net.version] = net, code


def _parse(raw, *, registry="apnic", codes=None):
    expected_reg = REGISTRIES[registry][0] if registry in REGISTRIES else registry
    target_codes = tuple(codes) if codes is not None else CODES
    lines = (line.split("|") for line in raw.decode("ascii").splitlines()
             if line and not line.startswith("#"))
    header = next(lines, [])
    if len(header) != 7:
        raise ValueError("注册机构报告表头缺失或不完整")
    version, reg, serial, total = header[0], header[1], header[2], header[3]
    if version not in ("2", "2.3") or reg != expected_reg:
        raise ValueError("数据格式或注册机构不符")
    if not re.fullmatch(r"[0-9]+", serial):
        raise ValueError("注册机构序列号无效")
    if registry == "apnic":
        datetime.strptime(serial, "%Y%m%d")
    # RIR serials can be opaque timestamps. The sixth field is the report end date.
    datetime.strptime(header[5], "%Y%m%d")
    expected, seen, groups = {}, Counter(), defaultdict(list)
    for fields in lines:
        if fields[0] != expected_reg:
            raise ValueError("含其他注册机构的记录")
        if len(fields) == 6 and fields[-1] == "summary":
            expected[fields[2]] = int(fields[4])
            continue
        _, cc, family, start, value, _, status = fields[:7]
        seen[family] += 1
        if cc not in target_codes or family == "asn" or status not in ("allocated", "assigned"):
            continue
        for net in ranges(family, start, value):
            groups[cc, net.version].append(net)
    if dict(seen) != expected or sum(seen.values()) != int(total):
        raise ValueError(f"{expected_reg.upper()} 汇总与明细不符")
    check_networks((net, cc) for (cc, _), nets in groups.items() for net in nets)
    return serial, groups, header[5]


def parse(raw, *, registry="apnic", codes=None):
    serial, groups, _ = _parse(raw, registry=registry, codes=codes)
    return serial, groups


def generate(raw, *, registry="apnic", codes=None):
    target_codes = tuple(codes) if codes is not None else CODES
    base_url = REGISTRIES[registry][1] if registry in REGISTRIES else URL
    serial, groups, report_end = _parse(raw, registry=registry, codes=target_codes)
    files = {}
    meta = {"serial": serial, "source": base_url + serial,
            "source_sha256": hashlib.sha256(raw).hexdigest(), "files": {}}
    if registry != "apnic":
        meta["registry"] = registry
        meta["report_end"] = report_end
        meta["source"] = base_url + "latest"
    for cc in target_codes:
        parts = []
        total_prefixes = 0
        for version, kind in TYPES.items():
            source = groups[cc, version]
            nets = list(ip.collapse_addresses(source))
            if not nets or sum(n.num_addresses for n in source) != sum(n.num_addresses for n in nets):
                raise ValueError(f"{cc} IPv{version} 地址数量异常")
            name = f"{cc}-IPv{version}.list"
            payload = "".join(f"{kind},{net}\n" for net in nets).encode("ascii")
            files[name] = payload
            meta["files"][name] = {"prefixes": len(nets), "sha256": hashlib.sha256(payload).hexdigest()}
            parts.append(payload)
            total_prefixes += len(nets)
        combined_name = f"{cc}.list"
        combined = b"".join(parts)
        files[combined_name] = combined
        meta["files"][combined_name] = {
            "prefixes": total_prefixes,
            "sha256": hashlib.sha256(combined).hexdigest(),
        }
    files["manifest.json"] = (json.dumps(meta, indent=2) + "\n").encode()
    return files


def check(root=ROOT, *, codes=None):
    target_codes = tuple(codes) if codes is not None else CODES
    meta = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
    split_names = {f"{cc}-IPv{v}.list" for cc in target_codes for v in TYPES}
    combined_names = {f"{cc}.list" for cc in target_codes}
    names = split_names | combined_names
    if names != set(meta["files"]) or names != {p.name for p in root.glob("*.list")}:
        raise ValueError("地区文件集合不符")
    entries = []
    cached = {}
    for name in sorted(split_names):
        info = meta["files"][name]
        data = (root / name).read_bytes()
        cached[name] = data
        version = int(name.split(".")[0][-1])
        lines = data.decode("ascii").splitlines()
        if not lines or info["prefixes"] != len(lines) or info["sha256"] != hashlib.sha256(data).hexdigest():
            raise ValueError(f"清单与文件不符 {name}")
        for line in lines:
            kind, cidr = line.split(",")
            net = ip.ip_network(cidr)
            if net.version != version or kind != TYPES[version] or str(net) != cidr:
                raise ValueError(f"格式错误 {name} {line}")
            entries.append((net, name))
    for cc in target_codes:
        name = f"{cc}.list"
        info = meta["files"][name]
        data = (root / name).read_bytes()
        expected_data = cached[f"{cc}-IPv4.list"] + cached[f"{cc}-IPv6.list"]
        expected_count = meta["files"][f"{cc}-IPv4.list"]["prefixes"] + meta["files"][f"{cc}-IPv6.list"]["prefixes"]
        if data != expected_data or info["prefixes"] != expected_count or info["sha256"] != hashlib.sha256(data).hexdigest():
            raise ValueError(f"合并地区文件与分协议文件不符 {name}")
    check_networks(entries)
    print(meta.get("registry", "apnic").upper(), meta["serial"], dict(Counter(net.version for net, _ in entries)))
    return meta


def fetch_latest(url):
    last_error = None
    for delay in (0, 2, 5):
        if delay:
            time.sleep(delay)
        req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
        try:
            with urllib.request.urlopen(req, timeout=60) as response:
                return response.read()
        except OSError as exc:
            last_error = exc
    raise last_error


def main():
    parser = argparse.ArgumentParser()
    origin = parser.add_mutually_exclusive_group()
    origin.add_argument("--source", type=Path)
    origin.add_argument("--latest", action="store_true")
    parser.add_argument("--registry", choices=sorted(REGISTRIES), default="apnic")
    parser.add_argument("--codes", help="Comma-separated country codes (default: APNIC 8 regions)")
    parser.add_argument("--output", type=Path, default=ROOT, help="Target region directory")
    parser.add_argument("--write", action="store_true", help="Write validated candidate files")
    args = parser.parse_args()
    codes = tuple(c.strip().upper() for c in args.codes.split(",") if c.strip()) if args.codes else CODES
    if not codes or len(set(codes)) != len(codes) or any(not re.fullmatch("[A-Z]{2}", c) for c in codes):
        parser.error("地区代码应为不重复的两位字母")
    if args.write and (args.registry != "apnic" or set(codes) != set(CODES)):
        dest = args.output.resolve()
        if dest == ROOT or ROOT in dest.parents or dest in ROOT.parents:
            parser.error("其他注册机构或自定义地区集合须使用独立的 --output 目录")
    if args.source:
        raw = args.source.read_bytes()
    elif args.latest:
        raw = fetch_latest(REGISTRIES[args.registry][1] + "latest")
    else:
        if args.write:
            parser.error("--write requires --source or --latest")
        check(args.output, codes=codes)
        return
    files = generate(raw, registry=args.registry, codes=codes)
    if args.write:
        old = {p.name for p in args.output.glob("*.list")}
        if old - files.keys():
            parser.error("输出目录含其他地区文件，请使用独立的 --output 目录")
        args.output.mkdir(parents=True, exist_ok=True)
        for name, content in files.items():
            (args.output / name).write_bytes(content)
        check(args.output, codes=codes)
    else:
        if (args.output / "manifest.json").exists():
            check(args.output, codes=codes)
        changes = [name for name, content in files.items()
                   if name.endswith(".list")
                   and (not (args.output / name).exists() or (args.output / name).read_bytes() != content)]
        print("候选快照", json.loads(files["manifest.json"])["serial"], "有变化的文件", changes)


if __name__ == "__main__":
    main()
