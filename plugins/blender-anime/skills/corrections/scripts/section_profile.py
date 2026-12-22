"""Measure radial sections of an evaluated character surface around pose bones."""
import argparse
import json
import hashlib
import math
import sys

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree


def profile(scene, args):
    deps = bpy.context.evaluated_depsgraph_get()
    rig = scene.objects[args.rig].evaluated_get(deps)
    mesh = scene.objects[args.mesh].evaluated_get(deps)
    if rig.type != "ARMATURE" or mesh.type != "MESH" or not mesh.data.polygons:
        raise ValueError("Expected an armature and a non-empty mesh")
    tree = BVHTree.FromPolygons([mesh.matrix_world @ v.co for v in mesh.data.vertices],
                               [tuple(p.vertices) for p in mesh.data.polygons])
    data = {}
    for name in args.bones:
        bone = rig.pose.bones[name]
        a, b = (rig.matrix_world @ p for p in (bone.head, bone.tail))
        axis = (b-a).normalized()
        x = rig.matrix_world.to_3x3() @ bone.x_axis
        x = (x-axis*x.dot(axis)).normalized()
        if min(axis.length, x.length) < .99:
            raise ValueError("Degenerate pose axes for " + name)
        y = axis.cross(x)
        delta = math.tau/args.rays
        directions = [x*math.cos(i*delta)+y*math.sin(i*delta) for i in range(args.rays)]
        rows = []
        for station in args.stations:
            origin = a.lerp(b, station)
            radii = []
            inward = 0
            for direction in directions:
                hit, normal, _, dist = tree.ray_cast(origin, direction, args.radius)
                radii.append(None if hit is None else dist)
                if hit is not None and normal.dot(direction) < 0:
                    inward += 1
            row = dict(t=station, center=list(origin), radii=radii, inward_hits=inward,
                       misses=radii.count(None), area=None, diameters=None)
            if not row["misses"] and not inward:
                row["area"] = .5*math.sin(delta)*sum(r*radii[i-1] for i, r in enumerate(radii))
                q = args.rays//4
                row["diameters"] = [radii[0]+radii[2*q], radii[q]+radii[3*q]]
            rows.append(row)
        parent = bone.parent
        angle = None
        if parent:
            along = rig.matrix_world.to_3x3() @ (parent.tail-parent.head)
            if along.length > 1e-8:
                angle = math.degrees(along.angle(axis))
        data[name] = dict(length=(b-a).length, x=list(x), y=list(y), sections=rows,
                          parent=parent.name if parent else None, parent_angle_deg=angle)
    pose = [tuple(round(v, 6) for row in rig.pose.bones[n].matrix for v in row)
            for n in args.bones]
    return dict(frame=scene.frame_current, subframe=scene.frame_subframe,
                seconds_from_start=(scene.frame_current_final-scene.frame_start) *
                                   scene.render.fps_base/scene.render.fps,
                pose_hash=hashlib.sha256(repr(pose).encode()).hexdigest(),
                bones=data)


def sources(obj):
    animation = obj.animation_data
    if not animation:
        return None
    return dict(action=animation.action.name if animation.action else None,
                use_nla=animation.use_nla, drivers=len(animation.drivers),
                tracks=[dict(name=t.name, mute=t.mute, solo=t.is_solo,
                             strips=[dict(name=s.name, start=s.frame_start, end=s.frame_end,
                                          mute=s.mute, action=s.action.name if s.action else None)
                                     for s in t.strips]) for t in animation.nla_tracks])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--rig", required=True)
    parser.add_argument("--mesh", required=True)
    parser.add_argument("--bones", nargs="+", required=True)
    parser.add_argument("--frames", type=int, nargs="+")
    parser.add_argument("--rays", type=int, default=32)
    parser.add_argument("--stations", type=float, nargs="+", default=[i/10 for i in range(1,10)])
    parser.add_argument("--radius", type=float, required=True, help="ray limit in world Blender units")
    args = parser.parse_args(sys.argv[sys.argv.index("--")+1:])
    if not 8 <= args.rays <= 512 or args.rays % 4:
        parser.error("rays must be a multiple of four, 8 to 512")
    if not math.isfinite(args.radius) or args.radius <= 0 or any(not 0 <= t <= 1 for t in args.stations):
        parser.error("radius must be positive and stations in [0,1]")
    scene = bpy.context.scene
    start, sub = scene.frame_current, scene.frame_subframe
    results = []
    try:
        for frame in args.frames or [None]:
            if frame is not None:
                scene.frame_set(frame)
            results.append(profile(scene, args))
    finally:
        if args.frames:
            scene.frame_set(start, subframe=sub)
    seen = {}
    for sample in results:
        first = seen.setdefault(sample["pose_hash"], sample["frame"])
        if first != sample["frame"]:
            sample["same_pose_as_frame"] = first
    obj = scene.objects[args.mesh]
    print(json.dumps(dict(mesh=args.mesh, rig=args.rig, radius=args.radius,
                          file=bpy.data.filepath, scene=scene.name,
                          fps=scene.render.fps/scene.render.fps_base,
                          rig_animation=sources(scene.objects[args.rig]),
                          mesh_animation=sources(obj), shape_animation=sources(obj.data.shape_keys)
                          if obj.data.shape_keys else None,
                          unit_system=scene.unit_settings.system,
                          scale_length=scene.unit_settings.scale_length,
                          samples=results), allow_nan=False))


if __name__ == "__main__":
    main()
