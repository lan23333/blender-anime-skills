"""Integration test. Run python tools/test_scene_check.py /path/to/blender."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile

SKILLS = Path(__file__).resolve().parents[1] / "plugins/blender-anime/skills"
CHECK = SKILLS / "guide/scripts/scene_check.py"
SOURCE = SKILLS / "hair/assets/strands.blend"
MAIN = "03A · 倾斜"
NEIGHBOR = "03B · 细束"


def digest(path):
    return hashlib.sha256(path.read_bytes()).digest()


def check_blender(folder, src, *args, success=True):
    cmd = [sys.argv[1] if len(sys.argv) > 1 else "blender", "--background", "--factory-startup",
           "--disable-autoexec", str(src), "--python-exit-code", "1", "--python", str(CHECK), "--", *args]
    result = subprocess.run(cmd, cwd=folder, capture_output=True, timeout=90)
    if success != (result.returncode == 0):
        raise RuntimeError((result.stdout + result.stderr).decode("utf-8", "replace"))


def check_clay(folder):
    original = digest(SOURCE)
    common = ["--object", MAIN, "--object", NEIGHBOR, "--size", "192", "--views", "front", "side"]
    check_blender(folder, SOURCE, *common, "--clay", "--front-axis=+X",
                  "--preview-dir", "clay", "--out", "clay.json")
    check_blender(folder, SOURCE, *common, "--match", "clay.json",
                  "--preview-dir", "matched", "--out", "matched.json")
    expected = {v + suffix for v in ("front", "side") for suffix in ("", "-left", "-right", "-high")}
    first, second = [json.loads((folder / (key + ".json")).read_bytes()) for key in ("clay", "matched")]
    assert first["framing"] == second["framing"] and first["framing"]["front_axis"] == "+X"
    assert first["artifacts"]["clay"] == second["artifacts"]["clay"]
    for name, doc in (("clay", first), ("matched", second)):
        hashes = {p.stem: digest(p).hex() for p in (folder / name).glob("*.png")}
        assert set(hashes) == expected and doc["artifacts"]["previews_sha256"] == hashes
    check_blender(folder, SOURCE, *common, "--match", "clay.json", "--front-axis=+Y",
                  "--preview-dir", "wrong-axis", success=False)
    assert not (folder / "wrong-axis").exists() and digest(SOURCE) == original
    print("PASS clay lighting, preview hashes, matching axes and source preservation")


def run(folder):
    check_clay(folder)
    original = digest(SOURCE)
    common = ["--object", MAIN, "--object", NEIGHBOR, "--size", "320", "--views", "front", "quarter", "side"]
    check_blender(folder, SOURCE, *common, "--preview-dir", "before", "--out", "before.json")
    # Change just one lock despite the shared profile. Keep the other lock as a control.
    edit = folder / "edit.py"
    edit.write_text(f"""
from pathlib import Path
import bpy

lock = bpy.data.objects[{MAIN!r}]
profile = lock.data.bevel_object
assert profile is bpy.data.objects[{NEIGHBOR!r}].data.bevel_object
new = profile.copy()
new.data = profile.data.copy()
profile.users_collection[0].objects.link(new)
lock.data.bevel_object = new
for pt in new.data.splines[0].bezier_points:
    pt.co.y *= 0.6
    pt.handle_left.y *= 0.6
    pt.handle_right.y *= 0.6
out = Path.cwd() / "edited.blend"
assert not out.exists()
bpy.ops.wm.save_as_mainfile(filepath=str(out), relative_remap=True)
""", encoding="utf-8")
    exe = sys.argv[1] if len(sys.argv) > 1 else "blender"
    subprocess.run([exe, "--background", "--factory-startup", "--disable-autoexec", str(SOURCE),
                    "--python-exit-code", "1", "--python", str(edit)], cwd=folder, check=True, timeout=90)
    check_blender(folder, folder / "edited.blend", *common, "--preview-dir", "after",
                  "--match", "before.json", "--out", "after.json")
    before, after = [json.loads((folder / (key+".json")).read_bytes()) for key in ("before", "after")]
    assert {MAIN, NEIGHBOR} <= set(before["objects"][MAIN]["profile_users"])
    assert after["objects"][MAIN]["profile_users"] == [MAIN]
    assert after["objects"][NEIGHBOR]["profile"] == before["objects"][NEIGHBOR]["profile"]
    assert after["objects"][MAIN]["profile"] != before["objects"][MAIN]["profile"]
    assert all(after["framing"]["bounds_inside"].values())
    for key in ("center", "ortho_scale", "size"):
        assert before["framing"][key] == after["framing"][key]
    for view in ("front.png", "quarter.png", "side.png"):
        assert (folder/"after"/view).read_bytes().startswith(b"\x89PNG\r\n")
        assert digest(folder/"before"/view) != digest(folder/"after"/view)
    previous = digest(folder/"before.json")
    check_blender(folder, SOURCE, "--out", "before.json", success=False)
    check_blender(folder, SOURCE, "--object", "Absent object", "--out", "missing.json", success=False)
    assert not (folder/"missing.json").exists()
    assert previous == digest(folder/"before.json") and original == digest(SOURCE)
    print("PASS isolated edit, unchanged source, matching cameras, overwrite and missing-object checks")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as temp:
        run(Path(temp))
