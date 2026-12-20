"""Auto-generate Surge .sgmodule files directly from repository rule files (single source of truth)."""
import re
from pathlib import Path
from urllib.parse import quote

import check

PAGES_BASE = "https://luke-lab666.github.io/FlowAtlas/"
MODULE_ROOT = "Modules"
PAGES_MODULES_PREFIX = "modules/"

REGION_NAMES = {
    "CN": "中国大陆",
    "HK": "中国香港",
    "MO": "中国澳门",
    "TW": "中国台湾",
    "JP": "日本",
    "KR": "韩国",
    "SG": "新加坡",
    "AU": "澳大利亚",
}

DEFAULT_ARGUMENTS = "policy:DIRECT"
DEFAULT_ARGUMENTS_DESC = (
    "policy: 替换为你的策略组名（如 PROXY、AI 或 DIRECT），默认 DIRECT 以免引用不存在的策略名报错；"
    "模块规则会排在现有规则前面。"
)
REGION_ARGUMENTS_DESC = (
    "policy: 替换为你的策略组名（如 DIRECT 或 PROXY），默认 DIRECT；"
    "模块规则会排在现有规则前面，地区 IP 请注意 no-resolve 对本地 DNS 解析的影响。"
)


def _single_line(text):
    return " ".join(str(text).split())


def module_rel_path(view, source_path):
    """Map a rule source path to its deterministic repository Modules/ path."""
    if view == "bundles":
        prefix = "Bundles/RuleSet/"
        if not source_path.startswith(prefix) or not source_path.endswith(".list"):
            raise ValueError(f"非法的聚合包路径 {source_path}")
        stem = source_path[len(prefix):-5]
        return f"{MODULE_ROOT}/Bundles/{stem}.sgmodule"
    if view in ("surge", "exact", "specific", "regions"):
        if not source_path.endswith(".list"):
            raise ValueError(f"非法的规则文件路径 {source_path}")
        return f"{MODULE_ROOT}/{source_path[:-5]}.sgmodule"
    raise ValueError(f"未知模块视图 {view}")


def pages_module_url(module_rel):
    prefix = f"{MODULE_ROOT}/"
    if not module_rel.startswith(prefix):
        raise ValueError(f"模块路径必须以 {prefix} 开头: {module_rel}")
    subpath = module_rel[len(prefix):]
    return PAGES_BASE + PAGES_MODULES_PREFIX + quote(subpath)


def raw_module_url(module_rel):
    prefix = f"{MODULE_ROOT}/"
    if not module_rel.startswith(prefix):
        raise ValueError(f"模块路径必须以 {prefix} 开头: {module_rel}")
    return check.RAW + quote(module_rel)


def install_module_url(module_url):
    return f"surge:///install-module?url={quote(module_url, safe='')}"


def load_service_labels(root=check.ROOT):
    sources_path = root / "SOURCES.md"
    if not sources_path.exists():
        raise ValueError("缺少 SOURCES.md，无法解析服务中文名称")
    sources = sources_path.read_text(encoding="utf-8")
    labels = {}
    for label, path in re.findall(r"^\| \[([^\]]+ · [^\]]+)\]\((Surge/[^)]+\.list)\)", sources, re.M):
        labels[path] = label
    if not labels:
        raise ValueError("未能从 SOURCES.md 解析出服务名称映射")
    return labels


