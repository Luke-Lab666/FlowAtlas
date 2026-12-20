"""Check published catalog rows offline and optionally compare every raw response."""
import argparse
import csv
import hashlib
import re
import time
from concurrent.futures import ThreadPoolExecutor
from http.client import HTTPException
from pathlib import Path
from urllib.parse import quote, unquote
from urllib.request import HTTPRedirectHandler, build_opener

from check import ROOT, RAW

CATALOGS = {"CATALOG.md": ("Surge", "Regions"), "EXACT.md": ("Exact",),
            "SPECIFIC.md": ("Specific",)}


def index(root=ROOT):
    links = {}
    for doc, folders in CATALOGS.items():
        expected = {p.relative_to(root).as_posix() for folder in folders
                    for p in (root / folder).rglob("*.list")}
        for number, line in enumerate((root / doc).read_text(encoding="utf-8").splitlines(), 1):
            if not line.startswith("| [") and "[原文](" not in line:
                continue
            row = re.fullmatch(r"\| \[[^]]+\]\(([^)]+)\) \| .* \| \[原文\]\(([^)]+)\) \|", line)
            if not row or line.count("[原文](") != 1:
                raise ValueError(f"{doc}:{number} 目录行格式错误")
            name = unquote(row[1])
            if name not in expected or row[1] != quote(name) or row[2] != RAW + quote(name):
                raise ValueError(f"{doc}:{number} 文件或原文链接错误、重复 {name}")
            expected.remove(name)
            data = (root / name).read_bytes()
            if not data.endswith(b"\n") or b"\r" in data or not data.isascii():
                raise ValueError(f"{name} 需要无 BOM 的 ASCII 文本及 LF 行尾")
            links[name] = row[2]
        if expected:
            raise ValueError(f"{doc} 漏列 {sorted(expected)}")
    if not links:
        raise ValueError("未找到订阅链接")
    return links


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def compare(item):
    name, url = item
    data = (ROOT / name).read_bytes()
    opener = build_opener(NoRedirect)
    for delay in (0, 2, 5):
        if delay:
            time.sleep(delay)
        try:
            with opener.open(url, timeout=15) as response:
                if response.status == 200 and response.read(len(data) + 1) == data:
                    status = "一致"
                    break
                status = f"HTTP {response.status} 状态或内容不符"
        except (OSError, HTTPException) as error:
            status = str(error)
    return name, url, hashlib.sha256(data).hexdigest(), status


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--online", action="store_true", help="逐个下载 main 分支原文并比对")
    parser.add_argument("--csv", type=Path, help="保存在线核对结果")
    args = parser.parse_args()
    if args.csv and not args.online:
        parser.error("--csv 需要 --online")
    links = index()
    print(f"目录与规则文件一致，共 {len(links)} 个原文链接", flush=True)
    if not args.online:
        return
    rows = []
    with ThreadPoolExecutor(8) as pool:
        for row in pool.map(compare, links.items()):
            rows.append(row)
            if row[-1] != "一致":
                print(row[0], row[-1], flush=True)
            if len(rows) % 200 == 0:
                print(f"已核对 {len(rows)}/{len(links)}", flush=True)
    if args.csv:
        with args.csv.open("w", encoding="utf-8-sig", newline="") as output:
            writer = csv.writer(output)
            writer.writerow(["文件", "原文链接", "本地 SHA-256", "结果"])
            writer.writerows(rows)
    failed = sum(row[-1] != "一致" for row in rows)
    print(f"在线核对 {len(rows)} 份，一致 {len(rows) - failed} 份，异常 {failed} 份")
    if failed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
