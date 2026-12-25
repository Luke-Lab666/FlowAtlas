"""构建 GitHub Pages 静态站（第 11 条）。数据全部来自 sources/ 与生成物，禁止手改。

python3 tools/build_pages.py --output _site
站点：全局搜索服务与域名、复制引用（标注 RULE-SET / DOMAIN-SET）、新手推荐组合、每服务作用与更新时间、
反馈页（本地分析 Surge 请求记录）。/lists/ 镜像全部 .list，含旧 URL。
"""
import argparse
import hashlib
import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path
from urllib.parse import quote

import atlas

ROOT = atlas.ROOT
PAGES_LISTS_BASE = "https://luke-lab666.github.io/FlowAtlas/lists/"
SITE_ASSETS = ("index.html", "styles.css", "app.js", "feedback.js", "favicon.svg", "og.png")
MIRROR_DIRS = ("Routes", "Rules", "Scenes", "Surge", "Specific", "Bundles", "Regions/APNIC")
VERSION_RE = re.compile(r"^v\d+\.\d+\.\d+$")
REGION_NAMES = {"CN": "中国大陆", "HK": "中国香港", "MO": "中国澳门", "TW": "中国台湾", "JP": "日本", "KR": "韩国",
                "SG": "新加坡", "AU": "澳大利亚"}
MARKER = ".flowatlas-build"


def pages_list_url(list_rel):
    if not list_rel.endswith(".list"):
        raise ValueError(f"规则文件路径必须以 .list 结尾: {list_rel}")
    return PAGES_LISTS_BASE + quote(list_rel)


def git(root, *args):
    if not (root / ".git").exists():
        return ""
    try:
        return subprocess.check_output(["git", *args], cwd=root, text=True, stderr=subprocess.DEVNULL).strip()
    except (OSError, subprocess.CalledProcessError):
        return ""


def release_meta(root):
    text = (root / "CHANGELOG.md").read_text(encoding="utf-8")
    m = re.search(r"^##\s+(v\d+\.\d+\.\d+)\b(?:.*?(\d{4}-\d{2}-\d{2}))?", text, re.M)
    if not m or not VERSION_RE.fullmatch(m[1]):
        raise ValueError("无法从 CHANGELOG.md 解析版本号")
    date = git(root, "log", "-1", "--format=%cs") or m[2]
    if not date:  # 源码包没有 .git：用 APNIC 快照日期
        serial = json.loads((root / "Regions/APNIC/manifest.json").read_text())["serial"] \
            if (root / "Regions/APNIC/manifest.json").exists() else ""
        date = f"{serial[:4]}-{serial[4:6]}-{serial[6:8]}" if re.fullmatch(r"\d{8}", serial) else None
    if not date:
        raise ValueError("无法确定更新日期")
    return m[1], date, git(root, "rev-parse", "HEAD") or None


def updated_dates(root):
    """每份源文件最近一次提交日期（一次 git log 取全量）。"""
    out = git(root, "log", "--format=>%cs", "--name-only", "--", atlas.SOURCES)
    dates, current = {}, None
    for line in out.splitlines():
        if line.startswith(">"):
            current = line[1:]
        elif line and current and line not in dates:
            dates[line] = current
    return dates


