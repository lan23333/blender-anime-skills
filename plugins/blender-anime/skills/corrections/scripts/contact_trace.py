"""Follow evaluated sole markers in world or platform coordinates, without saving."""
import argparse
import json
import math
import sys

import bpy
from mathutils import Vector


def analyze(rows, height, hz, forward):
    contacts = []
    start = None
    samples = []
    previous = None
    for i, p in enumerate(rows):
        v = (p-previous)*hz if previous is not None else None
        samples.append(dict(position=list(p), forward_speed=v.dot(forward) if v is not None else None,
                            vertical_speed=v.z if v is not None else None))
        if p.z <= height:
            if start is None:
                start, peak, at, step = i, 0., i, 0.
            else:
                gap = (p-rows[start]).xy.length
                if gap > peak:
                    peak, at = gap, i
                step = max(step, (p-previous).xy.length)
        if start is not None and (p.z > height or i == len(rows)-1):
            end = i if p.z <= height else i-1
            contacts.append(dict(first=start, last=end, peak_at=at, drift=peak, max_step=step,
                                 minimum_z=min(q.z for q in rows[start:end+1]),
                                 single_sample=start == end))
            start = None
        previous = p
    return dict(contacts=contacts, samples=samples)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--markers", nargs="+", required=True)
    ap.add_argument("--ground", help="object whose local XY plane defines ground")
    ap.add_argument("--height", type=float, required=True)
    ap.add_argument("--start", type=int, required=True)
    ap.add_argument("--end", type=int, required=True)
    ap.add_argument("--hz", type=float)
    ap.add_argument("--forward", type=float, nargs=2, default=(1., 0.))
    args = ap.parse_args(sys.argv[sys.argv.index("--")+1:])
    scene = bpy.context.scene
    fps = scene.render.fps/scene.render.fps_base
    hz = fps if args.hz is None else args.hz
    forward = Vector((*args.forward, 0.))
    if (args.end <= args.start or not 0 < hz <= 1000 or not 0 <= args.height < math.inf
            or not 0 < forward.length < math.inf or len(set(args.markers)) != len(args.markers)):
        ap.error("Check frame range, hz, height, forward direction and unique marker names")
    forward.normalize()
    frame, sub = scene.frame_current, scene.frame_subframe
    values = {name: [] for name in args.markers}
    frames = []
    try:
        for i in range(math.floor((args.end-args.start)*hz/fps+1e-7)+1):
            t = args.start+i*fps/hz
            frames.append(t)
            scene.frame_set(math.floor(t), subframe=t-math.floor(t))
            deps = bpy.context.evaluated_depsgraph_get()
            plane = None
            if args.ground:
                plane = scene.objects[args.ground].evaluated_get(deps).matrix_world
                if (not plane.to_3x3().is_orthogonal_axis_vectors or plane.to_3x3().determinant() <= 0):
                    raise ValueError("Use a ground marker without shear, reflection or zero scale")
            for name in values:
                p = scene.objects[name].evaluated_get(deps).matrix_world.translation.copy()
                if plane is not None:
                    p = plane.to_quaternion().inverted() @ (p-plane.translation)
                values[name].append(p)
    finally:
        scene.frame_set(frame, subframe=sub)
    print(json.dumps(dict(file=bpy.data.filepath, fps=fps, hz=hz, frames=frames,
                          ground=args.ground, height=args.height, forward=list(forward),
                          scale_length=scene.unit_settings.scale_length,
                          markers={n: analyze(ps, args.height, hz, forward) for n, ps in values.items()}),
                     allow_nan=False))


if __name__ == "__main__":
    main()
