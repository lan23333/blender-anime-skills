"""Run python -B -X utf8 tools/test_find_task.py without Blender."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

PLUGIN = Path(__file__).resolve().parents[1] / "plugins/blender-anime"
SCRIPT = PLUGIN / "skills/guide/scripts/find_task.py"
sys.path.insert(0, str(SCRIPT.parent))
import find_task


class FindTaskTests(unittest.TestCase):
    def test_game_hair(self):
        cases = [
            ("别的游戏怎么做精细的头发", "分层搭精细头发"),
            ("怎样做细腻的长发", "分层搭精细头发"),
            ("头发一坨坨的", "塑料感"),
            ("头发看上去太塑料了", "塑料感"),
            ("后面头发悬空了", "后发悬空"),
            ("刘海会不会太厚", "后发悬空"),
            ("侧面看鬓发遮住眼尾", "侧面发束挡眼"),
            ("刘海挡眼，侧脸看不清", "侧面发束挡眼"),
            ("从侧视看不到眼睛，可能是前发", "侧面发束挡眼"),
            ("发顶出现暗斑", "发根暗斑"),
            ("发丝纹理方向错了", "发流 UV"),
            ("马尾扎点露出发根截面", "扎点露茬"),
            ("白挑染旁发片像被平切了", "扎点露茬"),
            ("发束重导后分裂顶点数变化", "扎点露茬"),
            ("耳后到马尾有一道黑缝", "耳后黑缝"),
            ("发束导入后零切线", "耳后黑缝"),
            ("LOD2 头发黑线变粗", "耳后黑缝"),
            ("发束切线变成零向量", "耳后黑缝"),
            ("耳后发束接头截平", "耳后接头"),
            ("肩外两根细弧像提带", "耳后接头"),
            ("发束减面后发生自交", "发尾折角"),
            ("LOD2 发尾有折角", "发尾折角"),
        ]
        for query, title in cases:
            with self.subTest(query=query):
                first = find_task.search(query, limit=1)[0]
                self.assertEqual(first["path"], "skills/hair/references/fine-hair.md")
                self.assertIn(title, first["title"])
        self.assertFalse(any(hit["skill"] == "hair" for hit in find_task.search("游戏开发流程")))
        for query, owner in [("头发转头才漂移", "motion"), ("刘海遮住眼睛", "turnaround"),
                             ("发现裙摆有折角", "wardrobe"), ("前臂UV拉伸", "uv")]:
            with self.subTest(query=query):
                self.assertEqual(find_task.search(query)[0]["skill"], owner)

    def test_actions_and_sources(self):
        cases = [
            ("全身比例和肌肉检查", "corrections", "骨盆"),
            ("绑骨检查", "corrections", "局部轴"),
            ("双持握枪", "corrections", "前臂"),
            ("走跑切换", "corrections", "脚尖"),
            ("全流程复测", "corrections", "源文件"),
            ("角色的脸会不会太尖了些", "turnaround", "正面沿颊峰"),
            ("下巴特别长", "turnaround", "正面沿颊峰"),
            ("下颌线", "turnaround", "正面沿颊峰"),
            ("脸型尖", "turnaround", "正面沿颊峰"),
            ("嘴太厚", "turnaround", "先区分唇厚"),
            ("唇太厚", "turnaround", "先区分唇厚"),
            ("唇部", "turnaround", "先区分唇厚"),
            ("嘴唇呢", "turnaround", "先区分唇厚"),
            ("嘴角夹住", "turnaround", "嘴角夹痕"),
            ("唇线像刀刻", "turnaround", "侧看唇峰"),
            ("三角肌轮廓", "character", "三角肌包住"),
            ("整个手臂的肌肉线条像面条", "character", "区分原因"),
            ("肘部突然收窄", "character", "肘内侧观察"),
            ("手腕向内收又向外伸", "character", "腕部从上方"),
            ("前臂旋前扭曲", "character", "肱桡肌从"),
            ("手臂截面", "character", "截面脚本"),
            ("接手已有工程", "guide", "当前场景"),
            ("布尔开孔", "basics", "独立切体"),
            ("从零搭素体", "character", "颅腔"),
            ("侧面眼睛像斜板", "turnaround", "窄竖带"),
            ("眼睛怎么不是垂直的", "turnaround", "同一 X"),
            ("正面像，转头不像", "turnaround", "灰模"),
            ("眨眼半闭穿模", "turnaround", "闭眼落点"),
            ("材质转灯才出错", "shading", "光照层"),
            ("头发像面条", "hair", "扁截面"),
            ("跑步脚滑", "review", "投影位移"),
            ("按原画叠图验收", "review", "半透明叠图"),
            ("同一笔画到两边", "uv", "关闭笔刷对称"),
            ("裙子穿腿", "wardrobe", "只在动作中穿体"),
            ("怎么画眼睛", "paint", "先铺眼白"),
            ("动画循环卡顿", "motion", "避免重复首帧"),
            ("眼睛看起来斜", "turnaround", "窄竖带"),
            ("侧脸看眼睛这角度不合理", "turnaround", "侧看上下深度"),
            ("侧面眼睛上面往后倒", "turnaround", "侧看上下深度"),
            ("睁眼闭眼都正常，中间眼皮夹进眼球", "turnaround", "闭眼落点"),
            ("上眼皮和下眼皮相交", "turnaround", "闭眼落点"),
            ("导出后变形", "review", "干净环境重新导入"),
            ("导出后骨骼不对", "review", "骨架动作"),
            ("眼珠转动时穿睑", "turnaround", "球心"),
            ("板眼侧面消失", "turnaround", "保住中排"),
            ("加了刘海眼距变窄", "turnaround", "保住眼位"),
            ("肩甲偏移到后面了", "wardrobe", "标出接触点"),
            ("脚跟应该先着地", "review", "分段换点"),
            ("靴子展开后格子变形", "uv", "标缝"),
            ("刘海像管子", "hair", "扁截面"),
            ("头发高光", "shading", "高光"),
        ]
        for query, skill, action in cases:
            with self.subTest(query=query):
                hits = find_task.search(query)
                self.assertLessEqual(len(hits), 3)
                self.assertEqual(hits[0]["skill"], skill)
                self.assertIn(action, hits[0]["excerpt"])
                source = (PLUGIN / hits[0]["path"]).read_text(encoding="utf-8").splitlines()
                self.assertIn(action, source[hits[0]["line"] - 1])
                for hit in hits:
                    self.assertLessEqual(len(hit["excerpt"]), 260)
                    self.assertNotIn("https://", hit["excerpt"])
                    self.assertTrue(hit["title"])
        self.assertIn("比较静置", find_task.search("裙子穿腿")[1]["excerpt"])

    def test_neck(self):
        cases = [
            ("把头接上", "两圈如何接合"),
            ("把原头模接到新身体", "两圈如何接合"),
            ("脖子好像向外走了然后又往里收了", "先鼓再收"),
            ("脖子一个粗一个细", "先鼓再收"),
            ("头模和身体接不上", "两圈如何接合"),
            ("转头时领口穿模", "转头裂缝"),
            ("脖子太长了，是头小了吗", "颈长"),
            ("正面看喉咙那有个很明显的痕迹", "一道线"),
            ("UE5 导出后颈部裂开", "转头裂缝"),
            ("颈部接缝在张口形态键下裂开", "转头裂缝"),
            ("接脖子以后用白模多光照复测", "两圈如何接合"),
        ]
        for query, part in cases:
            with self.subTest(query=query):
                first = find_task.search(query, limit=1)[0]
                self.assertEqual(first["skill"], "neck")
                self.assertIn(part, first["title"])
        for query in ("耳后发束接头截平", "调整头身比", "头发扫过脖子", "下巴太尖", "导出后肘部变形"):
            matches = find_task.search(query, limit=1)
            self.assertFalse(matches and matches[0]["skill"] == "neck", query)

    def test_arm_context(self):
        for query, skill in [("导出后肘部变形", "review"), ("前臂UV拉伸", "uv"),
                             ("前臂权重", "motion"), ("发现手臂像面条", "character"),
                             ("手臂像直管", "character"), ("上臂像圆柱", "character")]:
            with self.subTest(query=query):
                self.assertEqual(find_task.search(query)[0]["skill"], skill)
        self.assertIn("截面脚本", find_task.search("小臂截面")[0]["excerpt"])

    def test_context(self):
        query = "我的角色正面挺好，侧面眼睛上面往后倒，怎么处理？没有工程给你，只想学做法。"
        self.assertIn("判断哪一端偏离", find_task.search(query)[1]["excerpt"])
        hits = find_task.search("角色转头时头发像一根面条，从哪开始查？")
        self.assertEqual(hits[0]["skill"], "hair")
        self.assertTrue(any("比较静置" in hit["excerpt"] for hit in hits))
        self.assertEqual(find_task.search("面条怎么煮"), [])

    def test_all_anchors_still_exist(self):
        items = list(find_task.passages())
        for _, *targets in find_task.ROUTES:
            for anchor in targets:
                skill, phrase = anchor.split(":")
                field = "title" if phrase.startswith("#") else "excerpt"
                self.assertTrue(any(item["skill"] == skill and phrase.lstrip("#") in item[field]
                                    for item in items), anchor)

    def cli(self, *args):
        return subprocess.run([sys.executable, "-B", "-X", "utf8", str(SCRIPT), *args],
                              capture_output=True, encoding="utf-8", cwd=PLUGIN)

    def test_output(self):
        data = json.loads(self.cli("侧面", "眼睛像斜板", "--json", "--limit", "1").stdout)
        self.assertEqual(data["query"], "侧面 眼睛像斜板")
        self.assertEqual(len(data["results"]), 1)
        self.assertEqual(data["results"][0]["path"], "skills/turnaround/references/eyes.md")
        self.assertIn("侧看眼面歪斜", self.cli("侧面眼睛像斜板").stdout)
        self.assertEqual(json.loads(self.cli("火星采矿", "--json").stdout)["results"], [])
        self.assertIn("未命中", self.cli("火星采矿").stdout)
        self.assertNotEqual(self.cli("头发", "--limit", "0").returncode, 0)


if __name__ == "__main__":
    unittest.main()
