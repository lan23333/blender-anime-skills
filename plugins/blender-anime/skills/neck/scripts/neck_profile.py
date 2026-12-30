"""Read-only Blender neck sections. Run in object mode at the current frame."""
import argparse
import bisect
import json
import math
import sys

# World Z up. First horizontal coordinate points to screen right, second to camera.
AXES = {"-Y": (0, 1, 1, -1), "+Y": (0, -1, 1, 1),
        "+X": (1, 1, 0, 1), "-X": (1, -1, 0, -1)}


def section(z, segments):
    """Follow actual edge indices. Coincident split vertices stay split."""
    graph = {}
    points = {}
    for a, b in segments:
        for (key, xy), other in ((a, b[0]), (b, a[0])):
            graph.setdefault(key, []).append(other)
            points[key] = xy
    if not graph:
        return dict(z=z, status="empty")
    unseen = set(graph)
    components = 0
    while unseen:
        components += 1
        queue = [unseen.pop()]
        while queue:
            for key in graph[queue.pop()]:
                if key in unseen:
                    unseen.remove(key)
                    queue.append(key)
    if components != 1:
        return dict(z=z, status="multiple", components=components)
    if any(len(v) != 2 or v[0] == v[1] for v in graph.values()):
        return dict(z=z, status="open_or_branched")
    x, y = zip(*points.values())
    left, right, back, front = min(x), max(x), min(y), max(y)
    if left == right or back == front:
        return dict(z=z, status="degenerate")
    return dict(z=z, status="ring", left=left, right=right, back=back, front=front,
                width=right-left, depth=front-back,
                center_x=(left+right)/2, center_y=(front+back)/2)


def measure(vertices, triangles, low, high, samples, front):
    if not (math.isfinite(low) and math.isfinite(high) and low < high and 3 <= samples <= 4097):
        raise ValueError("Use an increasing finite Z interval and 3 to 4097 samples.")
    a, sa, b, sb = AXES[front]
    coords = [(v[a]*sa, v[b]*sb, v[2]) for v in vertices]
    levels = [low+(high-low)*i/(samples-1) for i in range(samples)]
    levels[-1] = high
    slices = [[] for _ in levels]
    for tri in triangles:
        zmin, zmax = min(coords[i][2] for i in tri), max(coords[i][2] for i in tri)
        # A half-open interval counts a horizontal edge once at a ring vertex.
        for j in range(bisect.bisect_left(levels, zmin), bisect.bisect_left(levels, zmax)):
            hits = []
            for k in range(3):
                u, v = tri[k-1], tri[k]
                if coords[u][2] > coords[v][2]:
                    u, v = v, u
                x, y, z = coords[u]
                xx, yy, zz = coords[v]
                if z <= levels[j] < zz:
                    t = (levels[j]-z)/(zz-z)
                    hits.append(((u, v), (x+(xx-x)*t, y+(yy-y)*t)))
            if len(hits) == 2:
                slices[j].append(hits)
    rows = [section(z, hits) for z, hits in zip(levels, slices)]
    return dict(sections=rows, width_drop=width_drop(rows))


def width_drop(rows):
    """Largest decrease moving upward. Do not cross or silently skip missing rings."""
    if not rows or any(row["status"] != "ring" for row in rows):
        return None
    peak = rows[0]
    best = dict(amount=0., start_z=None, end_z=None)
    for row in rows:
        if row["width"] > peak["width"]:
            peak = row
        diff = peak["width"] - row["width"]
        if diff > best["amount"]:
            best = dict(amount=diff, start_z=peak["z"], end_z=row["z"])
    return best


def main(argv):
    import bpy

    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--mesh", required=True, help="one skin object")
    cli.add_argument("--material", nargs="+", help="exact evaluated material names")
    cli.add_argument("--front-axis", dest="front", required=True, choices=AXES, help="direction the character faces")
    cli.add_argument("--z", type=float, nargs=2, required=True, metavar=("LOW", "HIGH"))
    cli.add_argument("--samples", type=int, default=101)
    args = cli.parse_args(argv)
    scene = bpy.context.scene
    obj = scene.objects.get(args.mesh)
    if obj is None or obj.type != 'MESH' or obj.mode != 'OBJECT':
        cli.error("Select a mesh by name in object mode.")
    ev = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    names = [slot.material.name if slot.material else None for slot in ev.material_slots]
    if args.material and not set(args.material).issubset(names):
        cli.error(f"Unknown material. Available names: {names}")
    mesh = ev.to_mesh()
    try:
        mesh.calc_loop_triangles()
        tris = [tuple(f.vertices) for f in mesh.loop_triangles
                if not args.material or names[f.material_index] in args.material]
        if not tris:
            cli.error("No selected triangles.")
        world = ev.matrix_world.copy()
        report = measure((world @ v.co for v in mesh.vertices), tris, *args.z,
                         args.samples, args.front)
    finally:
        ev.to_mesh_clear()
    report.update(mesh=obj.name, materials=args.material, triangles=len(tris),
                  frame=scene.frame_current, subframe=scene.frame_subframe, front_axis=args.front,
                  scene=scene.name, file=bpy.data.filepath, unit="BU",
                  unit_system=scene.unit_settings.system, scale_length=scene.unit_settings.scale_length)
    print(json.dumps(report, allow_nan=False))


if __name__ == "__main__":
    main(sys.argv[sys.argv.index("--")+1:])
