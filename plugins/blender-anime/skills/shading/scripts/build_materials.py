"""Build a small, editable Blender library for the workflow. Requires bpy, no add-ons."""
import argparse
from pathlib import Path
import sys

import bpy


def node(tree, kind, label, x, y, **attrs):
    n = tree.nodes.new(kind)
    n.name = n.label = label
    n.location = x, y
    n.select = False
    for k, v in attrs.items():
        setattr(n, k, v)
    return n


def wire(tree, n, *values):
    for socket, value in zip(n.inputs, values):
        if isinstance(value, bpy.types.NodeSocket):
            tree.links.new(value, socket)
        elif value is not None:
            socket.default_value = value
    return n.outputs[0] if n.outputs else None


def math(tree, label, x, y, op, *args, clamp=False):
    return wire(tree, node(tree, 'ShaderNodeMath', label, x, y,
                           operation=op, use_clamp=clamp), *args)


def vec(tree, label, x, y, op, *args):
    n = node(tree, 'ShaderNodeVectorMath', label, x, y, operation=op)
    wire(tree, n, *args)
    return n.outputs[1 if op in ('DOT_PRODUCT', 'LENGTH') else 0]


def mix(tree, label, x, y, fac, a, b, mode='MIX'):
    return wire(tree, node(tree, 'ShaderNodeMixRGB', label, x, y,
                           blend_type=mode), fac, a, b)


def group(name, inputs, outputs, end):
    t = bpy.data.node_groups.new(name, 'ShaderNodeTree')
    for label, kind, default, *limits in inputs:
        s = t.interface.new_socket(name=label, in_out='INPUT', socket_type='NodeSocket'+kind)
        if limits:
            s.min_value, s.max_value = limits
        s.default_value = default
    for label, kind in outputs:
        t.interface.new_socket(name=label, in_out='OUTPUT', socket_type='NodeSocket'+kind)
    ni = node(t, 'NodeGroupInput', 'Controls', -1060, 100, width=190)
    no = node(t, 'NodeGroupOutput', 'Result', end, 160)
    t.use_fake_user = True
    return t, ni.outputs, no


WHITE = (1, 1, 1, 1)
BLACK = (0, 0, 0, 1)
SHADOW = (.52, .39, .57, 1)
LIGHT = (.5, -.64, .55)


def bands():
    t, g, out = group('AN_Bands', [
        ('Base', 'Color', (.73, .33, .23, 1)),
        ('To Light (World)', 'Vector', LIGHT),
        ('Shadow Tint', 'Color', SHADOW),
        ('Mid Tint', 'Color', (.94, .66, .63, 1)),
        ('Lit Tint', 'Color', WHITE),
        ('Split', 'Float', .04, -.95, .95),
        ('Mid Width', 'Float', .18, .0, .95),
        ('Feather', 'Float', .025, .001, .5)
    ], [('Color','Color'), ('Light Mask','Float')], 1090)
    geom = node(t, 'ShaderNodeNewGeometry', 'Shading normal', -800, 600)
    light = vec(t, 'Unit light', -800, 280, 'NORMALIZE', g[1])
    dot = vec(t, 'N dot L', -565, 450, 'DOT_PRODUCT', geom.outputs['Normal'], light)
    half = math(t, 'Half width', -810, -240, 'MULTIPLY', g[6], .5)
    masks = []
    for y, op, label in ((180, 'SUBTRACT', 'Lower'), (-420, 'ADD', 'Upper')):
        pivot = math(t, label+' split', -555, y, op, g[5], half)
        low = math(t, 'Start '+label, -325, y+100, 'SUBTRACT', pivot, g[7])
        high = math(t, 'End '+label, -325, y-105, 'ADD', pivot, g[7])
        n = node(t, 'ShaderNodeMapRange', label+' transition', -90, y+100,
                 interpolation_type='SMOOTHSTEP', clamp=True)
        masks.append(wire(t, n, dot, low, high, 0, 1))
    mid = mix(t, 'Shade to middle', 205, 260, masks[0], g[2], g[3])
    tint = mix(t, 'Middle to light', 445, 240, masks[1], mid, g[4])
    color = mix(t, 'Tint base', 690, 240, 1, g[0], tint, 'MULTIPLY')
    wire(t, out, color, masks[1])
    return t


