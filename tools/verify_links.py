"""Check published catalog rows offline and optionally compare every raw response."""
import argparse
import csv
import hashlib
import http.client
import re
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from http.client import HTTPException
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener, getproxies, proxy_bypass

from check import ROOT, RAW

CATALOGS = {
    "ROUTES.md": ("Routes",),
    "RULES.md": ("Rules", "Scenes"),
    "CATALOG.md": ("Surge", "Regions"),
    "SPECIFIC.md": ("Specific",),
    "BUNDLES.md": ("Bundles/RuleSet", "Bundles/DomainSet"),
}
USER_AGENT = "FlowAtlas/4.0 (+https://github.com/Luke-Lab666/FlowAtlas)"
_THREAD_LOCAL = threading.local()


def _parse_standard_row(doc, number, line, expected):
    row = re.fullmatch(r"\| \[[^]]+\]\(([^)]+)\) \| .* \| \[原文\]\(([^)]+)\) \|", line)
    if not row or line.count("[原文](") != 1:
        raise ValueError(f"{doc}:{number} 目录行格式错误")
    return [(row[1], row[2])]


def _parse_bundle_row(doc, number, line, expected):
    pairs = re.findall(r"\[[^]]+\]\((Bundles/(?:RuleSet|DomainSet)/[^)]+\.list)\) · \[原文\]\(([^)]+)\)", line)
    if not pairs or len(pairs) != line.count("[原文]("):
        raise ValueError(f"{doc}:{number} 聚合目录行格式错误")
    return pairs


def index(root=ROOT):
    links = {}
    for doc, folders in CATALOGS.items():
        expected = {
            p.relative_to(root).as_posix()
            for folder in folders
            if (root / folder).exists()
            for p in (root / folder).rglob("*.list")
        }
        doc_path = root / doc
        if not doc_path.exists():
            if expected:
                raise ValueError(f"缺少目录文件 {doc}")
            continue
        parser = _parse_bundle_row if doc == "BUNDLES.md" else _parse_standard_row
        for number, line in enumerate(doc_path.read_text(encoding="utf-8").splitlines(), 1):
            if not line.startswith("| ") or "[原文](" not in line:
                if line.startswith("| [") and doc != "BUNDLES.md":
                    raise ValueError(f"{doc}:{number} 目录行格式错误")
                continue
            for rel_encoded, raw_url in parser(doc, number, line, expected):
                name = unquote(rel_encoded)
                if name not in expected or rel_encoded != quote(name) or raw_url != RAW + quote(name):
                    raise ValueError(f"{doc}:{number} 文件或原文链接错误、重复 {name}")
                expected.remove(name)
                data = (root / name).read_bytes()
                if not data.endswith(b"\n") or b"\r" in data or not data.isascii():
                    raise ValueError(f"{name} 需要无 BOM 的 ASCII 文本及 LF 行尾")
                links[name] = raw_url
        if expected:
            raise ValueError(f"{doc} 漏列 {sorted(expected)}")
    if not links:
        raise ValueError("未找到订阅链接")
    return links


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def _get_conn(host, port):
    pool = getattr(_THREAD_LOCAL, "conns", None)
    if pool is None:
        pool = {}
        _THREAD_LOCAL.conns = pool
    key = (host, port)
    conn = pool.get(key)
    if conn is None:
        conn = http.client.HTTPSConnection(host, port, timeout=15)
        pool[key] = conn
    return conn, pool, key


def fetch_raw(url, limit):
    """Fetch via persistent HTTPSConnection when available (no redirects)."""
    parts = urlsplit(url)
    host = parts.hostname
    if getproxies().get("https") and not proxy_bypass(host):
        opener = build_opener(NoRedirect)
        req = Request(url, headers={"User-Agent": USER_AGENT})
        with opener.open(req, timeout=15) as response:
            return response.status, response.read(limit)
    port = parts.port or 443
    target = parts.path + (f"?{parts.query}" if parts.query else "")
    conn, pool, key = _get_conn(host, port)
    try:
        conn.request("GET", target, headers={"User-Agent": USER_AGENT, "Connection": "keep-alive"})
        response = conn.getresponse()
        body = response.read(limit)
        # Drain any trailing unread byte cleanly before reusing the connection.
        if response.read(1):
            conn.close()
            pool.pop(key, None)
        return response.status, body
    except (OSError, HTTPException):
        conn.close()
        pool.pop(key, None)
        raise


def compare(item):
    name, url = item
    data = (ROOT / name).read_bytes()
    for delay in (0, 2, 5):
        if delay:
            time.sleep(delay)
        try:
            status_code, body = fetch_raw(url, len(data) + 1)
            if status_code == 200 and body == data:
                status = "一致"
                break
            status = f"HTTP {status_code} 状态或内容不符"
        except (OSError, HTTPException) as error:
            status = str(error)
    return name, url, hashlib.sha256(data).hexdigest(), status


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--pages", action="store_true", help="在线核对 Pages 镜像")
    parser.add_argument("--online", action="store_true", help="逐个下载 main 分支原文并比对")
    parser.add_argument("--csv", type=Path, help="保存在线核对结果")
    args = parser.parse_args()
    if args.pages:
        from build_pages import pages_list_url
        args.online = True
    if args.csv and not args.online:
        parser.error("--csv 需要 --online")
    links = index()
    print(f"目录与规则文件一致，共 {len(links)} 个原文链接", flush=True)
    if not args.online:
        return
    if args.pages:
        links = {name: pages_list_url(name) for name in links}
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
