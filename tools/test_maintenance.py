"""Regression tests for safe publishing, network observations and matching."""
import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import build_pages
import bundles
import check
import dns_report
import regions
import surge_trace
import verify_links


class MaintenanceTests(unittest.TestCase):
    def test_preserve_unrelated_files_and_failed_build(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "site"
            output.mkdir()
            user_file = output / "notes"
            user_file.write_text("keep")
            with self.assertRaises(ValueError):
                build_pages.build_site(output)
            self.assertEqual(user_file.read_text(), "keep")
            user_file.unlink()
            with patch.object(build_pages, "write_site", return_value={}):
                build_pages.build_site(output)
                build_pages.build_site(output)
            marker = output / build_pages.MARKER
            original = marker.read_bytes()
            with patch.object(build_pages, "write_site", side_effect=OSError("interrupted")):
                with self.assertRaises(OSError):
                    build_pages.build_site(output)
            self.assertEqual(marker.read_bytes(), original)
            user_file.write_text("keep")
            with self.assertRaises(ValueError):
                build_pages.build_site(output)
            self.assertEqual(user_file.read_text(), "keep")
            for unsafe in (check.ROOT, check.ROOT.parent, check.ROOT / "site", check.ROOT / "Surge"):
                with self.assertRaises(ValueError):
                    build_pages.check_destination(unsafe, check.ROOT)

    def test_release_meta(self):
        with tempfile.TemporaryDirectory() as tmp:
            shutil.copy(check.ROOT / "CHANGELOG.md", tmp)
            (Path(tmp) / "Regions/APNIC").mkdir(parents=True)
            shutil.copy(check.ROOT / "Regions/APNIC/manifest.json", Path(tmp) / "Regions/APNIC")
            version, date, commit = build_pages.release_meta(Path(tmp))
            self.assertEqual((version[:2], len(date), commit), ("v4", 10, None))

    def test_bundle_overlap(self):
        rules = check.load_rules()
        compiled, _ = bundles.compile_bundles(rules, check.check_sources(rules))
        pairs = list(bundles.overlaps(compiled))
        lookup = {frozenset((p["a"], p["b"])): p for p in pairs}
        self.assertEqual(len(lookup), len(pairs))
        pair = lookup[frozenset(("Microsoft", "Developer"))]
        self.assertEqual(pair["relation"], "部分重叠")
        self.assertIn("Surge/Developer/VSCode.list", pair["files"])
        self.assertIn("包含", lookup[frozenset(("Telegram", "Social-Global"))]["relation"])

    def test_dns_failure_and_negative_responses(self):
        def lookup(kind, answers):
            with patch.object(dns_report, "doh_query", side_effect=answers), patch("time.sleep"):
                return dns_report.lookup_doh(("example.org", (kind, "fixture")))[-1]

        empty = {"Status": 0}
        failure = {"Status": 2, "Authority": [{"type": 6}]}
        self.assertEqual(lookup("DOMAIN", [empty, empty]), "主机无记录")
        self.assertEqual(lookup("DOMAIN-SUFFIX", [failure] * 2), "解析异常")
        self.assertEqual(lookup("DOMAIN-SUFFIX", [empty, empty, failure] * 2), "解析异常")
        self.assertEqual(lookup("DOMAIN-SUFFIX", [empty, empty, {"Status": 0, "Authority": [{"type": 6}]}]),
                         "根域无记录")
        self.assertEqual(lookup("DOMAIN", [failure, {"Status": 0, "Answer": [{"type": 1}]}]), "已解析")

    def test_ripe_opaque_serial(self):
        raw = (b"2|ripencc|1797721199|2|19700101|20261219|+0100\n"
               b"ripencc|*|ipv4|*|1|summary\nripencc|*|ipv6|*|1|summary\n"
               b"ripencc|GB|ipv4|81.0.0.0|256|20200101|allocated\n"
               b"ripencc|GB|ipv6|2a00::|32|20200101|allocated\n")
        files = regions.generate(raw, registry="ripe", codes=("GB",))
        meta = json.loads(files["manifest.json"])
        self.assertEqual((meta["serial"], meta["report_end"]), ("1797721199", "20261219"))
        with self.assertRaises(ValueError):
            regions.parse(raw.replace(b"20261219", b"20261319"), registry="ripe", codes=("GB",))

    def test_trace_ipv6_first_and_separate_counts(self):
        with tempfile.TemporaryDirectory() as tmp:
            trace = Path(tmp) / "requests.txt"
            trace.write_text("[2606:4700:4700::1111]:443 Browser\n1.0.1.1\n127.0.0.1\nexample.invalid\n")
            records = surge_trace.load_trace(trace)
            self.assertEqual(records[0][:2], ("2606:4700:4700::1111", "Browser"))
            result = surge_trace.analyze(records, check.load_rules())
            self.assertEqual(result["coverage"], dict(service=1, region=1, local=1, missed=1))

    def test_direct_transport_and_no_redirect(self):
        with patch.object(verify_links, "getproxies", return_value={}), \
                patch.object(verify_links, "_THREAD_LOCAL") as local, \
                patch.object(verify_links.http.client, "HTTPSConnection") as conn:
            local.conns = {}
            response = conn.return_value.getresponse.return_value
            response.status = 200
            response.read.side_effect = [b"ok", b"", b"ok", b""]
            for path in ("a", "b"):
                self.assertEqual(verify_links.fetch_raw("https://example.org/" + path, 3), (200, b"ok"))
            self.assertEqual(conn.call_count, 1)
            self.assertEqual(conn.return_value.request.call_count, 2)
        self.assertIsNone(verify_links.NoRedirect().redirect_request())

    @unittest.skipUnless(shutil.which("node"), "Node.js unavailable")
    def test_web_feedback_matches_cli(self):
        script = (check.ROOT / "site/feedback.js").read_text()
        subprocess.run(["node", "-e", script + """
const assert = require('node:assert/strict');
const lib = FlowFeedback.library([{id:'A/X', name:'X', rules:[['DOMAIN-SUFFIX,x.test','入口'],['IP-CIDR,1.1.1.0/24,no-resolve','服务 IP']]}], []);
assert.equal(FlowFeedback.match(lib, 'a.x.test'), 'A/X');
assert.equal(FlowFeedback.match(lib, '1.1.1.9'), 'A/X');
assert.equal(FlowFeedback.match(lib, 'x.test.evil'), null);
const recs = FlowFeedback.parse(JSON.stringify({requests:[
  {remoteHost:'new.x.test:443', rule:'FINAL'}, {remoteHost:'new.x.test:443', rule:'FINAL'},
  {remoteHost:'d1.cloudfront.net', rule:'FINAL'}, {remoteHost:'a.x.test', rule:'DOMAIN-SUFFIX'}]}));
const r = FlowFeedback.analyse(recs, lib);
assert.equal(r.rows[0].host, 'new.x.test'); assert.equal(r.rows[0].count, 2);
assert.equal(r.rows[1].kind, '第三方');
assert.match(FlowFeedback.markdown(r, 't'), /new\.x\.test/);
"""], check=True)
