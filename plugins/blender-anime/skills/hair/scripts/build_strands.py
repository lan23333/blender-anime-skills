"""Four original hair studies. Run inside an empty background Blender process."""
import argparse
from math import radians
from pathlib import Path
import sys

import bpy
import bmesh
from mathutils import Vector


PATH = [(.38,.26,1.41),(-.10,.07,1.61),(-.52,-.06,1.16),
        (-.40,.00,.42),(.19,.18,-.41),(.29,.05,-1.11),(-.32,-.23,-1.73)]
FLY = [(.32,-.09,1.40),(-.13,-.25,1.58),(-.38,-.42,1.15),
       (-.25,-.43,.49),(-.18,-.32,-.18),(-.35,-.30,-.73),(-.75,-.31,-1.03)]
SIZE = [.36,.84,1.01,.96,.75,.44,.019]
TURN = [0,0,0,0,0,0,0]
ROTATED = [16,46,57,9,-37,-23,22]


def paint(name, rgb):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*rgb,1)
    if bpy.app.version < (5,0,0):
        m.use_nodes = True
    bsdf = m.node_tree.nodes.get('Principled BSDF')
    bsdf.inputs['Base Color'].default_value = m.diffuse_color
    bsdf.inputs['Roughness'].default_value = .48
    return m


def curve(coll, label, x, points, resolution, cyclic=False):
    data = bpy.data.curves.new(label, 'CURVE')
    data.dimensions = '2D' if cyclic else '3D'
    data.resolution_u = resolution
    data.twist_mode = 'MINIMUM'
    data.fill_mode = 'NONE' if cyclic else 'FULL'
    span = data.splines.new('BEZIER')
    span.bezier_points.add(len(points)-1)
    span.use_cyclic_u = cyclic
    span.resolution_u = resolution
    span.use_smooth = True
    for co, pt in zip(points,span.bezier_points):
        pt.co = co
        pt.handle_left_type = pt.handle_right_type = 'AUTO'
        pt.select_control_point = pt.select_left_handle = pt.select_right_handle = False
    obj = bpy.data.objects.new(label, data)
    coll.objects.link(obj)
    obj.location.x = x
    return obj


def make_profile(coll):
    # Clockwise asymmetric section. The two broad sides differ in curvature.
    profile = curve(coll, 'P · 共享截面', -.96,
                    [(.37,0,0),(0,-.164,0),(-.37,0,0),(0,.067,0)],3,True)
    for p,(a,b) in zip(profile.data.splines[0].bezier_points,
                       [((.37,.048),(.37,-.086)),((.205,-.164),(-.205,-.164)),
                        ((-.37,-.086),(-.37,.048)),((-.205,.067),(.205,.067))]):
        p.handle_left_type = p.handle_right_type = 'FREE'
        p.handle_left = (*a,0)
        p.handle_right = (*b,0)
    profile.rotation_euler.x = radians(90)
    profile.location.z = -2.10
    profile.show_in_front = True
    profile.hide_render = True
    profile.display_type = 'WIRE'
    return profile


def strand(coll, name, x, mat, profile=None, angle=TURN, sizes=SIZE, spine=PATH):
    obj = curve(coll, name, x, spine, 5)
    data = obj.data
    data.materials.append(mat)
    if profile:
        data.bevel_mode = 'OBJECT'
        data.bevel_object = profile
        span = data.splines[0]
        span.radius_interpolation = 'LINEAR'
        span.tilt_interpolation = 'LINEAR'
        for j,(pt,deg,size) in enumerate(zip(span.bezier_points,angle,sizes)):
            pt.radius = size
            pt.tilt = radians(92 + deg)
            pt.select_control_point = j==3
    else:
        data.bevel_mode = 'ROUND'
        data.bevel_depth = .101
        data.bevel_resolution = 4
    data.use_fill_caps = True
    return obj


def snapshot(coll, source, x, material):
    """Make a separate mesh, merging only the small end ring with bmesh."""
    deps = bpy.context.evaluated_depsgraph_get()
    mesh = bpy.data.meshes.new_from_object(source.evaluated_get(deps), depsgraph=deps)
    mesh.name = '04 · 发尖合点'
    mesh.materials.clear()
    mesh.materials.append(material)
    bm = bmesh.new()
    bm.from_mesh(mesh)
    # Some Blender versions add a coincident ring when generating caps.
    bmesh.ops.remove_doubles(bm, verts=list(bm.verts), dist=0.00001)
    tip = Vector(PATH[-1])
    ring = [v for v in bm.verts if (v.co-tip).length < .012]
    assert len(ring) == 12, 'Check the profile resolution before merging the tip'
    bmesh.ops.pointmerge(bm, verts=ring, merge_co=tip)
    bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces))
    assert all(e.is_manifold for e in bm.edges)
    bm.to_mesh(mesh)
    bm.free()
    mesh.update()
    obj = bpy.data.objects.new(mesh.name, mesh)
    coll.objects.link(obj)
    obj.location.x = x
    obj.show_wire = obj.show_all_edges = True
    sel = obj.vertex_groups.new(name="Tip · 单尖")
    sel.add([v.index for v in mesh.vertices if (v.co-tip).length < .001],1.0,'REPLACE')
    return obj


