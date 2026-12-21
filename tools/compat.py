"""旧 URL 兼容核对（第 12、13 条）：v3.0.0 发布的 888 个规则 URL 永久保留相同命中。

python3 tools/compat.py            核对当前文件与冻结指纹
python3 tools/compat.py --freeze   重新冻结（只允许在用户批准后执行）

非数据源文件必须逐字节不变；官方 IP 数据源文件（APNIC、Telegram、Google、ChatGPT 语音）
只允许 IP 行随上游变化，域名行必须逐字节不变。
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "sources/compat/legacy-manifest.json"
BASELINE = "v3.0.0（6c87f87）"
LEGACY_DIRS = ("Surge", "Specific", "Bundles", "Regions/APNIC")
FEEDS = {
    "Surge/Social/Telegram.list": "Telegram 官方 CIDR",
    "Bundles/RuleSet/Telegram.list": "Telegram 官方 CIDR",
    "Bundles/RuleSet/Telegram-IP.list": "Telegram 官方 CIDR",
    "Bundles/RuleSet/Social-Global.list": "Telegram 官方 CIDR",
    "Bundles/RuleSet/Google-IP.list": "Google 官方 IP 范围",
    "Bundles/RuleSet/ChatGPT-Voice-IP.list": "OpenAI 官方语音地址",
}


def is_feed(rel):
    return rel.startswith("Regions/APNIC/") or rel in FEEDS


def digest(lines):
    return hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest()


def fingerprint(rel, text):
    lines = text.splitlines()
    if is_feed(rel):
        return {"feed": True, "domains": digest([l for l in lines if not l.startswith("IP-CIDR")])}
    return {"sha256": hashlib.sha256(text.encode("utf-8")).hexdigest()}


def current_files(root=ROOT):
    out = {}
    for d in LEGACY_DIRS:
        for path in sorted((root / d).rglob("*.list")):
            out[path.relative_to(root).as_posix()] = path.read_text(encoding="utf-8")
    return out


def verify(root=ROOT):
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))["files"]
    files = current_files(root)
    problems = []
    for rel, expect in manifest.items():
        if rel not in files:
            problems.append(f"旧 URL 文件缺失 {rel}")
            continue
        got = fingerprint(rel, files[rel])
        if got != expect:
            problems.append(f"旧 URL 命中改变 {rel}" + ("（域名行变化）" if expect.get("feed") else ""))
        elif expect.get("feed") and not any(l.startswith("IP-CIDR") for l in files[rel].splitlines()):
            if rel.startswith("Regions/") or rel in FEEDS:
                problems.append(f"数据源文件没有 IP 行 {rel}")
    return manifest, problems


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--freeze", action="store_true")
    args = parser.parse_args()
    if args.freeze:
        files = current_files()
        data = {"baseline": BASELINE, "note": "旧 URL 指纹；只有用户批准后才能重新冻结（第 12 条）",
                "files": {rel: fingerprint(rel, text) for rel, text in files.items()}}
        MANIFEST.write_text(json.dumps(data, ensure_ascii=False, indent=1, sort_keys=False) + "\n", encoding="utf-8")
        print(f"已冻结 {len(files)} 个旧 URL")
        return 0
    manifest, problems = verify()
    for p in problems:
        print(p, file=sys.stderr)
    print(f"旧 URL {len(manifest)} 个，{len(manifest) - len(problems)} 个命中不变")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
