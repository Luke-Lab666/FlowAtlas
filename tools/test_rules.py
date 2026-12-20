import ipaddress as ip
import re
import socket
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from urllib.parse import unquote
from zipfile import ZipFile

import build
import check
import dns_report
import exact
import regions
import verify_assets


class DomainTests(unittest.TestCase):
    def test_matching(self):
        rules = check.load_rules()

        def match(name):
            return [file for host, (kind, file) in rules.items()
                    if name == host or (kind == "DOMAIN-SUFFIX" and name.endswith("." + host))]

        cases = {
            "login.steamchina.com": "Game/SteamChina",
            "player.kick.com": "Media/Kick",
            "streaming.mastodon.social": "Social/MastodonSocial",
            "api.siliconflow.cn": "AI/SiliconFlowCN",
            "api.siliconflow.com": "AI/SiliconFlow",
            "iosapps.itunes.apple.com": "Apple/AppStore",
            "apple-relay.mask.apple-dns.net": "Apple/AppleIntelligence",
            "yt3.googleusercontent.com": "Media/YouTube",
            "cdn1.cdn-telegram.org": "Social/Telegram",
            "updates.tdesktop.com": "Social/Telegram",
            "ys.mihoyo.com": "Game/MiHoYo",
            "www.huolala.cn": "Transit/Huolala",
            "www.antigravity.google": "AI/Antigravity",
            "cloudcode-pa.googleapis.com": "AI/Antigravity",
            "businessaicode.googleapis.com": "AI/Antigravity",
            "api.muse.ai": "AI/Muse",
            "api.x.ai": "AI/Grok-Platform",
            "private-user-images.githubusercontent.com": "Developer/GitHub",
            "obs.line-apps.com": "Social/LINE",
            "android.clients.google.com": "Google/Play",
            "jules.google.com": "AI/Gemini",
            "aiplatform.googleapis.com": "Google/Cloud",
            "init.ess.apple.com": "Apple/Messaging",
            "weather-data.apple.com": "Apple/Weather",
            "www.meta.ai": "AI/MetaAI",
            "api.deepl.com": "AI/DeepL",
            "api.coze.cn": "AI/CozeCN",
            "www.larksuite.com": "Productivity/Lark",
            "vault.bitwarden.com": "Productivity/Bitwarden",
            "controlplane.tailscale.com": "Developer/Tailscale",
            "dns.nextdns.io": "Network/NextDNS",
            "www.189.cn": "China/ChinaTelecom",
            "audio-ssl.itunes.apple.com": "Apple/AppleMusic",
            "catalog.blzstatic.com": "Game/Blizzard",
            "cdn-0.nflximg.com": "Media/Netflix",
            "cdn-1.nflximg.com": "Media/Netflix",
            "cdn-2.nflximg.com": "Media/Netflix",
            "assets.huluim.com": "Media/Hulu",
            "assetshuluimcom-a.akamaihd.net": "Media/Hulu",
            "static-cdn.jtvnw.net": "Media/Twitch",
            "jtvnw.twitchcdn.net": "Media/Twitch",
            "www-apple-com.translate.goog": "Google/Translate",
            "developers-google-com.translate.goog": "Google/Translate",
            "www.freshippo.com": "Food/Hema",
            "www.uber.com": "Transit/Uber",
            "www.ubereats.com": "Food/UberEats",
            "food.grab.com": "Food/GrabFood",
            "www.grab.com": "Transit/Grab",
            "api.jdl.com": "Logistics/JDL",
            "www.jd.com": "Shopping/JD",
            "hotel.fliggy.com": "Travel/Fliggy",
            "www.airchina.com.cn": "Airlines/AirChina",
            "data.weather.gov.hk": "PublicService/HKO",
            "www.gov.cn": "PublicService/GovCN",
            "gjzwfw.www.gov.cn": "PublicService/GovernmentServices",
            "www.sf-express.com": "China/SFExpress",
            "hk.sf-express.com": "Logistics/SFHK",
            "www.apple.com": "Apple/AppleWeb",
            "developers.google.cn": "Google/Developers",
            "m365.cloud.microsoft": "Microsoft/Microsoft365Portal",
            "www.amazon.com": "Shopping/Amazon",
            "music.amazon.com": "Music/AmazonMusic",
            "play.qobuz.com": "Music/Qobuz",
            "luna.amazon.com": "Game/Luna",
            "gamejoin.roblox.com": "Game/Roblox",
            "webinstallers.gog-statics.com": "Game/GOGDownload",
            "dashscope.aliyuncs.com": "AI/Qwen-API",
            "api.moonshot.cn": "AI/Kimi-API",
            "al.hls.huya.com": "Media/HuyaLive",
            "player-services.paramountplus.com": "Media/ParamountPlus",
            "time.google.com": "Network/GoogleTime",
            "cloudflare-dns.com": "Network/CloudflareDNS",
            "aws.amazon.com": "Cloud/AWS",
            "www.cloudflare.com": "Cloud/Cloudflare",
            "speed.cloudflare.com": "SpeedTest/Cloudflare",
            "cloud.baidu.com": "Cloud/BaiduCloud",
            "map.baidu.com": "China/BaiduMaps",
            "pay.wechatpay.cn": "Finance/WeChatPay",
            "pay.weixin.qq.com": "Social/WeChat",
            "www.icbc.com.cn": "Finance/ICBC",
            "www.pinduoduo.com": "Shopping/Pinduoduo",
            "www.jetbrains.net": "Developer/JetBrains",
            "b23.tv": "Media/Bilibili",
            "tidalhifi.com": "Media/Tidal",
            "chatgpt.com": "AI/ChatGPT",
            "ws.chatgpt.com": "AI/ChatGPT",
            "api.openai.com": "AI/OpenAI-API",
            "cdn.files.1drv.com": "Microsoft/OneDrive",
            "video.bsky.app": "Social/Bluesky",
            "prod-static.disney-plus.net": "Media/DisneyShared",
            "checkout.steampowered.com": "Game/SteamStore",
            "avatars.fastly.steamstatic.com": "Game/SteamCommunity",
            "avatars.steamstatic.com": "Game/SteamCommunity",
            "bvc-drm.bilivideo.com": "Media/Bilibili",
            "qqmusic.qq.com": "Media/QQMusic",
            "slack-imgs.com": "Productivity/Slack",
            "accounts.google.com": "Google/Accounts",
            "www.figma.com": "Productivity/Figma",
        }
        for name, path in cases.items():
            self.assertEqual(match(name), ["Surge/" + path + ".list"])
        for name in ("other.steamchina.com", "x.player.kick.com", "other.mastodon.social",
                     "test.api.siliconflow.cn", "api.siliconflow.com.example",
                     "huluim.com", "www.huluim.com", "test.assets.huluim.com",
                     "nflximg.com", "other.nflximg.com", "x.cdn-0.nflximg.com",
                     "twitchcdn.net", "other.twitchcdn.net", "unrelated.akamaihd.net",
                     "translate.goog.example", "othertranslate.goog", "other.goog",
                     "other.cloud.microsoft", "tenant.developers.google.cn",
                     "www.hema.com", "x.hotel.fliggy.com", "x.api.jdl.com",
                     "other.gov.cn", "other.www.gov.cn", "www.gov.cn.example",
                     "unknown.uber.com", "unrelated.grab.com", "x.12306.cn",
                     "unrelated.apple.com", "www.icbc.com", "www.pdd.com", "tenant.amazonaws.com",
                     "accounts.google.cn", "figmausercontent.com", "x.figmausercontent.com",
                     "x.qqmusic.qq.com", "x.slack-imgs.com",
                     "x.music.amazon.com", "test.dashscope.aliyuncs.com",
                     "cdn.gog-statics.com", "x.time.google.com", "examplehuya.com",
                     "test.b23.tv", "test.jetbrains.net", "test.tidalhifi.com",
                     "examplechatgpt.com", "chatgpt.com.example", "x.api.openai.com",
                     "example.1drv.com", "bsky.video", "unrelated.googleapis.com"):
            self.assertEqual(match(name), [])

    def test_public_icon_comparisons(self):
        signature, *urls = verify_assets.ICONS["Hulu"]
        image = signature + b"example"
        with patch.object(verify_assets, "fetch", return_value=image):
            self.assertEqual(len(verify_assets.verify(signature, *urls)), 64)
        for data in (b"", b"<html>blocked", image + b"changed",
                     signature + bytes(verify_assets.LIMIT)):
            with patch.object(verify_assets, "fetch", side_effect=[image, data, image]):
                with self.assertRaises(ValueError):
                    verify_assets.verify(signature, *urls)

    def test_reject_bad_input(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(check, "ROOT", Path(tmp)):
            folder = Path(tmp) / "Surge"
            folder.mkdir()
            (folder / "A.list").write_text("DOMAIN-SUFFIX,example.org\n")
            for bad in ("", "DOMAIN-SUFFIX,example.org", "DOMAIN,www.example.org",
                        "DOMAIN,invalid..example", "DOMAIN,other.org,policy"):
                (folder / "B.list").write_text(bad)
                with self.assertRaises(ValueError):
                    check.load_rules()

    def test_specific_hosts(self):
        rules = check.load_rules()
        details = check.check_specific(rules, check.check_sources(rules))
        for host, target in (("gamejoin.roblox.com", "Game/RobloxJoin"),
                             ("sessiondirectory.xboxlive.com", "Game/XboxSessions"),
                             ("accounts.spotify.com", "Music/SpotifyAuth"),
                             ("api.deepseek.com", "AI/DeepSeekAPI"),
                             ("usher.ttvnw.net", "Media/TwitchPlayback")):
            self.assertEqual(details[host], ("DOMAIN", f"Specific/{target}.list"))
        self.assertNotIn("www.roblox.com", details)

    def test_service_boundaries(self):
        rules = check.load_rules()
        details = check.check_specific(rules, check.check_sources(rules))
        for host, target in (
            ("piston-meta.mojang.com", "Game/MinecraftVersion"),
            ("piston-data.mojang.com", "Game/MinecraftData"),
            ("voice.roblox.com", "Game/RobloxVoice"),
            ("gateway.discord.gg", "Social/DiscordGateway"),
            ("latency.discord.media", "Social/DiscordVoiceLatency"),
            ("sfu.voip.signal.org", "Social/SignalSFU"),
            ("a.upload.youtube.com", "Media/YouTubeUpload"),
            ("al.hls.huya.com", "Media/HuyaHLS"),
            ("al.flv.huya.com", "Media/HuyaFLV"),
            ("api.openai.com", "AI/OpenAIAPI"),
            ("platform.openai.com", "AI/OpenAIPlatform"),
            ("api.siliconflow.cn", "AI/SiliconFlowAPI"),
            ("api.siliconflow.com", "AI/SiliconFlowGlobalAPI"),
        ):
            self.assertEqual(details[host], ("DOMAIN", f"Specific/{target}.list"))
            self.assertNotIn("other." + host, details)

    def test_specific_index_validation(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(check, "ROOT", Path(tmp)):
            folder = Path(tmp) / "Specific"
            folder.mkdir()
            item = folder / "Test.list"
            index = Path(tmp) / "SPECIFIC.md"
            host = "play.svc.example.org"
            row = (f"| [Test](Specific/Test.list) | [Base](Surge/Base.list) | `{host}` | "
                   f"[Docs](https://example.org) | [原文]({check.RAW}Specific/Test.list) |")
            rules = {"example.org": ("DOMAIN-SUFFIX", "Surge/Base.list")}
            item.write_text(f"DOMAIN,{host}\n")
            index.write_text(row)
            self.assertIn(host, check.check_specific(rules, {"example.org"}))
            with self.assertRaises(ValueError):
                check.check_specific(rules, set())
            for invalid in ("", row + "\n" + row, row.replace("Base.list", "Other.list"),
                            row.replace(host, "other.example.org"), row.replace(check.RAW, ""),
                            row.replace("[Docs](https://example.org)", "")):
                index.write_text(invalid)
                with self.assertRaises(ValueError):
                    check.check_specific(rules, {"example.org"})
            for kind, name in (("DOMAIN-SUFFIX", host), ("DOMAIN", "example.org"),
                               ("DOMAIN", "play.badexample.org")):
                item.write_text(f"{kind},{name}\n")
                index.write_text(row.replace(host, name))
                with self.assertRaises(ValueError):
                    check.check_specific(rules, {"example.org"})

    def test_documented_subset_and_parent(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(check, "ROOT", Path(tmp)):
            folder = Path(tmp) / "Specific"
            folder.mkdir()
            item = folder / "Part.list"
            index = Path(tmp) / "SPECIFIC.md"
            host, other = "login.example.org", "files.example.org"
            base = ("DOMAIN", "Surge/Base.list")
            rules = {host: base, other: base}
            row = (f"| [Part](Specific/Part.list) | [Base](Surge/Base.list) | `{host}` | "
                   f"[Docs](https://example.org) | [原文]({check.RAW}Specific/Part.list) |")
            item.write_text(f"DOMAIN,{host}\n")
            index.write_text(row)
            self.assertIn(host, check.check_specific(rules, {host}))
            with self.assertRaises(ValueError):
                check.check_specific(rules, {other})
            with self.assertRaises(ValueError):
                check.check_specific({host: base}, {host})
            with self.assertRaises(ValueError):
                check.check_specific({host: ("DOMAIN", "Surge/Other.list"), other: base}, {host})
            with self.assertRaises(ValueError):
                check.check_specific({host: ("DOMAIN-SUFFIX", base[1]), other: base}, {host})

    def test_specific_ownership_and_dns(self):
        rules = check.load_rules()
        details = check.check_specific(rules, check.check_sources(rules))
        queries = dns_report.query_rules(rules)
        hosts = exact.collect(rules, check.check_sources(rules), details)
        domain_rules = {k for k, (kind, _) in rules.items() if kind in check.DOMAIN_KINDS}
        self.assertEqual(queries.keys(), domain_rules | details.keys() | hosts.keys())
        self.assertEqual(queries["api.github.com"], ("DOMAIN", "Specific/Developer/GitHubAPI.list"))
        self.assertEqual(queries["cli.github.com"], ("DOMAIN", "Exact/Developer/GitHub.list"))
        self.assertEqual(queries["github.com"], rules["github.com"])
        for host in rules.keys() & details.keys():
            self.assertEqual(queries[host], rules[host])
        for host, name in (("osrecovery.apple.com", "Apple/SystemRecovery"),
                           ("drive.usercontent.google.com", "Google/DriveDownload"),
                           ("drive-data-export.usercontent.google.com", "Google/DriveExport"),
                           ("passwordreset.microsoftonline.com", "Microsoft/PasswordReset"),
                           ("msedge.b.dl.delivery.mp.microsoft.com", "Microsoft/EdgeDelivery"),
                           ("api.push.apple.com", "Apple/APNsProduction")):
            self.assertEqual(details[host], ("DOMAIN", f"Specific/{name}.list"))
        self.assertEqual(queries["api.push.apple.com"], details["api.push.apple.com"])
        self.assertNotIn("drive.googleapis.com", details)

    def test_no_address_does_not_mean_dead_suffix(self):
        with patch.object(socket, "getaddrinfo", side_effect=socket.gaierror(socket.EAI_NONAME, "")), \
                patch("time.sleep"):
            for kind, expected in (("DOMAIN", "主机无记录"), ("DOMAIN-SUFFIX", "根域无记录")):
                self.assertEqual(dns_report.lookup(("example.org", (kind, "test")))[-1], expected)

    def test_validate_samples(self):
        rules = {"example.org": ("DOMAIN-SUFFIX", "test"), "other.org": ("DOMAIN", "test")}
        header = "suffix,sample,reference\n"
        row = "example.org,cdn.example.org,https://example.org/\n"
        with tempfile.TemporaryDirectory() as tmp, patch.object(check, "ROOT", Path(tmp)):
            path = Path(tmp) / "tools/dns_samples.csv"
            path.parent.mkdir()
            path.write_text(header + row)
            self.assertEqual(check.load_samples(rules), {"example.org": "cdn.example.org"})
            for sample in ("", row + row, row.replace("cdn.", ""), row.replace("cdn.", "bad"),
                           row.replace("example.org", "other.org"), row.replace("https://", "")):
                path.write_text(header + sample)
                with self.assertRaises(ValueError):
                    check.load_samples(rules)

    def test_samples_are_counted_separately(self):
        def fake_lookup(item):
            host, (kind, path) = item
            return path, kind, host, "已解析" if host.startswith("cdn.") else "根域无记录"

        rules = {"example.org": ("DOMAIN-SUFFIX", "base")}
        samples = {"example.org": "cdn.example.org"}
        with patch.object(dns_report, "lookup", side_effect=fake_lookup) as lookup:
            rows, probes = dns_report.observe(rules, samples)
            self.assertEqual(len(rows), 1)
            self.assertEqual(probes, [("example.org", "根域无记录", "cdn.example.org", "已解析")])
            self.assertEqual(lookup.call_count, 2)
            lookup.reset_mock()
            rules["cdn.example.org"] = ("DOMAIN", "specific")
            rows, probes = dns_report.observe(rules, samples)
            self.assertEqual(lookup.call_count, 2)
            self.assertEqual(len(rows), 2)
            self.assertIn(("specific", "DOMAIN", "cdn.example.org", "已解析"), rows)

    def test_daily_services(self):
        rules = check.load_rules()
        sources = check.check_sources(rules)
        details = check.check_specific(rules, sources)
        categories = {"Transit", "Airlines", "Travel", "Food", "Logistics", "PublicService"}
        for host, (kind, name) in rules.items():
            if name.split("/")[1] in categories:
                self.assertEqual(kind, "DOMAIN")
                self.assertIn(host, sources)
        for host, part, parent in (
            ("kyfw.12306.cn", "RailBooking", "China/ChinaRail"),
            ("hotels.ctrip.com", "CtripHotels", "China/Ctrip"),
            ("waimai.meituan.com", "MeituanDelivery", "China/Meituan"),
            ("trackings.post.japanpost.jp", "JapanPostTracking", "Logistics/JapanPost"),
            ("login.gjzwfw.gov.cn", "GovLogin", "PublicService/GovernmentServices"),
        ):
            self.assertEqual(details[host], ("DOMAIN", f"Specific/Life/{part}.list"))
            self.assertEqual(rules[host], ("DOMAIN", f"Surge/{parent}.list"))
        catalog = (check.ROOT / "CATALOG.md").read_text(encoding="utf-8")
        self.assertIn("[京东物流 · JDL](Surge/Logistics/JDL.list)", catalog)

    def test_specific_category_totals(self):
        rules = check.load_rules()
        docs = check.check_sources(rules)
        details = check.check_specific(rules, docs)
        meta = regions.check()
        readme = (check.ROOT / "README.md").read_text(encoding="utf-8")
        row = next(line for line in readme.splitlines() if "(SPECIFIC.md#游戏) |" in line)
        stale = re.sub(r"\| \d+ \| \d+ \|", "| 0 | 0 |", row)
        self.assertNotEqual(row, stale)
        self.assertEqual(build.refresh(readme.replace(row, stale), rules, docs, meta, details), readme)
        for replacement in ("", row + "\n" + row):
            with self.assertRaises(ValueError):
                build.refresh(readme.replace(row, replacement), rules, docs, meta, details)

    def test_exact_services(self):
        rules = check.load_rules()
        docs = check.check_sources(rules)
        details = check.check_specific(rules, docs)
        hosts = exact.collect(rules, docs, details)
        actual = check.load_rules("Exact")
        self.assertEqual(actual, {h: ("DOMAIN", exact.target(path)) for h, path in hosts.items()})
        self.assertTrue(details.keys() <= hosts.keys())
        self.assertTrue({h for h in docs if rules[h][0] == "DOMAIN"} <= hosts.keys())
        self.assertFalse((rules.keys() - docs) & hosts.keys())
        for h, path in (("www.notion.so", "Productivity/Notion"),
                        ("github.com", "Developer/GitHub"), ("api.github.com", "Developer/GitHub"),
                        ("ws.chatgpt.com", "AI/ChatGPT"), ("api.openai.com", "AI/OpenAI-API"),
                        ("api.hf.space", "AI/HuggingFace"), ("api.bitbucket.org", "Developer/Bitbucket")):
            self.assertEqual(actual[h], ("DOMAIN", "Exact/" + path + ".list"))
        for h in ("tenant.notion.site", "tenant.hf.space", "tenant.canva.site", "other.github.com",
                  "tenant.bitbucket.io", "other.api.openai.com", "cache.example.steamcontent.com"):
            self.assertNotIn(h, actual)
        self.assertIn("bilivideo.cn", docs)
        self.assertNotIn("bilivideo.cn", actual)

    def test_exact_supplement_validation(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(check, "ROOT", Path(tmp)):
            path = Path(tmp) / "tools/exact_hosts.csv"
            path.parent.mkdir()
            header = "file,host,reference\n"
            row = "Surge/A.list,web.example.org,https://example.org/\n"
            rules = {"example.org": ("DOMAIN-SUFFIX", "Surge/A.list"),
                     "cdn.example.net": ("DOMAIN", "Surge/B.list")}
            path.write_text(header + row)
            docs = set(rules)
            self.assertEqual(exact.collect(rules, docs, {})["web.example.org"], "Surge/A.list")
            with self.assertRaises(ValueError):
                exact.collect(rules, {"cdn.example.net"}, {})
            with self.assertRaises(ValueError):
                exact.collect(rules, docs, {"web.example.org": ("DOMAIN", "Specific/A.list")})
            for bad in (row + row, row.replace("A.list", "B.list"), row.replace("web.", "bad"),
                        row.replace("web.", "*."), row.replace("https:", "http:"),
                        row.replace("https://example.org/", ""), row.replace("web.example.org", "cdn.example.net"),
                        "Surge/B.list,x.cdn.example.net,https://example.net/\n"):
                path.write_text(header + bad)
                with self.assertRaises(ValueError):
                    exact.collect(rules, docs, {})

    def test_exact_catalog(self):
        text = (check.ROOT / "EXACT.md").read_text(encoding="utf-8")
        urls = re.findall(r"\[原文\]\(" + re.escape(check.RAW) + r"([^)]+)\)", text)
        files = [p.relative_to(check.ROOT).as_posix() for p in (check.ROOT / "Exact").rglob("*.list")]
        self.assertCountEqual([unquote(url) for url in urls], files)

    def test_catalog_links(self):
        text = (check.ROOT / "CATALOG.md").read_text(encoding="utf-8")
        urls = re.findall(r"\[原文\]\(https://raw\.githubusercontent\.com/Luke-Lab666/FlowAtlas/main/([^)]+)\)", text)
        expected = {p.relative_to(check.ROOT).as_posix()
                    for folder in ("Surge", "Regions")
                    for p in (check.ROOT / folder).rglob("*.list")}
        self.assertCountEqual([unquote(url) for url in urls], expected)

    def test_archives(self):
        rules = check.load_rules()
        docs = check.check_sources(rules)
        pending = check.check_pending(rules, docs)
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp)
            details = check.check_specific(rules, docs)
            files = exact.files(exact.collect(rules, docs, details))
            build.export(dest, rules, docs, details, files)
            with ZipFile(dest / "Surge-Exact.zip") as z:
                self.assertCountEqual(z.namelist(), [exact.target(n) for n in files])
                for path in z.namelist():
                    self.assertEqual(z.read(path), (check.ROOT / path).read_bytes())
            for name, hosts in (("Rules", set(rules)), ("Specific", set(details))):
                with ZipFile(dest / f"Surge-{name}.zip") as z:
                    actual = {line.split(",")[1] for p in z.namelist()
                              for line in z.read(p).decode().splitlines()}
                    self.assertEqual(actual, hosts)
            for name, folder in (("Bundles", "Bundles/RuleSet"), ("DomainSet", "Bundles/DomainSet")):
                with ZipFile(dest / f"Surge-{name}.zip") as z:
                    expected = [p.relative_to(check.ROOT).as_posix()
                                for p in (check.ROOT / folder).rglob("*.list")]
                    self.assertCountEqual(z.namelist(), expected)
                    for path in z.namelist():
                        self.assertEqual(z.read(path), (check.ROOT / path).read_bytes())
            self.assertEqual(set(rules) - docs, pending)


class RegionTests(unittest.TestCase):
    def test_arbitrary_ipv4_count(self):
        nets = regions.ranges("ipv4", "1.0.0.1", "7")
        self.assertEqual([str(n) for n in nets], ["1.0.0.1/32", "1.0.0.2/31", "1.0.0.4/30"])

    def test_ipv6_prefix(self):
        self.assertEqual(regions.ranges("ipv6", "2400::", "32"), [ip.ip_network("2400::/32")])
        with self.assertRaises(ValueError):
            regions.ranges("ipv6", "2400::1", "32")

    def test_overlap_and_adjacent(self):
        a = ip.ip_network("1.0.0.0/24")
        for b in (a, ip.ip_network("1.0.0.128/25")):
            with self.assertRaises(ValueError):
                regions.check_networks([(a, "CN"), (b, "JP")])
        regions.check_networks([(a, "CN"), (ip.ip_network("1.0.1.0/24"), "JP")])

    def test_truncated(self):
        with self.assertRaises(ValueError):
            regions.parse(b"2|apnic|20240101|1|19830613|20240101|+1000\napnic|*|ipv4|*|1|summary\n")

    def test_generated_snapshot(self):
        raw = b"""2|apnic|20240101|3|19830613|20240101|+1000
apnic|*|ipv4|*|2|summary
apnic|*|ipv6|*|1|summary
apnic|CN|ipv4|1.0.0.0|128|20240101|allocated
apnic|CN|ipv4|1.0.0.128|128|20240101|assigned
apnic|CN|ipv6|2400::|32|20240101|allocated
"""
        with patch.object(regions, "CODES", ("CN",)), tempfile.TemporaryDirectory() as tmp:
            files = regions.generate(raw)
            self.assertEqual(files["CN-IPv4.list"], b"IP-CIDR,1.0.0.0/24\n")
            self.assertEqual(files["CN-IPv6.list"], b"IP-CIDR6,2400::/32\n")
            self.assertEqual(files["CN.list"], b"IP-CIDR,1.0.0.0/24\nIP-CIDR6,2400::/32\n")
            for name, content in files.items():
                (Path(tmp) / name).write_bytes(content)
            regions.check(Path(tmp))
            (Path(tmp) / "CN-IPv4.list").write_bytes(b"")
            with self.assertRaises(ValueError):
                regions.check(Path(tmp))
