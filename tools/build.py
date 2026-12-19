"""Refresh the README or check a snapshot and export standalone rule archives."""
import argparse
import hashlib
import re
from collections import defaultdict
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from check import ROOT, load_rules, check_sources, check_pending
import regions


def refresh(text, rules, documented, meta):
    categories = defaultdict(set)
    counts = defaultdict(int)
    for _, name in rules.values():
        category = name.split("/")[1]
        categories[category].add(name)
        counts[category] += 1
    total = sum(map(len, categories.values()))
    text = re.sub(r"\*\*\d+ 份文件 · \d+ 条规则\*\*", f"**{total} 份文件 · {len(rules)} 条规则**", text)
    text = re.sub(r"当前 \d+ 条规则有", f"当前 {len(documented)} 条规则有", text)
    text = re.sub(r"另有 \[\d+ 条待补证规则", f"另有 [{len(rules)-len(documented)} 条待补证规则", text)
    rows = re.findall(r"\(Surge/(\w+)\) \| \d+ \| \d+ \|", text)
    if sorted(rows) != sorted(categories):
        raise ValueError("README 分类目录与规则文件不一致")
    for key in rows:
        text = re.sub(rf"\(Surge/{key}\) \| \d+ \| \d+ \|",
                      f"(Surge/{key}) | {len(categories[key])} | {counts[key]} |", text)

    table = [f'数据来自 [APNIC 分配报告 {meta["serial"]}]({meta["source"]})。'
             '代码表示登记分配地区，不能据此确定服务器位置。仅统计 APNIC 这份报告所列地址。', '',
             '| 地区代码 | IPv4 网段 | IPv6 网段 |', '| --- | ---: | ---: |']
    totals = [0, 0]
    for cc in regions.CODES:
        cells = []
        for i, v in enumerate((4, 6)):
            name = f"{cc}-IPv{v}.list"
            count = meta["files"][name]["prefixes"]
            totals[i] += count
            cells.append(f"[{count:,}](Regions/APNIC/{name})")
        table.append(f"| {cc} | {cells[0]} | {cells[1]} |")
    table.append(f"| 合计 | {totals[0]:,} | {totals[1]:,} |")
    start, end = "<!-- regions -->", "<!-- /regions -->"
    left, tail = text.split(start)
    _, right = tail.split(end)
    return left + start + "\n" + "\n".join(table) + "\n" + end + right


def archive(output, files):
    with ZipFile(output, "w") as stream:
        for name, data in sorted(files.items()):
            entry = ZipInfo(name)
            entry.external_attr = 0o100644 << 16
            stream.writestr(entry, data, compress_type=ZIP_DEFLATED)
    with ZipFile(output) as stream:
        if set(stream.namelist()) != files.keys() or any(stream.read(k) != v for k, v in files.items()):
            raise ValueError(f"压缩包回读失败 {output}")
    return hashlib.sha256(output.read_bytes()).hexdigest()


def export(folder, rules, documented):
    folder.mkdir(exist_ok=True, parents=True)
    names = {name for _, name in rules.values()}
    full = {n: (ROOT / n).read_bytes() for n in names}
    sourced = defaultdict(list)
    for host, (kind, name) in rules.items():
        if host in documented:
            sourced[name].append(f"{kind},{host}\n")
    ip_files = {p.relative_to(ROOT).as_posix(): p.read_bytes() for p in regions.ROOT.glob("*.list")}
    bundles = {"Surge-Rules.zip": full,
               "Surge-Sourced.zip": {n: "".join(v).encode() for n, v in sourced.items()},
               "Surge-APNIC.zip": ip_files}
    sums = [f"{archive(folder / file, contents)}  {file}\n" for file, contents in bundles.items()]
    (folder / "SHA256SUMS").write_text("".join(sums), encoding="ascii")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--refresh", action="store_true", help="Update README counts and region table")
    parser.add_argument("--output", type=Path, help="Directory for ZIPs and SHA256SUMS")
    args = parser.parse_args()
    rules = load_rules()
    docs = check_sources(rules)
    pending = check_pending(rules, docs)
    print(f"{len(rules)} 条域名规则，{len(docs)} 条有出处，{len(pending)} 条待补证")
    meta = regions.check()
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    updated = refresh(text, rules, docs, meta)
    if updated != text:
        if not args.refresh:
            raise ValueError("统计已变化，请执行 python3 tools/build.py --refresh")
        readme.write_text(updated, encoding="utf-8")
    if args.output:
        export(args.output, rules, docs)


if __name__ == "__main__":
    main()
