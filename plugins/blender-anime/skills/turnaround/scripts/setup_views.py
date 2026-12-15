"""Calibrate orthographic sheets and optionally add packed reference empties in Blender."""
import argparse
import hashlib
import itertools
import json
import math
from pathlib import Path
import struct
import sys


# World axis and sign of image-right. Image-up always follows world +Z.
RIGHT = {"front": ("x", 1), "side": ("y", 1), "back": ("x", -1), "left": ("y", -1)}
EXAMPLE = {
    "height": 1.7, "opacity": 0.45, "world_origin": [0, 0, 0],
    "views": {
        "front": {"image": "sheet.png", "origin": [300, 950], "ruler": [100, 950],
                  "points": {"A": [330, 250], "B": [300, 500]}},
        "side": {"image": "sheet.png", "origin": [900, 950], "ruler": [100, 950],
                 "points": {"A": [880, 255], "B": [850, 500]}},
        "back": {"image": "sheet.png", "origin": [1500, 950], "ruler": [100, 950],
                 "points": {"A": [1470, 250]}},
    },
    "notes": {"A": "核对侧图高度", "B": "深度以侧图为准"},
}


def require(valid, message):
    if not valid:
        raise ValueError(message)


def unique(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"Duplicate key: {key}")
        result[key] = value
    return result


def number(value):
    return type(value) in (float, int) and math.isfinite(value)


def vector(value, length, label):
    require(isinstance(value, list) and len(value) == length and all(map(number, value)),
            f"{label}: expected {length} finite numbers")
    return value


