"""Tests for static GitHub Pages generator (tools/build_pages.py), single-source integrity, and fail-fast parsing."""
import json
import re
import tempfile
import unittest
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

import build_pages
import check
import modules

EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]")
RULE_LITERAL_RE = re.compile(r"\b(?:DOMAIN|DOMAIN-SUFFIX|IP-CIDR|IP-CIDR6),[a-z0-9.:/-]+", re.I)


class PagesTests(unittest.TestCase):
    def test_site_source_has_no_copied_rules_or_emojis(self):
        """Ensure site/ contains zero duplicated rule bodies and stays pure template/UI code."""
        site_dir = check.ROOT / "site"
        for path in sorted(site_dir.rglob("*")):
            if not path.is_file() or path.suffix.lower() in (".png", ".ico"):
                continue
            text = path.read_text(encoding="utf-8")
            self.assertIsNone(RULE_LITERAL_RE.search(text), f"rule literal found in {path.name}")
            self.assertIsNone(EMOJI_RE.search(text), f"emoji found in {path.name}")

    def test_build_site_and_schema(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "_site"
            summary = build_pages.build_site(out)
            for rel in (".nojekyll", *build_pages.SITE_ASSETS, "data/index.json", "data/extra.json"):
                self.assertTrue((out / rel).exists(), rel)

            primary = json.loads((out / "data/index.json").read_text(encoding="utf-8"))
            extra = json.loads((out / "data/extra.json").read_text(encoding="utf-8"))

            self.assertRegex(summary["version"], r"^v\d+\.\d+\.\d+$")
            self.assertRegex(summary["updatedDate"], r"^\d{4}-\d{2}-\d{2}$")
            self.assertEqual(summary["latestAudit"]["path"], "docs/audits/AUDIT-13.md")
            self.assertTrue(summary["latestAudit"]["url"].endswith("/docs/audits/AUDIT-13.md"))

            self.assertEqual(len(primary["bundles"]), summary["bundleRuleSetCount"])
            self.assertEqual(len(primary["surge"]), summary["surgeFileCount"])
            self.assertEqual(len(primary["regions"]), summary["regionFileCount"])
            self.assertEqual(len(extra["exact"]), summary["exactFileCount"])
            self.assertEqual(len(extra["specific"]), summary["specificFileCount"])

            all_items = (
                primary["bundles"]
                + primary["surge"]
                + primary["regions"]
                + extra["exact"]
                + extra["specific"]
            )
            self.assertGreater(len(all_items), 1700)
            self.assertEqual(summary["moduleCount"], len(all_items))
            bundle_ids = {b["id"] for b in primary["bundles"]}
            self.assertEqual(len(summary["recommendedIds"]), len(build_pages.RECOMMENDED_BUNDLES))
            for rid in summary["recommendedIds"]:
                self.assertIn(rid, bundle_ids)

            published_modules = {p.relative_to(out / "modules").as_posix() for p in (out / "modules").rglob("*.sgmodule")}
            self.assertEqual(len(published_modules), len(all_items))

            published_lists = {p.relative_to(out / "lists").as_posix() for p in (out / "lists").rglob("*.list")}
            self.assertEqual(len(published_lists), summary["listMirrorCount"])
            self.assertEqual(summary["listMirrorCount"], len(all_items) + summary["bundleDomainSetCount"])
            mirror_prefix = modules.PAGES_BASE + modules.PAGES_LISTS_PREFIX

            for item in all_items:
                for key in (
                    "id", "title", "categoryLabel", "scenario", "example",
                    "mirrorUrl", "rawUrl", "githubUrl", "modulePath", "moduleUrl", "moduleRawUrl", "installUrl",
                ):
                    self.assertTrue(item.get(key), f"missing {key} in {item.get('id')}")
                self.assertTrue(item["rules"], f"empty rules in {item['id']}")
                self.assertTrue(item["mirrorUrl"].startswith(mirror_prefix))
                self.assertTrue(item["rawUrl"].startswith(check.RAW))
                self.assertTrue(item["githubUrl"].startswith(build_pages.REPO_BLOB))
                self.assertTrue(item["moduleUrl"].startswith(modules.PAGES_BASE + modules.PAGES_MODULES_PREFIX))
                self.assertTrue(item["installUrl"].startswith("surge:///install-module?url="))
                self.assertIn(mirror_prefix, item["example"])
                self.assertIn(check.RAW, item["example"])

                # Mirrored .list file matches repository source file byte-for-byte
                built_list = out / "lists" / item["id"]
                self.assertTrue(built_list.is_file(), f"missing mirrored list {item['id']}")
                self.assertEqual(built_list.read_bytes(), (check.ROOT / item["id"]).read_bytes())

                if item.get("domainSetUrl"):
                    self.assertTrue(item["domainSetMirrorUrl"].startswith(mirror_prefix))
                    ds_rel = item["domainSetMirrorUrl"][len(mirror_prefix):]
                    built_ds = out / "lists" / ds_rel
                    self.assertTrue(built_ds.is_file(), f"missing mirrored domainset {ds_rel}")
                    self.assertEqual(built_ds.read_bytes(), (check.ROOT / ds_rel).read_bytes())

                subpath = item["modulePath"][len(f"{modules.MODULE_ROOT}/"):]
                built_mod = out / "modules" / subpath
                self.assertTrue(built_mod.is_file(), f"missing built module {subpath}")
                self.assertEqual(
                    built_mod.read_text(encoding="utf-8"),
                    (check.ROOT / item["modulePath"]).read_text(encoding="utf-8"),
                )
                qs = parse_qs(urlsplit(item["installUrl"]).query, strict_parsing=True)
                self.assertEqual(qs["url"], [item["moduleUrl"]])

            # Stale DNS annotations dynamically parsed from docs/audits/AUDIT-11.md
            expected_stale = build_pages.load_stale_dns_hosts(check.ROOT)
            self.assertEqual(len(expected_stale), 4)
            stale_found = {h for item in primary["surge"] for h in item["staleHosts"]}
            self.assertEqual(stale_found, set(expected_stale))

            # Every Surge item's rules must match its source .list file line-for-line
            for item in primary["surge"]:
                disk_lines = (check.ROOT / item["id"]).read_text(encoding="utf-8").splitlines()
                self.assertEqual(item["rules"], disk_lines, item["id"])

            # No private paths or emojis leaked into built text assets
            for rel in ("index.html", "styles.css", "app.js", "qr.js", "favicon.svg", "data/index.json", "data/extra.json"):
                text = (out / rel).read_text(encoding="utf-8")
                self.assertNotIn("/Users/", text, rel)
                self.assertIsNone(EMOJI_RE.search(text), f"emoji found in {rel}")

    def test_fail_fast_on_missing_or_malformed_docs(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            # Missing AUDIT-11.md fails fast
            with self.assertRaises(ValueError):
                build_pages.load_stale_dns_hosts(root)
            # Empty docs/audits fails fast
            with self.assertRaises(ValueError):
                build_pages.find_latest_audit(root)
            # Missing README fails fast
            with self.assertRaises(ValueError):
                build_pages.load_category_titles(root, {"AI"})
            # Missing SOURCES fails fast
            with self.assertRaises(ValueError):
                build_pages.load_service_labels(root)
            # Missing SPECIFIC fails fast
            with self.assertRaises(ValueError):
                build_pages.load_specific_meta(root, ["Specific/AI/OpenAIAPI.list"])
            # Missing CHANGELOG and no git fails fast
            with self.assertRaises(ValueError):
                build_pages.detect_release_meta(root, "20261220")

            # Valid docs parse cleanly; highest stage audit wins automatically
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

            # Malformed SPECIFIC.md row fails fast
            (root / "SPECIFIC.md").write_text("| [Bad](Specific/Bad.list) | broken |\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                build_pages.load_specific_meta(root, ["Specific/Bad.list"])

            # Fallback version from CHANGELOG.md works; invalid serial fails fast
            (root / "CHANGELOG.md").write_text("# 变更\n\n## v1.2.3 · 测试\n", encoding="utf-8")
            self.assertEqual(build_pages.detect_release_meta(root, "20261220"), ("v1.2.3", "2026-12-20"))
            with self.assertRaises(ValueError):
                build_pages.detect_release_meta(root, "bad-serial")
