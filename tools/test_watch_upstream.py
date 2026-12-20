"""Offline unit tests for tools/watch_upstream.py."""
import json
from pathlib import Path
import tempfile
from unittest.mock import patch
import service_ips
import unittest

import watch_upstream


class WatchUpstreamTests(unittest.TestCase):
    def test_incomplete_watch_does_not_clear_report(self):
        with tempfile.TemporaryDirectory() as folder:
            report = Path(folder) / "report.md"
            report.write_text("previous")
            with patch("sys.argv", ["watch", "--report", str(report)]), patch.object(
                watch_upstream, "fetch_text", side_effect=OSError("offline")
            ), self.assertRaises(SystemExit):
                watch_upstream.main()
            self.assertEqual(report.read_text(), "previous")

    def test_all_dns_queries_failed(self):
        with patch.object(watch_upstream.dns_report, "observe", return_value=(
            [("a.list", "DOMAIN", "a.test", "解析异常")], []
        )), self.assertRaises(ValueError):
            watch_upstream.check_dns_anomalies()

    def test_non_contiguous_ips_preserve_order_when_unchanged(self):
        with tempfile.TemporaryDirectory() as folder:
            p = Path(folder) / "demo.list"
            ip = "IP-CIDR,1.1.1.1/32,no-resolve"
            before = "DOMAIN,a.test\n" + ip + "\nDOMAIN,b.test\n"
            p.write_text(before)
            self.assertEqual(service_ips.merge_domain_and_ips(p, [ip]), before)

    def test_parse_apple_apns_cidrs_filters_slash_8(self):
        html = (
            "<p>Allow 17.0.0.0/8 or dedicated APNs blocks: "
            "17.57.144.0/22, 17.188.20.0/23, 17.188.128.0/18, "
            "2403:300:a42::/48, 2620:149:a44::/48, 192.168.0.0/16.</p>"
        )
        got = watch_upstream.parse_apple_apns_cidrs(html)
        self.assertNotIn("17.0.0.0/8", got)
        self.assertNotIn("192.168.0.0/16", got)
        self.assertIn("17.57.144.0/22", got)
        self.assertIn("2620:149:a44::/48", got)
        with self.assertRaises(ValueError):
            watch_upstream.parse_apple_apns_cidrs("<p>error page</p>")

    def test_parse_github_actions_hosts(self):
        payload = json.dumps({
            "domains": {
                "actions": [
                    "productionresultssa0.blob.core.windows.net",
                    "hosted-compute-request-orchestrator-prod-eus-01.githubapp.com",
                    "unrelated.example.com",
                ],
                "actions_inbound": {
                    "full_domains": [
                        "productionresultssa1.blob.core.windows.net",
                    ]
                },
            }
        })
        storage, compute = watch_upstream.parse_github_actions_hosts(payload)
        self.assertEqual(storage, [
            "productionresultssa0.blob.core.windows.net",
            "productionresultssa1.blob.core.windows.net",
        ])
        self.assertEqual(compute, [
            "hosted-compute-request-orchestrator-prod-eus-01.githubapp.com",
        ])

    def test_parse_and_check_antigravity_hosts(self):
        html = (
            "antigravity.google www.antigravity.google antigravity.google.com "
            "aicode.googleapis.com cloudcode-pa.googleapis.com daily-cloudcode-pa.googleapis.com "
            "businessaicode.googleapis.com businessaicode.us.rep.googleapis.com "
            "businessaicode.eu.rep.googleapis.com businessaicode.mtls.googleapis.com "
            "antigravity-hub-auto-updater-974169037036.us-central1.run.app "
            "antigravity-cli-auto-updater-974169037036.us-central1.run.app "
            "accounts.google.com"
        )
        added, removed = watch_upstream.check_antigravity(html)
        self.assertEqual(added, [])
        self.assertEqual(removed, [])
        added2, removed2 = watch_upstream.check_antigravity(html + " extra-cloudcode-pa.googleapis.com")
        self.assertEqual(added2, ["extra-cloudcode-pa.googleapis.com"])
        self.assertEqual(removed2, [])

    def test_format_diff_section(self):
        self.assertIsNone(watch_upstream.format_diff_section("Demo", "https://example.com", [], []))
        md = watch_upstream.format_diff_section("Demo", "https://example.com", ["a.example"], ["b.example"])
        self.assertIn("`a.example`", md)
        self.assertIn("`b.example`", md)


if __name__ == "__main__":
    unittest.main()