def view_metal():
    """A procedural stand-in for a MatCap image, plus UVs for a supplied MatCap."""
    t, g, out = group('AN_ViewMetal', [
        ('Tint','Color',(.98,.58,.19,1)),
        ('Slope','Vector',(.29,.96,0))
    ], [('Metal Result','Color'), ('MatCap UV','Vector')], 955)
    geom = node(t,'ShaderNodeNewGeometry','World normal',-1050,590)
    cam = node(t, 'ShaderNodeVectorTransform', 'Normal to camera', -790, 580,
               vector_type='NORMAL', convert_from='WORLD', convert_to='CAMERA')
    t.links.new(geom.outputs['Normal'], cam.inputs['Vector'])
    normal = cam.outputs['Vector']
    direction = vec(t, 'Strip direction', -750, 80, 'NORMALIZE', g[1])
    dot = vec(t, 'Tilt reflection', -510, 465, 'DOT_PRODUCT', normal, direction)
    pos = math(t, 'Range 0 to 1', -285, 475, 'MULTIPLY_ADD', dot, .5, .5, clamp=True)
    ramp = node(t, 'ShaderNodeValToRGB', 'Studio reflection bands', -55, 500, width=270)
    stops = ((0,.24),(.20,.50),(.31,.85),(.46,.16),(.49,.13),(.51,.72),
             (.67,.97),(.75,.79),(.82,1.6),(.86,1.6),(.89,.69),(1,.38))
    cr = ramp.color_ramp
    cr.interpolation = 'LINEAR'
    cr.elements.remove(cr.elements[-1])
    for k,(p,v) in enumerate(stops):
        e = cr.elements.new(p) if k else cr.elements[0]
        e.color = (v, v, v, 1)
    wire(t,ramp,pos)
    color = mix(t, 'Alloy tint', 365, 460, 1, ramp.outputs[0], g[0], 'MULTIPLY')
    scale = vec(t, 'Half range', -220, -80, 'MULTIPLY', normal, (.5,.5,0))
    coords = vec(t, 'Center in texture', 135, -85, 'ADD', scale, (.5,.5,0))
    wire(t, out, color, coords)
    return t


def masks():
    t, g, out = group('AN_Masks', [
        ('Shaded Base','Color',WHITE),
        ('ILM (Data)','Color',BLACK),
        ('Metal Result','Color',(.86,.57,.23,1)),
        ('Fixed Tint','Color',(.51,.43,.58,1)),
        ('Accent','Color',(.74,.83,1,1)),
        ('Accent Gain','Float',0,0,8),
        ('Rim Tint','Color',(.69,.78,1,1)),
        ('Rim Power','Float',4,1,24),
        ('Rim Gain','Float',.10,0,3)
    ], [('Color','Color'), ('Metal','Float'), ('Fixed','Float'), ('Accent Mask','Float')], 1040)
    sep = node(t, 'ShaderNodeSeparateColor', 'R metal / G fixed / B optional', -800, 415, mode='RGB', width=220)
    wire(t, sep, g[1])
    red, green, blue = sep.outputs[:3]
    metal = mix(t, 'R replace', -465, 420, red, g[0], g[2])
    fixed = mix(t, 'G darken', -210, 410, green, metal, g[3], 'MULTIPLY')
    accent = mix(t, 'B isolate', -435, 120, blue, BLACK, g[4])
    gain = mix(t, 'Accent gain', -210, 95, 1, accent, g[5], 'MULTIPLY')
    geom = node(t, 'ShaderNodeNewGeometry', 'View and normal', -800, -400)
    facing = vec(t, 'N dot V', -540, -410, 'DOT_PRODUCT', geom.outputs['Normal'], geom.outputs['Incoming'])
    center = math(t, 'Fade grazing highlights', -300, -175, 'MULTIPLY_ADD',
                  facing, 1.8, -.45, clamp=True)
    soft = mix(t, 'Limit accent', 35, 40, 1, gain, center, 'MULTIPLY')
    result = mix(t, 'Add accent', 270, 395, 1, fixed, soft, 'ADD')
    edge = math(t, 'Edge', -325, -410, 'SUBTRACT', 1, facing, clamp=True)
    ramp = math(t, 'Rim shape', -105, -410, 'POWER', edge, g[7])
    power = math(t, 'Rim gain', 115, -415, 'MULTIPLY', ramp, g[8])
    rim = mix(t, 'Rim color', 345, -85, 1, g[6], power, 'MULTIPLY')
    final = mix(t, 'Add rim', 680, 290, 1, result, rim, 'ADD')
    wire(t, out, final, red, green, blue)
    return t


