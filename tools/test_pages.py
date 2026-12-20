"""Tests for static GitHub Pages generator (tools/build_pages.py) and single-source integrity."""
import json
import re
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import build_pages
import check

EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]")
RULE_LITERAL_RE = re.compile(r"\b(?:DOMAIN|DOMAIN-SUFFIX|IP-CIDR|IP-CIDR6),[a-z0-9.:/-]+", re.I)


class PagesTests(unittest.TestCase):
    def test_site_source_has_no_copied_rules_or_emojis(self):
        """Ensure site/ contains zero duplicated rule bodies and stays pure template/UI code."""
        site_dir = check.ROOT / "site"
        for path in sorted(site_dir.rglob("*")):
            if not path.is_file():
                continue
            text = path.read_text(encoding="utf-8")
            self.assertIsNone(RULE_LITERAL_RE.search(text), f"rule literal found in {path.name}")
            self.assertIsNone(EMOJI_RE.search(text), f"emoji found in {path.name}")

    def test_build_site_and_schema(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "_site"
            summary = build_pages.build_site(out)
            for rel in (".nojekyll", "index.html", "styles.css", "app.js", "data/index.json", "data/extra.json"):
                self.assertTrue((out / rel).exists(), rel)

            primary = json.loads((out / "data/index.json").read_text(encoding="utf-8"))
            extra = json.loads((out / "data/extra.json").read_text(encoding="utf-8"))

            self.assertEqual(len(primary["bundles"]), summary["bundleRuleSetCount"])
            self.assertEqual(len(primary["surge"]), summary["surgeFileCount"])
            self.assertEqual(len(primary["regions"]), summary["regionFileCount"])
            self.assertEqual(len(extra["exact"]), summary["exactFileCount"])
            self.assertEqual(len(extra["specific"]), summary["specificFileCount"])

            # Every item has title, scenario, rules, example, githubUrl, rawUrl
            all_items = (
                primary["bundles"]
                + primary["surge"]
                + primary["regions"]
                + extra["exact"]
                + extra["specific"]
            )
            self.assertGreater(len(all_items), 1700)
            for item in all_items:
                for key in ("id", "title", "categoryLabel", "scenario", "example", "rawUrl", "githubUrl"):
                    self.assertTrue(item.get(key), f"missing {key} in {item.get('id')}")
                self.assertTrue(item["rules"], f"empty rules in {item['id']}")
                self.assertTrue(item["rawUrl"].startswith(check.RAW))
                self.assertTrue(item["githubUrl"].startswith(build_pages.REPO_BLOB))

            # Stale DNS annotations dynamically parsed from AUDIT-11.md
            expected_stale = build_pages.load_stale_dns_hosts(check.ROOT)
            self.assertEqual(len(expected_stale), 4)
            stale_found = {h for item in primary["surge"] for h in item["staleHosts"]}
            self.assertEqual(stale_found, set(expected_stale))

            # Every Surge item's rules must match its source .list file line-for-line
            for item in primary["surge"]:
                disk_lines = (check.ROOT / item["id"]).read_text(encoding="utf-8").splitlines()
                self.assertEqual(item["rules"], disk_lines, item["id"])

            # No private paths or emojis leaked into built site
            for rel in ("index.html", "styles.css", "app.js", "data/index.json", "data/extra.json"):
                text = (out / rel).read_text(encoding="utf-8")
                self.assertNotIn("/Users/", text, rel)
                self.assertIsNone(EMOJI_RE.search(text), f"emoji found in {rel}")

    def test_stale_hosts_parsed_from_audit_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "docs/audits").mkdir(parents=True, exist_ok=True)
            (root / "docs/audits/AUDIT-11.md").write_text(
                "## 仍在官方资料中的未解析主机\n\n"
                "| 主机 | DNS 复查 | 依据 |\n"
                "| --- | --- | --- |\n"
                "| a.example.com、b.example.com | 无记录 | [官方清单](https://example.com/)仍列出。 |\n",
                encoding="utf-8",
            )
            parsed = build_pages.load_stale_dns_hosts(root)
            self.assertEqual(set(parsed), {"a.example.com", "b.example.com"})
            self.assertIn("官方清单仍列出", parsed["a.example.com"])
