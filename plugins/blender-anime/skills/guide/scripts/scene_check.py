"""Inspect a saved scene and optionally render isolated orthographic geometry views.

Run in a separate Blender background process. No source data is saved.
See ../references/workflow.md for supported geometry and comparison limits.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path
import sys

import bpy
from mathutils import Matrix, Vector

ANGLES = {
    "front": (0, -1, 0), "side": (1, 0, 0), "quarter": (1, -1, 0.25),
    "back": (0, 1, 0), "top": (0, 0, 1), "bottom": (0, 0, -1)
}
GEOMETRY = {"MESH", "CURVE", "SURFACE", "FONT"}
FRONT_YAW = {"-Y": 0, "+X": 90, "+Y": 180, "-X": -90}
# Camera-space azimuth, elevation and angular diameter in degrees.
CLAY_LIGHTS = {"soft": (0, 12, 58), "left": (-64, 15, 13),
               "right": (64, 15, 13), "high": (0, 69, 18)}


def parse():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--object", action="append", help="Exact object name, repeatable.")
    ap.add_argument("--frame", type=int, help="Evaluate one frame in this process.")
    ap.add_argument("--out", type=Path, help="Write a new JSON file.")
    ap.add_argument("--preview-dir", type=Path, help="Create a new folder for geometry PNGs.")
    ap.add_argument("--views", nargs="+", choices=ANGLES)
    ap.add_argument("--clay", action="store_true", help="Render four white-model lighting passes per view.")
    ap.add_argument("--front-axis", choices=FRONT_YAW, help="Model facing direction, e.g. --front-axis=+X. Default -Y.")
    ap.add_argument("--match", type=Path, help="Keep the center and scale of a prior preview report.")
    ap.add_argument("--detail", nargs=4, type=float, metavar=("X", "Y", "Z", "SPAN"),
                    help="Fix a local inspection frame in world coordinates and Blender units.")
    ap.add_argument("--size", type=int, default=640, help="Square preview resolution (128..2048).")
    opt = ap.parse_args(sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else [])
    if not bpy.app.background or not bpy.data.filepath:
        ap.error("Open a saved .blend with --background and --disable-autoexec.")
    if opt.preview_dir and not opt.object:
        ap.error("Choose at least one --object explicitly for previews.")
    if (opt.match or opt.views or opt.clay or opt.front_axis or opt.detail) and not opt.preview_dir:
        ap.error("--match, --views, --clay, --front-axis and --detail require --preview-dir.")
    if opt.detail and opt.match:
        ap.error("Use --detail on the baseline and --match on subsequent versions.")
    if not 128 <= opt.size <= 2048:
        ap.error("Expected --size in 128..2048.")
    for path in (opt.out, opt.preview_dir):
        if path and (path.exists() or path.is_symlink()):
            ap.error(f"Choose a new output path: {path}")
    if opt.out and opt.out.suffix.lower() != ".json":
        ap.error("--out must end in .json.")
    if opt.out and opt.preview_dir and opt.out.resolve() == opt.preview_dir.resolve():
        ap.error("The output file and preview directory must differ.")
    return opt


def name(block):
    return block.name if block else None


def texture_inputs(material):
    """Image nodes in this material and nested groups, including unconnected ones."""
    stack = [getattr(material, "node_tree", None)]
    seen, records = set(), {}
    while stack:
        tree = stack.pop()
        if not tree or tree in seen:
            continue
        seen.add(tree)
        for node in tree.nodes:
            if node.type == 'GROUP':
                stack.append(node.node_tree)
            if node.type not in {"TEX_IMAGE", "TEX_ENVIRONMENT"} or not node.image:
                continue
            image = node.image
            state = "unverified"
            if image.packed_file:
                state = "packed"
            elif image.source == "FILE" and image.filepath:
                path = Path(bpy.path.abspath(image.filepath, library=image.library))
                state = "on_disk" if path.is_file() else "missing"
            records[image.name_full] = dict(source=image.source, state=state,
                                            color=image.colorspace_settings.name, dirty=image.is_dirty)
    return records


def describe(obj, layer, materials, profile_users):
    data = obj.data
    keys = getattr(data, "shape_keys", None)
    anim = obj.animation_data
    mods = [dict(name=m.name, type=m.type, viewport=m.show_viewport, render=m.show_render,
                 target=name(getattr(m, "object", None))) for m in obj.modifiers]
    row = dict(type=obj.type, data=name(data), data_shared=bool(data and data.users > 1),
               linked=bool(obj.library or (data and data.library)), parent=name(obj.parent),
               parent_bone=obj.parent_bone or None, modifiers=mods,
               constraints=[c.type for c in obj.constraints], action=name(anim.action) if anim else None,
               scale=list(obj.scale), in_view_layer=obj.name in layer.objects,
               visible=obj.visible_get(view_layer=layer) if obj.name in layer.objects else False,
               hide_render=obj.hide_render, materials=[])
    for slot in obj.material_slots:
        mat = slot.material
        row["materials"].append(mat.name_full if mat else None)
        if mat and mat.name_full not in materials:
            materials[mat.name_full] = dict(users=mat.users, images=texture_inputs(mat))
    if obj.type == "MESH":
        row.update(vertices=len(data.vertices), faces=len(data.polygons),
                   uv_layers=[u.name for u in data.uv_layers], active_uv=name(data.uv_layers.active),
                   render_uv=[u.name for u in data.uv_layers if u.active_render],
                   vertex_groups=len(obj.vertex_groups))
    if keys:
        row["shape_keys"] = [k.name for k in keys.key_blocks]
    if obj.type == "CURVE":
        profile = data.bevel_object if data.bevel_mode == "OBJECT" else None
        row.update(splines=len(data.splines), profile=name(profile),
                   profile_users=profile_users.get(profile, []))
    if obj.type == "ARMATURE":
        row.update(bones=len(data.bones), deform_bones=sum(b.use_deform for b in data.bones))
    return row


def geometry(scene, objects, dg):
    corners = []
    for obj in objects:
        if obj.type not in GEOMETRY or obj.name not in bpy.context.view_layer.objects:
            raise ValueError(f"Select mesh, curve, surface or text in the current view layer: {obj.name}")
        ev = obj.evaluated_get(dg)
        mesh = bpy.data.meshes.new_from_object(ev, depsgraph=dg)
        if not mesh or not mesh.polygons:
            raise ValueError(f"No evaluated faces for {obj.name}")
        snap = bpy.data.objects.new("Snapshot", mesh)
        scene.collection.objects.link(snap)
        # Bake the evaluated world matrix, including shear from parenting.
        mesh.transform(ev.matrix_world)
        mesh.update()
        mesh.materials.clear()
        corners.extend(Vector(c) for c in snap.bound_box)
    return corners


def framing(corners, opt):
    front_axis = opt.front_axis
    if opt.match:
        report = json.loads(opt.match.read_text(encoding="utf-8"))
        frame = report["framing"]
        if "clay" in report.get("artifacts", {}):
            opt.clay = True
        original_axis = frame.get("front_axis", "-Y")
        if original_axis not in FRONT_YAW or (front_axis and front_axis != original_axis):
            raise ValueError("Incompatible --front-axis for --match")
        front_axis = original_axis
        center = Vector(frame["center"])
        span = float(frame["ortho_scale"])
    elif opt.detail:
        center, span = Vector(opt.detail[:3]), opt.detail[3]
    else:
        low, high = (Vector([fn(axis) for axis in zip(*corners)]) for fn in (min, max))
        center = (low + high) * 0.5
        span = (high - low).length * 1.10
    if len(center) != 3 or not all(math.isfinite(v) for v in center) or not 0 < span < math.inf:
        raise ValueError("Invalid camera framing")
    return center, span, front_axis or "-Y"


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for block in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def clay_setup(scene):
    """Use an isolated scene so user lighting, shaders and compositing cannot affect the test."""
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 16
    scene.cycles.use_denoising = True
    scene.cycles.max_bounces = 3
    scene.cycles.diffuse_bounces = 2
    scene.render.use_persistent_data = True
    scene.render.use_compositing = False
    scene.view_settings.look = "None"
    scene.view_settings.exposure = 0
    scene.view_settings.gamma = 1
    scene.world = bpy.data.worlds.new("Neutral fill")
    if scene.world.node_tree is None:
        scene.world.use_nodes = True
    bg = scene.world.node_tree.nodes.get("Background")
    bg.inputs["Color"].default_value = (0.155, 0.155, 0.155, 1)
    bg.inputs["Strength"].default_value = 1
    mat = bpy.data.materials.new("Inspection white")
    if mat.node_tree is None:
        mat.use_nodes = True
    bs = mat.node_tree.nodes.get("Principled BSDF")
    bs.inputs["Base Color"].default_value = (0.76, 0.76, 0.76, 1)
    bs.inputs["Roughness"].default_value = 0.71
    bs.inputs["Specular IOR Level"].default_value = 0.22
    scene.view_layers[0].material_override = mat
    light = bpy.data.lights.new("Inspection key", "SUN")
    light.energy = 2.7
    lamp = bpy.data.objects.new("Inspection key", light)
    scene.collection.objects.link(lamp)
    settings = dict(engine=scene.render.engine, base_color=bs.inputs["Base Color"].default_value[0],
                    roughness=bs.inputs["Roughness"].default_value,
                    specular=bs.inputs["Specular IOR Level"].default_value,
                    exposure=scene.view_settings.exposure, view_transform=scene.view_settings.view_transform,
                    ambient=bg.inputs["Color"].default_value[0], energy=light.energy,
                    camera_azimuth_elevation_diameter_deg=CLAY_LIGHTS)
    return lamp, settings


def previews(opt, objects, artifacts):
    scene = bpy.data.scenes.new("Geometry check")
    corners = geometry(scene, objects, bpy.context.evaluated_depsgraph_get())
    center, span, front = framing(corners, opt)
    turn = Matrix.Rotation(math.radians(FRONT_YAW[front]), 3, 'Z')
    camera = bpy.data.objects.new("Inspection", bpy.data.cameras.new("Ortho"))
    scene.collection.objects.link(camera)
    scene.camera = camera
    camera.data.type = "ORTHO"
    camera.data.ortho_scale = span
    distance = max(span * 2, max((p-center).length for p in corners) + span, 0.1)
    camera.data.clip_start = max(0.00001, distance / 10000)
    camera.data.clip_end = distance * 4
    scene.render.image_settings.file_format = 'PNG'
    scene.render.image_settings.color_mode = 'RGBA'
    scene.render.resolution_x = scene.render.resolution_y = opt.size
    scene.render.resolution_percentage = 100
    scene.render.use_stamp = False
    scene.render.film_transparent = True
    scene.view_settings.view_transform = "Standard"
    if opt.clay:
        lamp, artifacts["clay"] = clay_setup(scene)
    else:
        scene.render.engine = "BLENDER_WORKBENCH"
        style = scene.display.shading
        style.light = "STUDIO"
        style.color_type = "SINGLE"
        style.single_color = (0.62, 0.67, 0.80)
    opt.preview_dir.mkdir(parents=True, exist_ok=False)
    coverage = {}
    defaults = ("front", "side", "quarter", "back") if opt.clay else ("front", "side", "quarter")
    for key in dict.fromkeys(opt.views or defaults):
        z = Vector(ANGLES[key]).normalized()
        x = Vector((0, 0, 1)).cross(z).normalized() if abs(z.z) < 1 else Vector((1, 0, 0))
        y = z.cross(x)
        x, y, z = (turn @ axis for axis in (x, y, z))
        camera.matrix_world = Matrix((x, y, z)).transposed().to_4x4()
        camera.location = center + z * distance
        coverage[key] = all(abs((v-center).dot(axis)) <= span * 0.5 for v in corners for axis in (x, y))
        for light in CLAY_LIGHTS if opt.clay else ("soft",):
            if opt.clay:
                az, el, diameter = map(math.radians, CLAY_LIGHTS[light])
                direction = (math.sin(az) * x + math.cos(az) * z) * math.cos(el) + math.sin(el) * y
                lamp.rotation_euler = (-direction).to_track_quat('-Z', 'Y').to_euler()
                lamp.data.angle = diameter
            stem = key if light == "soft" else f"{key}-{light}"
            target = opt.preview_dir / (stem + ".png")
            scene.render.filepath = str(target.resolve())
            bpy.ops.render.render(scene=scene.name, write_still=True)
            if not target.is_file():
                raise RuntimeError(f"Missing preview: {target}")
            artifacts["previews_sha256"][stem] = sha256(target)
    return dict(center=list(center), ortho_scale=span, bounds_inside=coverage,
                size=opt.size, geometry_only=True, front_axis=front)


def main():
    opt = parse()
    scene, layer = bpy.context.scene, bpy.context.view_layer
    if opt.frame is not None:
        scene.frame_set(opt.frame)
    layer.update()
    names = list(dict.fromkeys(opt.object or sorted(o.name for o in scene.objects)))
    missing = [n for n in names if scene.objects.get(n) is None]
    if missing:
        raise ValueError(f"Object(s) not in active scene: {missing}")
    objects = [scene.objects[n] for n in names]
    mats = {}
    profile_users = {}
    for obj in bpy.data.objects:
        if obj.type == "CURVE" and obj.data.bevel_mode == "OBJECT" and obj.data.bevel_object:
            profile_users.setdefault(obj.data.bevel_object, []).append(obj.name_full)
    summary = dict(blender=bpy.app.version_string, scene=scene.name, view_layer=layer.name,
                   frame=scene.frame_current, frame_range=[scene.frame_start, scene.frame_end],
                   fps=scene.render.fps/scene.render.fps_base, engine=scene.render.engine,
                   camera=name(scene.camera),
                   objects={o.name:describe(o, layer, mats, profile_users) for o in objects},
                   materials=mats)
    if opt.preview_dir:
        summary["artifacts"] = dict(source_sha256=sha256(Path(bpy.data.filepath)), previews_sha256={})
        summary["framing"] = previews(opt, objects, summary["artifacts"])
    text = json.dumps(summary, ensure_ascii=False, indent=2, allow_nan=False)
    if opt.out:
        with opt.out.open("x", encoding="utf-8") as out:
            out.write(text + "\n")
    else:
        print(text)


if __name__ == "__main__":
    main()
