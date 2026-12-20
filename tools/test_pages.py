"""Tests for static GitHub Pages generator (tools/build_pages.py) and site assets."""
import json
import re
import tempfile
import unittest
from pathlib import Path

import build_pages
import check

EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]")


class PagesTests(unittest.TestCase):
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

            # Stale DNS annotations preserved on all 4 official hosts
            stale_found = {h for item in primary["surge"] for h in item["staleHosts"]}
            self.assertEqual(stale_found, set(build_pages.STALE_DNS_HOSTS))

            # No private paths or emojis leaked into built site
            for rel in ("index.html", "styles.css", "app.js", "data/index.json", "data/extra.json"):
                text = (out / rel).read_text(encoding="utf-8")
                self.assertNotIn("/Users/", text, rel)
                self.assertIsNone(EMOJI_RE.search(text), f"emoji found in {rel}")
