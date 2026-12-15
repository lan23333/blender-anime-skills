"""Build three original, editable pleat studies in an isolated Blender process."""
from math import cos, pi, sin, tau
from pathlib import Path
import argparse
import sys
import bpy
from mathutils import Vector


def make_material(name, rgb):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*rgb,1)
    if bpy.app.version < (5, 0, 0):
        mat.use_nodes = True
    node = mat.node_tree.nodes.get('Principled BSDF')
    node.inputs['Base Color'].default_value = mat.diffuse_color
    node.inputs['Roughness'].default_value = .67
    return mat


def pattern(count, stage, lean, lift):
    """Top ring and hem are boundaries. Each slot converges to a single, shared apex."""
    pts, faces, groups, mids = [], [], {}, []
    def v(angle, rx, ry, z, labels=()):
        idx = len(pts)
        pts.append((rx*sin(angle),-ry*cos(angle),z))
        for label in labels:
            groups.setdefault(label, []).append(idx)
        return idx
    def face(vertices, color):
        faces.append(tuple(vertices))
        mids.append(color)
    period = tau/count
    phase = period*.48
    last = None
    # Work from the top of the pleat upward. No duplicated seam at angle 2*pi.
    for z,rx,ry in [(.69,.99,.769),(.95,.88,.684),(1.15,.755,.586),
                    (1.22,.724,.563),(1.24,.738,.574),(1.36,.713,.552)]:
        ring = [v(phase+j*period/3,rx,ry,z,
                  ['Waist'] if z==1.36 else ['Fold Start'] if z==.69 and j%3==0 else [])
                for j in range(count*3)]
        if last:
            for k in range(len(ring)):
                n=(k+1)%len(ring)
                face([last[k],last[n],ring[n],ring[k]], 3 if z>=1.24 else 0)
        else:
            apex=ring
        last=ring

    cols = ('L','R','E','F') if stage==0 else ('L','U','V','R','E','F')
    upper=None
    for z0,rx,ry in [(.545,1.049,.824),(.35,1.129,.904),(.139,1.229,.987),
                     (.096,1.249,1.003),(.04,1.275,1.025),(.0,1.29,1.038)]:
        row=[]
        t=1-z0/.69
        for slot in range(count):
            d={}
            for col in cols:
                inside=col in ('U','V')
                labels=[]
                offset={'L':-.104+.128*lean, 'U':-.078-.162*lean,
                        'V':.078-.194*lean, 'R':.104+.009*lean,
                        'E':1/3, 'F':2/3}[col]
                if col not in ('E','F'):
                    offset*=t**.83
                    labels.append('Valleys' if inside else 'Outer Lips')
                if z0==0:
                    labels.append('Hem')
                    if inside:labels.append('Hem Lift')
                if slot<2 and col not in ('E','F'):labels.append('Two Folds')
                # Move the underside slightly up the skirt as the fold turns over.
                rise={'L':0.,'U':.058,'V':.075,'R':.037,'E':.026,'F':.013}
                up=rise[col]*lift*t*t
                depth=(.119*t if inside else 0.)+.45*up
                d[col]=v(phase+period*(slot+offset),rx-depth,ry-depth*.81,z0+up,labels)
            row.append(d)
        for j,lo in enumerate(row):
            nextj=(j+1)%count
            if upper is None:
                hi = {c:apex[3*j] for c in cols}
                hi.update(E=apex[3*j+1],F=apex[3*j+2])
                stop=apex[3*nextj]
            else:
                hi=upper[j]
                stop=upper[nextj]['L']
            for c,d in zip(cols,cols[1:]):
                quad=[lo[c],lo[d],hi[d]]
                if hi[d]!=hi[c]:quad.append(hi[c])
                if stage==0 and c=='L': color=2
                elif stage and c in ('L','U','V'):color=1 if c=='U' else 4
                else: color=3 if z0==.04 and stage==2 else 0
                face(quad,color)
            face([lo['F'],row[nextj]['L'],stop,hi['F']],3 if z0==.04 and stage==2 else 0)
        upper=row
    return pts,faces,groups,mids


