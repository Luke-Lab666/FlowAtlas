"""Tests for declarative Surge RULE-SET and DOMAIN-SET bundle generation."""
import ipaddress as ip
import re
import unittest
from urllib.parse import unquote

import bundles
import check


def _merge_intervals(nets):
    """Merge sorted [start, end] integer IP intervals to compare exact address-set coverage."""
    intervals = sorted((int(n.network_address), int(n.broadcast_address)) for n in nets)
    merged = []
    for start, end in intervals:
        if merged and start <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1], end))
        else:
            merged.append((start, end))
    return merged


class BundleTests(unittest.TestCase):
    def test_deduplicate_and_absorb(self):
        ordered = bundles.deduplicate_and_sort([
            ("DOMAIN", "sub.example.com"),
            ("DOMAIN", "example.com"),
            ("DOMAIN-SUFFIX", "sub.example.com"),
            ("DOMAIN-SUFFIX", "example.com"),
            ("DOMAIN", "api.other.org"),
            ("DOMAIN", "api.other.org"),
            ("IP-CIDR", "91.108.8.0/22"),
            ("IP-CIDR", "91.108.4.0/22"),
            ("IP-CIDR6", "2001:b28:f23f::/48"),
            ("IP-CIDR6", "2001:b28:f23d::/48"),
        ])
        self.assertEqual(ordered, [
            ("DOMAIN", "api.other.org"),
            ("DOMAIN-SUFFIX", "example.com"),
            ("IP-CIDR", "91.108.4.0/22"),
            ("IP-CIDR", "91.108.8.0/22"),
            ("IP-CIDR6", "2001:b28:f23d::/48"),
            ("IP-CIDR6", "2001:b28:f23f::/48"),
        ])

    def test_ip_cidr_collapse_exact_equivalence(self):
        # Adjacent aligned IPv4 & IPv6 CIDRs must collapse cleanly with identical address-set coverage.
        raw_entries = [
            ("IP-CIDR", "91.108.8.0/22"),
            ("IP-CIDR", "91.108.12.0/22"),
            ("IP-CIDR", "91.108.4.0/22"),
            ("IP-CIDR6", "2001:b28:f23c::/48"),
            ("IP-CIDR6", "2001:b28:f23d::/48"),
        ]
        ordered = bundles.deduplicate_and_sort(raw_entries)
        self.assertEqual(ordered, [
            ("IP-CIDR", "91.108.4.0/22"),
            ("IP-CIDR", "91.108.8.0/21"),
            ("IP-CIDR6", "2001:b28:f23c::/47"),
        ])
        self.assertEqual(
            _merge_intervals(ip.IPv4Network(v) for k, v in raw_entries if k == "IP-CIDR"),
            _merge_intervals(ip.IPv4Network(v) for k, v in ordered if k == "IP-CIDR"),
        )
        self.assertEqual(
            _merge_intervals(ip.IPv6Network(v) for k, v in raw_entries if k == "IP-CIDR6"),
            _merge_intervals(ip.IPv6Network(v) for k, v in ordered if k == "IP-CIDR6"),
        )

        # Verify every IP-containing compiled bundle preserves 100% exact address coverage vs untouched Surge/ sources.
        rules = check.load_rules()
        docs = check.check_sources(rules)
        compiled, _ = bundles.compile_bundles(rules, docs)
        by_file = {}
        for value, (kind, path) in rules.items():
            if value in docs:
                by_file.setdefault(path, []).append((kind, value))

        # Main library Surge/Social/Telegram.list stays untouched (14 raw IP CIDRs).
        tg_raw_ips = [v for k, v in by_file["Surge/Social/Telegram.list"] if k in check.IP_KINDS]
        self.assertEqual(len(tg_raw_ips), 14)

        for item in compiled:
            if not item["has_ip"]:
                continue
            src_entries = [e for path in item["sources"] for e in by_file[path]]
            src_v4 = [ip.IPv4Network(v) for k, v in src_entries if k == "IP-CIDR"]
            src_v6 = [ip.IPv6Network(v) for k, v in src_entries if k == "IP-CIDR6"]
            out_v4 = [ip.IPv4Network(v) for k, v in item["ordered"] if k == "IP-CIDR"]
            out_v6 = [ip.IPv6Network(v) for k, v in item["ordered"] if k == "IP-CIDR6"]
            self.assertEqual(_merge_intervals(src_v4), _merge_intervals(out_v4), item["spec"]["name"])
            self.assertEqual(_merge_intervals(src_v6), _merge_intervals(out_v6), item["spec"]["name"])
            self.assertEqual(sum(n.num_addresses for n in src_v4), sum(n.num_addresses for n in out_v4))
            self.assertEqual(sum(n.num_addresses for n in src_v6), sum(n.num_addresses for n in out_v6))

        by_name = {item["spec"]["name"]: item for item in compiled}
        tg_out_ips = [v for k, v in by_name["Telegram"]["ordered"] if k in check.IP_KINDS]
        self.assertEqual(len(tg_out_ips), 11)
        self.assertEqual(len(by_name["Telegram"]["ordered"]), 15)
        self.assertEqual(len(by_name["Social-Global"]["ordered"]), 92)

    def test_domainset_rendering_and_ip_exclusion(self):
        rules = check.load_rules()
        docs = check.check_sources(rules)
        compiled, outputs = bundles.compile_bundles(rules, docs)
        by_name = {item["spec"]["name"]: item for item in compiled}

        # OpenAI merges ChatGPT + Auth + API + OpenAI and is pure domain.
        openai = by_name["OpenAI"]
        self.assertFalse(openai["has_ip"])
        self.assertIsNotNone(openai["domainset"])
        rs_lines = outputs[openai["ruleset"]].splitlines()
        ds_lines = outputs[openai["domainset"]].splitlines()
        self.assertIn("DOMAIN,api.openai.com", rs_lines)
        self.assertIn("DOMAIN-SUFFIX,auth.openai.com", rs_lines)
        self.assertIn("DOMAIN-SUFFIX,chatgpt.com", rs_lines)
        self.assertIn("api.openai.com", ds_lines)
        self.assertIn(".auth.openai.com", ds_lines)
        self.assertIn(".chatgpt.com", ds_lines)

        # Telegram, Social-Global, Network-DNS contain IP rules and must be RULE-SET only.
        for name in ("Telegram", "Social-Global", "Network-DNS"):
            self.assertTrue(by_name[name]["has_ip"], name)
            self.assertIsNone(by_name[name]["domainset"], name)
            self.assertNotIn(f"Bundles/DomainSet/{name}.list", outputs)

        # Disney merges DisneyPlus + DisneyPlayback + DisneyShared.
        disney_lines = outputs[by_name["Disney"]["ruleset"]].splitlines()
        self.assertIn("DOMAIN-SUFFIX,disneyplus.com", disney_lines)
        self.assertIn("DOMAIN-SUFFIX,disney-plus.net", disney_lines)
        self.assertIn("DOMAIN,disney.api.edge.bamgrid.com", disney_lines)

        # AI-Global and AI-CN should be disjoint.
        ai_global = set(by_name["AI-Global"]["sources"])
        ai_cn = set(by_name["AI-CN"]["sources"])
        self.assertEqual(ai_global & ai_cn, set())
        self.assertIn("Surge/AI/ChatGPT.list", ai_global)
        self.assertIn("Surge/AI/DeepSeek.list", ai_cn)

        # China-Direct includes key domestic categories and newly verified bare apexes / CDNs.
        cn_lines = outputs[by_name["China-Direct"]["ruleset"]].splitlines()
        self.assertIn("DOMAIN,12306.cn", cn_lines)
        self.assertIn("DOMAIN,jd.com", cn_lines)
        self.assertIn("DOMAIN-SUFFIX,360buyimg.com", cn_lines)
        self.assertIn("DOMAIN-SUFFIX,alicdn.com", cn_lines)
        self.assertIn("DOMAIN-SUFFIX,meituan.net", cn_lines)

        # Claude bundle includes Claude Code and SSO domains.
        claude_lines = outputs[by_name["Claude"]["ruleset"]].splitlines()
        self.assertIn("DOMAIN,code.claude.com", claude_lines)
        self.assertIn("DOMAIN,sso.claude.com", claude_lines)
        self.assertIn("DOMAIN,platform.claude.com", claude_lines)

        # Every atomic Surge rule file must be covered by at least one bundle.
        all_files = {path for _, path in rules.values()}
        covered = {path for item in compiled for path in item["sources"]}
        self.assertEqual(all_files - covered, set())

    def test_bundles_catalog_matches_files(self):
        text = (check.ROOT / "BUNDLES.md").read_text(encoding="utf-8")
        urls = re.findall(r"\[原文\]\(" + re.escape(check.RAW) + r"([^)]+)\)", text)
        expected = [
            p.relative_to(check.ROOT).as_posix()
            for sub in ("Bundles/RuleSet", "Bundles/DomainSet")
            for p in (check.ROOT / sub).rglob("*.list")
        ]
        self.assertCountEqual([unquote(u) for u in urls], expected)
