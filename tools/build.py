"""Refresh the README or check a snapshot and export standalone rule archives."""
import argparse
import hashlib
import re
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import quote
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from check import RAW, ROOT, load_rules, load_samples, check_sources, check_pending, check_specific
import exact
import regions
import verify_links


def refresh(text, rules, documented, meta, details):
    categories = defaultdict(set)
    counts = defaultdict(int)
    for _, name in rules.values():
        category = name.split("/")[1]
        categories[category].add(name)
        counts[category] += 1
    total = sum(map(len, categories.values()))
    detail_files = len({name for _, name in details.values()})
    text = re.sub(r"细分目录共 \d+ 份文件、\d+ 条精确规则",
                  f"细分目录共 {detail_files} 份文件、{len(details)} 条精确规则", text)
    # Keep the original Chinese section links in SPECIFIC.md.
    aliases = {"游戏": "game", "流媒体": "media", "音乐与音频": "music"}
    groups = defaultdict(list)
    for _, name in details.values():
        groups[name.split("/")[1].lower()].append(name)
    anchors = re.findall(r"\(SPECIFIC.md#(\w+)\) \| \d+ \| \d+ \|", text)
    if sorted(aliases.get(key, key) for key in anchors) != sorted(groups):
        raise ValueError("README 细分目录与规则文件不一致")
    for key in anchors:
        files = groups[aliases.get(key, key)]
        text = re.sub(rf"\(SPECIFIC.md#{key}\) \| \d+ \| \d+ \|",
                      f"(SPECIFIC.md#{key}) | {len(set(files))} | {len(files)} |", text)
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


def catalog(readme, rules, documented, meta, *, exact_files=None):
    """List every rule file once, including the number of outstanding reviews."""
    raw = RAW
    counts = Counter(name for _, name in rules.values())
    pending = Counter(name for host, (_, name) in rules.items() if host not in documented)
    categories = re.findall(r"\[([^\]]+)\]\(Surge/(\w+)\) \|", readme)
    if {key for _, key in categories} != {name.split("/")[1] for name in counts}:
        raise ValueError("目录缺少分类")
    labels = {}
    sources = (ROOT / "SOURCES.md").read_text(encoding="utf-8")
    for label, path in re.findall(r"^\| \[([^\]]+ · [^\]]+)\]\((Surge/[^)]+\.list)\)", sources, re.M):
        if not label.endswith(" · " + Path(path).stem) or labels.get(path, label) != label:
            raise ValueError(f"来源索引的服务名与文件不一致 {path}")
        labels[path] = label
    if exact_files is not None:
        return exact_catalog(categories, labels, counts, exact_files)
    lines = ["# 规则文件目录", "",
             "文件名链接到仓库内的内容，原文链接指向 main 分支的纯文本文件。"
             "待补证数量来自[复核清单](REVIEW.md#待补证)。", "",
             " · ".join([f"[{title}](#{key.lower()})" for title, key in categories]
                        + ["[地区 IP](#apnic)", "[可选细分规则](SPECIFIC.md)"])]
    for title, key in categories:
        lines += ["", f"## {key}", "", f"| {title} | 规则 | 待补证 | 文件 |",
                  "| --- | ---: | ---: | --- |"]
        for name in sorted(counts, key=str.casefold):
            if name.split("/")[1] == key:
                label = labels.get(name, Path(name).stem)
                lines.append(f"| [{label}]({quote(name)}) | {counts[name]} | "
                             f"{pending[name]} | [原文]({raw}{quote(name)}) |")
    lines += ["", "## APNIC", "", "按登记分配地区划分，详见[生成说明](Regions/README.md)。", "",
              "| 文件 | 网段 | 纯文本 |", "| --- | ---: | --- |"]
    for name, data in meta["files"].items():
        path = "Regions/APNIC/" + quote(name)
        lines.append(f"| [{name}]({path}) | {data['prefixes']} | [原文]({raw}{path}) |")
    return "\n".join(lines) + "\n"


