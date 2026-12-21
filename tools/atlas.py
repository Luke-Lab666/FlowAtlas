"""FlowAtlas 数据核心：读取 sources/ 结构化源文件，校验，并生成全部规则产物。

人只改 sources/；以下目录全部由本工具生成，禁止手改：
  Rules/RuleSet、Rules/DomainSet   每份主库、细分、共享源各一份
  Scenes/RuleSet、Scenes/DomainSet 固定场景聚合（主库并集）
  Surge/、Specific/                旧 URL 兼容产物（逐字节保持旧内容）

python3 tools/atlas.py build           生成并写入
python3 tools/atlas.py build --check   只核对，产物与源文件不一致时报错
python3 tools/atlas.py fmt             规范化源文件格式
仅使用 Python 标准库。
"""
import argparse
import ipaddress as ip
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCES = "sources"
RAW = "https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/"

LABEL = r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?"
DOMAIN_RULE = re.compile(rf"(DOMAIN|DOMAIN-SUFFIX),((?:{LABEL}\.)+[a-z]{{2,63}})")
IP_RULE = re.compile(r"(IP-CIDR|IP-CIDR6),([^,\s]+),no-resolve")
IP_KINDS = ("IP-CIDR", "IP-CIDR6")

# 第 4 条固定场景，按推荐引用顺序排列。slug 决定文件名。
SCENES = [
    ("广告拦截", "AdBlock"),
    ("AI 工具", "AI"),
    ("流媒体", "Streaming"),
    ("社交", "Social"),
    ("游戏", "Gaming"),
    ("开发工具", "Developer"),
    ("国外常用", "Global"),
    ("国内直连", "China"),
    ("地区 IP", "Regions"),
]
SCENE_SLUG = dict(SCENES)
ROLES = ("入口", "官方域名（含子域）", "业务主机", "接口", "账号登录", "推送", "下载更新", "统计遥测",
         "静态资源/CDN", "服务 IP")
ROLE_THIRD = "第三方 CDN/托管"
GENERATED_DIRS = ("Rules", "Scenes", "Surge", "Specific")
SERVICE_KEYS = ["id", "name", "entry", "region", "scene", "shared", "notes", "rules", "subsets"]
SHARED_KEYS = ["id", "name", "users", "rules"]
RULE_KEYS = ["rule", "role", "source", "url", "note", "legacy"]


# ------------------------------------------------------------------ 源文件读写
def _dump_rule(item):
    ordered = {k: item[k] for k in RULE_KEYS if k in item}
    ordered.update({k: v for k, v in item.items() if k not in ordered})
    return json.dumps(ordered, ensure_ascii=False)


def dumps(data):
    """规范格式：键按固定顺序，每条规则独占一行，便于人工修改和审阅 diff。"""
    keys = SHARED_KEYS if str(data.get("id", "")).startswith("@") else SERVICE_KEYS
    ordered = [k for k in keys if k in data] + [k for k in data if k not in keys]
    out = ["{"]
    for i, key in enumerate(ordered):
        value = data[key]
        tail = "," if i < len(ordered) - 1 else ""
        if key == "rules":
            out.append(f'  "rules": [')
            out += [f"    {_dump_rule(r)}{',' if j < len(value) - 1 else ''}" for j, r in enumerate(value)]
            out.append(f"  ]{tail}")
        elif key == "subsets":
            out.append('  "subsets": [')
            for j, sub in enumerate(value):
                head = {k: v for k, v in sub.items() if k != "rules"}
                body = json.dumps(head, ensure_ascii=False)[:-1]
                out.append(f'    {body}, "rules": [')
                out += [f"      {json.dumps(r, ensure_ascii=False)}{',' if k < len(sub['rules']) - 1 else ''}"
                        for k, r in enumerate(sub["rules"])]
                out.append(f"    ]}}{',' if j < len(value) - 1 else ''}")
            out.append(f"  ]{tail}")
        else:
            out.append(f"  {json.dumps(key)}: {json.dumps(value, ensure_ascii=False)}{tail}")
    out.append("}")
    return "\n".join(out) + "\n"


