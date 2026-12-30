"""Read-only Blender limb audit against the pinned Google GNM Body reference."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
import numpy as np

SHA = "262c7a3ff1a3b28926b3b251324a58c465eace7a8d1950c9da28f41db3556353"
CHAINS = [(("arm", "elbow", "hand"), ("UpperArm", "LowerArm", "Hand")),
          (("leg", "knee", "foot"), ("UpperLeg", "LowerLeg", "Foot"))]
STATIONS = (.2, .35, .5, .65, .8)


def profile(points, edges, weights, start, end):
    """Approximate mean caliper width across planes normal to the joint axis."""
    axis = end - start
    length = float(np.linalg.norm(axis))
    if not np.isfinite(length) or length < 1e-8:
        raise ValueError("Invalid joint span")
    axis = axis / length
    x = np.cross(axis, np.eye(3)[np.argmin(abs(axis))])
    x /= np.linalg.norm(x)
    y = np.cross(axis, x)
    a, b = edges[weights[edges].max(axis=1) >= .25].T
    t = ((points - start) @ axis) / length
    widths = []
    angles = np.arange(24) * np.pi / 12
    directions = np.stack([np.cos(angles), np.sin(angles)])
    for s in STATIONS:
        cross = (t[a] < s) != (t[b] < s)
        i, j = a[cross], b[cross]
        u = (s - t[i]) / (t[j] - t[i])
        keep = weights[i] * (1-u) + weights[j] * u >= .25
        p = points[i] + u[:, None] * (points[j] - points[i])
        xy = (p[keep] - start) @ np.stack([x, y], axis=1)
        if len(xy) < 6:
            widths.append(None)
            continue
        theta = np.sort(np.arctan2(xy[:, 1], xy[:, 0]))
        gap = np.diff(np.r_[theta, theta[0] + 2*np.pi]).max()
        widths.append(None if gap > np.pi/2 else float(np.ptp(xy @ directions, axis=0).mean()))
    return dict(length=length, width=widths)


def reference(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != SHA:
        raise ValueError("Unexpected GNM Body v4 checksum")
    with np.load(path, allow_pickle=False) as d:
        names = d["joint_names"].tolist()
        joints, points = d["template_joint_positions"], d["template_vertex_positions"]
        weights = d["skinning_weights"]
        tri = d["triangles"]
        edges = np.concatenate([tri[:, [i, (i+1)%3]] for i in range(3)])
        result = {}
        for side in ("left", "right"):
            for chain, bones in CHAINS:
                ids = [names.index(side + "_" + n) for n in chain]
                for k, (i, j) in enumerate(zip(ids, ids[1:])):
                    key = bones[k] + "_" + side[0].upper()
                    result[key] = profile(points, edges, weights[i], joints[i], joints[j])
        return result


def geometry(obj, materials):
    mesh = obj.data
    xyz = np.empty(len(mesh.vertices)*3, np.float32)
    mesh.vertices.foreach_get("co", xyz)
    matrix = np.array(obj.matrix_world)
    points = xyz.reshape(-1, 3) @ matrix[:3, :3].T + matrix[:3, 3]
    ids = {i for i, s in enumerate(obj.material_slots) if s.name in materials}
    if not ids or len(ids) != len(materials):
        raise ValueError("Check --material names on " + obj.name)
    edges = {edge for poly in mesh.polygons if poly.material_index in ids for edge in poly.edge_keys}
    if not edges:
        raise ValueError("No faces selected")
    return points, np.array(sorted(edges))


def capture(obj, rig, args, posed):
    points, edges = geometry(obj, args.material)
    bones = rig.pose.bones if posed else rig.data.bones
    def joint(name):
        bone = bones[args.mapping.get(name, name)]
        return np.array(rig.matrix_world @ (bone.head if posed else bone.head_local))
    out = {}
    for side in ("L", "R"):
        for _, chain in CHAINS:
            keys = [name + "_" + side for name in chain]
            for key, child in zip(keys, keys[1:]):
                names = [args.mapping.get(key, key)] + args.extra.get(key, [])
                groups = {obj.vertex_groups[name].index for name in names}
                weights = np.fromiter((sum(g.weight for g in v.groups if g.group in groups)
                                       for v in obj.data.vertices), dtype=float)
                out[key] = profile(points, edges, weights, joint(key), joint(child))
    return out


def delta(a, b):
    return [round(100*(x/y-1), 2) if x and y else None for x, y in zip(a, b)]


def compare(base, pose, ref):
    out = {}
    for key, row in base.items():
        other = base[key[:-1] + ("R" if key.endswith("L") else "L")]
        norm = lambda r: [w/r["length"] if w else None for w in r["width"]]
        out[key] = dict(rest=row, evaluated=pose[key], gnm=ref[key],
                        normalized_vs_gnm_pct=delta(norm(row), norm(ref[key])),
                        side_vs_opposite_pct=delta(row["width"], other["width"]),
                        evaluated_vs_rest_pct=delta(pose[key]["width"], row["width"]))
    return out


def ratios(rows):
    return {a+"_"+side: round(rows[a+"_"+side]["length"]/rows[b+"_"+side]["length"], 5)
            for _, (a,b,_) in CHAINS for side in ("L", "R")}


def main(argv):
    import bpy
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", type=Path, default=Path.home()/"gnm_body_v4.npz")
    parser.add_argument("--mesh", required=True)
    parser.add_argument("--rig", required=True)
    parser.add_argument("--material", action="append", required=True)
    parser.add_argument("--map", type=Path, help="JSON with bones and extra_groups")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(argv)
    if args.out.suffix.lower() != ".json" or args.out.exists():
        parser.error("Choose a new .json report path")
    config = json.loads(args.map.read_text("utf8")) if args.map else {}
    args.mapping, args.extra = config.get("bones", {}), config.get("extra_groups", {})
    ctx = bpy.context
    obj, rig = [ctx.scene.objects[n] for n in (args.mesh, args.rig)]
    if obj.type != "MESH" or rig.type != "ARMATURE" or obj.find_armature() != rig:
        parser.error("Mesh and armature do not match")
    ref = reference(args.model)
    base = capture(obj, rig, args, False)
    graph = ctx.evaluated_depsgraph_get()
    pose = capture(obj.evaluated_get(graph), rig.evaluated_get(graph), args, True)
    data = dict(file=bpy.data.filepath, frame=ctx.scene.frame_current, mesh=obj.name,
                rig=rig.name, materials=args.material, mapping=config, model_sha256=SHA,
                stations=STATIONS, units="scene world units and independent GNM units",
                rest_proximal_distal=ratios(base), gnm_proximal_distal=ratios(ref),
                segments=compare(base, pose, ref))
    payload = json.dumps(data, ensure_ascii=False, allow_nan=False, indent=2)
    with args.out.open("x", encoding="utf8") as f:
        f.write(payload + "\n")
    print(args.out, data["rest_proximal_distal"])
    for key, row in data["segments"].items():
        print(key, row["normalized_vs_gnm_pct"], row["evaluated_vs_rest_pct"])


if __name__ == "__main__":
    main(sys.argv[sys.argv.index("--")+1:])
