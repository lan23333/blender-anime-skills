"""Read-only UV metrics for Blender. See ../references/uv.md for interpretation."""
import argparse
import json
import math
import statistics
import sys
from collections import defaultdict
from pathlib import Path

import bpy


def parse_args(argv):
    ap = argparse.ArgumentParser(description="Read-only per-object UV report. Face numbers start at zero.")
    ap.add_argument("--object", action="append", help="Exact mesh object name. Repeat as needed.")
    ap.add_argument("--size", nargs=2, type=int, default=(2048, 2048), metavar=("WIDTH", "HEIGHT"))
    ap.add_argument("--uv", help="Use this UV layer instead of the active one.")
    ap.add_argument("--evaluated", action="store_true", help="Use evaluated objects in the active view layer.")
    ap.add_argument("--limit", type=int, default=12, help="Example faces per issue")
    ap.add_argument("--ratio", type=float, default=2.0, help="Flag triangles above this anisotropy threshold")
    ap.add_argument("--out", type=Path, help="Create a new JSON file. Never overwrite.")
    opts = ap.parse_args(argv)
    if min(opts.size) <= 0 or opts.limit < 1 or opts.ratio < 1 or not math.isfinite(opts.ratio):
        ap.error("Require positive sizes, limit >= 1 and finite ratio >= 1")
    return opts


def distribution(values):
    if not values:
        return None
    return {"min": min(values), "median": statistics.median(values), "max": max(values)}


def inspect_mesh(mesh, transform, opts):
    layer = mesh.uv_layers.get(opts.uv) if opts.uv else mesh.uv_layers.active
    result = {"faces": len(mesh.polygons), "layers": list(mesh.uv_layers.keys())}
    if layer is None:
        return dict(result, status="requested_layer_missing" if opts.uv else "no_active_uv")
    result.update(uv=layer.name, active_for_render=bool(layer.active_render))
    flags = defaultdict(set)
    worst = {}
    density, stretch = [], []
    width, height = opts.size
    linear = transform.to_3x3()
    mesh.calc_loop_triangles()
    uvdata = layer.uv if hasattr(layer, "uv") else None
    def read_uv(idx):
        return uvdata[idx].vector.copy() if uvdata is not None else layer.data[idx].uv.copy()

    for tri in mesh.loop_triangles:
        face = tri.polygon_index
        uv = [read_uv(i) for i in tri.loops]
        xyz = [mesh.vertices[i].co for i in tri.vertices]
        if any(not math.isfinite(c) for point in uv + xyz for c in point):
            flags["non_finite"].add(face)
            continue
        if any(c < -1e-6 or c > 1.000001 for point in uv for c in point):
            flags["outside_unit_tile"].add(face)
        # Transform differences, avoiding loss of precision from a large world-space translation.
        a = linear @ (xyz[1] - xyz[0])
        b = linear @ (xyz[2] - xyz[0])
        area3 = a.cross(b).length
        e, f = ((float(q.x-uv[0].x)*width, float(q.y-uv[0].y)*height) for q in uv[1:])
        signed = e[0]*f[1] - e[1]*f[0]
        if area3 <= 1e-14:
            flags["zero_world_area"].add(face)
        if abs(signed) <= 1e-10:
            flags["zero_uv_area"].add(face)
        elif signed < 0.0:
            flags["negative_uv_winding"].add(face)
        if area3 <= 1e-14 or abs(signed) <= 1e-10:
            continue
        density.append(math.sqrt(abs(signed) / area3))
        # Map the triangle's orthonormal tangent basis to pixel coordinates.
        x = a.length
        x2, y2 = a.dot(b) / x, area3 / x
        j11, j21 = e[0] / x, e[1] / x
        j12, j22 = (f[0] - x2*j11) / y2, (f[1] - x2*j21) / y2
        trace = j11*j11 + j21*j21 + j12*j12 + j22*j22
        det = abs(signed)/area3
        ratio = (trace + math.sqrt(max(0.0, trace*trace - 4*det*det))) / (2*det)
        ratio = max(1.0, ratio)
        stretch.append(ratio)
        if ratio > opts.ratio + 1e-6:
            flags["anisotropy"].add(face)
            worst[face] = max(ratio, worst.get(face, 0.0))

    result.update(status="ok", triangles=len(mesh.loop_triangles), measured_triangles=len(density),
                  pixels_per_world_unit=distribution(density), anisotropy=distribution(stretch),
                  issues={key: {"face_count": len(faces), "sample_faces": sorted(faces)[:opts.limit]}
                          for key, faces in sorted(flags.items())},
                  worst_faces=[{"face": idx, "ratio": value}
                               for idx, value in sorted(worst.items(), key=lambda pair: -pair[1])[:opts.limit]])
    return result


def report(opts):
    objects = bpy.context.view_layer.objects if opts.evaluated else bpy.context.scene.objects
    names = list(dict.fromkeys(opts.object or sorted(o.name for o in objects if o.type == "MESH")))
    dg = bpy.context.evaluated_depsgraph_get() if opts.evaluated else None
    records = {}
    for name in names:
        obj = objects.get(name)
        if obj is None or obj.type != "MESH":
            records[name] = {"status": "not_a_mesh" if obj else "object_not_found"}
            continue
        if obj.mode == "EDIT":
            records[name] = {"status": "edit_mode_unsynced"}
            continue
        if dg is not None:
            ev = obj.evaluated_get(dg)
            try:
                mesh = ev.to_mesh(preserve_all_data_layers=True, depsgraph=dg)
                records[name] = inspect_mesh(mesh, ev.matrix_world, opts)
            finally:
                ev.to_mesh_clear()
        else:
            records[name] = inspect_mesh(obj.data, obj.matrix_world, opts)
    return {"size_px": list(opts.size), "mode": "evaluated" if opts.evaluated else "base",
            "frame": bpy.context.scene.frame_current, "requested_layer": opts.uv, "face_index_base": 0,
            "anisotropy_limit": opts.ratio, "overlap_tested": False, "objects": records}


def main():
    opts = parse_args(sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else [])
    data = json.dumps(report(opts), ensure_ascii=False, indent=2, allow_nan=False)
    if opts.out:
        with opts.out.open("x", encoding="utf-8") as stream:
            stream.write(data+"\n")
    print(data)


if __name__ == "__main__":
    main()