def dimensions(raw):
    """Read PNG IHDR or JPEG SOF dimensions. Blender verifies decoded pixels before saving."""
    if raw.startswith(b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR") and len(raw) >= 33:
        return struct.unpack_from(">II", raw, 16)
    if raw.startswith(b"\xff\xd8"):
        i = 2
        while i + 4 <= len(raw) and raw[i] == 255:
            i += 1
            if raw[i] == 255:
                continue
            kind = raw[i]
            length = int.from_bytes(raw[i+1:i+3], "big")
            if length < 2 or i + 1 + length > len(raw) or kind in (0xda, 0xd9):
                break
            if kind in (0xc0, 0xc1, 0xc2) and length >= 8:
                h, w = struct.unpack_from(">HH", raw, i+4)
                return w, h
            i += length + 1
    raise ValueError("Expected static PNG or JPEG, with orientation baked into pixels")


def project(model_world, base, views, observations):
    """Invert calibration for each observed view, without clipping to image bounds."""
    world = dict(zip("xyz", model_world))
    predictions = {}
    for view, observation in observations.items():
        axis, sign = RIGHT[view]
        x0, y0 = views[view]["origin"]
        unit = views[view]["units_per_pixel"]
        u = x0 + sign * (world[axis] - base[axis]) / unit
        v = y0 - (world["z"] - base["z"]) / unit
        x, y = observation["pixel"]
        predictions[view] = dict(predicted_pixel=[u, v], model_minus_art_px=[u-x, v-y])
    return predictions


def calibrate(path):
    raw = path.read_bytes()
    cfg = json.loads(raw.decode("utf-8-sig"), object_pairs_hook=unique)
    allowed = {"views", "height", "world_origin", "opacity", "notes", "model_points"}
    require(isinstance(cfg, dict) and set(cfg) <= allowed, "Check config keys")
    views = cfg["views"]
    require(isinstance(views, dict) and views and views.keys() <= RIGHT.keys(),
            "Expected one or more views: front side back left")
    height, opacity = cfg["height"], cfg.get("opacity", 0.45)
    require(number(height) and height > 0, "height must be positive")
    require(number(opacity) and 0 <= opacity <= 1, "opacity must be in [0, 1]")
    origin = vector(cfg.get("world_origin", [0, 0, 0]), 3, "world_origin")
    base = dict(zip("xyz", origin))
    notes = cfg.get("notes", {})
    require(isinstance(notes, dict) and all(isinstance(n, str) for n in notes.values()),
            "notes must map point names to text")
    results, points, sources, spans = {}, {}, {}, {}
    for view, entry in views.items():
        require(isinstance(entry, dict) and set(entry) <= {"image", "origin", "ruler", "points"},
                f"{view}: check view keys")
        require(isinstance(entry["image"], str) and entry["image"], f"{view}: image required")
        source = (path.parent / entry["image"]).resolve(strict=True)
        sources[view] = source
        data = source.read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        w, h = dimensions(data)
        require(w > 0 and h > 0, f"{view}: invalid image size")
        x0, y0 = vector(entry["origin"], 2, f"{view}.origin")
        top, bottom = vector(entry["ruler"], 2, f"{view}.ruler")
        require(0 <= top < bottom <= h, f"{view}: ruler must be [upper row, lower row] within image")
        span = bottom - top
        require(math.isclose(spans.setdefault(digest, span), span, rel_tol=1e-10),
                f"{view}: shared image must use the same ruler span")
        scale = height / span
        size = max(w, h) * scale
        require(0.0001 <= size <= 1000, f"{view}: Empty size outside Blender range 0.0001..1000")
        axis, sign = RIGHT[view]
        results[view] = dict(image=source.name, sha256=digest, pixels=[w, h],
                             origin=[x0, y0], ruler=[top, bottom], units_per_pixel=scale,
                             ruler_z=[base["z"] + (y0 - y) * scale for y in (top, bottom)],
                             right=("+" if sign == 1 else "-") + axis.upper(),
                             display_size=size, image_offset=[-x0/w, y0/h-1])
        marks = entry.get("points", {})
        require(isinstance(marks, dict), f"{view}: points must map names to [x, y]")
        for name, pixel in marks.items():
            require(name.strip(), f"{view}: empty point name")
            x, y = vector(pixel, 2, f"{view}.{name}")
            require(0 <= x <= w and 0 <= y <= h, f"{view}.{name}: point outside image")
            observations = points.setdefault(name, {"observations": {}, "residuals": []})["observations"]
            observations[view] = {"pixel": pixel, axis: base[axis] + sign*(x-x0)*scale,
                                  "z": base["z"] + (y0-y)*scale}
    require(notes.keys() <= points.keys(), "Unobserved point in notes")
    measured = cfg.get("model_points", {})
    require(isinstance(measured, dict), "model_points must map observed names to [x, y, z]")
    for name, value in measured.items():
        require(name in points, f"Unobserved point in model_points: {name}")
        coords = vector(value, 3, f"model_points.{name}")
        points[name]["model_world"] = coords
        points[name]["projections"] = project(coords, base, results, points[name]["observations"])
    for name, point in points.items():
        obs = point["observations"]
        if name in notes:
            point["note"] = notes[name]
        for a, b in itertools.combinations(obs, 2):
            delta = {k: obs[b][k]-obs[a][k] for k in "xyz" if k in obs[a] and k in obs[b]}
            point["residuals"].append(dict(first=a, second=b, second_minus_first=delta))
    report = dict(config_sha256=hashlib.sha256(raw).hexdigest(), units="Blender units",
                  world_origin=origin, height=height, opacity=opacity, views=results, points=points)
    return report, sources


def build_scene(report, sources, out):
    import bpy
    from mathutils import Matrix, Vector

    require(bpy.app.background, "Use a separate Blender background process")
    if bpy.data.filepath:
        source = Path(bpy.data.filepath)
        require(source.resolve() != out.resolve(), "Choose a new .blend file")
        digest = hashlib.sha256()
        with source.open("rb") as handle:
            for chunk in iter(lambda: handle.read(1024 * 1024), b""):
                digest.update(chunk)
        report["source_sha256"] = digest.hexdigest()
    else:
        bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    collection = bpy.data.collections.new("Turnaround · 参考图")
    scene.collection.children.link(collection)
    report["collection"] = collection.name
    images = {}
    for view, row in report["views"].items():
        path = sources[view]
        if path not in images:
            # Always create a new datablock so existing materials and images stay untouched.
            img = bpy.data.images.load(str(path), check_existing=False)
            require(list(img.size) == row["pixels"] and img.source == "FILE",
                    f"{view}: Blender could not decode the static image at the reported size")
            img.display_aspect = (1, 1)
            img.pack()
            require(img.packed_file and hashlib.sha256(img.packed_file.data).hexdigest() == row["sha256"],
                    f"{view}: packed image differs from input")
            images[path] = img
        obj = bpy.data.objects.new("Reference · " + view, None)
        collection.objects.link(obj)
        obj.empty_display_type = "IMAGE"
        obj.data = images[path]
        obj.empty_display_size = row["display_size"]
        obj.empty_image_offset = row["image_offset"]
        obj.empty_image_side = "FRONT"
        obj.empty_image_depth = "FRONT"
        obj.show_empty_image_perspective = False
        obj.show_empty_image_orthographic = True
        obj.show_empty_image_only_axis_aligned = True
        obj.use_empty_image_alpha = True
        obj.color[3] = report["opacity"]
        axis, sign = RIGHT[view]
        right = Vector((sign, 0, 0) if axis == "x" else (0, sign, 0))
        up = Vector((0, 0, 1))
        obj.matrix_world = Matrix((right, up, right.cross(up))).transposed().to_4x4()
        obj.location = report["world_origin"]
        row["object"] = obj.name

    out.parent.mkdir(parents=True, exist_ok=True)
    # Reserve a new filename exclusively. Avoid retaining a backup of our empty placeholder.
    with out.open("xb"):
        pass
    prefs = bpy.context.preferences.filepaths
    previous = prefs.save_version
    try:
        prefs.save_version = 0
        result = bpy.ops.wm.save_as_mainfile(filepath=str(out), copy=True, relative_remap=True)
        require("FINISHED" in result and out.stat().st_size, "Could not save Blender scene")
    finally:
        prefs.save_version = previous


def new_file(path, suffix):
    require(path.suffix.lower() == suffix and not path.exists() and not path.is_symlink(),
            f"Choose a new {suffix} file: {path}")


def write_json(path, value):
    text = json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
    if path:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("x", encoding="utf-8", newline="\n") as stream:
            stream.write(text)
    else:
        print(text, end="")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--template", type=Path, help="New example configuration (.json)")
    mode.add_argument("--config", type=Path, help="User-edited JSON with image paths relative to it")
    parser.add_argument("--report", type=Path, help="New calibration JSON, default stdout")
    parser.add_argument("--out", type=Path, help="New .blend copy (Blender background only)")
    args = sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else sys.argv[1:]
    opt = parser.parse_args(args)
    try:
        if opt.template:
            require(not opt.report and not opt.out, "--template is used alone")
            new_file(opt.template, ".json")
            write_json(opt.template, EXAMPLE)
            return
        if opt.report:
            new_file(opt.report, ".json")
        if opt.out:
            new_file(opt.out, ".blend")
            require("bpy" in sys.modules, "Use Blender background mode for --out")
            require("--" in sys.argv, "Pass Blender script arguments after --")
        report, paths = calibrate(opt.config)
        json.dumps(report, allow_nan=False)
        if opt.out:
            build_scene(report, paths, opt.out.absolute())
        write_json(opt.report, report)
    except (KeyError, ValueError, TypeError, OSError, RuntimeError, OverflowError, RecursionError) as exc:
        parser.error(f"Check configuration, images and output paths: {exc}")


if __name__ == "__main__":
    main()
