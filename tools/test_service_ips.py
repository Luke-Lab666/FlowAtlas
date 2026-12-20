"""Tests for service-level official IP rules, DoH lookup, multi-RIR regions, and source parsing."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import audit
import check
import dns_report
import regions
import service_ips


class ServiceIPTests(unittest.TestCase):
    def test_telegram_and_dns_ips_in_main_rules(self):
        rules = check.load_rules()
        self.assertEqual(list(audit.matches_ip("149.154.167.50", rules)), ["Surge/Social/Telegram.list"])
        self.assertEqual(list(audit.matches_ip("2001:b28:f23d::1", rules)), ["Surge/Social/Telegram.list"])
        self.assertEqual(list(audit.matches_ip("17.57.144.27", rules)), ["Surge/Apple/Push.list"])
        self.assertEqual(list(audit.matches_ip("17.188.143.157", rules)), ["Surge/Apple/Push.list"])
        self.assertEqual(list(audit.matches_ip("2620:149:a44::1", rules)), ["Surge/Apple/Push.list"])
        self.assertEqual(list(audit.matches_ip("2403:300:a42::1", rules)), ["Surge/Apple/Push.list"])
        self.assertEqual(list(audit.matches_ip("2a01:b740:a42::1", rules)), ["Surge/Apple/Push.list"])
        self.assertEqual(list(audit.matches_ip("1.1.1.1", rules)), ["Surge/Network/CloudflareDNS.list"])
        self.assertEqual(list(audit.matches_ip("8.8.8.8", rules)), ["Surge/Network/GoogleDNS.list"])
        self.assertEqual(list(audit.matches_ip("223.5.5.5", rules)), ["Surge/Network/AliDNS.list"])
        self.assertEqual(list(audit.matches_ip("9.9.9.9", rules)), ["Surge/Network/Quad9.list"])
        self.assertEqual(list(audit.matches_ip("94.140.14.14", rules)), ["Surge/Network/AdGuardDNS.list"])
        self.assertEqual(list(audit.matches_ip("2a10:50c0::ad1:ff", rules)), ["Surge/Network/AdGuardDNS.list"])
        self.assertEqual(list(audit.matches_ip("2001:4860:4860::6464", rules)), ["Surge/Network/GoogleDNS.list"])
        self.assertEqual(list(audit.matches_ip("192.0.2.1", rules)), [])

    def test_bare_apex_and_gap_additions(self):
        rules = check.load_rules()
        for host, expected in (
            ("google.com", "Surge/Google/Search.list"),
            ("apple.com", "Surge/Apple/AppleCore.list"),
            ("amazon.com", "Surge/Shopping/Amazon.list"),
            ("baidu.com", "Surge/China/Baidu.list"),
            ("jd.com", "Surge/Shopping/JD.list"),
            ("img14.360buyimg.com", "Surge/Shopping/JD.list"),
            ("g.alicdn.com", "Surge/China/AlibabaCDN.list"),
            ("p0.meituan.net", "Surge/China/Meituan.list"),
            ("us-east-1.console.aws.amazon.com", "Surge/Cloud/AWS.list"),
            ("login.oci.oraclecloud.com", "Surge/Cloud/OracleCloud.list"),
            ("ai.google.dev", "Surge/AI/Gemini.list"),
            ("account.proton.me", "Surge/Productivity/ProtonMail.list"),
            ("one.one.one.one", "Surge/Network/CloudflareDNS.list"),
            ("init-p01md.apple.com", "Surge/Apple/Push.list"),
            ("1.courier-push-apple.com.akadns.net", "Surge/Apple/Push.list"),
            ("api-vs.push-apple.com.akadns.net", "Surge/Apple/Push.list"),
        ):
            self.assertEqual(list(audit.matches(host, rules)), [expected], host)

    def test_reject_bad_service_ip_rules(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(check, "ROOT", Path(tmp)):
            folder = Path(tmp) / "Surge"
            folder.mkdir()
            (folder / "A.list").write_text("IP-CIDR,91.108.4.0/22,no-resolve\n", encoding="utf-8")
            self.assertIn("91.108.4.0/22", check.load_rules())
            for bad in (
                "IP-CIDR,91.108.4.0/22\n",          # missing no-resolve
                "IP-CIDR,192.168.1.0/24,no-resolve\n",  # private range
                "IP-CIDR,91.108.4.1/22,no-resolve\n",   # non-canonical host bits
                "IP-CIDR6,91.108.8.0/22,no-resolve\n",  # wrong family
                "IP-CIDR,91.108.5.0/24,no-resolve\n",   # overlaps A.list
            ):
                (folder / "B.list").write_text(bad, encoding="utf-8")
                with self.assertRaises(ValueError, msg=bad):
                    check.load_rules()

    def test_service_ip_parser(self):
        raw = b"# Telegram\n149.154.160.0/20\n91.108.4.0/22\n2001:b28:f23d::/48\n"
        self.assertEqual(service_ips.parse_cidrs(raw), [
            "IP-CIDR,91.108.4.0/22,no-resolve",
            "IP-CIDR,149.154.160.0/20,no-resolve",
            "IP-CIDR6,2001:b28:f23d::/48,no-resolve",
        ])
        with self.assertRaises(ValueError):
            service_ips.parse_cidrs(b"91.108.4.0/22\n91.108.5.0/24\n")

    def test_sync_sources_text_updates_exact_cidr_row(self):
        sample = (
            "| [Social/Telegram](Surge/Social/Telegram.list) | `*.t.me` | [t.me](https://t.me) | 入口 |\n"
            "| [Social/Telegram](Surge/Social/Telegram.list) | `91.108.4.0/22` | [core.telegram.org](https://core.telegram.org/resources/cidr.txt) | 清单 |\n"
        )
        updated = service_ips.sync_sources_text(
            sample,
            "Surge/Social/Telegram.list",
            "https://core.telegram.org/resources/cidr.txt",
            ["IP-CIDR,91.108.4.0/22,no-resolve", "IP-CIDR6,2001:b28:f23d::/48,no-resolve"],
        )
        self.assertIn("`91.108.4.0/22`、`2001:b28:f23d::/48`", updated)
        self.assertIn("`*.t.me`", updated)
        with self.assertRaises(ValueError):
            service_ips.sync_sources_text(sample, "Surge/Social/Missing.list", "https://core.telegram.org/resources/cidr.txt", ["IP-CIDR,1.1.1.1/32,no-resolve"])

    def test_sources_subheading_keeps_section_reference(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(check, "ROOT", Path(tmp)):
            (Path(tmp) / "SOURCES.md").write_text(
                "## [Official](https://example.org/)\n"
                "### SubGroup\n"
                "| [A](Surge/A.list) | `a.example.org`、`1.1.1.1/32` |\n",
                encoding="utf-8",
            )
            rules = {
                "a.example.org": ("DOMAIN", "Surge/A.list"),
                "1.1.1.1/32": ("IP-CIDR", "Surge/A.list"),
            }
            self.assertEqual(check.check_sources(rules), {"a.example.org", "1.1.1.1/32"})

    def test_doh_lookup_distinguishes_live_zone_and_nxdomain(self):
        def fake_doh(endpoint, host, qtype, timeout=8):
            if host == "live.example" and qtype == "A":
                return {"Status": 0, "Answer": [{"type": 1, "data": "93.184.216.34"}]}
            if host == "apexless.example":
                if qtype in ("A", "AAAA"):
                    return {"Status": 0}
                return {"Status": 0, "Answer": [{"type": 6, "name": host + ".", "data": "ns1.example."}]}
            return {"Status": 3}

        with patch.object(dns_report, "doh_query", side_effect=fake_doh), patch("time.sleep"):
            self.assertEqual(dns_report.lookup_doh(("live.example", ("DOMAIN", "p")))[-1], "已解析")
            self.assertEqual(dns_report.lookup_doh(("apexless.example", ("DOMAIN-SUFFIX", "p")))[-1], "根域无记录(活区)")
            self.assertEqual(dns_report.lookup_doh(("dead.example", ("DOMAIN-SUFFIX", "p")))[-1], "后缀NXDOMAIN")
            self.assertEqual(dns_report.lookup_doh(("dead.example", ("DOMAIN", "p")))[-1], "主机NXDOMAIN")

    def test_multi_rir_parse_arin_and_ripe(self):
        arin_raw = (
            b"2.3|arin|1797688822887|2|19971222|20261220|-0500\n"
            b"arin|*|ipv4|*|1|summary\n"
            b"arin|*|ipv6|*|1|summary\n"
            b"arin|US|ipv4|8.8.8.0|256|20200101|allocated|opaque-id-1\n"
            b"arin|US|ipv6|2600::|32|20200101|allocated|opaque-id-2\n"
        )
        files = regions.generate(arin_raw, registry="arin", codes=("US",))
        self.assertEqual(files["US-IPv4.list"], b"IP-CIDR,8.8.8.0/24\n")
        self.assertEqual(files["US-IPv6.list"], b"IP-CIDR6,2600::/32\n")
        self.assertEqual(files["US.list"], b"IP-CIDR,8.8.8.0/24\nIP-CIDR6,2600::/32\n")
