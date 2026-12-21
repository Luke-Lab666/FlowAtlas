"""Tests for declarative Surge RULE-SET and DOMAIN-SET bundle generation."""
import ipaddress as ip
import json
import re
import tempfile
import unittest
from pathlib import Path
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

        # Main library Surge/Social/Telegram.list stays uncollapsed with canonical IP CIDRs.
        tg_raw_ips = [v for k, v in by_file["Surge/Social/Telegram.list"] if k in check.IP_KINDS]
        self.assertGreaterEqual(len(tg_raw_ips), 10)

        for item in compiled:
            if not item["has_ip"]:
                continue
            if item.get("feed"):
                self.assertIn(item["spec"]["name"], {"Google-IP", "ChatGPT-Voice-IP"})
                continue  # dedicated partition tests in test_upgrade.py
            src_entries = [e for path in item["sources"] for e in by_file[path]]
            src_v4 = [ip.IPv4Network(v) for k, v in src_entries if k == "IP-CIDR"]
            src_v6 = [ip.IPv6Network(v) for k, v in src_entries if k == "IP-CIDR6"]
            out_v4 = [ip.IPv4Network(v) for k, v in item["ordered"] if k == "IP-CIDR"]
            out_v6 = [ip.IPv6Network(v) for k, v in item["ordered"] if k == "IP-CIDR6"]
            self.assertEqual(_merge_intervals(src_v4), _merge_intervals(out_v4), item["spec"]["name"])
            self.assertEqual(_merge_intervals(src_v6), _merge_intervals(out_v6), item["spec"]["name"])
            self.assertEqual(sum(n.num_addresses for n in src_v4), sum(n.num_addresses for n in out_v4))
            self.assertEqual(sum(n.num_addresses for n in src_v6), sum(n.num_addresses for n in out_v6))
            # Output CIDRs must be maximally collapsed (idempotent under collapse_addresses).
            self.assertEqual(out_v4, list(ip.collapse_addresses(out_v4)), item["spec"]["name"])
            self.assertEqual(out_v6, list(ip.collapse_addresses(out_v6)), item["spec"]["name"])

        by_name = {item["spec"]["name"]: item for item in compiled}
        tg_out_ips = [v for k, v in by_name["Telegram"]["ordered"] if k in check.IP_KINDS]
        sg_out_ips = [v for k, v in by_name["Social-Global"]["ordered"] if k in check.IP_KINDS]
        self.assertEqual(tg_out_ips, sg_out_ips)
        self.assertLessEqual(len(tg_out_ips), len(tg_raw_ips))
        # Synthetic collapse check for adjacent Telegram-like /22 blocks
        collapsed = bundles.deduplicate_and_sort([
            ("IP-CIDR", "91.108.4.0/22"),
            ("IP-CIDR", "91.108.8.0/22"),
            ("IP-CIDR", "91.108.12.0/22"),
            ("IP-CIDR", "91.108.16.0/22"),
            ("IP-CIDR", "91.108.20.0/22"),
        ])
        self.assertEqual(
            collapsed,
            [
                ("IP-CIDR", "91.108.4.0/22"),
                ("IP-CIDR", "91.108.8.0/21"),
                ("IP-CIDR", "91.108.16.0/21"),
            ],
        )

    def test_domainset_rendering_and_ip_exclusion(self):
        rules = check.load_rules()
        docs = check.check_sources(rules)
        compiled, outputs = bundles.compile_bundles(rules, docs)
        by_name = {item["spec"]["name"]: item for item in compiled}

        # OpenAI merges ChatGPT + Auth + API + OpenAI, promotes openai.com, and is pure domain.
        openai = by_name["OpenAI"]
        self.assertFalse(openai["has_ip"])
        self.assertIsNotNone(openai["domainset"])
        rs_lines = outputs[openai["ruleset"]].splitlines()
        ds_lines = outputs[openai["domainset"]].splitlines()
        self.assertIn("DOMAIN-SUFFIX,openai.com", rs_lines)
        self.assertIn("DOMAIN-SUFFIX,chatgpt.com", rs_lines)
        self.assertIn(".openai.com", ds_lines)
        self.assertIn(".chatgpt.com", ds_lines)

        # Apple, Telegram, Social-Global, Network-DNS contain IP rules and must be RULE-SET only.
        for name in ("Apple", "Telegram", "Social-Global", "Network-DNS"):
            self.assertTrue(by_name[name]["has_ip"], name)
            self.assertIsNone(by_name[name]["domainset"], name)
            self.assertNotIn(f"Bundles/DomainSet/{name}.list", outputs)

        # Apple bundle promotes apple.com/cdn-apple.com and keeps APNs CNAME targets and official IPv4/IPv6 ranges.
        apple_lines = outputs[by_name["Apple"]["ruleset"]].splitlines()
        self.assertIn("DOMAIN-SUFFIX,apple.com", apple_lines)
        self.assertIn("DOMAIN-SUFFIX,cdn-apple.com", apple_lines)
        self.assertIn("DOMAIN-SUFFIX,courier-push-apple.com.akadns.net", apple_lines)
        self.assertIn("DOMAIN-SUFFIX,push-apple.com.akadns.net", apple_lines)
        self.assertIn("IP-CIDR,17.57.144.0/22,no-resolve", apple_lines)
        self.assertIn("IP-CIDR6,2620:149:a44::/48,no-resolve", apple_lines)

        # Google and Microsoft promote first-party split roots while keeping pure DOMAIN-SET and multi-tenant safety.
        google_rs = outputs[by_name["Google"]["ruleset"]].splitlines()
        for suf in ("google.com", "googleapis.com", "gstatic.com", "ggpht.com", "googleusercontent.com", "goo.gl", "google.cl", "widevine.com"):
            self.assertIn(f"DOMAIN-SUFFIX,{suf}", google_rs)
        self.assertIsNotNone(by_name["Google"]["domainset"])
        self.assertNotIn("DOMAIN-SUFFIX,google.cn", google_rs)

        ms_rs = outputs[by_name["Microsoft"]["ruleset"]].splitlines()
        for suf in ("microsoft.com", "live.com", "office.com", "windows.com", "cloud.microsoft"):
            self.assertIn(f"DOMAIN-SUFFIX,{suf}", ms_rs)
        self.assertNotIn("DOMAIN-SUFFIX,windows.net", ms_rs)
        self.assertNotIn("DOMAIN-SUFFIX,trafficmanager.net", ms_rs)
        self.assertIsNotNone(by_name["Microsoft"]["domainset"])

        # Promote guardrails: reject forbidden multi-tenant roots and undocumented suffixes.
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "sources/compat").mkdir(parents=True)
            (root / "sources/compat/bundles.json").write_text(json.dumps([{
                "name": "Bad", "group": "ecosystem", "title": "Bad", "description": "Bad",
                "includes": ["Surge/A.list"], "promote_suffixes": ["windows.net"],
            }]), encoding="utf-8")
            with self.assertRaises(ValueError):
                bundles.load_manifest(root=root)

            (root / "sources/compat/bundles.json").write_text(json.dumps([{
                "name": "Undoc", "group": "ecosystem", "title": "Undoc", "description": "Undoc",
                "includes": ["Surge/A.list"], "promote_suffixes": ["other.example"],
            }]), encoding="utf-8")
            with self.assertRaises(ValueError):
                bundles.compile_bundles(
                    {"a.test.example": ("DOMAIN", "Surge/A.list")},
                    {"a.test.example"},
                    root=root,
                )

        # Disney merges DisneyPlus + DisneyPlayback + DisneyShared.
        disney_lines = outputs[by_name["Disney"]["ruleset"]].splitlines()
        self.assertIn("DOMAIN-SUFFIX,disneyplus.com", disney_lines)
        self.assertIn("DOMAIN-SUFFIX,disney-plus.net", disney_lines)
        self.assertIn("DOMAIN-SUFFIX,bamgrid.com", disney_lines)
        self.assertIn("DOMAIN-SUFFIX,dssott.com", disney_lines)

        # AI-Global and AI-CN should be disjoint.
        ai_global = set(by_name["AI-Global"]["sources"])
        ai_cn = set(by_name["AI-CN"]["sources"])
        self.assertEqual(ai_global & ai_cn, set())
        self.assertIn("Surge/AI/ChatGPT.list", ai_global)
        self.assertIn("Surge/AI/DeepSeek.list", ai_cn)

        # China-Direct includes key domestic categories and full first-party suffixes / CDNs.
        cn_lines = outputs[by_name["China-Direct"]["ruleset"]].splitlines()
        self.assertIn("DOMAIN-SUFFIX,12306.cn", cn_lines)
        self.assertIn("DOMAIN-SUFFIX,jd.com", cn_lines)
        self.assertIn("DOMAIN-SUFFIX,360buyimg.com", cn_lines)
        self.assertIn("DOMAIN-SUFFIX,alicdn.com", cn_lines)
        self.assertIn("DOMAIN-SUFFIX,meituan.net", cn_lines)
        self.assertIn("DOMAIN-SUFFIX,taobao.com", cn_lines)
        self.assertIn("DOMAIN-SUFFIX,alipay.com", cn_lines)

        # Claude bundle promotes claude.com and anthropic.com (covering code/sso/platform.claude.com).
        claude_lines = outputs[by_name["Claude"]["ruleset"]].splitlines()
        self.assertIn("DOMAIN-SUFFIX,claude.com", claude_lines)
        self.assertIn("DOMAIN-SUFFIX,anthropic.com", claude_lines)
        self.assertIn("DOMAIN-SUFFIX,claude.ai", claude_lines)

        # Every atomic Surge rule file must be covered by at least one bundle.
        all_files = {path for _, path in rules.values()}
        covered = {path for item in compiled for path in item["sources"]}
        self.assertEqual(all_files - covered, set())

    def test_domainset_line_by_line_validity_and_match_equivalence(self):
        """Every DOMAIN-SET file must have valid pure-domain lines and match the exact same host scope as RULE-SET."""
        # 1. Negative checks on non-domain-set rule kinds & malformed lines
        for bad_kind, val in (
            ("DOMAIN-KEYWORD", "openai"),
            ("DOMAIN-WILDCARD", "*.openai.com"),
            ("IP-CIDR", "1.1.1.1/32"),
            ("IP-CIDR6", "2606:4700:4700::1111/128"),
        ):
            entries = [("DOMAIN", "example.com"), (bad_kind, val)]
            self.assertFalse(bundles.can_generate_domainset(entries), bad_kind)
            with self.assertRaises(ValueError):
                bundles.render_domainset("BadBundle", entries, 1)

        for invalid_line in (
            "",
            "DOMAIN,example.com",
            "DOMAIN-SUFFIX,example.com",
            "DOMAIN-KEYWORD,openai",
            "DOMAIN-WILDCARD,*.openai.com",
            "*.example.com",
            "..example.com",
            "example.com.",
            "Example.com",
            "1.1.1.1",
            "149.154.160.0/20",
            "2001:b28:f23c::/47",
            "localhost",
            "-bad.example.com",
            "bad-.example.com",
            "has space.example.com",
        ):
            self.assertFalse(bundles.is_valid_domainset_line(invalid_line), f"should reject {invalid_line!r}")

        for valid_line in ("x.com", ".t.me", "api.openai.com", ".disney-plus.net", "12306.cn", ".360buyimg.com"):
            self.assertTrue(bundles.is_valid_domainset_line(valid_line), f"should accept {valid_line!r}")

        # 2. Verify every generated DOMAIN-SET file on disk line-by-line & probe matching equivalence
        def match_domainset(host, ds_exact, ds_suffixes):
            if host in ds_exact:
                return True
            parts = host.split(".")
            return any(".".join(parts[i:]) in ds_suffixes for i in range(len(parts)))

        def match_ruleset(host, rs_rules):
            parts = host.split(".")
            for kind, val in rs_rules:
                if kind == "DOMAIN" and host == val:
                    return True
                if kind == "DOMAIN-SUFFIX" and (host == val or host.endswith("." + val)):
                    return True
            return False

        ds_dir = check.ROOT / "Bundles/DomainSet"
        rs_dir = check.ROOT / "Bundles/RuleSet"
        ds_files = sorted(ds_dir.glob("*.list"))
        pure = {p.name for p in rs_dir.glob("*.list")
                if not any(r.startswith("IP-CIDR") for r in p.read_text().splitlines())}
        self.assertEqual({p.name for p in ds_files}, pure)
        self.assertGreaterEqual(len(ds_files), 33)

        total_lines_checked = 0
        total_probes_checked = 0
        for ds_path in ds_files:
            rs_path = rs_dir / ds_path.name
            self.assertTrue(rs_path.is_file(), f"missing paired RuleSet for {ds_path.name}")
            self.assertNotEqual(ds_path.resolve(), rs_path.resolve())
            self.assertNotEqual(ds_path.read_bytes(), rs_path.read_bytes())

            ds_lines = [
                l for l in ds_path.read_text(encoding="ascii").splitlines()
                if l and not l.startswith("#")
            ]
            rs_lines = [
                l for l in rs_path.read_text(encoding="ascii").splitlines()
                if l and not l.startswith("#")
            ]
            self.assertEqual(len(ds_lines), len(rs_lines), ds_path.name)

            # Line-by-line pure domain validation + 1:1 conversion parity
            expected_ds = []
            rs_rules = []
            for rs_line in rs_lines:
                parts = rs_line.split(",")
                self.assertEqual(len(parts), 2, f"{rs_path.name} non-domain rule: {rs_line}")
                kind, val = parts
                self.assertIn(kind, bundles.DOMAIN_SET_KINDS, f"{rs_path.name} invalid kind for DOMAIN-SET: {kind}")
                rs_rules.append((kind, val))
                expected_ds.append(val if kind == "DOMAIN" else f".{val}")

            for ds_line in ds_lines:
                self.assertTrue(bundles.is_valid_domainset_line(ds_line), f"{ds_path.name} invalid line: {ds_line!r}")
                total_lines_checked += 1
            self.assertEqual(ds_lines, expected_ds, f"{ds_path.name} conversion mismatch vs {rs_path.name}")

            # Independent matching-scope equivalence across positive & negative boundary probes
            ds_exact = {l for l in ds_lines if not l.startswith(".")}
            ds_suffixes = {l[1:] for l in ds_lines if l.startswith(".")}
            probes = {"unrelated.example.invalid"}
            for kind, val in rs_rules:
                probes.add(val)
                probes.add(f"sub.{val}")
                probes.add(f"a.b.{val}")
                probes.add(f"not-{val}")
                probes.add(f"evil{val}")
            for probe in probes:
                self.assertEqual(
                    match_domainset(probe, ds_exact, ds_suffixes),
                    match_ruleset(probe, rs_rules),
                    f"{ds_path.name} match mismatch on probe {probe}",
                )
                total_probes_checked += 1

        self.assertGreater(total_lines_checked, 2000)
        self.assertGreater(total_probes_checked, 10000)

    def test_bundles_catalog_matches_files(self):
        text = (check.ROOT / "BUNDLES.md").read_text(encoding="utf-8")
        urls = re.findall(r"\[原文\]\(" + re.escape(check.RAW) + r"([^)]+)\)", text)
        expected = [
            p.relative_to(check.ROOT).as_posix()
            for sub in ("Bundles/RuleSet", "Bundles/DomainSet")
            for p in (check.ROOT / sub).rglob("*.list")
        ]
        self.assertCountEqual([unquote(u) for u in urls], expected)