def face_uv():
    # Head axes: -Y forward, +X right, +Z up. The authored side uses +X.
    t, g, out = group('AN_FaceUV', [
        ('UV','Vector',(0,0,0)),
        ('To Light (Head)','Vector',LIGHT),
        ('U Center','Float',.5,-10,10),
        ('Swap Sides','Float',0,0,1)
    ], [('Sample UV','Vector'), ('Cutoff','Float')], 890)
    split = node(t, 'ShaderNodeSeparateXYZ', 'UV components', -815, 450)
    wire(t, split, g[0])
    plane = vec(t, 'Horizontal', -825, -110, 'MULTIPLY', g[1], (1,1,0))
    length = vec(t, 'Length', -605, -440, 'LENGTH', plane)
    near_zero = math(t, 'Vertical light', -370, -445, 'LESS_THAN', length, .00001)
    unit = vec(t, 'Unit direction', -600, -105, 'NORMALIZE', plane)
    direction = node(t, 'ShaderNodeSeparateXYZ', 'Local X / Y', -375, -70)
    wire(t, direction, unit)
    side = math(t, 'Left light', -120, -10, 'LESS_THAN', direction.outputs[0], 0)
    diff = math(t, 'Side override', 90, -10, 'SUBTRACT', side, g[3])
    flip = math(t, 'Flip amount', 295, -10, 'ABSOLUTE', diff)
    double = math(t, '2 x center', -575, 205, 'MULTIPLY', 2, g[2])
    mirror = math(t, 'Mirror U', -330, 215, 'SUBTRACT', double, split.outputs[0])
    mapped = wire(t, node(t, 'ShaderNodeCombineXYZ', 'Flipped UV', 5, 365),
                  mirror, split.outputs[1], split.outputs[2])
    uv = vec(t, 'Select side', 570, 270, 'ADD', g[0],
             vec(t, 'Apply flip', 315, 285, 'MULTIPLY',
                 vec(t,'UV delta', 105, 620, 'SUBTRACT', mapped, g[0]), flip))
    threshold = math(t, 'Forward 1 to back 0', 10, -355, 'MULTIPLY_ADD', direction.outputs[1], -.5, .5)
    cutoff = math(t, 'Vertical = front', 415, -345, 'MAXIMUM', threshold, near_zero)
    wire(t, out, uv, cutoff)
    return t


def face_tint():
    t, g, out = group('AN_FaceTint', [
        ('Base','Color',(.93,.64,.48,1)), ('Field','Float',0,0,1),
        ('Cutoff','Float',.5,0,1), ('Feather','Float',.01,.0001,.25),
        ('Shadow Tint','Color',(.76,.50,.52,1))
    ], [('Color','Color'), ('Shadow Mask','Float')], 385)
    lo = math(t,'Lower edge',-725,150,'SUBTRACT',g[2],g[3])
    hi = math(t,'Upper edge',-725,-110,'ADD',g[2],g[3])
    n = node(t, 'ShaderNodeMapRange', 'Field above cutoff', -465, 210,
             interpolation_type='SMOOTHSTEP', clamp=True)
    mask = wire(t,n,g[1],lo,hi,0,1)
    color = mix(t,'Tint shadow',-90,220,mask,g[0],g[4],'MULTIPLY')
    wire(t, out, color, mask)
    return t


def make_library():
    first, second, guide, face = bands(), masks(), face_uv(), face_tint()
    cap = view_metal()
    m = bpy.data.materials.new('AN_Study_Toon')
    if m.node_tree is None:
        m.use_nodes = True
    m.use_fake_user = True
    t = m.node_tree
    t.nodes.clear()
    a = node(t, 'ShaderNodeGroup', '01 Base + three light bands', -560, 230,
             node_tree=first, width=250)
    b = node(t, 'ShaderNodeGroup', '02 ILM + rim', -215, 230,
             node_tree=second, width=250)
    metal = node(t, 'ShaderNodeGroup', 'Optional view-space metal', -560, -285,
                 node_tree=cap, width=250)
    wire(t, b, a.outputs['Color'], None, metal.outputs['Metal Result'])
    color = wire(t, node(t, 'ShaderNodeEmission', 'Display color', 150, 210),
                 b.outputs['Color'], 1)
    wire(t, node(t, 'ShaderNodeOutputMaterial', 'Surface', 410, 210), color)
    return {m, first, second, guide, face, cap}


def main(argv):
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('output', type=Path, help='New .blend library path')
    dest = cli.parse_args(argv).output.expanduser().resolve()
    if dest.suffix.lower() != '.blend' or dest.exists():
        raise ValueError('Supply an unused .blend path. Existing files are preserved.')
    dest.parent.mkdir(exist_ok=True, parents=True)
    blocks = make_library()
    bpy.data.libraries.write(str(dest), blocks, fake_user=True, compress=True)
    print('Saved', dest, sorted(b.name for b in blocks))


if __name__ == '__main__':
    main(sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else [])
