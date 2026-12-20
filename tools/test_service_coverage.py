"""Regression cases for documented service entry points and shared hosts."""
import unittest

import audit
import check


class ServiceCoverageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.main = check.load_rules()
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
                     "tenant.file.myqcloud.com", "unlisted.trafficmanager.net"):
            with self.subTest(host=host):
                self.assertEqual(list(audit.matches(host, self.main)), [])

    def test_update_roles_and_dynamic_hosts(self):
        for host, target in (
            ("msedge.f.dl.delivery.mp.microsoft.com", "Microsoft/EdgeDelivery"),
            ("msedgeextensions.f.dl.delivery.mp.microsoft.com", "Microsoft/EdgeDelivery"),
            ("ota.googlezip.net", "Google/AndroidOTA"),
            ("mask.icloud.com", "Apple/PrivateRelay"),
        ):
            self.assertEqual(list(audit.matches(host, self.specific)), [f"Specific/{target}.list"])
        for host, service in (("sample.apps-marketplace.apple.com", "AppStore"),
                              ("sample.gc.apple.com", "iCloud")):
            self.assertEqual(list(audit.matches(host, self.main)), [f"Surge/Apple/{service}.list"])

    def test_stage16_first_party_discovery_upgrades(self):
        for host, service in (
            ("mail.me.com", "Apple/iCloud"),
            ("gsp-ssl.ls.apple.com", "Apple/AppleMaps"),
            ("www.appstore.com", "Apple/AppStore"),
            ("r1.gvt1.com", "Google/SharedServices"),
            ("www.chromium.org", "Google/Chrome"),
            ("maps.google.co.jp", "Google/Search"),
            ("api.1drv.com", "Microsoft/OneDrive"),
            ("login.microsoftonline.com", "Microsoft/Account"),
            ("www.hotmail.com", "Microsoft/Outlook"),
            ("cdn.svc.ms", "Microsoft/Office"),
            ("dev.twittercommunity.com", "Social/X"),
            ("d3j5vwomefv46c.twitpic.com", "Social/X"),
            ("www.grokipedia.com", "AI/Grok"),
            ("www.grokbot.com", "AI/Grok"),
            ("api.byteintl.com", "Media/TikTok"),
            ("cm1.steamserver.net", "Game/SteamShared"),
            ("images.steamusercontent.com", "Game/SteamShared"),
            ("cdn.sstatic.net", "Developer/StackOverflow"),
            ("api.cloudflarewarp.com", "Cloud/Cloudflare"),
            ("m.media-amazon.com", "Shopping/Amazon"),
            ("api.braintreepayments.com", "Finance/PayPal"),
            ("js.stripeassets.com", "Finance/Stripe"),
            ("api.atl-paas.net", "Productivity/Atlassian"),
            ("www.pr.tn", "Productivity/ProtonMail"),
            ("www.alitrip.com", "Travel/Fliggy"),
            ("www.mtr.bj.cn", "Transit/BJMTR"),
        ):
            with self.subTest(host=host):
                self.assertEqual(list(audit.matches(host, self.main)), [f"Surge/{service}.list"])
        self.assertEqual(list(audit.matches("other.bj.cn", self.main)), [])

    def test_global_bundles_contain_no_cn_domains_and_no_provincial_cn_suffixes(self):
        for path in sorted((check.ROOT / "Bundles/RuleSet").glob("*-Global.list")):
            for line in path.read_text(encoding="utf-8").splitlines():
                if line.startswith("DOMAIN"):
                    dom = line.split(",")[1]
                    self.assertFalse(dom.endswith(".cn"), f"{path.name} leaked .cn domain: {dom}")
        cn_provinces = {
            "ac", "ah", "bj", "cq", "fj", "gd", "gs", "gz", "gx", "ha", "hb", "he", "hi", "hk", "hl", "hn",
            "jl", "js", "jx", "ln", "mo", "nm", "nx", "qh", "sc", "sd", "sh", "sn", "sx", "tj", "tw", "xj", "xz", "yn", "zj",
        }
        for val, (kind, path) in self.main.items():
            if kind == "DOMAIN-SUFFIX":
                parts = val.split(".")
                self.assertFalse(
                    len(parts) == 2 and parts[1] == "cn" and parts[0] in cn_provinces,
                    f"{path} uses overly broad provincial .cn suffix: {val}",
                )
