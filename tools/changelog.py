"""每日自动更新的变更日志（第 12 条）：有变化才写，写在 CHANGELOG.md 的自动更新段落。

python3 tools/changelog.py           根据工作区相对 HEAD 的改动追加一行，并打印提交摘要
python3 tools/changelog.py --check   只打印摘要，不写文件
"""
import argparse
import datetime as dt
import json
import subprocess
import sys

import atlas

ROOT = atlas.ROOT
START, END = "<!-- auto -->", "<!-- /auto -->"
KEEP = 90


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout


def changed_files():
    out = git("status", "--porcelain", "--untracked-files=all")
    return sorted({line[3:].split(" -> ")[-1] for line in out.splitlines() if line.strip()})


def rule_delta(path):
    old = git("show", f"HEAD:{path}") if path in git("ls-tree", "-r", "--name-only", "HEAD", path) else ""
    new = (ROOT / path).read_text(encoding="utf-8") if (ROOT / path).exists() else ""
    a, b = set(old.splitlines()), set(new.splitlines())
    return len(b - a), len(a - b)


def content_changed(path):
    """忽略只影响旧地址行号（legacy）的改动。"""
    def strip(text):
        data = json.loads(text) if text else {}
        for r in data.get("rules", []):
            r.pop("legacy", None)
        return data
    try:
        old = git("show", f"HEAD:{path}")
    except subprocess.CalledProcessError:
        old = ""
    new = (ROOT / path).read_text(encoding="utf-8") if (ROOT / path).exists() else ""
    return strip(old) != strip(new)


def summary(files):
    parts = []
    if any(f.startswith("Regions/APNIC/") for f in files):
        serial = json.loads((ROOT / "Regions/APNIC/manifest.json").read_text())["serial"]
        parts.append(f"APNIC {serial}")
    if "sources/services/Social/Telegram.json" in files:
        plus, minus = rule_delta("Surge/Social/Telegram.list")
        parts.append(f"Telegram CIDR（+{plus} −{minus}）")
    if "tools/google_ip.json" in files:
        parts.append("Google-IP")
    if "tools/voice_ip.json" in files:
        parts.append("ChatGPT-Voice-IP")
    if "docs/coverage/coverage.json" in files:
        cov = json.loads((ROOT / "docs/coverage/coverage.json").read_text())["upstreams"]
        parts.append("覆盖矩阵（" + "、".join(f"{k} {v['revision'].split()[0]}" for k, v in cov.items()) + "）")
    other = [f for f in files if f.startswith(("sources/services/", "sources/shared/"))
             and f != "sources/services/Social/Telegram.json" and content_changed(f)]
    if other:
        parts.append(f"服务源文件 {len(other)} 份")
    return parts


def write(parts, today):
    path = ROOT / "CHANGELOG.md"
    text = path.read_text(encoding="utf-8")
    if START not in text:
        head, rest = text.split("\n\n", 1)
        text = f"{head}\n\n## 自动更新\n\n每日同步官方 IP 数据与上游覆盖对照，有变化才发布。\n\n{START}\n{END}\n\n{rest}"
    left, tail = text.split(START)
    body, right = tail.split(END)
    lines = [l for l in body.strip().splitlines() if l.strip()]
    lines.insert(0, f"- {today}：" + "；".join(parts))
    path.write_text(left + START + "\n" + "\n".join(lines[:KEEP]) + "\n" + END + right, encoding="utf-8")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    files = [f for f in changed_files() if f != "CHANGELOG.md"]
    parts = summary(files)
    if not parts:
        print("无数据变化")
        return 1
    if not args.check:
        write(parts, dt.datetime.now(dt.timezone.utc).date().isoformat())
    print(" + ".join(parts))
    return 0


if __name__ == "__main__":
    sys.exit(main())
