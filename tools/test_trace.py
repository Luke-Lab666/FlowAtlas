"""Tests for offline Surge request log replay helper (tools/surge_trace.py)."""
import json
import tempfile
import unittest
from pathlib import Path

import check
import surge_trace


class TraceTests(unittest.TestCase):
    def test_load_formats(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            # Surge /v1/requests/recent JSON format
            j = base / "recent.json"
            j.write_text(json.dumps({
                "requests": [
                    {"remoteHost": "chatgpt.com", "processPath": "/Applications/ChatGPT.app/Contents/MacOS/ChatGPT", "rule": "FINAL", "policyName": "Proxy"},
                    {"URL": "https://api.openai.com:443/v1/models", "processPath": "/Applications/ChatGPT.app/Contents/MacOS/ChatGPT"},
                ]
            }), encoding="utf-8")
            recs = surge_trace.load_trace(j)
            self.assertEqual([r[:2] for r in recs], [("chatgpt.com", "ChatGPT"), ("api.openai.com", "ChatGPT")])

            # CSV format
            c = base / "log.csv"
            c.write_text("Host,Process,Rule,Policy\nwww.google.com.,Safari,RULE-SET,Proxy\n149.154.167.50:443,Telegram,FINAL,DIRECT\n", encoding="utf-8")
            recs_c = surge_trace.load_trace(c)
            self.assertEqual([r[:2] for r in recs_c], [("www.google.com", "Safari"), ("149.154.167.50", "Telegram")])

            # Plain text format
            t = base / "hosts.txt"
            t.write_text("# comment\njd.com\nunknown.example.invalid AppX\n", encoding="utf-8")
            recs_t = surge_trace.load_trace(t)
            self.assertEqual([r[:2] for r in recs_t], [("jd.com", "(unknown)"), ("unknown.example.invalid", "AppX")])

    def test_analyze_and_split_detection(self):
        rules = check.load_rules()
        records = [
            ("chatgpt.com", "ChatGPT", "", ""),
            ("unlisted-telemetry.example.invalid", "ChatGPT", "", ""),
            ("149.154.167.50", "Telegram", "", ""),
            ("1.0.1.1", "WeChat", "", ""),
            ("192.168.1.1", "Safari", "", ""),
            ("100.64.0.1", "Tailscale", "", ""),
            ("google.com", "Safari", "", ""),
        ]
        report = surge_trace.analyze(records, rules, include_regions=True)
        self.assertEqual(report["total"], 7)
        self.assertEqual(len(report["matched"]), 6)
        self.assertEqual(len(report["missed"]), 1)
        self.assertEqual(report["missed_hosts"]["unlisted-telemetry.example.invalid"], 1)
        self.assertEqual(report["hits_by_file"]["Surge/Social/Telegram.list"], 1)
        self.assertEqual(report["hits_by_file"]["Regions/APNIC/CN-IPv4.list"], 1)
        self.assertEqual(report["hits_by_file"]["LAN/LOCAL"], 2)
        self.assertEqual(report["hits_by_file"]["Surge/Google/Search.list"], 1)
        self.assertEqual(len(report["split_apps"]), 1)
        self.assertEqual(report["split_apps"][0]["process"], "ChatGPT")
