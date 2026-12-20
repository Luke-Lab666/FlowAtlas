"""Regression tests for the ordered Surge configuration builder and compiled coverage."""
import json
import subprocess
import tempfile
import unittest
from pathlib import Path

import build_pages
import bundles
import check


class PlannerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.primary, cls.extra, cls.mirrors = build_pages.build_data()
        cls.packs = {p["name"]: p for p in cls.primary["bundles"]}

    def test_promotion_is_an_overlap_without_shared_input_files(self):
        def pair(first, second):
            return next(p for p in self.primary["summary"]["overlaps"]
                        if {p["a"], p["b"]} == {first, second})

        for narrow, broad, count in (("Gemini", "Google", 16), ("YouTube", "Google", 10),
                                     ("AI-Global", "GitHub", 2), ("AI-Global", "Microsoft", 7)):
            p = pair(narrow, broad)
            self.assertEqual(p["files"], [])
            self.assertEqual(p["aCovered" if p["a"] == narrow else "bCovered"], count)
            self.assertTrue(p["examples"])
        self.assertTrue(pair("GitHub", "Developer")["files"])

    def test_scoped_versions_only_merge_documented_inputs(self):
        rules = check.load_rules()
        compiled, _ = bundles.compile_bundles(rules, check.check_sources(rules))
        items = {c["spec"]["name"]: c for c in compiled}
        for name in ("Apple", "Google", "GitHub", "Microsoft", "Developer"):
            full, scoped = items[name], items[name + "-Scoped"]
            self.assertEqual(full["sources"], scoped["sources"])
            sources = set(scoped["sources"])
            self.assertEqual(scoped["ordered"], bundles.deduplicate_and_sort(
                [(kind, v) for v, (kind, path) in rules.items() if path in sources]))
            self.assertFalse(scoped["spec"]["promote_suffixes"])
            self.assertTrue(set(full["ordered"]) - set(scoped["ordered"]))
        self.assertNotIn("DOMAIN-SUFFIX,googleapis.com", self.packs["Google-Scoped"]["rules"])
        self.assertFalse(self.packs["Apple-Scoped"]["hasDomainSet"])

    def test_ip_and_domain_boundaries(self):
        example = [
            dict(spec={"name": "Small"}, sources=[], ordered=[
                ("DOMAIN", "root.example"), ("DOMAIN-SUFFIX", "sub.site.test"),
                ("IP-CIDR", "192.0.2.0/26"), ("IP-CIDR6", "2001:db8:1000::/48")]),
            dict(spec={"name": "Large"}, sources=[], ordered=[
                ("DOMAIN-SUFFIX", "root.example"), ("DOMAIN", "site.test"),
                ("IP-CIDR", "192.0.2.0/24"), ("IP-CIDR6", "2001:db8:2000::/48")])]
        p, = bundles.overlaps(example)
        self.assertEqual((p["aCovered"], p["bCovered"]), (2, 0))

    def test_apple_specific_and_shared_assets(self):
        modules = {x["name"]: x["rules"] for x in self.extra["specific"]}
        self.assertIn("DOMAIN,beta.itunes.apple.com", modules["TestFlight"])
        self.assertIn("DOMAIN,news-assets.apple.com", modules["AppleNews"])
        self.assertIn("DOMAIN-SUFFIX,apps.apple.com",
                      (check.ROOT / "Surge/Apple/AppStore.list").read_text().splitlines())
        self.assertIn("DOMAIN-SUFFIX,mzstatic.com", self.packs["Apple-CDN"]["rules"])
        self.assertNotIn("DOMAIN-SUFFIX,cdn-apple.com", self.packs["Apple-CDN"]["rules"])
        self.assertEqual(self.primary["summary"]["commit"], self.extra["commit"])

    def test_planner_exports_and_replay(self):
        # Exercise the same browser logic on the generated catalog, without a DOM or network.
        with tempfile.TemporaryDirectory() as folder:
            data = Path(folder) / "items.json"
            data.write_text(json.dumps(self.primary["bundles"] + self.primary["surge"] +
                                       self.extra["specific"]), encoding="utf-8")
            subprocess.run(["node", str(check.ROOT / "tools/test_planner.cjs"), str(data)], check=True)


if __name__ == "__main__":
    unittest.main()