def exact_catalog(categories, labels, counts, files):
    total = sum(len(text.splitlines()) for text in files.values())
    lines = ["# 精确主机目录", "",
             f"共 {len(files)} 份文件、{total} 个主机，仅使用 `DOMAIN`。"
             "文件名指向精确版，原文链接指向 main 分支的纯文本文件。"
             "服务名称沿用[主库目录](CATALOG.md)。", "",
             "主机来自[已补证的主库精确规则](SOURCES.md)、[细分目录](SPECIFIC.md)和"
             "[补充主机表](tools/exact_hosts.csv)。同一主机只列一次。"
             "未列出的子域、租户站点或动态下载节点不会命中。"
             "[覆盖范围与核对记录](AUDIT-10.md)", ""]
    missing = sorted(counts.keys() - files.keys())
    if missing:
        lines += ["未生成精确文件的服务包括 " + "、".join(
            f"[{Path(name).stem}]({quote(name)})" for name in missing) + "。", ""]
    lines.append(" · ".join(f"[{title}](#{key.lower()})" for title, key in categories))
    for title, key in categories:
        lines += ["", f"## {key}", "", f"| {title} | 主机数 | 纯文本 |", "| --- | ---: | --- |"]
        for name in sorted(files, key=str.casefold):
            if name.split("/")[1] == key:
                link = quote(exact.target(name))
                label = labels.get(name, Path(name).stem)
                lines.append(f"| [{label}]({link}) | {len(files[name].splitlines())} | "
                             f"[原文]({RAW}{link}) |")
    return "\n".join(lines) + "\n"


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


def export(folder, rules, documented, details, exact_files):
    folder.mkdir(exist_ok=True, parents=True)
    names = {name for _, name in rules.values()}
    full = {n: (ROOT / n).read_bytes() for n in names}
    sourced = defaultdict(list)
    for host, (kind, name) in rules.items():
        if host in documented:
            sourced[name].append(f"{kind},{host}\n")
    ip_files = {p.relative_to(ROOT).as_posix(): p.read_bytes() for p in regions.ROOT.glob("*.list")}
    bundles = {"Surge-Rules.zip": full,
               "Surge-Exact.zip": {exact.target(n): v.encode() for n, v in exact_files.items()},
               "Surge-Specific.zip": {n: (ROOT / n).read_bytes() for _, n in set(details.values())},
               "Surge-Sourced.zip": {n: "".join(v).encode() for n, v in sourced.items()},
               "Surge-APNIC.zip": ip_files}
    sums = [f"{archive(folder / file, contents)}  {file}\n" for file, contents in bundles.items()]
    (folder / "SHA256SUMS").write_text("".join(sums), encoding="ascii")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--refresh", action="store_true", help="Refresh indexes, README and exact lists")
    parser.add_argument("--output", type=Path, help="Directory for ZIPs and SHA256SUMS")
    args = parser.parse_args()
    rules = load_rules()
    docs = check_sources(rules)
    pending = check_pending(rules, docs)
    details = check_specific(rules, docs)
    load_samples(rules)
    print(f"{len(rules)} 条域名规则，{len(docs)} 条有出处，{len(pending)} 条待补证")
    print(f"另有 {len(details)} 条可选细分规则")
    meta = regions.check()
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    updated = refresh(text, rules, docs, meta, details)
    hosts = exact.collect(rules, docs, details)
    exact_files = exact.files(hosts)
    print(f"精确版 {len(exact_files)} 份文件，{len(hosts)} 个主机")
    updated = re.sub(r"精确版共 \d+ 份文件、\d+ 个主机",
                     f"精确版共 {len(exact_files)} 份文件、{len(hosts)} 个主机", updated)
    outputs = {readme: updated, ROOT / "CATALOG.md": catalog(updated, rules, docs, meta),
               ROOT / "EXACT.md": catalog(updated, rules, docs, meta, exact_files=exact_files)}
    generated = {ROOT / exact.target(n): v for n, v in exact_files.items()}
    stale = set((ROOT / "Exact").rglob("*.list")) - generated.keys()
    if stale:
        raise ValueError(f"请核对不再生成的精确文件 {sorted(stale)}")
    outputs.update(generated)
    for path, content in outputs.items():
        if not path.exists() or path.read_text(encoding="utf-8") != content:
            if not args.refresh:
                raise ValueError(f"{path.name} 已变化，请执行 python3 tools/build.py --refresh")
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
    print(f"原文链接与文件核对通过，共 {len(verify_links.index())} 份")
    if args.output:
        export(args.output, rules, docs, details, exact_files)


if __name__ == "__main__":
    main()
