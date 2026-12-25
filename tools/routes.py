"""Generate optional combinations without changing the existing subscription URLs."""
import json
import re

import atlas
import bundles
import check


def compile_routes(files, root=atlas.ROOT):
    specs = json.loads((root / "sources/routes.json").read_text(encoding="utf-8"))
    outputs = {}
    rows = ["# Surge 组合订阅", "",
            "适用于多个服务使用同一策略的配置。使用 RULE-SET 引用，按需添加 extended-matching。"
            "IP 行均带 no-resolve。各表由 [组合清单](sources/routes.json) 随主库重新生成。", "",
            "| 文件 | 规则数 | 范围与顺序 | 链接 |", "| --- | ---: | --- | --- |"]
    for name, spec in specs.items():
        if not bundles.NAME_PATTERN.fullmatch(name) or set(spec) - {"description", "include", "select", "extra"}:
            raise ValueError(f"组合清单格式错误 {name}")
        lines = list(spec.get("extra", []))
        selected = spec.get("select", {})
        for path in [*spec.get("include", []), *selected]:
            if not re.fullmatch(r"(Rules|Bundles)/RuleSet/[A-Za-z0-9./_-]+\.list", path) or path not in files:
                raise ValueError(f"{name} 缺少源规则表 {path}")
            source = {s for s in files[path].splitlines() if s and not s.startswith("#")}
            if path in selected:
                missing = set(selected[path]) - source
                if missing:
                    raise ValueError(f"{name} 选定的规则已变化 {path} {sorted(missing)}")
                lines.extend(selected[path])
            else:
                lines.extend(source)
        entries = bundles.deduplicate_and_sort(atlas.parse_rule(line, name) for line in lines)
        if not entries:
            raise ValueError(f"空组合 {name}")
        rel = f"Routes/RuleSet/{name}.list"
        outputs[rel] = "".join(check.format_rule(k, v) + "\n" for k, v in entries)
        rows.append(f"| [{name}]({rel}) | {len(entries)} | {spec['description']} | [原文]({atlas.RAW}{rel}) |")
    outputs["ROUTES.md"] = "\n".join(rows) + "\n"
    return outputs
