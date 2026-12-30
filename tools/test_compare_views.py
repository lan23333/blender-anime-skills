"""Run python tools/test_compare_views.py (no Blender or third-party modules)."""
import base64
import hashlib
import json
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest
import zlib


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "plugins/blender-anime/skills/review/scripts/compare_views.py"
REPORTS = ("--before-report", "before.json", "--after-report", "after.json")


def rgba(width=128, height=128, color=b"\x20\x30\xff\x80"):
    """Small valid static PNG fixture with private metadata and transparent edges."""
    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data))

    row = b"\0" * 5 + color * (width - 1)
    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0))
            + chunk(b"tEXt", b"Comment\0/private/art/shot.blend")
            + chunk(b"IDAT", zlib.compress(row * height)) + chunk(b"IEND", b""))


class CompareViews(unittest.TestCase):
    def setUp(self):
        scratch = ROOT / "dist/test"
        scratch.mkdir(exist_ok=True, parents=True)
        tmp = tempfile.TemporaryDirectory(dir=scratch)
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        self.output = self.folder / "review.html"
        self.doc = dict(frame=12, objects={"</script><script>alert(1)</script>": {}},
                        framing=dict(center=[0, 1, 2], size=128, ortho_scale=3.5,
                                     bounds_inside={"front": True, "side": True}, geometry_only=True))
        for version in ("before", "after"):
            folder = self.folder / version
            folder.mkdir()
            for view in ("front", "side"):
                data = rgba() if version == "before" else rgba(color=b"\x80\x50\x30\xff")
                (folder / (view + ".png")).write_bytes(data)
            (self.folder / (version + ".json")).write_text(json.dumps(self.doc), encoding="utf-8")

    def invoke(self, *args, fail=False):
        exists = self.output.exists()
        cmd = [sys.executable, "-X", "utf8", str(SCRIPT), "--before", "before",
               "--after", "after", "--out", "review.html", *args]
        result = subprocess.run(cmd, cwd=self.folder, capture_output=True, encoding="utf-8", timeout=15)
        if fail:
            self.assertEqual(result.returncode, 2, result.stderr)
            self.assertEqual(self.output.exists(), exists)
            return result.stderr
        self.assertEqual(result.returncode, 0, result.stderr)
        text = self.output.read_text(encoding="utf-8")
        self.assertNotIn(str(self.folder), text)
        self.assertNotIn("alert(1)", text)
        return json.loads(text.split('id="data">', 1)[1].split("</script>", 1)[0])

    def test_reports_and_reference(self):
        ref = self.folder / "人物 & '设定'.png"
        ref.write_bytes(rgba(384, 128))
        self.doc["framing"]["bounds_inside"]["side"] = False
        (self.folder / "after.json").write_text(json.dumps(self.doc), encoding="utf-8")
        old = {p: p.read_bytes() for p in self.folder.rglob("*") if p.is_file()}
        data = self.invoke(*REPORTS, "--reference", ref.name, "--views", "side", "front")
        self.assertEqual(list(data["views"]), ["side", "front"])
        self.assertEqual(data["reference"]["name"], ref.name)
        self.assertEqual(data["reference"]["size"], [384, 128])
        self.assertIn("超出画幅", "".join(data["notes"]))
        self.assertIn("无法确认图片批次", "".join(data["notes"]))
        for filename, item in [(ref, data["reference"]),
                               (self.folder / "before/front.png", data["images"]["front"][0]),
                               (self.folder / "after.json", data["reports"][1])]:
            self.assertEqual(hashlib.sha256(old[filename]).hexdigest(), item["sha256"])
            if "data" in item:
                self.assertNotIn(b"/private/", base64.b64decode(item["data"], validate=True))
        saved = self.output.read_bytes()
        self.invoke(fail=True)
        self.assertEqual(saved, self.output.read_bytes())
        for file, original in old.items():
            self.assertEqual(original, file.read_bytes())

    def test_clay_lighting(self):
        lights = {"soft": [0, 12, 58], "left": [-64, 15, 13], "right": [64, 15, 13], "high": [0, 69, 18]}
        self.doc["framing"]["front_axis"] = "+X"
        for version in ("before", "after"):
            folder = self.folder / version
            hashes = {}
            for light in lights:
                stem = "front" if light == "soft" else "front-" + light
                image = folder / (stem + ".png")
                image.write_bytes(rgba())
                hashes[stem] = hashlib.sha256(image.read_bytes()).hexdigest()
            self.doc["artifacts"] = dict(source_sha256="c"*64, previews_sha256=hashes,
                                         clay=dict(camera_azimuth_elevation_diameter_deg=lights))
            (self.folder / (version + ".json")).write_text(json.dumps(self.doc), encoding="utf-8")
        args = (*REPORTS, "--views", "front")
        old = lights["right"]
        lights["right"] = [33, 15, 13]
        (self.folder / "after.json").write_text(json.dumps(self.doc), encoding="utf-8")
        self.assertIn("Different clay", self.invoke(*args, fail=True))
        lights["right"] = old
        (self.folder / "after.json").write_text(json.dumps(self.doc), encoding="utf-8")
        path = self.folder / "after/front-right.png"
        path.write_bytes(rgba(color=b"abcd"))
        self.assertIn("SHA-256 mismatch: front-right", self.invoke(*args, fail=True))
        path.unlink()
        self.invoke(*args, fail=True)
        path.write_bytes(rgba())
        data = self.invoke(*args)
        self.assertEqual(list(data["images"]), ["front", "front-left", "front-right", "front-high"])

    def test_common_views_without_reports(self):
        (self.folder / "after/side.png").unlink()
        self.invoke("--views", "front", "side", fail=True)
        data = self.invoke()
        self.assertEqual(list(data["views"]), ["front"])
        self.assertIsNone(data["reference"])
        notes = "".join(data["notes"])
        self.assertIn("无报告", notes)
        self.assertIn("新版缺少侧面", notes)

    def test_replaced_image_same_size(self):
        for version in ("before", "after"):
            hashes = {p.stem: hashlib.sha256(p.read_bytes()).hexdigest()
                      for p in (self.folder / version).glob("*.png")}
            self.doc["artifacts"] = dict(source_sha256="a"*64, previews_sha256=hashes)
            (self.folder / (version+".json")).write_text(json.dumps(self.doc), encoding="utf-8")
        path = self.folder / "after/side.png"
        original = path.read_bytes()
        path.write_bytes(rgba())
        self.assertIn("SHA-256 mismatch: side", self.invoke(*REPORTS, fail=True))
        path.write_bytes(original)
        data = self.invoke(*REPORTS)
        self.assertEqual(data["reports"][1]["source_sha256"], "a"*64)
        self.assertNotIn("无法确认图片批次", "".join(data["notes"]))

    def test_camera_mismatch_or_invalid_report(self):
        self.invoke(*REPORTS[:2], fail=True)
        path = self.folder / "after.json"
        for key, value in [("center", [0, 1, 2.01]), ("center", [0, 1, True]),
                           ("ortho_scale", 4), ("ortho_scale", float("nan")), ("size", 256),
                           ("frame", 13), ("bounds_inside", {"front": True})]:
            with self.subTest(key=key, value=value):
                doc = json.loads(json.dumps(self.doc))
                (doc if key == "frame" else doc["framing"])[key] = value
                path.write_text(json.dumps(doc), encoding="utf-8")
                self.invoke(*REPORTS, fail=True)

    def test_image_mismatch_and_corruption(self):
        after = self.folder / "after/front.png"
        after.write_bytes(rgba(129))
        self.invoke(fail=True)
        (self.folder / "before/front.png").write_bytes(after.read_bytes())
        self.invoke(*REPORTS, fail=True)
        for data in [b"not png", rgba()[:-3], rgba()[:-1]+b"\x00"]:
            after.write_bytes(data)
            self.assertIn("Invalid or incomplete PNG", self.invoke(fail=True))


if __name__ == "__main__":
    unittest.main()
