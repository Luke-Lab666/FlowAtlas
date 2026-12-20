"""Tests for declarative Surge RULE-SET and DOMAIN-SET bundle generation."""
import re
import unittest
from urllib.parse import unquote

import bundles
import check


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