def build_data(root=ROOT):
    a = atlas.Atlas(root)
    files = a.outputs()
    version, date, commit = release_meta(root)
    dates = updated_dates(root)
    fallback = date
    coverage = {}
    cov_path = root / "docs/coverage/coverage.json"
    if cov_path.exists():
        coverage = json.loads(cov_path.read_text(encoding="utf-8")).get("services", {})

    def pair(rel_id, base="Rules"):
        rs = f"{base}/RuleSet/{rel_id}.list"
        ds = f"{base}/DomainSet/{rel_id}.list"
        return {"ruleset": rs, "domainset": ds if ds in files else None}

    services = []
    for sid, d in a.services.items():
        roles = {}
        for r in d["rules"]:
            key = r["role"].split("：")[0]
            roles[key] = roles.get(key, 0) + 1
        services.append({
            "id": sid, "name": d["name"], "entry": d.get("entry"), "scene": d.get("scene"),
            "region": d["region"], "shared": d.get("shared", []), "notes": d.get("notes", []),
            "updated": dates.get(f"{atlas.SOURCES}/services/{sid}.json", fallback),
            "roles": roles, "rules": [[r["rule"], r["role"]] for r in d["rules"]],
            "coverage": coverage.get(sid, []),
            "subsets": [{"id": s["id"], "name": s["name"], "count": len(s["rules"]), **pair(s["id"])}
                        for s in d.get("subsets", [])],
            **pair(sid),
        })
    shared = [{"id": ref, "name": d["name"], "users": d["users"],
               "updated": dates.get(f"{atlas.SOURCES}/shared/{ref[1:]}.json", fallback),
               "rules": [[r["rule"], r["role"]] for r in d["rules"]], **pair("Shared/" + ref[1:])}
              for ref, d in a.shared.items()]
    scenes = []
    for order, (scene, slug) in enumerate(atlas.SCENES, 1):
        item = {"order": order, "name": scene, "slug": slug}
        if scene == "地区 IP":
            item.update(note="单独一类；引用时加 no-resolve，放在 [Rule] 末尾、FINAL 之前")
        elif scene == "广告拦截":
            item.update(note="暂不提供（E-08 批复）", services=0, rules=0)
        else:
            ids, refs = a.scene_members(scene)
            item.update(services=len(ids), shared=refs,
                        rules=len(files[f"Scenes/RuleSet/{slug}.list"].splitlines()), **pair(slug, "Scenes"))
        scenes.append(item)
    manifest = json.loads((root / "Regions/APNIC/manifest.json").read_text(encoding="utf-8"))
    regions = []
    for cc, name in REGION_NAMES.items():
        regions.append({"cc": cc, "name": name, "files": [
            {"path": f"Regions/APNIC/{f}", "prefixes": manifest["files"][f]["prefixes"]}
            for f in (f"{cc}.list", f"{cc}-IPv4.list", f"{cc}-IPv6.list")]})
    data = {
        "meta": {"version": version, "date": date, "commit": commit, "apnic": manifest["serial"],
                 "base": PAGES_LISTS_BASE, "counts": {
                     "services": len(services), "shared": len(shared), "rules": len(a.owner),
                     "legacy": len(json.loads((root / "sources/compat/legacy-manifest.json").read_text())["files"])}},
        "scenes": scenes, "services": services, "shared": shared, "regions": regions,
    }
    mirrors = {}
    for d in MIRROR_DIRS:
        for path in sorted((root / d).rglob("*.list")):
            rel = path.relative_to(root).as_posix()
            raw = path.read_bytes()
            if not raw.isascii() or not raw.endswith(b"\n") or b"\r" in raw:
                raise ValueError(f"{rel} 需要 ASCII 文本与 LF 行尾")
            mirrors[rel] = raw
    for item in [*services, *shared, *scenes]:
        for key in ("ruleset", "domainset"):
            if item.get(key) and item[key] not in mirrors:
                raise ValueError(f"失效引用 {item[key]}")
    return data, mirrors


def tree_digest(out):
    h = hashlib.sha256()
    for path in sorted(p for p in out.rglob("*") if p.is_file() and p.name != MARKER):
        h.update(path.relative_to(out).as_posix().encode() + b"\0" + path.read_bytes())
    return h.hexdigest()


def check_destination(out, root):
    inside = out.is_relative_to(root)
    top = out.relative_to(root).parts[0] if inside and out != root else ""
    if root.is_relative_to(out) or (inside and not top.startswith(("_", "."))):
        raise ValueError(f"拒绝写入 {out}：只能写到仓库外，或仓库内以 _ 开头的目录")
    if out.exists() and any(out.iterdir()):
        marker = out / MARKER
        if not marker.exists() or marker.read_text(encoding="ascii") != tree_digest(out):
            raise ValueError(f"{out} 非空，且不是本工具上次生成后未改动的输出目录")


def write_site(out, root):
    site = root / "site"
    missing = [a for a in SITE_ASSETS if not (site / a).is_file()]
    if missing:
        raise ValueError(f"site/ 缺少资源文件 {missing}")
    data, mirrors = build_data(root)
    stamp = (data["meta"]["commit"] or data["meta"]["date"])[:12]
    for asset in SITE_ASSETS:
        shutil.copyfile(site / asset, out / asset)
    index = out / "index.html"
    text = index.read_text(encoding="utf-8")
    for asset in SITE_ASSETS:
        if asset.endswith((".js", ".css")):
            text = text.replace(f'"./{asset}"', f'"./{asset}?v={stamp}"')
    index.write_text(text.replace("./data/atlas.json", f"./data/atlas.json?v={stamp}"), encoding="utf-8")
    (out / ".nojekyll").write_text("", encoding="ascii")
    (out / "data").mkdir()
    (out / "data/atlas.json").write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    for rel, raw in mirrors.items():
        dest = out / "lists" / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(raw)
    return data, len(mirrors)


def build_site(output, root=ROOT):
    if Path(output).is_symlink():
        raise ValueError("输出目录不能是符号链接")
    out = Path(output).resolve()
    check_destination(out, root.resolve())
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=out.parent, prefix=".flowatlas-") as tmp:
        stage = Path(tmp) / "new"
        stage.mkdir()
        result = write_site(stage, root)
        (stage / MARKER).write_text(tree_digest(stage), encoding="ascii")
        previous = Path(tmp) / "old"
        if out.exists():
            out.rename(previous)
        try:
            stage.rename(out)
        except BaseException:
            if previous.exists():
                previous.rename(out)
            raise
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--output", type=Path, default=ROOT / "_site")
    args = parser.parse_args()
    data, n = build_site(args.output)
    size = (args.output / "data/atlas.json").stat().st_size / 1024
    m = data["meta"]
    print(f"Pages 构建完成（{m['version']} · {m['date']}）-> {args.output} | 主库 {m['counts']['services']} · "
          f"共享源 {m['counts']['shared']} · 规则 {m['counts']['rules']} | 镜像 {n} 个 .list | atlas.json {size:.0f} KiB")


if __name__ == "__main__":
    main()
