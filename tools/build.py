"""Refresh indexes, README, bundles and export standalone rule archives."""
import argparse
import hashlib
import re
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import quote
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

import atlas
import bundles
import check
from check import RAW, ROOT, load_rules, load_samples, check_sources, check_pending, check_specific
import regions
import routes
import verify_links


def replace_once(pattern, repl, text):
    updated, count = re.subn(pattern, repl, text)
    if count != 1:
        raise ValueError(f"README 模板替换异常（匹配 {count} 次）: {pattern}")
    return updated


LEGACY_CATEGORIES = [
    ("AI", "AI"), ("Apple", "Apple"), ("Google", "Google"), ("Microsoft", "Microsoft"), ("流媒体", "Media"),
    ("音乐与音频", "Music"), ("社交", "Social"), ("开发", "Developer"), ("游戏", "Game"), ("办公", "Productivity"),
    ("知识与教育", "Knowledge"), ("国内服务", "China"), ("金融与支付", "Finance"), ("购物", "Shopping"),
    ("云计算", "Cloud"), ("网络测速", "SpeedTest"), ("DNS 与时间服务", "Network"), ("公共交通与用车", "Transit"),
    ("航空与航班", "Airlines"), ("旅行与住宿", "Travel"), ("餐饮与外卖", "Food"), ("快递与物流", "Logistics"),
    ("政务与公共服务", "PublicService"),
]


def _section(text, name, body):
    start, end = f"<!-- {name} -->", f"<!-- /{name} -->"
    if text.count(start) != 1 or text.count(end) != 1:
        raise ValueError(f"README 缺少 {start} 标记")
    left, tail = text.split(start)
    _, right = tail.split(end)
    return left + start + "\n" + body + "\n" + end + right


def refresh(text, a, meta):
    """README 中的数量与表格全部由源数据生成，标记之外的说明文字由人维护。"""
    rows = ["| 场景 | 主库 | 规则 | RULE-SET | DOMAIN-SET |", "| --- | ---: | ---: | --- | --- |"]
    files = a.outputs()
    for scene, slug in atlas.SCENES:
        if scene in ("广告拦截", "地区 IP"):
            continue
        ids, _ = a.scene_members(scene)
        rs, ds = f"Scenes/RuleSet/{slug}.list", f"Scenes/DomainSet/{slug}.list"
        rows.append(f"| {scene} | {len(ids)} | {len(files[rs].splitlines())} | [{slug}]({rs}) | "
                    + (f"[{slug}]({ds})" if ds in files else "含 IP，只提供 RULE-SET") + " |")
    no_scene = sum(1 for d in a.services.values() if d.get("scene") is None)
    stats = (f"**{len(a.services)} 份主库 · {len(a.shared)} 份共享源 · {len(a.owner)} 条规则**。"
             f"其中 {no_scene} 份（DNS、NTP、测速、VPN）不进任何场景，只提供主库文件；广告拦截暂不提供。")
    text = _section(text, "atlas", stats + "\n\n" + "\n".join(rows))
    table = [f'数据来自 [APNIC 分配报告 {meta["serial"]}]({meta["source"]})。'
             '代码表示登记分配地区，不能据此确定服务器位置。', '',
             '| 地区代码 | IPv4 网段 | IPv6 网段 | 合并版（v4+v6） |',
             '| --- | ---: | ---: | ---: |']
    totals = [0, 0, 0]
    for cc in regions.CODES:
        cells = []
        for i, name in enumerate((f"{cc}-IPv4.list", f"{cc}-IPv6.list", f"{cc}.list")):
            count = meta["files"][name]["prefixes"]
            totals[i] += count
            cells.append(f"[{count:,}](Regions/APNIC/{name})")
        table.append(f"| {cc} | " + " | ".join(cells) + " |")
    table.append(f"| 合计 | {totals[0]:,} | {totals[1]:,} | {totals[2]:,} |")
    return _section(text, "regions", "\n".join(table))


def catalog(readme, rules, documented, meta):
    """List every rule file once, including the number of outstanding reviews."""
    raw = RAW
    counts = Counter(name for _, name in rules.values())
    pending = Counter(name for host, (_, name) in rules.items() if host not in documented)
    categories = LEGACY_CATEGORIES
    if {key for _, key in categories} != {name.split("/")[1] for name in counts}:
        raise ValueError("目录缺少分类")
    labels = {}
    sources = (ROOT / "SOURCES.md").read_text(encoding="utf-8")
    for label, path in re.findall(r"^\| \[([^\]]+ · [^\]]+)\]\((Surge/[^)]+\.list)\)", sources, re.M):
        if not label.endswith(" · " + Path(path).stem) or labels.get(path, label) != label:
            raise ValueError(f"来源索引的服务名与文件不一致 {path}")
        labels[path] = label
    lines = ["# 旧版规则文件目录（v3.0.0 兼容）", "",
             "这些地址永久保留、命中内容与 v3.0.0 一致，由 sources/ 自动生成。新配置请用 [RULES.md](RULES.md)。"
             "文件名链接到仓库内的内容，原文链接指向 main 分支的纯文本文件。"
             "待补证数量来自[复核清单](REVIEW.md#待补证)。", "",
             " · ".join([f"[{title}](#{key.lower()})" for title, key in categories]
                        + ["[地区 IP](#apnic)", "[聚合规则](BUNDLES.md)", "[可选细分规则](SPECIFIC.md)"])]
    for title, key in categories:
        lines += ["", f"## {key}", "", f"| {title} | 规则 | 待补证 | 文件 |",
                  "| --- | ---: | ---: | --- |"]
        for name in sorted(counts, key=str.casefold):
            if name.split("/")[1] == key:
                label = labels.get(name, Path(name).stem)
                lines.append(f"| [{label}]({quote(name)}) | {counts[name]} | "
                             f"{pending[name]} | [原文]({raw}{quote(name)}) |")
    lines += ["", "## APNIC", "", "按登记分配地区划分，含分协议与合并版，详见[生成说明](Regions/README.md)。", "",
              "| 文件 | 网段 | 纯文本 |", "| --- | ---: | --- |"]
    for name, data in meta["files"].items():
        path = "Regions/APNIC/" + quote(name)
        lines.append(f"| [{name}]({path}) | {data['prefixes']} | [原文]({raw}{path}) |")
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


