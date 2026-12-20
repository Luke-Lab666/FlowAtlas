"""Tests for auto-generated Surge .sgmodule files (tools/modules.py)."""
import re
import unittest
from pathlib import Path
from urllib.parse import parse_qs, quote, unquote, urlsplit

import bundles
import check
import exact
import modules
import regions

MIRROR_PREFIX = modules.PAGES_BASE + modules.PAGES_LISTS_PREFIX
MIRROR_RULE_RE = re.compile(
    r"^(DOMAIN-SET|RULE-SET),(" + re.escape(MIRROR_PREFIX) + r"[^\s,]+\.list),(\{\{\{policy\}\}\})(,no-resolve)?$"
)
RAW_FALLBACK_RE = re.compile(
    r"^# Fallback \(GitHub Raw\): (DOMAIN-SET|RULE-SET),(" + re.escape(check.RAW) + r"[^\s,]+\.list),(\{\{\{policy\}\}\})(,no-resolve)?$"
)


class ModulesTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rules = check.load_rules()
        cls.docs = check.check_sources(cls.rules)
        cls.details = check.check_specific(cls.rules, cls.docs)
        cls.meta_regions = regions.check()
        cls.compiled_bundles, _ = bundles.compile_bundles(cls.rules, cls.docs)
        cls.exact_hosts = exact.collect(cls.rules, cls.docs, cls.details)
        cls.exact_files = exact.files(cls.exact_hosts)
        cls.compiled_modules = modules.compile_modules(
            cls.rules, cls.meta_regions, cls.compiled_bundles, cls.exact_files
        )

    def test_disk_modules_match_compiled_output_1_to_1(self):
        mod_root = check.ROOT / modules.MODULE_ROOT
        self.assertTrue(mod_root.is_dir(), "Modules/ directory missing; run build.py --refresh")
        disk_paths = {p.relative_to(check.ROOT).as_posix() for p in mod_root.rglob("*.sgmodule")}
        self.assertEqual(disk_paths, set(self.compiled_modules.keys()))
        for rel, expected in self.compiled_modules.items():
            raw = (check.ROOT / rel).read_bytes()
            self.assertTrue(raw.endswith(b"\n"), f"{rel} missing trailing LF")
            self.assertNotIn(b"\r", raw, f"{rel} contains CR")
            self.assertFalse(raw.startswith(b"\xef\xbb\xbf"), f"{rel} contains UTF-8 BOM")
            self.assertEqual(raw.decode("utf-8"), expected, f"{rel} out of sync with rules")

    def test_every_module_syntax_reference_policy_and_encoding(self):
        expected_total = (
            len(self.compiled_bundles)
            + len({path for _, path in self.rules.values()})
            + len(self.exact_files)
            + len({path for _, path in self.details.values()})
            + len(self.meta_regions["files"])
        )
        self.assertEqual(len(self.compiled_modules), expected_total)

        bundle_ip_map = {item["spec"]["name"]: item["has_ip"] for item in self.compiled_bundles}

        for rel, text in self.compiled_modules.items():
            lines = text.splitlines()
            meta = {}
            for line in lines:
                if line.startswith("#!"):
                    k, sep, v = line[2:].partition("=")
                    self.assertTrue(sep, f"{rel} malformed metadata: {line}")
                    meta[k] = v
            self.assertTrue(meta.get("name"), f"{rel} missing #!name")
            self.assertTrue(meta.get("desc"), f"{rel} missing #!desc")
            self.assertEqual(meta.get("arguments"), "policy:DIRECT", f"{rel} must default policy to DIRECT")
            self.assertIn("policy", meta.get("arguments-desc", ""), f"{rel} missing #!arguments-desc")
            self.assertIn("[Rule]", lines, f"{rel} missing [Rule]")

            rule_idx = lines.index("[Rule]")
            after_rule = lines[rule_idx + 1:]
            rule_lines = [l for l in after_rule if l and not l.startswith("#")]
            fallback_lines = [l for l in after_rule if l.startswith("# Fallback (GitHub Raw): ")]
            self.assertEqual(len(rule_lines), 1, f"{rel} should contain exactly one active rule line")
            self.assertEqual(len(fallback_lines), 1, f"{rel} should contain exactly one GitHub Raw fallback comment")
            rule_line = rule_lines[0]
            fallback_line = fallback_lines[0]

            # Never hardcode PROXY or non-parameterized policy
            self.assertNotIn(",PROXY", rule_line, f"{rel} must not hardcode PROXY")
            match = MIRROR_RULE_RE.fullmatch(rule_line)
            self.assertIsNotNone(match, f"{rel} invalid active mirror rule line: {rule_line}")
            kind, mirror_url, placeholder, no_resolve = match.groups()
            self.assertEqual(placeholder, "{{{policy}}}")

            fb_match = RAW_FALLBACK_RE.fullmatch(fallback_line)
            self.assertIsNotNone(fb_match, f"{rel} invalid GitHub Raw fallback line: {fallback_line}")
            fb_kind, raw_url, fb_placeholder, fb_no_resolve = fb_match.groups()
            self.assertEqual((fb_kind, fb_placeholder, fb_no_resolve), (kind, placeholder, no_resolve))

            # Verify both mirror and raw URLs map to the exact same existing .list file in the repository
            target_rel = unquote(mirror_url[len(MIRROR_PREFIX):])
            raw_target_rel = unquote(raw_url[len(check.RAW):])
            self.assertEqual(target_rel, raw_target_rel, f"{rel} mirror/raw target mismatch")
            self.assertEqual(mirror_url, MIRROR_PREFIX + quote(target_rel), f"{rel} mirror URL encoding mismatch")
            self.assertEqual(raw_url, check.RAW + quote(target_rel), f"{rel} raw URL encoding mismatch")
            self.assertTrue((check.ROOT / target_rel).is_file(), f"{rel} points to missing file {target_rel}")

            # Verify DOMAIN-SET vs RULE-SET & Region no-resolve semantics
            if rel.startswith("Modules/Bundles/"):
                name = Path(rel).stem
                if bundle_ip_map[name]:
                    self.assertEqual(kind, "RULE-SET", f"{rel} has IPs so must use RULE-SET")
                    self.assertTrue(target_rel.startswith("Bundles/RuleSet/"))
                else:
                    self.assertEqual(kind, "DOMAIN-SET", f"{rel} is pure domain so should use DOMAIN-SET")
                    self.assertTrue(target_rel.startswith("Bundles/DomainSet/"))
                self.assertIsNone(no_resolve)
            elif rel.startswith("Modules/Regions/APNIC/"):
                # ALL region modules (including CN*) MUST default to no-resolve because modules prepend before [Rule]
                self.assertEqual(kind, "RULE-SET")
                self.assertEqual(no_resolve, ",no-resolve", f"{rel} must append no-resolve")
                self.assertIn("no-resolve", meta["desc"])
                self.assertIn("[Rule] 末尾", meta["desc"])
            else:
                self.assertEqual(kind, "RULE-SET")
                self.assertIsNone(no_resolve)

            # Verify surge:///install-module?url= percent encoding round-trip
            pages_url = modules.pages_module_url(rel)
            install_url = modules.install_module_url(pages_url)
            self.assertTrue(install_url.startswith("surge:///install-module?url="))
            encoded_part = install_url.split("?url=", 1)[1]
            self.assertNotIn(":", encoded_part, f"{rel} install URL did not percent-encode colon")
            self.assertNotIn("/", encoded_part, f"{rel} install URL did not percent-encode slash")
            parsed = urlsplit(install_url)
            self.assertEqual(parsed.scheme, "surge")
            self.assertEqual(parsed.path, "/install-module")
            qs = parse_qs(parsed.query, strict_parsing=True)
            self.assertEqual(qs["url"], [pages_url])


if __name__ == "__main__":
    unittest.main()
