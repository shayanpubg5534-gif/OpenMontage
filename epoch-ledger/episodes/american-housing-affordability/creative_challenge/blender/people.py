"""Shadow-casting stand-ins for a couple looking at the house. They are never
seen by the camera: only their long evening shadows fall into frame, so the
viewer stands with the buyers. Built from simple volumes; proportions follow
average adult measurements (1.80 m and 1.66 m)."""
from ellib import *


def _ell(bm, c, r, seg=16):
    res = bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg // 2, radius=1.0)
    bmesh.ops.transform(bm, matrix=Matrix.Translation(c) @ Matrix.Diagonal((r[0], r[1], r[2], 1)), verts=res['verts'])


def _limb(bm, a, b, r0, r1, seg=12):
    a, b = Vector(a), Vector(b)
    d = b - a
    res = bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r0, radius2=r1, depth=d.length)
    rot = Vector((0, 0, 1)).rotation_difference(d.normalized()).to_matrix().to_4x4()
    bmesh.ops.transform(bm, matrix=Matrix.Translation((a + b) / 2) @ rot, verts=res['verts'])
    _ell(bm, a, (r0, r0, r0), 10)
    _ell(bm, b, (r1, r1, r1), 10)


def figure(name, height=1.8, female=False, arm_out=0.0, col=None):
    """Standing figure facing +Y, origin between the feet."""
    k = height / 1.8
    bm = bmesh.new()
    hip, sh = 0.95 * k, 1.47 * k
    hw = (0.17 if not female else 0.18) * k         # half hip width
    sw = (0.22 if not female else 0.185) * k        # half shoulder width
    _ell(bm, (0, 0, 1.68 * k), (0.095 * k, 0.11 * k, 0.125 * k))          # head
    if female:
        _ell(bm, (0, -0.03 * k, 1.66 * k), (0.115 * k, 0.12 * k, 0.15 * k))     # hair
        _ell(bm, (0, -0.05 * k, 1.5 * k), (0.11 * k, 0.07 * k, 0.12 * k))
    _limb(bm, (0, 0, 1.5 * k), (0, 0, 1.58 * k), 0.05 * k, 0.05 * k)       # neck
    _ell(bm, (0, 0, 1.3 * k), (sw * 0.98, 0.12 * k, 0.24 * k))             # chest
    _ell(bm, (0, 0, 1.08 * k), ((hw + sw) / 2 * 0.9, 0.115 * k, 0.2 * k))  # waist
    _ell(bm, (0, 0, hip), (hw * 1.05, 0.125 * k, 0.16 * k))                # hips
    if female:
        # knee-length skirt
        res = bmesh.ops.create_cone(bm, cap_ends=True, segments=18, radius1=0.27 * k, radius2=0.17 * k, depth=0.5 * k)
        bmesh.ops.transform(bm, matrix=Matrix.Translation((0, 0, 0.74 * k)), verts=res['verts'])
    else:
        # jacket hem
        res = bmesh.ops.create_cone(bm, cap_ends=True, segments=18, radius1=0.215 * k, radius2=0.2 * k, depth=0.32 * k)
        bmesh.ops.transform(bm, matrix=Matrix.Translation((0, 0, 0.98 * k)) @ Matrix.Diagonal((1, 0.62, 1, 1)), verts=res['verts'])
    for s in (-1, 1):
        _limb(bm, (s * hw * 0.62, 0, hip), (s * hw * 0.66, 0.01, 0.5 * k), 0.085 * k, 0.06 * k)      # thigh
        _limb(bm, (s * hw * 0.66, 0.01, 0.5 * k), (s * hw * 0.7, 0, 0.08 * k), 0.058 * k, 0.04 * k)  # shin
        _ell(bm, (s * hw * 0.7, 0.06 * k, 0.04 * k), (0.05 * k, 0.13 * k, 0.04 * k))                 # foot
        out = arm_out if s == 1 else 0.0
        el = (s * (sw + 0.03 * k + out * 0.16), 0.0, 1.17 * k + out * 0.05)
        ha = (s * (sw + 0.05 * k + out * 0.34), 0.03, 0.86 * k + out * 0.16)
        _limb(bm, (s * sw, 0, sh), el, 0.05 * k, 0.042 * k)
        _limb(bm, el, ha, 0.042 * k, 0.034 * k)
        _ell(bm, (ha[0], ha[1], ha[2] - 0.05 * k), (0.04 * k, 0.03 * k, 0.07 * k))
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new(name, me)
    me.materials.append(simple_mat(name + '_m', (0.1, 0.1, 0.1), 0.8))
    link(o, col)
    o.visible_camera = False
    o.visible_glossy = False
    return o


def couple(loc, facing, col=None):
    """Man and woman standing side by side, his arm slightly toward her."""
    col = col or collection('people')
    root = bpy.data.objects.new('couple', None)
    root.location = loc
    root.rotation_euler = (0, 0, facing)
    link(root, col)
    m = figure('buyer_m', 1.80, False, arm_out=0.0, col=col)
    w = figure('buyer_w', 1.66, True, arm_out=0.0, col=col)
    m.parent = root
    w.parent = root
    m.location = (0.3, 0, 0)
    w.location = (-0.32, 0.05, 0)
    w.rotation_euler = (0, 0, -0.12)
    m.rotation_euler = (0, 0, 0.08)
    return root, m, w
