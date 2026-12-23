"""Read one UE5 skeletal mesh and its material dependencies. No edits or scans."""
import json
import re
import sys

import unreal as ue


def path_of(obj):
    return obj.get_path_name() if obj else None


def prop(obj, name):
    try:
        return obj.get_editor_property(name)
    except Exception:
        # Some builds hide editor-only properties. Do not infer a default.
        return None


def inspect(path):
    if not re.fullmatch(r"/Game/(?:[\w-]+/)*[\w-]+(?:\.[\w-]+)?", path):
        raise ValueError("Expected one /Game/.../SK_Name asset path")
    mesh = ue.load_asset(path)
    if not isinstance(mesh, ue.SkeletalMesh):
        raise ValueError("Expected a loadable SkeletalMesh")
    slots = prop(mesh, "materials")
    if slots is None:
        raise RuntimeError("Cannot read SkeletalMesh.materials")

    budget = 220
    seen = set()
    textures = set()
    omitted = set()
    library = getattr(ue, "MaterialEditingLibrary", None)

    def emit(kind, **data):
        nonlocal budget
        if budget <= 0:
            omitted.add("event_limit")
            return
        budget -= 1
        ue.log("UE5_ANIME " + json.dumps(dict(kind=kind, **data), ensure_ascii=False))

    def texture(obj):
        key = path_of(obj)
        if not obj or key in textures or budget <= 0:
            return key
        textures.add(key)
        setting = prop(obj, "compression_settings")
        compression = getattr(setting, "name", None)
        srgb = prop(obj, "srgb")
        hint = None
        if compression in ("TC_NORMALMAP", "TC_MASKS"):
            hint = "check_linear_sampling" if srgb else "verify_channel_layout"
        elif srgb and re.search(r"_(mask|masks|orm|mro|normal|n|hn|p)(_|$)", obj.get_name(), re.I):
            hint = "check_if_data_texture"
        emit("texture", path=key, srgb=srgb, compression=compression, hint=hint)
        return key

    def overrides(mat):
        for family in ("texture", "scalar", "vector"):
            values = prop(mat, family + "_parameter_values")
            if values is None:
                omitted.add("unavailable_" + family + "_overrides")
                continue
            if len(values) > 24:
                omitted.add("override_limit")
            for entry in list(values)[:24]:
                if budget <= 0:
                    omitted.add("event_limit")
                    return
                info = prop(entry, "parameter_info")
                name = prop(info, "name")
                value = prop(entry, "parameter_value")
                if family == "texture":
                    value = texture(value)
                elif family == "vector" and value is not None:
                    value = [getattr(value, k, None) for k in "rgba"]
                emit("override", material=path_of(mat), family=family,
                     name=str(name) if name is not None else None,
                     association=getattr(prop(info, "association"), "name", None),
                     index=prop(info, "index"), value=value)

    def package_textures(mat):
        # Only inspect direct package references. These can include unused textures.
        try:
            registry = ue.AssetRegistryHelpers.get_asset_registry()
            package = path_of(mat).split(".", 1)[0]
            deps = registry.get_dependencies(package, ue.AssetRegistryDependencyOptions())
            if deps is None:
                omitted.add("dependency_query_unavailable")
                return
            if len(deps) > 64:
                omitted.add("dependency_limit")
            found = []
            for dep in list(deps)[:64]:
                if len(found) >= 32 or budget <= 0:
                    omitted.add("dependency_texture_limit")
                    break
                for item in list(registry.get_assets_by_package_name(dep) or ())[:8]:
                    kind = str(item.asset_class_path.asset_name)
                    if kind in ("Texture2D", "Texture2DArray", "TextureCube", "VolumeTexture"):
                        obj = item.get_asset()
                        if obj and len(found) < 32:
                            found.append(texture(obj))
            emit("package_refs", material=path_of(mat), textures=found)
        except Exception as exc:
            emit("unavailable", material=path_of(mat), query="package_refs",
                 error=type(exc).__name__)

    def related(mat):
        if isinstance(mat, ue.Material):
            used = []
            try:
                used = list(library.get_used_textures(mat) or ())
            except Exception as exc:
                emit("unavailable", material=path_of(mat), query="base_used",
                     error=type(exc).__name__)
            if len(used) > 32:
                omitted.add("base_texture_limit")
            if used:
                emit("base_used", material=path_of(mat), textures=[texture(t) for t in used[:32]])
            else:
                emit("base_unconfirmed", material=path_of(mat))
                package_textures(mat)
        if library is None:
            omitted.add("MaterialEditingLibrary")
            return
        try:
            names = library.get_texture_parameter_names(mat)
            if len(names) > 24:
                omitted.add("texture_parameter_limit")
            for name in list(names)[:24]:
                if budget <= 0:
                    omitted.add("event_limit")
                    return
                if isinstance(mat, ue.MaterialInstanceConstant):
                    tex = library.get_material_instance_texture_parameter_value(mat, name)
                elif isinstance(mat, ue.Material):
                    tex = library.get_material_default_texture_parameter_value(mat, name)
                else:
                    omitted.add("unknown_interface")
                    return
                emit("global_texture", material=path_of(mat), name=str(name), texture=texture(tex))
        except Exception as exc:
            emit("unavailable", material=path_of(mat), query="texture_bindings",
                 error=type(exc).__name__)

    emit("mesh", path=path_of(mesh), slots=len(slots))
    if len(slots) > 64:
        omitted.add("slot_limit")
    roots = []
    for index, slot in enumerate(list(slots)[:64]):
        mat = prop(slot, "material_interface")
        emit("slot", index=index, name=str(prop(slot, "material_slot_name")),
             material=path_of(mat))
        if mat:
            roots.append(mat)

    overlay = prop(mesh, "overlay_material")
    if overlay:
        emit("overlay", material=path_of(overlay))
        roots.append(overlay)

    for mat in roots:
        chain = set()
        for _ in range(12):
            if not mat:
                break
            key = path_of(mat)
            if key in chain:
                omitted.add("cycle")
                break
            if key in seen:
                break
            if budget <= 0:
                omitted.add("event_limit")
                break
            chain.add(key)
            seen.add(key)
            parent = prop(mat, "parent") if isinstance(mat, ue.MaterialInstance) else None
            emit("material", path=key, type=mat.get_class().get_name(), parent=path_of(parent))
            if isinstance(mat, ue.Material):
                emit("render", material=key,
                     blend=getattr(prop(mat, "blend_mode"), "name", None),
                     shading=getattr(prop(mat, "shading_model"), "name", None),
                     two_sided=prop(mat, "two_sided"))
            if isinstance(mat, ue.MaterialInstance):
                overrides(mat)
            related(mat)
            mat = parent
        else:
            if mat:
                omitted.add("parent_limit")
    ue.log("UE5_ANIME " + json.dumps(dict(kind="end", limits=sorted(omitted))))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise ValueError("Usage: inspect_character.py /Game/Characters/SK_Hero")
    inspect(sys.argv[1])
