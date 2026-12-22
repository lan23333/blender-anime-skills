"""Run inside Blender with factory startup. Uses only unsaved fixture objects."""
from pathlib import Path
import contextlib
import io
import json
import math
import runpy
import sys

import bpy

scripts = Path(__file__).resolve().parents[1]/"plugins/blender-anime/skills/corrections/scripts"
scene = bpy.context.scene
if bpy.data.filepath:
    raise RuntimeError("Use factory startup without opening a file")


def cli(name, *args):
    old = sys.argv
    stream = io.StringIO()
    try:
        sys.argv = [name, "--", *args]
        with contextlib.redirect_stdout(stream):
            runpy.run_path(str(scripts/(name+".py")), run_name="__main__")
    finally:
        sys.argv = old
    return json.loads(next(line for line in stream.getvalue().splitlines() if line.startswith("{")))


bpy.ops.object.armature_add()
rig = bpy.context.object
bone = rig.data.bones[0]
bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=.2, depth=1, location=(0, 0, .5))
mesh = bpy.context.object
mod = mesh.modifiers.new("fixture", "ARMATURE")
mod.object = rig
group = mesh.vertex_groups.new(name=bone.name)
group.add([1], .5, "REPLACE")
group.add(list(range(2, len(mesh.data.vertices))), 1, "REPLACE")
common = ["--rig", rig.name, "--mesh", mesh.name]
audit = cli("rig_audit", *common)
assert audit["issues"]["no_deform_weight"]["count"] == 1
assert audit["issues"]["sum_outside_0.001"]["count"] == 1
assert "over_limit" not in audit["issues"]
scene.frame_set(7, subframe=.25)
profile = cli("section_profile", *common, "--bones", bone.name, "--radius", ".4", "--frames", "1", "2")
assert profile["samples"][1]["same_pose_as_frame"] == 1
for row in profile["samples"][0]["bones"][bone.name]["sections"]:
    assert abs(row["area"]-math.pi*.04) < .001
miss = cli("section_profile", *common, "--bones", bone.name, "--radius", ".1")
assert miss["samples"][0]["bones"][bone.name]["sections"][0]["area"] is None
bpy.ops.object.empty_add()
ground = bpy.context.object
bpy.ops.object.empty_add()
marker = bpy.context.object
scene.render.fps = 30
scene.render.fps_base = 1
for f, z in enumerate([0., 0., .1, 0., 0.], 1):
    ground.location.x = f
    marker.location = (f + .01*f, 0, z)
    for obj in (marker, ground):
        obj.keyframe_insert(data_path="location", frame=f)
trace = cli("contact_trace", "--markers", marker.name, "--ground", ground.name, "--height", ".005",
            "--start", "1", "--end", "5", "--hz", "30")
rows = trace["markers"][marker.name]["contacts"]
assert len(rows) == 2 and all(abs(r["drift"]-.01)<1e-5 for r in rows)
assert scene.frame_current == 7 and abs(scene.frame_subframe-.25) < 1e-5
print("Corrections fixtures passed")
