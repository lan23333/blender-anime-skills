"""Read-only Blender arm profile in current pose, evaluated mesh, world space."""
import argparse
import math
import sys

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree


def main():
    parser = argparse.ArgumentParser()
    for option, default in [('mesh','Tide'),('rig','Armature'),('upper','UpperArm_{side}'),
                            ('lower','LowerArm_{side}'),('hand','Hand_{side}')]:
        parser.add_argument('--'+option, default=default)
    args = parser.parse_args(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else [])
    scene = bpy.context.scene
    deps = bpy.context.evaluated_depsgraph_get()
    rig = scene.objects[args.rig].evaluated_get(deps)
    mesh = scene.objects[args.mesh].evaluated_get(deps)
    tree = BVHTree.FromPolygons([mesh.matrix_world @ v.co for v in mesh.data.vertices],
                               [tuple(p.vertices) for p in mesh.data.polygons])
    mm = scene.unit_settings.scale_length * 1000
    print('frame',scene.frame_current,'mesh',mesh.name,'mm per Blender unit',mm)
    for side in ('R','L'):
        upper, lower, hand = [rig.pose.bones[t.format(side=side)]
                              for t in (args.upper,args.lower,args.hand)]
        a, e, w = [rig.matrix_world @ p.head for p in (upper,lower,hand)]
        u, f = (e-a).normalized(), (w-e).normalized()
        normal = u.cross(f)
        if normal.length < .04:
            axis = min((Vector(t) for t in ((1,0,0),(0,1,0),(0,0,1))),key=lambda v:abs(u.dot(v)))
            normal = u.cross(axis)
            print(side,'near straight, using fallback plane, in/out labels arbitrary')
        normal.normalize()
        print(side,'bend degrees',round(math.degrees(u.angle(f)),2))
        print('segment,station,inside_mm,outside_mm,normal_plus_mm,normal_minus_mm')
        for segment, start, end in [('upper',a,e),('lower',e,w)]:
            along = (end-start).normalized()
            inside = normal.cross(along).normalized()
            for t in (.1,.2,.3,.4,.5,.6,.7,.8,.9,.95):
                origin = start.lerp(end,t)
                row = []
                for direction in (inside,-inside,normal,-normal):
                    hit = tree.ray_cast(origin,direction,(end-start).length*.45)
                    row.append('NA' if hit[0] is None else f'{mm*hit[3]:.2f}')
                print(','.join([segment,str(t),*row]))


if __name__ == '__main__':
    main()
