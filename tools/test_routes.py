import unittest

import atlas
import bundles
import check
import routes


class RouteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        rules = check.load_rules()
        _, combos = bundles.compile_bundles(rules, check.check_sources(rules))
        cls.files = {**atlas.Atlas().outputs(), **combos}
        cls.outputs = routes.compile_routes(cls.files)

    def test_current_and_valid(self):
        for rel, text in self.outputs.items():
            self.assertEqual((atlas.ROOT / rel).read_text(encoding="utf-8"), text)
            if rel.endswith(".list"):
                for line in text.splitlines():
                    atlas.parse_rule(line, rel)

    def test_service_boundaries(self):
        def rows(name):
            return set(self.outputs[f"Routes/RuleSet/{name}.list"].splitlines())

        google = rows("Google-YouTube")
        self.assertIn("DOMAIN-SUFFIX,googlefiber.net", google)
        self.assertNotIn("DOMAIN-SUFFIX,google.cn", google)
        dns = set(self.files["Rules/RuleSet/Network/GoogleDNS.list"].splitlines())
        self.assertEqual({x for x in google - dns if x.startswith("IP-CIDR")},
                         {"IP-CIDR,173.194.0.0/16,no-resolve", "IP-CIDR,74.125.0.0/16,no-resolve"})
        self.assertEqual(rows("Apple-Fallback"), {"DOMAIN-SUFFIX,apple.com", "DOMAIN-SUFFIX,cdn-apple.com"})
        self.assertNotIn("DOMAIN-SUFFIX,apple.com", rows("Apple-Services"))
        self.assertIn("DOMAIN,ocsp.digicert.cn", rows("Apple-Services"))
        self.assertEqual({x for x in rows("Telegram-Extra") if x.startswith("DOMAIN")},
                         {"DOMAIN-SUFFIX,contest.com", "DOMAIN-SUFFIX,stel.com"})

    def test_missing_selection_fails(self):
        files = dict(self.files)
        files["Rules/RuleSet/Social/Telegram.list"] = ""
        with self.assertRaisesRegex(ValueError, "Telegram-Extra"):
            routes.compile_routes(files)
