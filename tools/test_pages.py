"""Tests for static GitHub Pages generator (tools/build_pages.py), single-source integrity, and type labeling."""
import json
import re
import tempfile
import unittest
from pathlib import Path

import build_pages
import bundles
import check

EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]")
RULE_LITERAL_RE = re.compile(r"\b(?:DOMAIN|DOMAIN-SUFFIX|IP-CIDR|IP-CIDR6),[a-z0-9.:/-]+", re.I)


class PagesTests(unittest.TestCase):
    def test_no_legacy_modules_or_exact_exist_in_repo(self):
        self.assertFalse((check.ROOT / "Modules").exists(), "Modules/ directory should be completely removed")
        self.assertFalse((check.ROOT / "Exact").exists(), "Exact/ directory should be completely removed")
        self.assertFalse((check.ROOT / "EXACT.md").exists())
        self.assertFalse((check.ROOT / "tools/exact.py").exists())
        self.assertFalse((check.ROOT / "tools/exact_hosts.csv").exists())
        self.assertEqual(list(check.ROOT.rglob("*.sgmodule")), [])
        self.assertFalse((check.ROOT / "tools/modules.py").exists())
        self.assertFalse((check.ROOT / "tools/test_modules.py").exists())
        self.assertFalse((check.ROOT / "site/qr.js").exists())

    def test_site_source_has_no_copied_rules_emojis_or_module_import(self):
        """Ensure site/ contains zero duplicated rule bodies, zero emojis, and zero module import schemes."""
        site_dir = check.ROOT / "site"
        for path in sorted(site_dir.rglob("*")):
            if not path.is_file() or path.suffix.lower() in (".png", ".ico"):
                continue
            text = path.read_text(encoding="utf-8")
            self.assertIsNone(RULE_LITERAL_RE.search(text), f"rule literal found in {path.name}")
            self.assertIsNone(EMOJI_RE.search(text), f"emoji found in {path.name}")
            self.assertNotIn("surge:///install-module", text, f"install-module found in {path.name}")
            self.assertNotIn(".sgmodule", text, f".sgmodule found in {path.name}")

    def test_build_site_schema_and_strict_type_labeling(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "_site"
            summary = build_pages.build_site(out)
            for rel in (".nojekyll", *build_pages.SITE_ASSETS, "data/index.json", "data/extra.json"):
                self.assertTrue((out / rel).exists(), rel)
            self.assertFalse((out / "modules").exists(), "_site/modules/ must not be generated")

            primary = json.loads((out / "data/index.json").read_text(encoding="utf-8"))
            extra = json.loads((out / "data/extra.json").read_text(encoding="utf-8"))

            self.assertNotIn("moduleCount", summary)
            self.assertRegex(summary["version"], r"^v\d+\.\d+\.\d+$")
            self.assertRegex(summary["updatedDate"], r"^\d{4}-\d{2}-\d{2}$")
            stages = [int(p.stem.split("-")[1]) for p in (check.ROOT / "docs/audits").glob("AUDIT-*.md")]
            self.assertGreaterEqual(max(stages), 14)
            latest = f"docs/audits/AUDIT-{max(stages)}.md"
            self.assertEqual(summary["latestAudit"]["path"], latest)
            self.assertTrue(summary["latestAudit"]["url"].endswith("/" + latest))

            self.assertEqual(len(primary["bundles"]), summary["bundleRuleSetCount"])
            self.assertEqual(len(primary["surge"]), summary["surgeFileCount"])
            self.assertEqual(len(primary["regions"]), summary["regionFileCount"])
            self.assertNotIn("exact", extra)
            self.assertNotIn("exactFileCount", summary)
            self.assertEqual(len(extra["specific"]), summary["specificFileCount"])

            all_items = (
                primary["bundles"]
                + primary["surge"]
                + primary["regions"]
                + extra["specific"]
            )
            self.assertGreater(len(all_items), 700)
            bundle_ids = {b["id"] for b in primary["bundles"]}
            self.assertEqual(len(summary["recommendedIds"]), len(build_pages.RECOMMENDED_BUNDLES))
            for rid in summary["recommendedIds"]:
                self.assertIn(rid, bundle_ids)

            published_lists = {p.relative_to(out / "lists").as_posix() for p in (out / "lists").rglob("*.list")}
            self.assertEqual(len(published_lists), summary["listMirrorCount"])
            self.assertEqual(summary["listMirrorCount"], len(all_items) + summary["bundleDomainSetCount"])
            mirror_prefix = build_pages.PAGES_LISTS_BASE
            all_ds_urls = set()
            all_rs_urls = set()

            for item in all_items:
                for forbidden in ("modulePath", "moduleUrl", "moduleRawUrl", "installUrl"):
                    self.assertNotIn(forbidden, item, f"{item.get('id')} must not contain {forbidden}")
                for key in ("id", "title", "categoryLabel", "scenario", "example", "format", "mirrorUrl", "rawUrl", "githubUrl"):
                    self.assertTrue(item.get(key), f"missing {key} in {item.get('id')}")
                self.assertTrue(item["rules"], f"empty rules in {item['id']}")
                self.assertTrue(item["mirrorUrl"].startswith(mirror_prefix))
                self.assertTrue(item["rawUrl"].startswith(check.RAW))
                self.assertTrue(item["githubUrl"].startswith(build_pages.REPO_BLOB))
                self.assertIn(mirror_prefix, item["example"])
                self.assertIn(check.RAW, item["example"])
                all_rs_urls.add(item["mirrorUrl"])
                all_rs_urls.add(item["rawUrl"])

                # Mirrored .list file matches repository source file byte-for-byte
                built_list = out / "lists" / item["id"]
                self.assertTrue(built_list.is_file(), f"missing mirrored list {item['id']}")
                disk_bytes = (check.ROOT / item["id"]).read_bytes()
                self.assertEqual(built_list.read_bytes(), disk_bytes)

                # Strict type-label vs actual rule file content verification
                disk_lines = [
                    l.strip() for l in disk_bytes.decode("utf-8").splitlines()
                    if l.strip() and not l.strip().startswith("#")
                ]
                disk_kinds = {l.split(",")[0] for l in disk_lines}
                actual_has_ip = bool(disk_kinds & set(check.IP_KINDS))
                has_ruleset_only_kind = bool(disk_kinds & bundles.RULE_SET_ONLY_KINDS)
                self.assertEqual(item["hasIp"], actual_has_ip, f"hasIp mismatch for {item['id']}")

                active_example_lines = [
                    l.strip() for l in item["example"].splitlines()
                    if l.strip() and not l.strip().startswith("#")
                ]
                self.assertTrue(active_example_lines, f"empty example for {item['id']}")
                for ex in active_example_lines:
                    ex_parts = ex.split(",")
                    if ex_parts[0] == "DOMAIN-SET":
                        all_ds_urls.add(ex_parts[1])
                    elif ex_parts[0] == "RULE-SET":
                        all_rs_urls.add(ex_parts[1])

                if actual_has_ip or has_ruleset_only_kind:
                    # IP / DOMAIN-KEYWORD / DOMAIN-WILDCARD files MUST NEVER be labeled DOMAIN-SET
                    self.assertEqual(item["format"], "RULE-SET", f"RULE-SET-only file {item['id']} labeled {item['format']}")
                    self.assertFalse(item["hasDomainSet"], f"RULE-SET-only file {item['id']} hasDomainSet=True")
                    self.assertIsNone(item.get("domainSetUrl"), f"RULE-SET-only file {item['id']} must not have domainSetUrl")
                    self.assertIsNone(item.get("domainSetMirrorUrl"))
                    for ex in active_example_lines:
                        self.assertTrue(ex.startswith("RULE-SET,"), f"RULE-SET-only file {item['id']} example must use RULE-SET: {ex}")
                elif item["view"] == "bundles":
                    # Pure-domain bundles MUST be labeled DOMAIN-SET and have a separate pure-domain file
                    self.assertEqual(item["format"], "DOMAIN-SET", f"pure-domain bundle {item['id']} must be DOMAIN-SET")
                    self.assertTrue(item["hasDomainSet"])
                    self.assertTrue(item["hasRuleSet"])
                    self.assertTrue(item["domainSetMirrorUrl"].startswith(mirror_prefix))
                    self.assertTrue(item["domainSetUrl"].startswith(check.RAW))
                    self.assertNotEqual(item["domainSetMirrorUrl"], item["mirrorUrl"])
                    self.assertNotEqual(item["domainSetUrl"], item["rawUrl"])
                    all_ds_urls.add(item["domainSetMirrorUrl"])
                    all_ds_urls.add(item["domainSetUrl"])
                    ds_rel = item["domainSetMirrorUrl"][len(mirror_prefix):]
                    built_ds = out / "lists" / ds_rel
                    self.assertTrue(built_ds.is_file(), f"missing mirrored domainset {ds_rel}")
                    ds_bytes = (check.ROOT / ds_rel).read_bytes()
                    self.assertEqual(built_ds.read_bytes(), ds_bytes)
                    self.assertNotEqual(ds_bytes, disk_bytes, f"{ds_rel} must be a distinct DOMAIN-SET file")
                    # Line-by-line pure domain validation + 1:1 conversion check vs RULE-SET lines
                    ds_lines = [
                        l.strip() for l in ds_bytes.decode("utf-8").splitlines()
                        if l.strip() and not l.strip().startswith("#")
                    ]
                    expected_ds = [
                        (l.split(",")[1] if l.startswith("DOMAIN,") else f".{l.split(',')[1]}")
                        for l in disk_lines
                    ]
                    for ds_line in ds_lines:
                        self.assertTrue(bundles.is_valid_domainset_line(ds_line), f"invalid DOMAIN-SET line in {ds_rel}: {ds_line!r}")
                    self.assertEqual(ds_lines, expected_ds, f"conversion mismatch between {item['id']} and {ds_rel}")
                    self.assertTrue(active_example_lines[0].startswith("DOMAIN-SET,"), item["id"])
                    self.assertTrue(any(ex.startswith("RULE-SET,") for ex in active_example_lines), item["id"])
                else:
                    # Surge / Specific files use RULE-SET syntax
                    self.assertEqual(item["format"], "RULE-SET", item["id"])
                    self.assertFalse(item["hasDomainSet"], item["id"])
                    for ex in active_example_lines:
                        self.assertTrue(ex.startswith("RULE-SET,"), f"{item['id']} example must use RULE-SET: {ex}")

                if item["view"] == "regions":
                    self.assertTrue(actual_has_ip, item["id"])
                    self.assertEqual(item["rules"], disk_lines[:40])
                    if "-IPv" in item["id"]:
                        self.assertEqual(extra["networks"][item["id"]], disk_lines)
                for ex in active_example_lines:
                    kind, url = ex.split(",")
                    self.assertIn(url, (item["domainSetUrl"], item["domainSetMirrorUrl"])
                                  if kind == "DOMAIN-SET" else (item["mirrorUrl"], item["rawUrl"]))

            # Hard invariant: ZERO URL may ever be offered as both DOMAIN-SET and RULE-SET
            self.assertTrue(all_ds_urls, "expected non-empty DOMAIN-SET URL set")
            self.assertTrue(all_rs_urls, "expected non-empty RULE-SET URL set")
            self.assertEqual(all_ds_urls & all_rs_urls, set(), "same URL used as both DOMAIN-SET and RULE-SET")

            # Stale DNS annotations dynamically parsed from docs/audits/AUDIT-11.md
            expected_stale = build_pages.load_stale_dns_hosts(check.ROOT)
            self.assertIn("utscf.apple.com", expected_stale)
            self.assertIn("desktop.chat.openai.com", expected_stale)
            stale_found = {h for item in primary["surge"] for h in item["staleHosts"]}
            self.assertEqual(stale_found, set(expected_stale))

            # Every Surge item's rules must match its source .list file line-for-line
            for item in primary["surge"]:
                disk_lines = (check.ROOT / item["id"]).read_text(encoding="utf-8").splitlines()
                self.assertEqual(item["rules"], disk_lines, item["id"])

            # No private paths, emojis, or module install links leaked into built text assets
            for rel in (*[s for s in build_pages.SITE_ASSETS if s.endswith((".html", ".js", ".css", ".svg"))], "data/index.json", "data/extra.json"):
                text = (out / rel).read_text(encoding="utf-8")
                self.assertNotIn("/Users/", text, rel)
                self.assertNotIn("surge:///install-module", text, rel)
                self.assertNotIn(".sgmodule", text, rel)
                self.assertIsNone(EMOJI_RE.search(text), f"emoji found in {rel}")

    def test_fail_fast_on_missing_or_malformed_docs(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            with self.assertRaises(ValueError):
                build_pages.load_stale_dns_hosts(root)
            with self.assertRaises(ValueError):
                build_pages.find_latest_audit(root)
            with self.assertRaises(ValueError):
                build_pages.load_category_titles(root, {"AI"})
            with self.assertRaises(ValueError):
                build_pages.load_service_labels(root)
            with self.assertRaises(ValueError):
                build_pages.load_specific_meta(root, ["Specific/AI/OpenAIAPI.list"])
            with self.assertRaises(ValueError):
                build_pages.detect_release_meta(root, "20261220")

            audits = root / "docs/audits"
            audits.mkdir(parents=True)
            (audits / "AUDIT-11.md").write_text(
                "# 第十一阶段\n\n## 仍在官方资料中的未解析主机\n\n"
                "| 主机 | DNS 复查 | 依据 |\n"
                "| --- | --- | --- |\n"
                "| a.example.com、b.example.com | 无记录 | [官方清单](https://example.com/)仍列出。 |\n",
                encoding="utf-8",
            )
            (audits / "AUDIT-14.md").write_text("# 第十四阶段 · 自动发现\n", encoding="utf-8")
            parsed = build_pages.load_stale_dns_hosts(root)
            self.assertEqual(set(parsed), {"a.example.com", "b.example.com"})
            latest = build_pages.find_latest_audit(root)
            self.assertEqual(latest["name"], "AUDIT-14.md")
            self.assertEqual(latest["title"], "第十四阶段 · 自动发现")

            (root / "SPECIFIC.md").write_text("| [Bad](Specific/Bad.list) | broken |\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                build_pages.load_specific_meta(root, ["Specific/Bad.list"])

            (root / "CHANGELOG.md").write_text("# 变更\n\n## v1.2.3 · 测试\n", encoding="utf-8")
            self.assertEqual(build_pages.detect_release_meta(root, "20261220"), ("v1.2.3", "2026-12-20"))
            with self.assertRaises(ValueError):
                build_pages.detect_release_meta(root, "bad-serial")

    def test_format_invariants_reject_url_reuse_and_bad_kinds(self):
        base = build_pages.PAGES_LISTS_BASE
        # 1. Reusing the same URL as both DOMAIN-SET and RULE-SET must fail fast
        bad_reuse = [{
            "id": "Bundles/RuleSet/Demo.list",
            "format": "DOMAIN-SET",
            "hasDomainSet": True,
            "rules": ["DOMAIN,example.com"],
            "mirrorUrl": f"{base}Bundles/RuleSet/Demo.list",
            "rawUrl": f"{check.RAW}Bundles/RuleSet/Demo.list",
            "domainSetMirrorUrl": f"{base}Bundles/RuleSet/Demo.list",
            "domainSetUrl": f"{check.RAW}Bundles/RuleSet/Demo.list",
            "example": f"DOMAIN-SET,{base}Bundles/RuleSet/Demo.list",
        }]
        with self.assertRaises(ValueError):
            build_pages.assert_format_invariants(bad_reuse, {"Bundles/RuleSet/Demo.list": b"DOMAIN,example.com\n"})

        # 2. Labeling DOMAIN-KEYWORD / DOMAIN-WILDCARD / IP files as DOMAIN-SET must fail fast
        for rule_line in ("DOMAIN-KEYWORD,openai", "DOMAIN-WILDCARD,*.openai.com", "IP-CIDR,1.1.1.1/32,no-resolve"):
            bad_kind_item = [{
                "id": "Bundles/RuleSet/Bad.list",
                "format": "DOMAIN-SET",
                "hasDomainSet": True,
                "rules": [rule_line],
                "mirrorUrl": f"{base}Bundles/RuleSet/Bad.list",
                "rawUrl": f"{check.RAW}Bundles/RuleSet/Bad.list",
                "domainSetMirrorUrl": f"{base}Bundles/DomainSet/Bad.list",
                "domainSetUrl": f"{check.RAW}Bundles/DomainSet/Bad.list",
                "example": f"DOMAIN-SET,{base}Bundles/DomainSet/Bad.list",
            }]
            with self.assertRaises(ValueError):
                build_pages.assert_format_invariants(bad_kind_item, {"Bundles/DomainSet/Bad.list": b"example.com\n"})

        # 3. RULE-SET line disguised inside a DOMAIN-SET file must fail fast
        disguised_item = [{
            "id": "Bundles/RuleSet/Fake.list",
            "format": "DOMAIN-SET",
            "hasDomainSet": True,
            "rules": ["DOMAIN,example.com"],
            "mirrorUrl": f"{base}Bundles/RuleSet/Fake.list",
            "rawUrl": f"{check.RAW}Bundles/RuleSet/Fake.list",
            "domainSetMirrorUrl": f"{base}Bundles/DomainSet/Fake.list",
            "domainSetUrl": f"{check.RAW}Bundles/DomainSet/Fake.list",
            "example": f"DOMAIN-SET,{base}Bundles/DomainSet/Fake.list",
        }]
        with self.assertRaises(ValueError):
            build_pages.assert_format_invariants(disguised_item, {"Bundles/DomainSet/Fake.list": b"DOMAIN,example.com\n"})

        # 4. Cross-item example URL overlap (same URL offered as DOMAIN-SET in one item and RULE-SET in another)
        cross_overlap = [
            {
                "id": "Bundles/RuleSet/A.list",
                "format": "DOMAIN-SET",
                "hasDomainSet": True,
                "rules": ["DOMAIN,a.example.com"],
                "mirrorUrl": f"{base}Bundles/RuleSet/A.list",
                "rawUrl": f"{check.RAW}Bundles/RuleSet/A.list",
                "domainSetMirrorUrl": f"{base}Bundles/DomainSet/A.list",
                "domainSetUrl": f"{check.RAW}Bundles/DomainSet/A.list",
                "example": f"DOMAIN-SET,{base}Bundles/DomainSet/A.list\nRULE-SET,{base}Bundles/RuleSet/A.list",
            },
            {
                "id": "Surge/Test/B.list",
                "format": "RULE-SET",
                "hasDomainSet": False,
                "rules": ["DOMAIN,b.example.com"],
                "mirrorUrl": f"{base}Bundles/DomainSet/A.list",
                "rawUrl": f"{check.RAW}Surge/Test/B.list",
                "example": f"RULE-SET,{base}Bundles/DomainSet/A.list",
            },
        ]
        with self.assertRaises(ValueError):
            build_pages.assert_format_invariants(
                cross_overlap,
                {
                    "Bundles/RuleSet/A.list": b"DOMAIN,a.example.com\n",
                    "Bundles/DomainSet/A.list": b"a.example.com\n",
                    "Surge/Test/B.list": b"DOMAIN,b.example.com\n",
                },
            )

        # 5. Full mirror content (beyond preview) containing IP must reject DOMAIN-SET label
        hidden_ip = [{
            "id": "Bundles/RuleSet/Trunc.list",
            "format": "DOMAIN-SET",
            "hasDomainSet": True,
            "rules": ["DOMAIN,a.example.com"],
            "mirrorUrl": f"{base}Bundles/RuleSet/Trunc.list",
            "rawUrl": f"{check.RAW}Bundles/RuleSet/Trunc.list",
            "domainSetMirrorUrl": f"{base}Bundles/DomainSet/Trunc.list",
            "domainSetUrl": f"{check.RAW}Bundles/DomainSet/Trunc.list",
            "example": f"DOMAIN-SET,{base}Bundles/DomainSet/Trunc.list",
        }]
        with self.assertRaises(ValueError):
            build_pages.assert_format_invariants(
                hidden_ip,
                {
                    "Bundles/RuleSet/Trunc.list": b"DOMAIN,a.example.com\nIP-CIDR,1.1.1.1/32,no-resolve\n",
                    "Bundles/DomainSet/Trunc.list": b"a.example.com\n",
                },
            )
