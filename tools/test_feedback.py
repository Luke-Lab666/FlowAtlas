"""反馈工具（第 9 条）：FINAL 统计、排序、按标准判断、离线。"""
import json
import socket
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import atlas
import feedback


class FeedbackTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.lib = feedback.Library(atlas.Atlas())

    def run_trace(self, payload, suffix=".json"):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / f"trace{suffix}"
            path.write_text(payload, encoding="utf-8")
            out = Path(tmp) / "missing.md"
            with patch.object(socket, "socket", side_effect=AssertionError("不允许联网")):
                feedback.main([str(path), "--out", str(out)])
            return out.read_text(encoding="utf-8")

    def test_final_hosts_ranked_and_judged(self):
        trace = json.dumps({"requests": [
            {"remoteHost": "newsvc.openai.com:443", "rule": "FINAL"},
            {"remoteHost": "newsvc.openai.com:443", "rule": "FINAL"},
            {"remoteHost": "d1.cloudfront.net:443", "rule": "FINAL"},
            {"remoteHost": "unknown-service.example:443", "rule": "FINAL"},
            {"remoteHost": "chatgpt.com:443", "rule": "RULE-SET"},
        ]})
        md = self.run_trace(trace)
        rows = [l for l in md.splitlines() if l.startswith("| ") and "`" in l]
        self.assertTrue(rows[0].startswith("| 2 | `newsvc.openai.com` | 同主域多服务"))
        self.assertIn("第三方", next(r for r in rows if "cloudfront" in r))
        self.assertIn("新服务", next(r for r in rows if "unknown-service" in r))
        self.assertFalse(any("chatgpt.com" in r for r in rows))

    def test_without_rule_column_uses_library_match(self):
        _, rows = feedback.analyse([("chatgpt.com", "", "", ""), ("a.example", "", "", "")], self.lib)
        self.assertEqual([r["host"] for r in rows], ["a.example"])

    def test_same_root_single_owner(self):
        kind, owner, _ = self.lib.judge("new.netflix.com")
        self.assertEqual((kind, owner), ("同主域", "Media/Netflix"))


if __name__ == "__main__":
    unittest.main()
