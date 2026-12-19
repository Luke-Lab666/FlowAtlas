"""Build Surge IP rules from the unmodified APNIC delegated statistics file."""
import argparse
import hashlib
import ipaddress as ip
import json
import urllib.request
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "Regions" / "APNIC"
URL = "https://ftp.apnic.net/stats/apnic/delegated-apnic-"
CODES = ("CN", "HK", "MO", "TW", "JP", "KR", "SG", "AU")
TYPES = {4: "IP-CIDR", 6: "IP-CIDR6"}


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


def parse(raw):
    lines = (line.split("|") for line in raw.decode("ascii").splitlines()
             if line and not line.startswith("#"))
    version, registry, serial, total, _, _, _ = next(lines)
    if (version, registry) != ("2", "apnic"):
        raise ValueError("数据格式或注册机构不符")
    datetime.strptime(serial, "%Y%m%d")
    expected, seen, groups = {}, Counter(), defaultdict(list)
    for fields in lines:
        if fields[0] != "apnic":
            raise ValueError("含其他注册机构的记录")
        if len(fields) == 6 and fields[-1] == "summary":
            expected[fields[2]] = int(fields[4])
            continue
        _, cc, family, start, value, _, status = fields
        seen[family] += 1
        if cc not in CODES or family == "asn" or status not in ("allocated", "assigned"):
            continue
        for net in ranges(family, start, value):
            groups[cc, net.version].append(net)
    if dict(seen) != expected or sum(seen.values()) != int(total):
        raise ValueError("APNIC 汇总与明细不符")
    check_networks((net, cc) for (cc, _), nets in groups.items() for net in nets)
    return serial, groups


def generate(raw):
    serial, groups = parse(raw)
    files = {}
    meta = {"serial": serial, "source": URL + serial,
            "source_sha256": hashlib.sha256(raw).hexdigest(), "files": {}}
    for cc in CODES:
        for version, kind in TYPES.items():
            source = groups[cc, version]
            nets = list(ip.collapse_addresses(source))
            if not nets or sum(n.num_addresses for n in source) != sum(n.num_addresses for n in nets):
                raise ValueError(f"{cc} IPv{version} 地址数量异常")
            name = f"{cc}-IPv{version}.list"
            payload = "".join(f"{kind},{net}\n" for net in nets).encode("ascii")
            files[name] = payload
            meta["files"][name] = {"prefixes": len(nets), "sha256": hashlib.sha256(payload).hexdigest()}
    files["manifest.json"] = (json.dumps(meta, indent=2) + "\n").encode()
    return files


def check(root=ROOT):
    meta = json.loads((root / "manifest.json").read_text())
    names = {f"{cc}-IPv{v}.list" for cc in CODES for v in TYPES}
    if names != set(meta["files"]) or names != {p.name for p in root.glob("*.list")}:
        raise ValueError("地区文件集合不符")
    entries = []
    for name, info in meta["files"].items():
        data = (root / name).read_bytes()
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
    check_networks(entries)
    print("APNIC", meta["serial"], dict(Counter(net.version for net, _ in entries)))
    return meta


def main():
    parser = argparse.ArgumentParser()
    origin = parser.add_mutually_exclusive_group()
    origin.add_argument("--source", type=Path)
    origin.add_argument("--latest", action="store_true")
    parser.add_argument("--write", action="store_true", help="Write validated candidate files")
    args = parser.parse_args()
    if args.source:
        raw = args.source.read_bytes()
    elif args.latest:
        with urllib.request.urlopen(URL + "latest", timeout=60) as response:
            raw = response.read()
    else:
        if args.write:
            parser.error("--write requires --source or --latest")
        check()
        return
    files = generate(raw)
    if args.write:
        ROOT.mkdir(parents=True, exist_ok=True)
        for name, content in files.items():
            (ROOT / name).write_bytes(content)
        check()
    else:
        check()
        changes = [name for name, content in files.items()
                   if name.endswith(".list") and (ROOT / name).read_bytes() != content]
        print("候选快照", json.loads(files["manifest.json"])["serial"], "有变化的文件", changes)


if __name__ == "__main__":
    main()
