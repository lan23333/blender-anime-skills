"""Run python tools/test_setup_views.py [path/to/blender] for CLI and real Blender round trips."""
import hashlib
import json
from pathlib import Path
import struct
import subprocess
import sys
import unittest
from uuid import uuid4
import zlib


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "plugins/blender-anime/skills/turnaround/scripts/setup_views.py"
BLENDER = sys.argv[1] if len(sys.argv) > 1 and __name__ == "__main__" else "blender"


def solid(path, width, height):
    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data))
    path.write_bytes(b"\x89PNG\r\n\x1a\n"
                     + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
                     + chunk(b"IDAT", zlib.compress((b"\0" + b"\x40\x60\x80"*width)*height))
                     + chunk(b"IEND", b""))


class TestViews(unittest.TestCase):
    def invoke(self, *args, fail=False):
        proc = subprocess.run(args, cwd=self.root, capture_output=True, timeout=90)
        msg = (proc.stdout + proc.stderr).decode("utf-8", "replace")
        self.assertEqual(proc.returncode == 0, not fail, msg)
        return msg

    def cli(self, *args, fail=False):
        return self.invoke(sys.executable, "-X", "utf8", SCRIPT, *args, fail=fail)

    def blender(self, *args, fail=False):
        return self.invoke(BLENDER, "--background", "--factory-startup", "--disable-autoexec",
                           "--python-exit-code", "1", *args, fail=fail)

    def setUp(self):
        scratch = ROOT / "dist/test/turnaround"
        scratch.mkdir(parents=True, exist_ok=True)
        self.root = scratch / (self._testMethodName + "-" + uuid4().hex[:12])
        self.root.mkdir()
        print("Evidence:", self.root, flush=True)
        self.cfg = self.root / "views.json"
        self.cli("--template", self.cfg)
        self.config = json.loads(self.cfg.read_bytes())
        self.sheet = self.root / "sheet.png"
        solid(self.sheet, 1800, 1000)

    def write(self):
        self.cfg.write_text(json.dumps(self.config), encoding="utf-8", newline="\n")

    def add_left(self):
        solid(self.root / "left.png", 450, 600)
        self.config["views"]["left"] = dict(image="left.png", origin=[200.5, 475.5],
                                            ruler=[50.5, 475.5], points={"A": [215.5, 125.5]})
        self.config["world_origin"] = [2, 3, 4]
        self.write()

    def test_shared_and_independent(self):
        self.add_left()
        self.config["views"]["back"]["ruler"] = [110, 960]
        self.config["views"]["back"]["origin"][1] = 960
        self.config["views"]["back"]["points"]["A"] = [1460, 260]
        self.write()
        doc = json.loads(self.cli("--config", self.cfg))
        self.assertEqual(doc["config_sha256"], hashlib.sha256(self.cfg.read_bytes()).hexdigest())
        self.assertEqual(doc["views"]["front"]["sha256"], hashlib.sha256(self.sheet.read_bytes()).hexdigest())
        for view in doc["views"].values():
            self.assertEqual(view["ruler_z"], [5.7, 4])
        pt = doc["points"]["A"]
        self.assertEqual(pt["note"], self.config["notes"]["A"])
        obs = pt["observations"]
        self.assertEqual(set(obs["front"]), {"pixel", "x", "z"})
        self.assertEqual(set(obs["left"]), {"pixel", "y", "z"})
        self.assertAlmostEqual(obs["front"]["x"], 2.06)
        self.assertAlmostEqual(obs["back"]["x"], 2.08)
        self.assertAlmostEqual(obs["side"]["y"], 2.96)
        self.assertAlmostEqual(obs["left"]["y"], 2.94)
        residuals = {(r["first"], r["second"]): r["second_minus_first"] for r in pt["residuals"]}
        self.assertEqual(len(residuals), 6)
        self.assertAlmostEqual(residuals["front", "side"]["z"], -0.01)
        self.assertAlmostEqual(residuals["front", "back"]["x"], 0.02)
        self.assertAlmostEqual(residuals["side", "left"]["y"], -0.02)
        self.assertNotIn("x", residuals["front", "side"])

    def test_model_projections(self):
        self.add_left()
        plain = json.loads(self.cli("--config", self.cfg))
        self.assertNotIn("projections", plain["points"]["A"])
        self.config["model_points"] = {}
        self.write()
        self.assertEqual(json.loads(self.cli("--config", self.cfg))["points"], plain["points"])
        self.config["model_points"]["A"] = [2.12, 2.90, 5.42]
        self.write()
        points = json.loads(self.cli("--config", self.cfg))["points"]
        self.assertEqual(points["B"], plain["points"]["B"])
        self.assertEqual(points["A"]["residuals"], plain["points"]["A"]["residuals"])
        self.assertEqual(points["A"]["model_world"], self.config["model_points"]["A"])
        expected = {"front": (360, 240, 30, -10), "side": (850, 240, -30, -15),
                    "back": (1440, 240, -30, -10), "left": (225.5, 120.5, 10, -5)}
        for view, values in expected.items():
            p = points["A"]["projections"][view]
            for a, b in zip(p["predicted_pixel"] + p["model_minus_art_px"], values, strict=True):
                self.assertAlmostEqual(a, b)
        self.config["model_points"]["B"] = [6, 0, 4]
        self.write()
        off = json.loads(self.cli("--config", self.cfg))["points"]["B"]["projections"]
        self.assertEqual(set(off), {"front", "side"})
        self.assertEqual(off["front"]["predicted_pixel"], [2300, 950])
        self.assertEqual(off["side"]["predicted_pixel"], [-600, 950])

    def test_practice(self):
        doc = SCRIPT.parents[1] / "references/setup.md"
        config = json.loads(doc.read_text(encoding="utf-8").split("```json", 1)[1].split("```", 1)[0])
        for name, width in [("front.png", 600), ("side.png", 500)]:
            solid(self.root / name, width, 600)
        for z, dy in [(1.555, (10, -12.5)), (1.56, (0, -25))]:
            config["model_points"] = {"外眼角": [0.03, 0.012, z]}
            cfg = self.root / f"face-{z}.json"
            cfg.write_text(json.dumps(config, ensure_ascii=False), encoding="utf-8")
            report = self.root / f"result-{z}.json"
            self.cli("--config", cfg, "--report", report)
            pts = json.loads(report.read_bytes())["points"]
            for view, shift in zip(("front", "side"), dy):
                p = pts["外眼角"]["projections"][view]
                self.assertAlmostEqual(p["model_minus_art_px"][0], 0)
                self.assertAlmostEqual(p["model_minus_art_px"][1], shift)
                self.assertAlmostEqual(p["predicted_pixel"][1], (280 if view=="front" else 300)+shift)

    def test_rejections(self):
        original = self.cfg.read_bytes()
        self.cli("--template", self.cfg, fail=True)
        self.cli("--config", self.cfg, "--report", self.cfg, fail=True)
        self.assertEqual(original, self.cfg.read_bytes())
        for key, bad in [("ruler", [50, 50]), ("ruler", [100, 949]), ("origin", [False, 2]),
                         ("points", {"A": [50, 2001]}), ("image", "absent.png")]:
            with self.subTest(key=key, bad=bad):
                self.config = json.loads(original)
                self.config["views"]["side"][key] = bad
                self.write()
                self.cli("--config", self.cfg, "--report", "invalid.json", fail=True)
                self.assertFalse((self.root / "invalid.json").exists())
        for bad in (None, [], {"unknown": [0, 0, 0]}, {"A": [0, 1]}, {"A": [0, 0, True]},
                    {"A": [0, 0, float("nan")]}, {"A": [0, "0", 0]}):
            with self.subTest(model_points=bad):
                self.config = json.loads(original)
                self.config["model_points"] = bad
                self.write()
                self.assertIn("model_points", self.cli("--config", self.cfg, fail=True))
        self.cfg.write_bytes(original)
        self.sheet.write_bytes(b"invalid image")
        self.cli("--config", self.cfg, fail=True)

    def test_blender(self):
        self.add_left()
        self.blender("--python-expr", """
import bpy
import json
from pathlib import Path
cube = bpy.data.objects["Cube"]
cube.location = (2,3,4)
bpy.context.view_layer.update()
ev = cube.evaluated_get(bpy.context.evaluated_depsgraph_get())
xyz = list(ev.matrix_world @ ev.data.vertices[0].co)
Path("vertex.json").write_text(json.dumps(xyz), encoding="utf-8")
mat = bpy.data.materials.new("Original")
cube.data.materials.clear()
cube.data.materials.append(mat)
mat.use_nodes = True
img = bpy.data.images.load(str(Path("sheet.png").resolve()))
mat.node_tree.nodes.new("ShaderNodeTexImage").image = img
bpy.context.scene.camera.data.lens = 73
bpy.ops.wm.save_as_mainfile(filepath=str(Path("source.blend").resolve()))
""")
        source = self.root / "source.blend"
        self.config["model_points"] = {"A": json.loads((self.root / "vertex.json").read_bytes())}
        self.write()
        snapshot = source.read_bytes()
        self.blender(source, "--python", SCRIPT, "--", "--config", self.cfg, "--out", source, fail=True)
        self.blender(source, "--python", SCRIPT, "--", "--config", self.cfg,
                     "--out", "refs.blend", "--report", "built.json")
        self.assertEqual(source.read_bytes(), snapshot)
        report = json.loads((self.root / "built.json").read_bytes())
        self.assertEqual(report["source_sha256"], hashlib.sha256(snapshot).hexdigest())
        self.assertEqual(report["views"]["front"]["sha256"], hashlib.sha256(self.sheet.read_bytes()).hexdigest())
        self.sheet.rename(self.root / "removed.png")
        (self.root / "left.png").rename(self.root / "removed-left.png")
        self.blender("refs.blend", "--python-expr", """
import bpy, json, hashlib
from pathlib import Path
from mathutils import Vector
doc = json.loads(Path("built.json").read_bytes())
scene = bpy.context.scene
cube = scene.objects["Cube"]
assert len(scene.objects) == 7 and len(cube.data.vertices) == 8 and tuple(cube.location) == (2,3,4)
assert scene.camera.name == "Camera" and scene.camera.data.lens == 73
assert bpy.context.selected_objects == [cube] and bpy.context.active_object == cube
assert cube.active_material.name == "Original"
original = next(n.image for n in cube.active_material.node_tree.nodes if n.type == "TEX_IMAGE")
assert not original.packed_file
refs = bpy.data.collections[doc["collection"]].objects
assert len(refs) == 4 and len({o.data for o in refs}) == 2
axes = {"front": ((1,0,0),(0,-1,0)), "side": ((0,1,0),(1,0,0)),
        "back": ((-1,0,0),(0,1,0)), "left": ((0,-1,0),(-1,0,0))}
for view, (right, facing) in axes.items():
    row = doc["views"][view]
    ob = refs[row["object"]]
    assert ob.type == "EMPTY" and ob.empty_display_type == "IMAGE" and ob.data != original
    assert ob.show_empty_image_only_axis_aligned and ob.empty_image_side == "FRONT"
    assert ob.show_empty_image_orthographic and not ob.show_empty_image_perspective
    assert ob.use_empty_image_alpha and abs(ob.color[3] - 0.45) < 1e-6
    assert hashlib.sha256(ob.data.packed_file.data).hexdigest() == row["sha256"]
    w,h = ob.data.size
    assert (w,h) == ((450,600) if view=="left" else (1800,1000))
    assert abs(ob.empty_display_size - (2.4 if view=="left" else 3.6)) < 1e-6
    for index, expected in enumerate((right, (0,0,1), facing)):
        assert (ob.matrix_world.to_3x3().col[index] - Vector(expected)).length < 1e-6
    def world(x,y):
        dx,dy = ob.empty_image_offset
        unit = ob.empty_display_size / max(w,h)
        return ob.matrix_world @ Vector(((x+dx*w)*unit, (h-y+dy*h)*unit, 0))
    x,y = row["origin"]
    assert (world(x,y)-Vector((2,3,4))).length < 1e-6
    assert abs(world(x,row["ruler"][0]).z-5.7) < 1e-6
    predicted = doc["points"]["A"]["projections"][view]["predicted_pixel"]
    measured = cube.matrix_world @ cube.data.vertices[0].co
    assert tuple(measured) == tuple(doc["points"]["A"]["model_world"])
    assert abs((world(*predicted)-measured).dot(Vector(right))) < 1e-6
    assert abs(world(*predicted).z-measured.z) < 1e-6
""")


if __name__ == "__main__":
    unittest.main(argv=[sys.argv[0]])
