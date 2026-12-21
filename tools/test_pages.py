"""新版 Pages（第 11 条）：数据单一来源、类型标注、无一键导入、镜像含全部旧 URL、无失效引用。"""
import json
import re
import tempfile
import unittest
from pathlib import Path

import atlas
import build_pages
import compat

ROOT = atlas.ROOT


class PagesTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.out = Path(cls.tmp.name) / "site"
        cls.data, cls.n = build_pages.build_site(cls.out)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_assets_and_data(self):
        for rel in (".nojekyll", *build_pages.SITE_ASSETS, "data/atlas.json"):
            self.assertTrue((self.out / rel).is_file(), rel)
        data = json.loads((self.out / "data/atlas.json").read_text(encoding="utf-8"))
        self.assertRegex(data["meta"]["version"], r"^v\d+\.\d+\.\d+$")
        self.assertRegex(data["meta"]["date"], r"^\d{4}-\d{2}-\d{2}$")
        self.assertEqual(len(data["services"]), len(atlas.Atlas().services))

    def test_every_service_has_roles_updated_and_valid_links(self):
        mirrors = {p.relative_to(self.out / "lists").as_posix() for p in (self.out / "lists").rglob("*.list")}
        for s in self.data["services"]:
            self.assertRegex(s["updated"], r"^\d{4}-\d{2}-\d{2}$", s["id"])
            self.assertEqual(sum(s["roles"].values()), len(s["rules"]), s["id"])
            self.assertIn(s["ruleset"], mirrors)
            has_ip = any(r.startswith("IP-CIDR") for r, _ in s["rules"])
            self.assertEqual(s["domainset"] is None, has_ip, s["id"])
            if s["domainset"]:
                self.assertIn(s["domainset"], mirrors)

    def test_scene_order_and_regions(self):
        names = [s["name"] for s in self.data["scenes"]]
        self.assertEqual(names, [n for n, _ in atlas.SCENES])
        self.assertEqual(names[-1], "地区 IP")
        self.assertEqual(len(self.data["regions"]), 8)

    def test_legacy_urls_are_mirrored(self):
        manifest = json.loads(compat.MANIFEST.read_text(encoding="utf-8"))["files"]
        for rel in manifest:
            self.assertTrue((self.out / "lists" / rel).is_file(), rel)
            self.assertEqual((self.out / "lists" / rel).read_bytes(), (ROOT / rel).read_bytes())

    def test_site_source_has_no_import_module_or_rules(self):
        for path in (ROOT / "site").iterdir():
            if path.suffix not in (".html", ".js", ".css"):
                continue
            text = path.read_text(encoding="utf-8")
            self.assertNotRegex(text, r"(?i)surge:///install|install-module|\.sgmodule|\[Module\]", path.name)
            self.assertNotRegex(text, r"DOMAIN(?:-SUFFIX)?,[a-z0-9-]+\.(?:com|net|org)\b", path.name)

    def test_copy_lines_are_labelled(self):
        app = (ROOT / "site/app.js").read_text(encoding="utf-8")
        self.assertIn("refLine('DOMAIN-SET', item.domainset", app)
        self.assertIn("refLine('RULE-SET', item.ruleset", app)
        self.assertRegex(app, r"Regions/APNIC/CN\.list', D, ',no-resolve'")
        html = (ROOT / "site/index.html").read_text(encoding="utf-8")
        self.assertIn('prefers-color-scheme', (ROOT / "site/styles.css").read_text(encoding="utf-8"))
        self.assertIn('name="viewport"', html)
        self.assertIn('id="release"', html)

    def test_feedback_is_local_only(self):
        text = (ROOT / "site/feedback.js").read_text(encoding="utf-8")
        self.assertNotRegex(text, r"\bfetch\(|XMLHttpRequest|sendBeacon|WebSocket")
        app = (ROOT / "site/app.js").read_text(encoding="utf-8")
        self.assertEqual(re.findall(r"\bfetch\(([^)]*)\)", app), ["script.dataset.src"])


if __name__ == "__main__":
    unittest.main()
