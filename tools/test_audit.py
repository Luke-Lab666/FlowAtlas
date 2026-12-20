import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import audit
import check


class AuditTests(unittest.TestCase):
    def test_all_views(self):
        counts, rows = audit.review()
        self.assertTrue(all(counts.values()))
        self.assertEqual(len(rows), len({row[0] for row in rows}))
        for host, kind, main, specific, strict, status in rows:
            self.assertEqual(status, "有出处", host)
            if kind == "DOMAIN" or specific:
                self.assertEqual(strict, main.replace("Surge/", "Exact/", 1), host)

    def test_archive_and_unrelated_hosts(self):
        rules = check.load_rules()
        for name in ("gitee.io", "icloud.net", "zoomcdn.net", "discordcdn.com",
                     "tenant.gitee.io", "test.icloud.net", "cdn.zoomcdn.net", "other.discordcdn.com",
                     "gsp-ssl.ls.apple.com", "gspe35-ssl.ls.apple.com", "drive.googleapis.com",
                     "translate.googleusercontent.com", "www.googleapis.com", "other.githubapp.com",
                     "other.blob.core.windows.net", "other.microsoft.com", "other.apple.com"):
            self.assertEqual(list(audit.matches(name, rules)), [], name)

    def test_storage_and_shared_services(self):
        rules = check.load_rules()
        for name, service in (
            ("productionresultssa0.blob.core.windows.net", "Developer/GitHubActionsStorage"),
            ("productionresultssa199.blob.core.windows.net", "Developer/GitHubActionsStorage"),
            ("github-cloud.githubusercontent.com", "Developer/GitHub"),
            ("pos-device.apple.com", "Apple/TapToPay"),
            ("humb.apple.com", "Apple/SharedServices"),
            ("gs.apple.com", "Apple/SharedServices"),
            ("itunes.apple.com", "Apple/SharedServices"),
            ("audio-ssl.itunes.apple.com", "Apple/AppleMusic"),
            ("chat.googleapis.com", "Google/Chat"),
            ("pay.weixin.qq.com", "Social/WeChat"),
            ("pay.wechatpay.cn", "Finance/WeChatPay"),
        ):
            self.assertEqual(list(audit.matches(name, rules)), [f"Surge/{service}.list"])
        for number in (20, 29, 50, 99, 200):
            self.assertEqual(list(audit.matches(f"productionresultssa{number}.blob.core.windows.net", rules)), [])
        details = check.load_rules("Specific")
        for host, path in (("pay.weixin.qq.com", "Social/WeChatPay"),
                           ("work.weixin.qq.com", "Social/WeChatWork"),
                           ("api.github.com", "Developer/GitHubAPI"),
                           ("codeload.github.com", "Developer/GitHubCodeDownload")):
            self.assertEqual(list(audit.matches(host, details)), [f"Specific/{path}.list"])

    def test_proof_scope(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(check, "ROOT", Path(tmp)):
            source = Path(tmp) / "SOURCES.md"
            row = "| [A](Surge/A.list) | `example.org` |"
            header = "## [Official](https://example.org/)\n"
            rules = {"example.org": ("DOMAIN", "Surge/A.list")}
            for text in (row, header + "## Next\n" + row, row + " [HTTP](http://example.org/)"):
                source.write_text(text)
                with self.assertRaises(ValueError):
                    check.check_sources(rules)
            for text in (header + row, row + " [Site](https://example.org/)"):
                source.write_text(text)
                self.assertEqual(check.check_sources(rules), {"example.org"})
