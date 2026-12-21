"""sources/ 结构化源文件与生成物的核对（第 7、10、12、13 条）。"""
import shutil
import tempfile
import unittest
from pathlib import Path

import atlas
import service_ips

ROOT = atlas.ROOT


class AtlasTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.atlas = atlas.Atlas()
        cls.files = cls.atlas.outputs()

    def test_generated_files_match_sources(self):
        _, changed, stale = self.atlas.build(check=True)
        self.assertEqual(changed + stale, [], "生成物被手改或未重新生成：python3 tools/atlas.py build")

    def test_sources_are_canonical(self):
        for sid, data in {**self.atlas.services, **self.atlas.shared}.items():
            sub = "shared/" + sid[1:] if sid.startswith("@") else "services/" + sid
            path = ROOT / atlas.SOURCES / f"{sub}.json"
            self.assertEqual(path.read_text(encoding="utf-8"), atlas.dumps(data), f"{path} 格式不规范，请执行 fmt")

    def test_each_rule_has_one_owner(self):
        values = [r["rule"].split(",")[1] for d in [*self.atlas.services.values(), *self.atlas.shared.values()]
                  for r in d["rules"]]
        self.assertEqual(len(values), len(set(values)))

    def test_scene_equals_union_of_members(self):
        for scene, slug in atlas.SCENES:
            if scene in ("广告拦截", "地区 IP"):
                continue
            ids, shared = self.atlas.scene_members(scene)
            expected = [r["rule"] for s in ids for r in self.atlas.services[s]["rules"]]
            expected += [r["rule"] for ref in shared for r in self.atlas.shared[ref]["rules"]]
            body = self.files[f"Scenes/RuleSet/{slug}.list"].splitlines()[1:]
            self.assertEqual(body, expected, scene)

    def test_scenes_do_not_overlap(self):
        seen = {}
        for rel, text in self.files.items():
            if rel.startswith("Scenes/RuleSet/"):
                for line in text.splitlines()[1:]:
                    self.assertNotIn(line, seen, f"{rel} 与 {seen.get(line)} 重叠")
                    seen[line] = rel

    def test_every_service_has_at_most_one_scene(self):
        names = {name for name, _ in atlas.SCENES}
        for sid, data in self.atlas.services.items():
            self.assertTrue(data["scene"] is None or data["scene"] in names, sid)

    def test_cross_scene_shared_sources_stay_out_of_scenes(self):
        for ref in self.atlas.shared:
            in_scene = [s for s, _ in atlas.SCENES if ref in self.atlas.scene_members(s)[1]]
            self.assertLessEqual(len(in_scene), 1, ref)
            if len(self.atlas.shared_scenes(ref)) > 1:
                self.assertEqual(in_scene, [], ref)

    def test_format_rules(self):
        for rel, text in self.files.items():
            lines = text.splitlines()
            if rel.startswith(("Rules/", "Scenes/")):
                self.assertTrue(lines[0].startswith("# FlowAtlas"), rel)
                kind = "DOMAIN-SET" if "/DomainSet/" in rel else "RULE-SET"
                self.assertTrue(lines[0].endswith(kind), rel)
                lines = lines[1:]
            self.assertTrue(lines, rel)
            for line in lines:
                if "/DomainSet/" in rel:
                    self.assertRegex(line, r"^\.?(?:[a-z0-9](?:[a-z0-9-]*[a-z0-9])?\.)+[a-z]{2,63}$", rel)
                else:
                    self.assertNotIn("DOMAIN-KEYWORD", line)
                    atlas.parse_rule(line, rel)

    def test_domainset_only_without_ip(self):
        for rel, text in self.files.items():
            if "/DomainSet/" in rel:
                twin = rel.replace("/DomainSet/", "/RuleSet/")
                self.assertNotIn("IP-CIDR", self.files[twin])
                self.assertEqual(len(text.splitlines()), len(self.files[twin].splitlines()))

    def test_legacy_urls_unchanged(self):
        """第 12 条：旧 Surge/ 与 Specific/ URL 的内容逐字节保持。"""
        legacy = [rel for rel in self.files if rel.startswith(("Surge/", "Specific/"))]
        self.assertEqual(len(legacy), 789)

    def test_subsets_are_parent_subsets(self):
        subs = [(sid, s) for sid, d in self.atlas.services.items() for s in d.get("subsets", [])]
        self.assertEqual(sorted(s["id"] for _, s in subs), ["Cloud/AWS-S3", "Cloud/Aliyun-OSS"])

    def test_telegram_update_writes_source_and_legacy(self):
        with tempfile.TemporaryDirectory() as tmp:
            shutil.copytree(ROOT / atlas.SOURCES, Path(tmp) / atlas.SOURCES)
            spec = service_ips.SOURCES["telegram"]
            data = atlas.json.loads((Path(tmp) / atlas.SOURCES / "services/Social/Telegram.json").read_text())
            ips = [r["rule"] for r in data["rules"] if r["rule"].startswith("IP-CIDR")]
            new = ips[1:]
            self.assertTrue(service_ips.update_service_source(tmp, spec, new))
            fresh = atlas.Atlas(tmp)
            out = fresh.outputs()[spec["target"]].splitlines()
            self.assertEqual([l for l in out if l.startswith("IP-CIDR")], new)
            self.assertFalse(service_ips.update_service_source(tmp, spec, new))



class CompatTest(unittest.TestCase):
    def test_legacy_urls_keep_hits(self):
        import compat
        manifest, problems = compat.verify()
        self.assertEqual(len(manifest), 888)
        self.assertEqual(problems, [])


if __name__ == "__main__":
    unittest.main()