def aim(obj,loc,target):
    obj.location=loc
    obj.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler()


def studio(scene):
    coll=bpy.data.collections.new("Studio · 相机与灯")
    scene.collection.children.link(coll)
    cam=bpy.data.objects.new("Overview",bpy.data.cameras.new("Overview"))
    coll.objects.link(cam)
    aim(cam,(0,-15,.1),(0,0,-.05))
    cam.data.type='ORTHO'
    cam.data.ortho_scale=7.7
    scene.camera=cam
    for name,loc,energy,size,color in [
        ('Softbox',(-3.4,-4.2,6.2),645,4.8,(1,.93,.9)),
        ('Fill',(4.4,-2.5,3.6),290,4,(.71,.82,1)),
        ('Kicker',(1.4,2.2,5),640,3,(.83,.89,1))]:
        light=bpy.data.lights.new(name,'AREA')
        light.energy=energy
        light.shape='DISK'
        light.size=size
        light.color=color
        obj=bpy.data.objects.new(name,light)
        coll.objects.link(obj)
        aim(obj,loc,(0,0,.6))
    for obj in coll.objects:obj.hide_set(True)
    scene.world=bpy.data.worlds.new("Studio")
    scene.world.color=(.31,.35,.49)
    scene.render.engine='CYCLES'
    scene.cycles.samples=10
    scene.cycles.use_denoising=True
    scene.render.resolution_x=1220
    scene.render.resolution_y=655
    scene.render.resolution_percentage=100
    scene.render.film_transparent=True
    scene.render.image_settings.file_format='PNG'
    scene.render.image_settings.color_mode='RGBA'
    scene.view_settings.view_transform='AgX'
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type=='VIEW_3D':
                view=area.spaces.active
                view.shading.type='SOLID'
                view.shading.color_type='MATERIAL'
                view.shading.show_cavity=True
                view.shading.cavity_type='WORLD'
                view.overlay.show_floor=False
                view.overlay.show_axis_x=False
                view.overlay.show_axis_y=False
                view.overlay.show_cursor=False
                view.overlay.show_object_origins=False
                view.region_3d.view_rotation=cam.rotation_euler.to_quaternion()
                view.region_3d.view_location=(0,0,-.19)
                view.region_3d.view_perspective='ORTHO'
                view.region_3d.view_distance=5.1



def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("output",type=Path)
    parser.add_argument("--render",type=Path)
    args = parser.parse_args(sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else [])
    if not bpy.app.background or bpy.data.filepath or bpy.data.is_dirty:
        raise RuntimeError("Use --background --factory-startup with no input file")
    for file, ext in [(args.output,'.blend'),(args.render,'.png')]:
        if file and (file.exists() or file.suffix.lower()!=ext):
            raise ValueError("Choose a new "+ext+" path")
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.name = 'Strands · 发束练习'
    coll = bpy.data.collections.new('Locks · 发束与截面')
    scene.collection.children.link(coll)
    light = paint('Lavender · 圆束',(.41,.51,.90))
    blue = paint('Blue · 主束',(.115,.18,.578))
    orange = paint('Amber · 细束',(1,.36,.072))
    frozen = paint('Ink · 网格',(.19,.29,.69))
    profile = make_profile(coll)
    strand(coll, '01 · 圆管',-2.88,light)
    strand(coll, '02 · 压扁收尖',-.96,blue,profile)
    main_lock = strand(coll, '03A · 倾斜',.96,blue,profile,ROTATED)
    strand(coll, '03B · 细束',.96,orange,profile,
           [8,16,11,-10,12,32,27],[.14,.34,.42,.40,.35,.22,.018],FLY)
    bpy.context.view_layer.update()
    snapshot(coll,main_lock,2.88,frozen)
    bpy.context.view_layer.objects.active = main_lock
    main_lock.select_set(True)
    studio(scene)
    bpy.context.view_layer.update()
    bpy.ops.wm.save_as_mainfile(filepath=str(args.output.resolve()),compress=True)
    if args.render:
        scene.render.filepath = str(args.render.resolve())
        bpy.ops.render.render(write_still=True)


if __name__ == '__main__':
    main()