def load_specific_meta(root, required_paths):
    spec_path = root / "SPECIFIC.md"
    if not spec_path.exists():
        raise ValueError("缺少 SPECIFIC.md，无法解析细分规则说明")
    meta = {}
    for number, line in enumerate(spec_path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.startswith("| ["):
            continue
        match = re.match(
            r"\| \[([^]]+)\]\((Specific/[^)]+\.list)\) \| \[([^]]+)\]\((Surge/[^)]+\.list)\)",
            line,
        )
        if not match:
            raise ValueError(f"SPECIFIC.md:{number} 细分索引行解析失败: {line}")
        label, spath, parent_label, parent_path = match.groups()
        meta[spath] = {
            "title": label,
            "parentLabel": parent_label,
            "parentPath": parent_path,
        }
    missing = set(required_paths) - set(meta)
    if missing:
        raise ValueError(f"SPECIFIC.md 缺少细分文件记录: {sorted(missing)}")
    return meta


def render_module(name, desc, rule_line, *, comment, arguments_desc=DEFAULT_ARGUMENTS_DESC):
    lines = [
        f"#!name={_single_line(name)}",
        f"#!desc={_single_line(desc)}",
        f"#!arguments={DEFAULT_ARGUMENTS}",
        f"#!arguments-desc={_single_line(arguments_desc)}",
        "",
        "[Rule]",
        f"# {_single_line(comment)}",
        rule_line,
    ]
    return "\n".join(lines) + "\n"


def compile_modules(rules, meta_regions, compiled_bundles, exact_files, *, root=check.ROOT):
    """Compile .sgmodule files for every bundle, atomic rule, exact list, specific list, and region IP list."""
    surge_paths = sorted(p.relative_to(root).as_posix() for p in (root / "Surge").rglob("*.list"))
    specific_paths = sorted(p.relative_to(root).as_posix() for p in (root / "Specific").rglob("*.list"))

    service_labels = load_service_labels(root)
    specific_meta = load_specific_meta(root, specific_paths)

    ip_files = {path for kind, path in rules.values() if kind in check.IP_KINDS}
    outputs = {}

    # 1. Bundles (prefer DOMAIN-SET for pure-domain bundles, RULE-SET when official IPs are included)
    for item in compiled_bundles:
        spec = item["spec"]
        rs_path = item["ruleset"]
        ds_path = item["domainset"]
        mod_rel = module_rel_path("bundles", rs_path)
        if ds_path and not item["has_ip"]:
            target_url = check.RAW + quote(ds_path)
            rule_line = f"DOMAIN-SET,{target_url},{{{{{{policy}}}}}}"
            comment = (
                f"FlowAtlas pure-domain bundle ({spec['name']}): "
                "uses Surge native DOMAIN-SET; rules are inserted before existing rules."
            )
            fmt_note = "纯域名聚合包，采用 Surge 原生 DOMAIN-SET。"
        else:
            target_url = check.RAW + quote(rs_path)
            rule_line = f"RULE-SET,{target_url},{{{{{{policy}}}}}}"
            comment = (
                f"FlowAtlas IP-enabled bundle ({spec['name']}): "
                "uses RULE-SET (first-party service IP rows already include no-resolve)."
            )
            fmt_note = "含第一方官方服务 IP（文件内已带 no-resolve），采用 RULE-SET。"
        desc = (
            f"{spec['description']}。{fmt_note}"
            "启用时请将 policy 改为你自己的策略组名；模块规则会排在现有规则前面。"
        )
        outputs[mod_rel] = render_module(
            f"FlowAtlas - {spec['title']}",
            desc,
            rule_line,
            comment=comment,
        )

    # 2. Surge atomic files (RULE-SET format)
    for rel in surge_paths:
        stem = Path(rel).stem
        title = service_labels.get(rel, stem)
        mod_rel = module_rel_path("surge", rel)
        target_url = check.RAW + quote(rel)
        has_ip = rel in ip_files
        ip_note = "含第一方官方服务 IP（文件内已带 no-resolve）。" if has_ip else ""
        comment = (
            f"FlowAtlas atomic RULE-SET ({rel})"
            + (" with first-party no-resolve service IPs." if has_ip else ".")
        )
        desc = (
            f"主库单服务规则（{rel}）。{ip_note}"
            "启用时请将 policy 改为你自己的策略组名；模块规则会排在现有规则前面。"
        )
        outputs[mod_rel] = render_module(
            f"FlowAtlas - {title}",
            desc,
            f"RULE-SET,{target_url},{{{{{{policy}}}}}}",
            comment=comment,
        )

    # 3. Exact host-only files (DOMAIN-only RULE-SET format)
    for surge_rel in sorted(exact_files):
        rel = f"Exact/{surge_rel[len('Surge/'):]}"
        stem = Path(rel).stem
        title = service_labels.get(surge_rel, stem)
        mod_rel = module_rel_path("exact", rel)
        target_url = check.RAW + quote(rel)
        desc = (
            f"严格单主机精确版（仅 DOMAIN，{rel}）。"
            "启用时请将 policy 改为你自己的策略组名；模块规则会排在现有规则前面。"
        )
        outputs[mod_rel] = render_module(
            f"FlowAtlas 精确版 - {title}",
            desc,
            f"RULE-SET,{target_url},{{{{{{policy}}}}}}",
            comment=f"FlowAtlas exact host-only RULE-SET ({rel}).",
        )

    # 4. Specific sub-service files (DOMAIN-only RULE-SET format)
    for rel in specific_paths:
        info = specific_meta[rel]
        mod_rel = module_rel_path("specific", rel)
        target_url = check.RAW + quote(rel)
        desc = (
            f"从 {info['parentLabel']} 提取的单一业务细分主机（{rel}）。"
            "模块规则天然排在主配置规则之前，启用时请将 policy 改为你自己的策略组名。"
        )
        outputs[mod_rel] = render_module(
            f"FlowAtlas 细分版 - {info['title']}",
            desc,
            f"RULE-SET,{target_url},{{{{{{policy}}}}}}",
            comment=f"FlowAtlas specific sub-service RULE-SET ({rel}); evaluated ahead of main profile rules.",
        )

    # 5. Regions APNIC IP files (with explicit no-resolve semantics & documentation)
    for name in meta_regions["files"]:
        rel = f"Regions/APNIC/{name}"
        cc = name.split("-")[0].split(".")[0]
        if cc not in REGION_NAMES:
            raise ValueError(f"未知地区代码 {cc}")
        cc_label = REGION_NAMES[cc]
        if name.endswith("-IPv4.list"):
            proto = "IPv4"
        elif name.endswith("-IPv6.list"):
            proto = "IPv6"
        else:
            proto = "IPv4+IPv6 合并版"
        mod_rel = module_rel_path("regions", rel)
        target_url = check.RAW + quote(rel)
        if cc == "CN":
            rule_line = f"RULE-SET,{target_url},{{{{{{policy}}}}}}"
            comment = (
                f"APNIC {cc} IP RULE-SET ({rel}): omits no-resolve by default so local DNS can resolve domestic hosts; "
                "append ,no-resolve if you do not want local DNS resolution. Note: module rules run before main profile rules."
            )
            desc = (
                f"APNIC 登记{cc_label}（{cc}）{proto}网段。"
                "默认不加 no-resolve 以便本地 DNS 命中国内 IP 直连（如不想触发本地 DNS 可手动追加 no-resolve）；"
                "注意模块规则会排在主配置规则之前，建议仅按需启用并在启用时设置 policy。"
            )
        else:
            rule_line = f"RULE-SET,{target_url},{{{{{{policy}}}}}},no-resolve"
            comment = (
                f"APNIC {cc} IP RULE-SET ({rel}): appends no-resolve to avoid triggering local DNS lookups "
                "for unresolved domains. Note: module rules run before main profile rules."
            )
            desc = (
                f"APNIC 登记{cc_label}（{cc}）{proto}网段，已附带 no-resolve 避免对未解析域名触发本地 DNS 查询。"
                "注意模块规则会排在主配置规则之前，启用时请将 policy 改为你自己的策略组名。"
            )
        outputs[mod_rel] = render_module(
            f"FlowAtlas 地区 IP - {cc_label} {proto}",
            desc,
            rule_line,
            comment=comment,
            arguments_desc=REGION_ARGUMENTS_DESC,
        )

    return outputs