def write_json(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(dumps(data), encoding="utf-8")


def parse_rule(line, where):
    m = DOMAIN_RULE.fullmatch(line)
    if m and len(m[2]) <= 253:
        return m[1], m[2]
    m = IP_RULE.fullmatch(line)
    if not m:
        raise ValueError(f"{where} 规则格式错误 {line!r}")
    kind, cidr = m.groups()
    net = ip.ip_network(cidr, strict=True)
    if kind != ("IP-CIDR" if net.version == 4 else "IP-CIDR6") or str(net) != cidr:
        raise ValueError(f"{where} IP 规则格式或地址族不规范 {line}")
    if not net.is_global or net.is_multicast or net.prefixlen == 0:
        raise ValueError(f"{where} 非全球单播地址 {cidr}")
    return kind, cidr


class Atlas:
    def __init__(self, root=ROOT):
        self.root = Path(root)
        base = self.root / SOURCES
        self.services = {}
        self.shared = {}
        for path in sorted((base / "services").rglob("*.json")):
            data = json.loads(path.read_text(encoding="utf-8"))
            rel = path.relative_to(base / "services").with_suffix("").as_posix()
            if data.get("id") != rel:
                raise ValueError(f"{path} 的 id 应为 {rel}")
            self.services[rel] = data
        for path in sorted((base / "shared").glob("*.json")):
            data = json.loads(path.read_text(encoding="utf-8"))
            if data.get("id") != "@" + path.stem:
                raise ValueError(f"{path} 的 id 应为 @{path.stem}")
            self.shared[data["id"]] = data
        self.extra = json.loads((base / "compat/specific-extra.json").read_text(encoding="utf-8"))["rules"]
        self.validate()

    # -------------------------------------------------------------- 校验
    def validate(self):
        owner = {}
        errors = []
        for sid, data in {**self.services, **self.shared}.items():
            keys = SHARED_KEYS if sid.startswith("@") else SERVICE_KEYS
            unknown = set(data) - set(keys)
            if unknown:
                errors.append(f"{sid} 有未知字段 {sorted(unknown)}")
            if not data.get("name"):
                errors.append(f"{sid} 缺少 name")
            if not data.get("rules"):
                errors.append(f"{sid} 没有规则")
            for n, item in enumerate(data.get("rules", []), 1):
                where = f"{sid}#{n}"
                try:
                    kind, value = parse_rule(item.get("rule", ""), where)
                except ValueError as exc:
                    errors.append(str(exc))
                    continue
                if value in owner:
                    errors.append(f"{where} {value} 已归属 {owner[value][1]}（第 2 条：每条域名只归一份）")
                owner[value] = (kind, sid)
                role = item.get("role", "")
                if role not in ROLES and not role.startswith(ROLE_THIRD):
                    errors.append(f"{where} 作用标注不在固定词表 {role!r}")
                if kind in IP_KINDS and role != "服务 IP":
                    errors.append(f"{where} IP 规则的作用应为「服务 IP」")
                if not item.get("source") or not re.fullmatch(r"https://[^\s/]+(?:/\S*)?", item.get("url", "")):
                    errors.append(f"{where} 缺少来源或 HTTPS 依据链接")
                if set(item) - set(RULE_KEYS):
                    errors.append(f"{where} 有未知字段 {sorted(set(item) - set(RULE_KEYS))}")
        # 后缀覆盖：同一主机不得被另一份文件的 DOMAIN-SUFFIX 吞掉
        for value, (kind, sid) in owner.items():
            if kind in IP_KINDS:
                continue
            parts = value.split(".")
            for i in range(1, len(parts)):
                parent = ".".join(parts[i:])
                if parent in owner and owner[parent][0] == "DOMAIN-SUFFIX":
                    errors.append(f"{sid} 的 {value} 被 {owner[parent][1]} 的 {parent} 覆盖")
        nets = sorted(((ip.ip_network(v), s) for v, (k, s) in owner.items() if k in IP_KINDS),
                      key=lambda x: (x[0].version, x[0]))
        for (a, sa), (b, sb) in zip(nets, nets[1:]):
            if a.version == b.version and a.overlaps(b):
                errors.append(f"服务 IP 网段重叠 {sa}:{a} / {sb}:{b}")
        scene_names = {name for name, _ in SCENES}
        for sid, data in self.services.items():
            scene = data.get("scene")
            if scene is None:
                if not any(n.startswith("E-05") for n in data.get("notes", [])):
                    errors.append(f"{sid} 没有场景，且未标注 E-05 批复")
            elif scene not in scene_names or scene in ("广告拦截", "地区 IP"):
                errors.append(f"{sid} 场景 {scene!r} 不在第 4 条固定场景内")
            if data.get("region") not in ("cn", "global"):
                errors.append(f"{sid} region 只能是 cn 或 global")
            elif scene is not None and (data["region"] == "cn") != (scene == "国内直连"):
                errors.append(f"{sid} region 与场景不一致（E-03：国内服务归国内直连）")
            for ref in data.get("shared", []):
                if ref not in self.shared:
                    errors.append(f"{sid} 引用了不存在的共享源 {ref}")
                elif sid not in self.shared[ref].get("users", []):
                    errors.append(f"{ref} 的 users 未列出 {sid}")
            for sub in data.get("subsets", []):
                errors += self._check_subset(sid, sub, owner)
        for ref, data in self.shared.items():
            users = data.get("users", [])
            if len(users) < 2:
                errors.append(f"{ref} 只有 {len(users)} 个使用者（第 2 条③要求多个服务共用）")
            for u in users:
                if u not in self.services or ref not in self.services[u].get("shared", []):
                    errors.append(f"{ref} 的使用者 {u} 不存在或未引用它")
        errors += self._check_legacy()
        if errors:
            raise ValueError("源文件校验失败：\n" + "\n".join(errors[:50]) +
                             (f"\n……共 {len(errors)} 项" if len(errors) > 50 else ""))
        self.owner = owner

    def _check_subset(self, sid, sub, owner):
        errors = []
        if not re.fullmatch(r"[A-Za-z]+/[A-Za-z0-9.+-]+", sub.get("id", "")) or sub["id"] in self.services:
            errors.append(f"{sid} 的细分 id 非法或与主库重名 {sub.get('id')}")
        if len(sub.get("rules", [])) < 5:
            errors.append(f"{sid} 的细分 {sub.get('id')} 少于 5 条（第 3 条②）")
        for line in sub.get("rules", []):
            kind, value = parse_rule(line, f"{sid}:{sub.get('id')}")
            if owner.get(value) == (kind, sid):
                continue
            parts = value.split(".")
            if kind in IP_KINDS or not any(owner.get(".".join(parts[i:])) == ("DOMAIN-SUFFIX", sid)
                                           for i in range(1, len(parts))):
                errors.append(f"{sub.get('id')} 的 {line} 不在主库 {sid} 范围内（细分必须是主库子集）")
        return errors

    def _check_legacy(self):
        errors = []
        seen = defaultdict(dict)
        for line, legacy in self.legacy_items():
            for tag in legacy:
                m = re.fullmatch(r"((?:Surge|Specific)/[A-Za-z]+/[A-Za-z0-9.+-]+\.list):(\d+)", tag)
                if not m:
                    errors.append(f"兼容标记格式错误 {tag}")
                    continue
                path, n = m[1], int(m[2])
                if n in seen[path]:
                    errors.append(f"{path} 第 {n} 行被重复占用")
                seen[path][n] = line
        for path, rows in seen.items():
            if sorted(rows) != list(range(1, len(rows) + 1)):
                errors.append(f"{path} 的兼容行号不连续")
        self.legacy = {p: [rows[n] for n in sorted(rows)] for p, rows in seen.items()}
        return errors

    def legacy_items(self):
        for data in [*self.services.values(), *self.shared.values()]:
            for item in data["rules"]:
                yield item["rule"], item.get("legacy", [])
        for item in self.extra:
            yield item["rule"], item["legacy"]

    # -------------------------------------------------------------- 查询
    def scene_members(self, scene):
        """场景聚合 = 该场景主库并集 + 只被该场景主库引用的共享源（E-10 批复 C）。"""
        ids = sorted(s for s, d in self.services.items() if d.get("scene") == scene)
        shared = sorted(ref for ref, d in self.shared.items() if self.shared_scenes(ref) == {scene})
        return ids, shared

    def shared_scenes(self, ref):
        return {self.services[u].get("scene") for u in self.shared[ref]["users"]}

    @staticmethod
    def has_ip(lines):
        return any(line.startswith("IP-CIDR") for line in lines)

    # -------------------------------------------------------------- 生成
    def outputs(self):
        files = {}

        def emit(rel_id, lines):
            files[f"Rules/RuleSet/{rel_id}.list"] = "\n".join(lines) + "\n"
            if not self.has_ip(lines):
                files[f"Rules/DomainSet/{rel_id}.list"] = "\n".join(map(domainset_line, lines)) + "\n"

        for sid, data in self.services.items():
            emit(sid, [r["rule"] for r in data["rules"]])
            for sub in data.get("subsets", []):
                emit(sub["id"], sub["rules"])
        for ref, data in self.shared.items():
            emit(f"Shared/{ref[1:]}", [r["rule"] for r in data["rules"]])
        for scene, slug in SCENES:
            if scene in ("广告拦截", "地区 IP"):
                continue
            ids, shared = self.scene_members(scene)
            lines = [r["rule"] for s in ids for r in self.services[s]["rules"]]
            lines += [r["rule"] for ref in shared for r in self.shared[ref]["rules"]]
            files[f"Scenes/RuleSet/{slug}.list"] = "\n".join(lines) + "\n"
            if not self.has_ip(lines):
                files[f"Scenes/DomainSet/{slug}.list"] = "\n".join(map(domainset_line, lines)) + "\n"
        for path, lines in self.legacy.items():
            files[path] = "\n".join(lines) + "\n"
        files["RULES.md"] = self.catalog(files)
        return files

    def catalog(self, files):
        """新结构目录：每个生成的 .list 一行，供人查阅和 verify_links 在线核对。"""
        from urllib.parse import quote
        out = ["# 规则目录", "", "由 `tools/atlas.py` 从 [sources/](sources/) 自动生成，请勿手改。"
               "分类依据见[分类表](docs/redesign/CLASSIFICATION.md)。旧版文件见 [CATALOG.md](CATALOG.md)。", "",
               "`RULE-SET` 与 `DOMAIN-SET` 是两个不同的 URL，引用时类型必须对应，不能混用。", "",
               "## 场景聚合", "", "推荐按本表顺序放进 `[Rule]`；地区 IP 放在末尾并加 `no-resolve`。", "",
               "| 文件 | 场景 | 主库 | 类型 | 链接 |", "| --- | --- | ---: | --- | --- |"]

        def row(rel, *cells):
            kind = "DOMAIN-SET" if "/DomainSet/" in rel else "RULE-SET"
            out.append(f"| [{rel}]({quote(rel)}) | " + " | ".join(cells) + f" | {kind} | [原文]({RAW}{quote(rel)}) |")

        for scene, slug in SCENES:
            if scene in ("广告拦截", "地区 IP"):
                continue
            ids, _ = self.scene_members(scene)
            for kind in ("RuleSet", "DomainSet"):
                rel = f"Scenes/{kind}/{slug}.list"
                if rel in files:
                    row(rel, scene, str(len(ids)))
        out += ["", "广告拦截：E-08 批复暂不提供。场景为空的主库（DNS、NTP、测速、VPN，E-05）只提供主库文件。", "",
                "## 主库与细分", "", "| 文件 | 名称 | 场景 | 类型 | 链接 |", "| --- | --- | --- | --- | --- |"]
        for sid, data in self.services.items():
            for kind in ("RuleSet", "DomainSet"):
                rel = f"Rules/{kind}/{sid}.list"
                if rel in files:
                    row(rel, data["name"], data.get("scene") or "—")
            for sub in data.get("subsets", []):
                for kind in ("RuleSet", "DomainSet"):
                    rel = f"Rules/{kind}/{sub['id']}.list"
                    if rel in files:
                        row(rel, f"{sub['name']}（{data['name']}的细分）", data.get("scene") or "—")
        out += ["", "## 共享源", "", "| 文件 | 说明 | 使用者 | 类型 | 链接 |", "| --- | --- | ---: | --- | --- |"]
        for ref, data in self.shared.items():
            for kind in ("RuleSet", "DomainSet"):
                rel = f"Rules/{kind}/Shared/{ref[1:]}.list"
                if rel in files:
                    row(rel, data["name"], str(len(data["users"])))
        return "\n".join(out) + "\n"

    def build(self, check=False):
        files = self.outputs()
        changed, stale = [], []
        for rel, text in files.items():
            path = self.root / rel
            if not path.exists() or path.read_text(encoding="utf-8") != text:
                changed.append(rel)
                if not check:
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_text(text, encoding="utf-8")
        for d in GENERATED_DIRS:
            for path in (self.root / d).rglob("*.list") if (self.root / d).exists() else []:  # noqa: E501
                rel = path.relative_to(self.root).as_posix()
                if rel not in files:
                    stale.append(rel)
                    if not check:
                        path.unlink()
        if not check:
            for d in GENERATED_DIRS:
                for folder in sorted((self.root / d).rglob("*"), reverse=True) if (self.root / d).exists() else []:
                    if folder.is_dir() and not any(folder.iterdir()):
                        folder.rmdir()
        return files, changed, stale


def domainset_line(line):
    kind, value = line.split(",")[:2]
    return "." + value if kind == "DOMAIN-SUFFIX" else value


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build")
    b.add_argument("--check", action="store_true")
    sub.add_parser("fmt")
    args = parser.parse_args(argv)
    atlas = Atlas()
    if args.cmd == "fmt":
        for sid, data in {**atlas.services, **atlas.shared}.items():
            path = ROOT / SOURCES / ("shared/" + sid[1:] if sid.startswith("@") else "services/" + sid)
            write_json(path.with_suffix(".json"), data)
        return 0
    files, changed, stale = atlas.build(check=args.check)
    n_rules = len(atlas.owner)
    print(f"{len(atlas.services)} 份主库，{len(atlas.shared)} 份共享源，{n_rules} 条规则；生成 {len(files)} 个文件")
    if args.check and (changed or stale):
        print("以下生成物与源文件不一致，请执行 python3 tools/atlas.py build：", file=sys.stderr)
        for rel in (changed + stale)[:30]:
            print("  " + rel, file=sys.stderr)
        return 1
    if not args.check:
        print(f"已更新 {len(changed)} 个，删除 {len(stale)} 个")
    return 0


if __name__ == "__main__":
    sys.exit(main())
