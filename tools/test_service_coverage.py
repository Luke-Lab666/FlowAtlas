"""Regression cases for documented service entry points and shared hosts."""
import unittest

import audit
import check


class ServiceCoverageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.main = check.load_rules()
        cls.exact = check.load_rules("Exact")
        cls.specific = check.load_rules("Specific")

    def test_service_entry_points(self):
        # Include both direct DOMAIN entries and hosts selected from suffix rules.
        for host, service in (
            ("cdn.openaimerge.com", "AI/ChatGPT"),
            ("setup.auth.openai.com", "AI/OpenAI-Auth"),
            ("hotels.airnewzealand.com", "Airlines/AirNewZealand"),
            ("mask-h2.icloud.com", "Apple/iCloud"),
            ("iforgot.apple.com", "Apple/AppleAccount"),
            ("weread.qq.com", "China/WeRead"),
            ("passport.baidu.com", "China/Baidu"),
            ("oss-cn-shanghai.aliyuncs.com", "Cloud/Aliyun"),
            ("download.pytorch.org", "Developer/PyTorch"),
            ("vscode-sync.trafficmanager.net", "Developer/VSCode"),
            ("app.abchina.com.cn", "Finance/ABC"),
            ("business.just-eat.co.uk", "Food/JustEat"),
            ("controller.dl.playstation.net", "Game/PlayStation"),
            ("tile.googleapis.com", "Google/Maps"),
            ("androidmanagement.googleapis.com", "Google/Android"),
            ("lh3.googleusercontent.com", "Google/SharedServices"),
            ("static.arxiv.org", "Knowledge/Arxiv"),
            ("developer.ups.com", "Logistics/UPS"),
            ("s.ytimg.com", "Media/YouTube"),
            ("displaycatalog.mp.microsoft.com", "Microsoft/Store"),
            ("i.audiomack.com", "Music/Audiomack"),
            ("time-b-g.nist.gov", "Network/NIST"),
            ("pcs.baidu.com", "Productivity/BaiduPan"),
            ("weather.cma.cn", "PublicService/CMA"),
            ("order.jd.com", "Shopping/JD"),
            ("res.wx.qq.com", "Social/WeChat"),
            ("b.cdnst.net", "SpeedTest/Ookla"),
            ("accounts.tfl.gov.uk", "Transit/TfL"),
            ("order.qunar.com", "Travel/Qunar"),
        ):
            with self.subTest(host=host):
                self.assertEqual(list(audit.matches(host, self.main)), [f"Surge/{service}.list"])
                self.assertEqual(self.exact.get(host), ("DOMAIN", f"Exact/{service}.list"))

    def test_cloud_endpoint_groups(self):
        # Include previously documented endpoints when expanding a regional set.
        for parent, prefix, suffix, group, example in (
            ("AWS", "ec2.", "amazonaws.com", "AWSCompute", "ec2.ap-northeast-1.amazonaws.com"),
            ("AWS", "s3.", "amazonaws.com", "AWSS3", "s3.eu-west-1.amazonaws.com"),
            ("AWS", "sts.", "amazonaws.com", "AWSCredentials", "sts.amazonaws.com"),
            ("AWS", "api.ecr.", "amazonaws.com", "AWSECR", "api.ecr.us-west-2.amazonaws.com"),
            ("AWS", "bedrock-runtime.", "amazonaws.com", "AWSBedrockRuntime",
             "bedrock-runtime.us-east-1.amazonaws.com"),
            ("Aliyun", "oss-", "aliyuncs.com", "AliyunOSS", "oss-cn-hangzhou.aliyuncs.com"),
        ):
            with self.subTest(group=group):
                endpoints = {h for h, rule in self.main.items()
                             if rule == ("DOMAIN", f"Surge/Cloud/{parent}.list")
                             and h.startswith(prefix) and h.endswith("." + suffix)}
                self.assertIn(example, endpoints)
                self.assertEqual(endpoints, {h for h, (_, path) in self.specific.items()
                                             if path == f"Specific/Cloud/{group}.list"})

    def test_shared_infrastructure_does_not_capture_other_tenants(self):
        for host in ("tenant.s3.eu-west-1.amazonaws.com", "tenant.oss-cn-shanghai.aliyuncs.com",
                     "unlisted.googleapis.com", "tenant.storage.googleapis.com", "other.qq.com",
                     "tenant.file.myqcloud.com", "unlisted.trafficmanager.net", "other.bdimg.com"):
            with self.subTest(host=host):
                self.assertEqual(list(audit.matches(host, self.main)), [])
                self.assertNotIn(host, self.exact)

    def test_update_roles_and_dynamic_hosts(self):
        for host, target in (
            ("msedge.f.dl.delivery.mp.microsoft.com", "Microsoft/EdgeDelivery"),
            ("msedgeextensions.f.dl.delivery.mp.microsoft.com", "Microsoft/EdgeExtensions"),
            ("ota.googlezip.net", "Google/AndroidOTA"),
            ("mask.icloud.com", "Apple/PrivateRelay"),
        ):
            self.assertEqual(self.specific.get(host), ("DOMAIN", f"Specific/{target}.list"))
        for host, service in (("sample.apps-marketplace.apple.com", "AppStore"),
                              ("sample.gc.apple.com", "iCloud")):
            self.assertEqual(list(audit.matches(host, self.main)), [f"Surge/Apple/{service}.list"])
            self.assertNotIn(host, self.exact)
