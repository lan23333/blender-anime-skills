"""Inspect rest bones, live constraint targets and source weights. Never edit or save."""
import argparse
import json
import sys

import bpy


def audit(rig, mesh, limit=None, mirror_axis="X"):
    if rig.type != "ARMATURE" or mesh.type != "MESH" or mesh.mode == "EDIT":
        raise ValueError("Use an armature and a mesh outside Edit Mode")
    if limit is not None and limit < 1:
        raise ValueError("limit must be positive")
    bones = rig.data.bones
    deform = {b.name for b in bones if b.use_deform}
    mods = [m for m in mesh.modifiers if m.type == "ARMATURE"]
    active = [m for m in mods if m.object == rig and m.show_viewport]
    flags = []
    if not active:
        flags.append("no_active_modifier_for_rig")
    if sum(m.show_viewport for m in mods) > 1:
        flags.append("multiple_active_armature_modifiers")
    if active and mesh.parent == rig and mesh.parent_type == "BONE":
        flags.append("bone_parent_and_skin")
    if any(m.use_bone_envelopes or m.vertex_group or not m.use_vertex_groups for m in active):
        flags.append("masked_or_envelope_binding_check_manually")
    if rig.data.pose_position == "REST":
        flags.append("rest_display")
    groups = {g.index: g.name for g in mesh.vertex_groups if g.name in deform}
    counts = dict.fromkeys(groups.values(), 0)
    issues = {k: {"count": 0, "examples": []} for k in
              ("no_deform_weight", "sum_outside_0.001", "over_limit")}
    if limit is None:
        del issues["over_limit"]

    def report(key, vertex, weights):
        bucket = issues[key]
        bucket["count"] += 1
        if len(bucket["examples"]) < 10:
            bucket["examples"].append([vertex.index, round(sum(weights), 6), len(weights)])

    for vertex in mesh.data.vertices:
        weights = []
        for elem in vertex.groups:
            if elem.group in groups and elem.weight > 0:
                counts[groups[elem.group]] += 1
                weights.append(elem.weight)
        if not weights:
            report("no_deform_weight", vertex, weights)
        elif abs(sum(weights)-1) > .001:
            report("sum_outside_0.001", vertex, weights)
        if limit and len(weights) > limit:
            report("over_limit", vertex, weights)
    pairs = []
    axis = "XYZ".index(mirror_axis)
    def mirror_error(a, b):
        v = a.copy()
        v[axis] *= -1
        return (v-b).length
    for b in bones:
        if b.name.endswith((".L", "_L", "-L")):
            other = bones.get(b.name[:-1]+"R")
            if other:
                pairs.append([b.name, other.name, b.length, other.length,
                              mirror_error(b.head_local, other.head_local),
                              mirror_error(b.tail_local, other.tail_local)])
    constraints = []
    for obj in [mesh, rig, *rig.pose.bones]:
        for c in obj.constraints:
            target = getattr(c, "target", None)
            sub = getattr(c, "subtarget", "")
            constraints.append(dict(owner=obj.name, name=c.name, type=c.type,
                                    target=target.name if target else None, bone=sub,
                                    missing_bone=bool(target and target.type == "ARMATURE"
                                                      and sub and sub not in target.data.bones),
                                    muted=c.mute, valid=c.is_valid, influence=c.influence))
    return dict(file=bpy.data.filepath, scene=bpy.context.scene.name,
                mesh=mesh.name, rig=rig.name, frame=bpy.context.scene.frame_current,
                vertices=len(mesh.data.vertices), limit=limit, flags=flags, issues=issues,
                rig_scale=list(rig.scale), mesh_scale=list(mesh.scale),
                parent_bone=mesh.parent_bone if mesh.parent_type == "BONE" else None,
                modifiers=[dict(name=m.name, target=m.object.name if m.object else None,
                                mask=m.vertex_group, groups=m.use_vertex_groups,
                                envelopes=m.use_bone_envelopes, viewport=m.show_viewport,
                                render=m.show_render) for m in mods],
                unpaired_groups=[g.name for g in mesh.vertex_groups if g.name not in deform],
                bones=[dict(name=b.name, parent=b.parent.name if b.parent else None,
                            connected=b.use_connect, deform=b.use_deform,
                            head=list(b.head_local), tail=list(b.tail_local),
                            rest_x=list(b.matrix_local.to_3x3().col[0]),
                            weighted_vertices=counts.get(b.name, 0)) for b in bones],
                mirror_axis=mirror_axis, rest_pairs=pairs, constraints=constraints)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--rig", required=True)
    ap.add_argument("--mesh", required=True)
    ap.add_argument("--limit", type=int)
    ap.add_argument("--mirror-axis", choices=list("XYZ"), default="X")
    args = ap.parse_args(sys.argv[sys.argv.index("--")+1:])
    scene = bpy.context.scene
    print(json.dumps(audit(scene.objects[args.rig], scene.objects[args.mesh], args.limit, args.mirror_axis),
                     allow_nan=False))