def export(folder, rules, documented, details, bundle_outputs=None):
    folder.mkdir(exist_ok=True, parents=True)
    names = {name for _, name in rules.values()}
    full = {n: (ROOT / n).read_bytes() for n in names}
    if bundle_outputs is None:
        _, bundle_outputs = bundles.compile_bundles(rules, documented)
    ruleset_bundles = {
        path: text.encode("utf-8")
        for path, text in bundle_outputs.items()
        if path.startswith("Bundles/RuleSet/")
    }
    domainset_bundles = {
        path: text.encode("utf-8")
        for path, text in bundle_outputs.items()
        if path.startswith("Bundles/DomainSet/")
    }
    ip_files = {p.relative_to(ROOT).as_posix(): p.read_bytes() for p in regions.ROOT.glob("*.list")}
    packages = {
        "Surge-Rules.zip": full,
        "Surge-Bundles.zip": ruleset_bundles,
        "Surge-DomainSet.zip": domainset_bundles,
        "Surge-Specific.zip": {n: (ROOT / n).read_bytes() for _, n in set(details.values())},
        "Surge-APNIC.zip": ip_files,
        "FlowAtlas-Rules.zip": {p.relative_to(ROOT).as_posix(): p.read_bytes() for p in (ROOT / "Rules").rglob("*.list")},
        "FlowAtlas-Scenes.zip": {p.relative_to(ROOT).as_posix(): p.read_bytes() for p in (ROOT / "Scenes").rglob("*.list")},
    }
    sums = [f"{archive(folder / file, contents)}  {file}\n" for file, contents in packages.items()]
    (folder / "SHA256SUMS").write_text("".join(sums), encoding="ascii")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--refresh", action="store_true", help="Refresh indexes, README and bundles")
    parser.add_argument("--output", type=Path, help="Directory for ZIPs and SHA256SUMS")
    args = parser.parse_args()
    # 第 7 条：先从 sources/ 生成主库、场景与旧 Surge/Specific 兼容产物，再编译旧聚合包
    a = atlas.Atlas()
    files, changed, stale = a.build(check=not args.refresh)
    if not args.refresh and (changed or stale):
        raise ValueError(f"生成物与 sources/ 不一致（{len(changed) + len(stale)} 个），请执行 python3 tools/build.py --refresh")
    rules = load_rules()
    docs = check_sources(rules)
    pending = check_pending(rules, docs)
    details = check_specific(rules, docs)
    load_samples(rules)
    ip_count = sum(kind in check.IP_KINDS for kind, _ in rules.values())
    print(f"{len(rules)} 条主库规则（含 {ip_count} 条服务 IP），{len(docs)} 条有出处，{len(pending)} 条待补证")
    print(f"另有 {len(details)} 条可选细分规则")
    meta = regions.check()
    compiled_bundles, bundle_outputs = bundles.compile_bundles(rules, docs)
    ds_count = sum(item["domainset"] is not None for item in compiled_bundles)
    print(f"聚合包 {len(compiled_bundles)} 份 RULE-SET，{ds_count} 份 DOMAIN-SET")
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    updated = refresh(text, a, meta)
    outputs = {
        readme: updated,
        ROOT / "CATALOG.md": catalog(updated, rules, docs, meta),
        ROOT / "BUNDLES.md": bundles.catalog(compiled_bundles),
    }
    generated_bundles = {ROOT / rel: content for rel, content in bundle_outputs.items()}
    bundle_root = ROOT / "Bundles"
    stale_bundles = (set(bundle_root.rglob("*.list")) if bundle_root.exists() else set()) - generated_bundles.keys()
    if stale_bundles:
        raise ValueError(f"请核对不再生成的聚合文件 {sorted(stale_bundles)}")
    outputs.update(generated_bundles)
    routes_out = routes.compile_routes({**files, **bundle_outputs})
    outputs.update({ROOT / rel: text for rel, text in routes_out.items()})
    for path, content in outputs.items():
        if not path.exists() or path.read_text(encoding="utf-8") != content:
            if not args.refresh:
                raise ValueError(f"{path.name} 已变化，请执行 python3 tools/build.py --refresh")
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
    print(f"原文链接与文件核对通过，共 {len(verify_links.index())} 份")
    if args.output:
        export(args.output, rules, docs, details, bundle_outputs=bundle_outputs)


if __name__ == "__main__":
    main()