def study(collection, mats, stage, count):
    label=['01 · 裙壳与窄条','02 · 褶谷内压','03 · 同向折叠与上提'][stage]
    pts,faces,groups,mids=pattern(count,stage,0,0)
    mesh=bpy.data.meshes.new(label)
    mesh.from_pydata(pts,[],faces)
    mesh.update()
    assert not mesh.validate()
    obj=bpy.data.objects.new(label,mesh)
    collection.objects.link(obj)
    obj.location.x=(stage-1)*3.04
    obj['folds']=count
    obj['lesson']=['01:15:10','01:16:12','01:21:44'][stage]
    for name,indices in groups.items():
        obj.vertex_groups.new(name=name).add(indices,1.0,'REPLACE')
    for mat in mats:mesh.materials.append(mat)
    for poly,material in zip(mesh.polygons,mids):
        poly.material_index=material
        poly.use_smooth=False
    obj.show_wire=stage==0
    obj.show_all_edges=stage==0
    if stage==2:
        obj.shape_key_add(name="Basis",from_mix=False)
        for name,lean,lift in [('Lean',1,0),('Lift',0,1)]:
            k=obj.shape_key_add(name=name,from_mix=False)
            points=pattern(count,stage,lean,lift)[0]
            for vertex,co in zip(k.data,points):
                vertex.co=co
            k.value=1.0
        obj.active_shape_key_index=1
    return obj


def aim(obj,loc,target):
    obj.location=loc
    obj.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler()


def studio(scene):
    coll=bpy.data.collections.new("Studio · 相机与灯")
    scene.collection.children.link(coll)
    cam=bpy.data.objects.new("Overview",bpy.data.cameras.new("Overview"))
    coll.objects.link(cam)
    aim(cam,(0,-15,5.9),(0,0,.55))
    cam.data.type='ORTHO'
    cam.data.ortho_scale=9.72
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
    scene.render.resolution_x=1590
    scene.render.resolution_y=480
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
                view.region_3d.view_location=(0,0,.66)
                view.region_3d.view_perspective='ORTHO'
                view.region_3d.view_distance=6.5


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("output",type=Path)
    parser.add_argument("--folds",type=int,choices=range(8,25),default=14)
    parser.add_argument("--render",type=Path)
    args=parser.parse_args(sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else [])
    if not bpy.app.background or bpy.data.filepath or bpy.data.is_dirty:
        raise RuntimeError("Start a new background Blender process with --factory-startup and no input .blend.")
    if args.output.suffix.lower()!='.blend' or args.output.exists():
        raise ValueError("Choose a new .blend path")
    if args.render and (args.render.suffix.lower()!='.png' or args.render.exists()):
        raise ValueError("Choose a new .png path")
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene=bpy.context.scene
    scene.name='Pleats · 裙褶练习'
    coll=bpy.data.collections.new('Pleats · 三个阶段')
    scene.collection.children.link(coll)
    mats=[make_material(name,rgb) for name,rgb in [
        ('Main · 外面',(.156,.23,.61)), ('Inside · 谷底',(.065,.078,.214)),
        ('Select · 窄条',(.995,.298,.055)), ('Braid · 织带',(1.0,.844,.622)),
        ('Turn · 内折',(.134,.167,.396))]]
    objects=[study(coll,mats,i,args.folds) for i in range(3)]
    bpy.context.view_layer.objects.active=objects[-1]
    studio(scene)
    bpy.context.view_layer.update()
    bpy.ops.wm.save_as_mainfile(filepath=str(args.output.resolve()),compress=True)
    if args.render:
        scene.render.filepath=str(args.render.resolve())
        bpy.ops.render.render(write_still=True)


if __name__=="__main__":
    main()
