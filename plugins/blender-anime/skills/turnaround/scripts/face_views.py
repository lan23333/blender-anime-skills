"""Render matching orthographic face crops in a disposable Blender background process."""
import argparse
import math
from pathlib import Path
import sys


def arguments():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--center", type=float, nargs=3, required=True, help="World-space crop center")
    parser.add_argument("--scale", type=float, required=True, help="Square width in world units")
    parser.add_argument("--front", choices=("X", "-X", "Y", "-Y"), default="X",
                        help="Direction from center to camera, turning clockwise from above")
    parser.add_argument("--output", type=Path, required=True, help="Existing directory")
    parser.add_argument("--prefix", default="face")
    parser.add_argument("--size", type=int, default=768)
    parser.add_argument("--samples", type=int, default=16)
    parser.add_argument("--mesh", help="Mesh object owning the shape key")
    parser.add_argument("--key", help="Compare a relative shape key at 0 and 1")
    parser.add_argument("--values", nargs="+", type=float, help="Distinct key weights in [0, 1], default 0 1")
    parser.add_argument("--clay", action="store_true", help="Override materials with matte gray")
    parser.add_argument("--hide", action="append", default=[], help="Exact object name, repeatable")
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    # argparse treats standalone -X and -Y as option flags.
    for i in range(len(argv) - 1):
        if argv[i] == "--front" and argv[i + 1] in ("-X", "-Y"):
            argv[i:i + 2] = ["--front=" + argv[i + 1]]
            break
    args = parser.parse_args(argv)
    if not args.output.is_dir() or not args.prefix or any(c in args.prefix for c in "/\\:"):
        parser.error("Provide an existing output directory and a simple filename prefix")
    if not all(map(math.isfinite, [*args.center, args.scale])) or args.scale < 0.0001:
        parser.error("Expected finite coordinates and scale >= 0.0001")
    if not 4 <= args.size <= 65536 or args.samples < 1:
        parser.error("Expected size 4..65536 and positive samples")
    if args.key is not None and not args.mesh:
        parser.error("--key requires --mesh")
    if args.values is not None:
        if not args.key or any(not 0 <= v <= 1 for v in args.values):
            parser.error("--values requires --key and weights in [0, 1]")
        if len({format(v, ".7g") for v in args.values}) != len(args.values):
            parser.error("Use distinct comparison weights")
    return args


def comparison_key(scene, args):
    if args.mesh is None:
        return None
    obj = scene.objects[args.mesh]
    if obj.type != "MESH":
        raise ValueError("--mesh must name a mesh object")
    if args.key is None:
        return None
    keys = obj.data.shape_keys
    if not keys or not keys.use_relative:
        raise ValueError("Expected relative shape keys")
    key = keys.key_blocks[args.key]
    if key == keys.reference_key or key.mute or obj.show_only_shape_key:
        raise ValueError("Choose a non-basis, unmuted key and disable shape key pinning")
    animation = keys.animation_data
    if animation and (animation.action or animation.nla_tracks or
                      any(d.data_path == key.path_from_id("value") for d in animation.drivers)):
        raise ValueError("Use a copy with shape key animation and the target driver detached.")
    if key.slider_min > 0 or key.slider_max < 1:
        raise ValueError("Shape key range must include both 0 and 1")
    return key


def main():
    args = arguments()
    import bpy
    from mathutils import Vector

    if not bpy.app.background:
        raise RuntimeError("Run with blender -b in a separate process")
    scene = bpy.context.scene
    layer = bpy.context.view_layer
    key = comparison_key(scene, args)
    front = Vector((1, 0, 0) if args.front.endswith("X") else (0, 1, 0))
    if args.front.startswith("-"):
        front.negate()
    side = Vector((front.y, -front.x, 0))
    views = {"front": front, "turn": (front + side).normalized(), "side": side}
    jobs = []
    for value in (args.values or ((0, 1) if key is not None else (None,))):
        stem = args.prefix if value is None else f"{args.prefix}_{value:.7g}"
        for name, direction in views.items():
            path = args.output.resolve() / f"{stem}_{name}.png"
            if path.exists() or path.is_symlink():
                raise FileExistsError(path)
            jobs.append((value, direction, path))

    for name in args.hide:
        scene.objects[name].hide_render = True
    render = scene.render
    render.engine = "CYCLES"
    scene.cycles.samples = args.samples
    render.resolution_x = render.resolution_y = args.size
    render.resolution_percentage = 100
    render.pixel_aspect_x = render.pixel_aspect_y = 1
    render.use_border = render.use_multiview = False
    render.use_compositing = render.use_sequencer = False
    render.image_settings.file_format = "PNG"
    render.image_settings.color_mode = "RGBA"
    if args.clay:
        mat = bpy.data.materials.new("Face clay")
        mat.diffuse_color = (0.55, 0.55, 0.55, 1)
        mat.roughness = 1
        layer.material_override = mat

    camera = bpy.data.objects.new("Face views", bpy.data.cameras.new("Face views"))
    scene.collection.objects.link(camera)
    scene.camera = camera
    camera.data.type = "ORTHO"
    camera.data.ortho_scale = args.scale
    camera.data.clip_start = args.scale * 0.01
    camera.data.clip_end = args.scale * 20
    for value, direction, path in jobs:
        camera.location = Vector(args.center) + direction * (args.scale * 5)
        camera.rotation_euler = (-direction).to_track_quat("-Z", "Y").to_euler()
        if key is not None:
            key.value = value
        layer.update()
        if bpy.ops.render.render(layer=layer.name) != {"FINISHED"}:
            raise RuntimeError(f"Render cancelled for {path}")
        if key is not None and not math.isclose(key.value, value, abs_tol=1e-7):
            raise RuntimeError("Shape key value changed during evaluation. Check animation or drivers.")
        path.touch(exist_ok=False)
        bpy.data.images["Render Result"].save_render(str(path), scene=scene)
        print(f"Saved {path}")


if __name__ == "__main__":
    main()