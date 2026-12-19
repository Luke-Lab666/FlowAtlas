import ipaddress as ip
import re
import socket
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from urllib.parse import unquote
from zipfile import ZipFile

import build
import check
import dns_report
import regions


class DomainTests(unittest.TestCase):
    def test_matching(self):
        rules = check.load_rules()

        def match(name):
            return [file for host, (kind, file) in rules.items()
                    if name == host or (kind == "DOMAIN-SUFFIX" and name.endswith("." + host))]

        cases = {
            "www.amazon.com": "Shopping/Amazon",
            "aws.amazon.com": "Cloud/AWS",
            "www.cloudflare.com": "Cloud/Cloudflare",
            "speed.cloudflare.com": "SpeedTest/Cloudflare",
            "cloud.baidu.com": "Cloud/BaiduCloud",
            "map.baidu.com": "China/BaiduMaps",
            "pay.wechatpay.cn": "Finance/WeChatPay",
            "pay.weixin.qq.com": "Social/WeChat",
            "www.icbc.com.cn": "Finance/ICBC",
            "www.pinduoduo.com": "Shopping/Pinduoduo",
            "www.jetbrains.net": "Developer/JetBrains",
            "b23.tv": "Media/Bilibili",
            "tidalhifi.com": "Media/Tidal",
            "chatgpt.com": "AI/ChatGPT",
            "ws.chatgpt.com": "AI/ChatGPT",
            "api.openai.com": "AI/OpenAI-API",
            "cdn.files.1drv.com": "Microsoft/OneDrive",
            "video.bsky.app": "Social/Bluesky",
            "prod-static.disney-plus.net": "Media/DisneyShared",
            "checkout.steampowered.com": "Game/SteamStore",
            "avatars.fastly.steamstatic.com": "Game/SteamCommunity",
        }
        for name, path in cases.items():
            self.assertEqual(match(name), ["Surge/" + path + ".list"])
        for name in ("www.icbc.com", "www.pdd.com", "tenant.amazonaws.com",
                     "test.b23.tv", "test.jetbrains.net", "test.tidalhifi.com",
                     "examplechatgpt.com", "chatgpt.com.example", "x.api.openai.com",
                     "example.1drv.com", "bsky.video", "unrelated.googleapis.com"):
            self.assertEqual(match(name), [])

    def test_reject_bad_input(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(check, "ROOT", Path(tmp)):
            folder = Path(tmp) / "Surge"
            folder.mkdir()
            (folder / "A.list").write_text("DOMAIN-SUFFIX,example.org\n")
            for bad in ("", "DOMAIN-SUFFIX,example.org", "DOMAIN,www.example.org",
                        "DOMAIN,invalid..example", "DOMAIN,other.org,policy"):
                (folder / "B.list").write_text(bad)
                with self.assertRaises(ValueError):
                    check.load_rules()

    def test_no_address_does_not_mean_dead_suffix(self):
        with patch.object(socket, "getaddrinfo", side_effect=socket.gaierror(socket.EAI_NONAME, "")), \
                patch("time.sleep"):
            for kind, expected in (("DOMAIN", "主机无记录"), ("DOMAIN-SUFFIX", "根域无记录")):
                self.assertEqual(dns_report.lookup(("example.org", (kind, "test")))[-1], expected)

    def test_catalog_links(self):
        text = (check.ROOT / "CATALOG.md").read_text(encoding="utf-8")
        urls = re.findall(r"\[原文\]\(https://raw\.githubusercontent\.com/Luke-Lab666/FlowAtlas/main/([^)]+)\)", text)
        expected = {p.relative_to(check.ROOT).as_posix()
                    for folder in ("Surge", "Regions")
                    for p in (check.ROOT / folder).rglob("*.list")}
        self.assertCountEqual([unquote(url) for url in urls], expected)

    def test_archives(self):
        rules = check.load_rules()
        docs = check.check_sources(rules)
        pending = check.check_pending(rules, docs)
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp)
            build.export(dest, rules, docs)
            for name, hosts in (("Rules", set(rules)), ("Sourced", docs)):
                with ZipFile(dest / f"Surge-{name}.zip") as z:
                    actual = {line.split(",")[1] for p in z.namelist()
                              for line in z.read(p).decode().splitlines()}
                    self.assertEqual(actual, hosts)
            self.assertEqual(set(rules) - docs, pending)


class RegionTests(unittest.TestCase):
    def test_arbitrary_ipv4_count(self):
        nets = regions.ranges("ipv4", "1.0.0.1", "7")
        self.assertEqual([str(n) for n in nets], ["1.0.0.1/32", "1.0.0.2/31", "1.0.0.4/30"])

    def test_ipv6_prefix(self):
        self.assertEqual(regions.ranges("ipv6", "2400::", "32"), [ip.ip_network("2400::/32")])
        with self.assertRaises(ValueError):
            regions.ranges("ipv6", "2400::1", "32")

    def test_overlap_and_adjacent(self):
        a = ip.ip_network("1.0.0.0/24")
        for b in (a, ip.ip_network("1.0.0.128/25")):
            with self.assertRaises(ValueError):
                regions.check_networks([(a, "CN"), (b, "JP")])
        regions.check_networks([(a, "CN"), (ip.ip_network("1.0.1.0/24"), "JP")])

    def test_truncated(self):
        with self.assertRaises(ValueError):
            regions.parse(b"2|apnic|20240101|1|19830613|20240101|+1000\napnic|*|ipv4|*|1|summary\n")

    def test_generated_snapshot(self):
        raw = b"""2|apnic|20240101|3|19830613|20240101|+1000
apnic|*|ipv4|*|2|summary
apnic|*|ipv6|*|1|summary
apnic|CN|ipv4|1.0.0.0|128|20240101|allocated
apnic|CN|ipv4|1.0.0.128|128|20240101|assigned
apnic|CN|ipv6|2400::|32|20240101|allocated
"""
        with patch.object(regions, "CODES", ("CN",)), tempfile.TemporaryDirectory() as tmp:
            files = regions.generate(raw)
            self.assertEqual(files["CN-IPv4.list"], b"IP-CIDR,1.0.0.0/24\n")
            self.assertEqual(files["CN-IPv6.list"], b"IP-CIDR6,2400::/32\n")
            for name, content in files.items():
                (Path(tmp) / name).write_bytes(content)
            regions.check(Path(tmp))
            (Path(tmp) / "CN-IPv4.list").write_bytes(b"")
            with self.assertRaises(ValueError):
                regions.check(Path(tmp))
