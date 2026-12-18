"""Shared helpers for the path-traced "table" styleframes T1 and T4 (Blender 4.2, Cycles on CPU).

Run with the isolated Blender module:   /home/user/el_lab/venv/bin/python t1_scene.py ...

The scene is a light table in a dim room, at real size in metres. Paper is a thin sheet that reflects light from above
and passes light from below; what is printed on it comes from an RGBA texture drawn in code (ink in the colour
channels, perforation holes and torn-away parts in alpha). Frames are written as linear OpenEXR and turned into a
float array, so the lens and film (bloom, curve, grain, footer) are applied afterwards by tfin_a.py with the same
film curve as the lightbox renderer.
"""
import math
import os

import bpy
import numpy as np

SCRATCH = '/tmp/claude-0/-home-user-OpenMontage/92250858-2334-5f2c-a5f5-e0f89b5b6510/scratchpad/fork_a'
GLOW = (1.00, 0.93, 0.82)          # rd.TABLE_GLOW_LIN


def srgb(c):
    """sRGB 0..255 -> linear 0..1 (r, g, b, 1)."""
    def f(v):
        v /= 255.0
        return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    return (f(c[0]), f(c[1]), f(c[2]), 1.0)


# ---- scene ------------------------------------------------------------------------------------------------------------
def reset(res=(2560, 1440), spp=128, threads=2, seed=7, noise=0.01):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    S = bpy.context.scene
    S.render.engine = 'CYCLES'
    C = S.cycles
    C.device = 'CPU'
    C.samples = spp
    C.seed = seed
    C.use_adaptive_sampling = True
    C.adaptive_threshold = noise
    C.use_denoising = True
    C.denoiser = 'OPENIMAGEDENOISE'
    C.denoising_input_passes = 'RGB_ALBEDO_NORMAL'
    C.max_bounces = 8
    C.diffuse_bounces = 4
    C.glossy_bounces = 4
    C.transmission_bounces = 8
    C.transparent_max_bounces = 24
    C.caustics_reflective = False
    C.caustics_refractive = False
    C.sample_clamp_indirect = 10.0
    S.render.threads_mode = 'FIXED'
    S.render.threads = threads
    S.render.resolution_x, S.render.resolution_y = res
    S.render.resolution_percentage = 100
    S.render.image_settings.file_format = 'OPEN_EXR'
    S.render.image_settings.color_depth = '32'
    S.render.image_settings.exr_codec = 'ZIP'
    S.render.film_transparent = False
    w = bpy.data.worlds.new('room')
    w.use_nodes = True
    w.node_tree.nodes['Background'].inputs[0].default_value = (0.010, 0.009, 0.012, 1)
    w.node_tree.nodes['Background'].inputs[1].default_value = 1.0
    S.world = w
    return S


def link(o):
    bpy.context.scene.collection.objects.link(o)
    return o


def image(path, data=False):
    im = bpy.data.images.load(path, check_existing=True)
    im.colorspace_settings.name = 'Non-Color' if data else 'sRGB'
    return im


def mat(name):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    return m, nt, out


def N(nt, kind, **kw):
    n = nt.nodes.new(kind)
    for k, v in kw.items():
        setattr(n, k, v)
    return n


# ---- materials --------------------------------------------------------------------------------------------------------
def paper_mat(name, art, fibre, through=0.62, fibre_mm=46.0, tint=(1.0, 0.98, 0.93), art_alpha=True, rough=0.78, density=1.25,
              sheen=0.25, formation=2.6, deepen=0.25, fine=1.0):
    """Paper printed with `art` (an RGBA image path, or a linear colour).

    through: how much of the sheet's response is light passed from below. Ink absorbs on the way through, so the
    transmitted colour is the printed colour deepened (multiplied by itself at `ink`), times the paper's own cloudy density (the `fibre` tile, laid at
    two scales so the repeat does not show). density < 1 makes a heavier stock."""
    m, nt, out = mat(name)
    geo = N(nt, 'ShaderNodeNewGeometry')
    if isinstance(art, str):
        tex = N(nt, 'ShaderNodeTexImage', image=image(art), interpolation='Cubic', extension='CLIP')
        colr, alpha = tex.outputs['Color'], tex.outputs['Alpha']
    else:
        rgb = N(nt, 'ShaderNodeRGB')
        rgb.outputs[0].default_value = art
        colr, alpha = rgb.outputs[0], None
    # fibres in world space, so sheets that overlap do not share a pattern by accident
    fim = image(fibre, data=True)
    f = []
    for scale, rot in ((1000.0 / fibre_mm, 0.31), (1000.0 / (fibre_mm * 3.7), 1.9)):
        mp = N(nt, 'ShaderNodeMapping')
        mp.inputs['Scale'].default_value = (scale, scale, scale)
        mp.inputs['Rotation'].default_value = (0, 0, rot)
        nt.links.new(geo.outputs['Position'], mp.inputs['Vector'])
        t = N(nt, 'ShaderNodeTexImage', image=fim, interpolation='Cubic')
        nt.links.new(mp.outputs['Vector'], t.inputs['Vector'])
        f.append(t)
    fm = N(nt, 'ShaderNodeMath', operation='MULTIPLY')
    nt.links.new(f[0].outputs['Color'], fm.inputs[0])
    nt.links.new(f[1].outputs['Color'], fm.inputs[1])
    # reflected: the print, a touch of the fibres
    refl = N(nt, 'ShaderNodeMixRGB', blend_type='MULTIPLY')
    refl.inputs['Fac'].default_value = 0.22
    nt.links.new(colr, refl.inputs['Color1'])
    nt.links.new(fm.outputs[0], refl.inputs['Color2'])
    # transmitted: print squared x density x warm paper
    sq = N(nt, 'ShaderNodeMixRGB', blend_type='MULTIPLY')
    sq.inputs['Fac'].default_value = deepen
    nt.links.new(colr, sq.inputs['Color1'])
    nt.links.new(colr, sq.inputs['Color2'])
    d1 = N(nt, 'ShaderNodeMath', operation='POWER')            # fine fibres, gently
    nt.links.new(f[0].outputs['Color'], d1.inputs[0])
    d1.inputs[1].default_value = fine
    d2 = N(nt, 'ShaderNodeMath', operation='POWER')            # the sheet's uneven formation, seen against the light
    nt.links.new(f[1].outputs['Color'], d2.inputs[0])
    d2.inputs[1].default_value = formation
    dens = N(nt, 'ShaderNodeMath', operation='MULTIPLY')
    nt.links.new(d1.outputs[0], dens.inputs[0])
    nt.links.new(d2.outputs[0], dens.inputs[1])
    dm = N(nt, 'ShaderNodeMixRGB', blend_type='MULTIPLY')
    dm.inputs['Fac'].default_value = 1.0
    nt.links.new(sq.outputs[0], dm.inputs['Color1'])
    nt.links.new(dens.outputs[0], dm.inputs['Color2'])
    tn = N(nt, 'ShaderNodeMixRGB', blend_type='MULTIPLY')
    tn.inputs['Fac'].default_value = 1.0
    nt.links.new(dm.outputs[0], tn.inputs['Color1'])
    tn.inputs['Color2'].default_value = (tint[0] * density, tint[1] * density, tint[2] * density, 1)
    bump = N(nt, 'ShaderNodeBump')
    bump.inputs['Strength'].default_value = 0.35
    bump.inputs['Distance'].default_value = 0.00004
    nt.links.new(f[0].outputs['Color'], bump.inputs['Height'])
    top = N(nt, 'ShaderNodeBsdfPrincipled')
    top.inputs['Roughness'].default_value = rough
    top.inputs['Specular IOR Level'].default_value = 0.35
    top.inputs['Sheen Weight'].default_value = sheen
    top.inputs['Sheen Roughness'].default_value = 0.6
    nt.links.new(refl.outputs[0], top.inputs['Base Color'])
    nt.links.new(bump.outputs[0], top.inputs['Normal'])
    thru = N(nt, 'ShaderNodeBsdfTranslucent')
    nt.links.new(tn.outputs[0], thru.inputs['Color'])
    nt.links.new(bump.outputs[0], thru.inputs['Normal'])
    mix = N(nt, 'ShaderNodeMixShader')
    mix.inputs[0].default_value = through
    nt.links.new(top.outputs[0], mix.inputs[1])
    nt.links.new(thru.outputs[0], mix.inputs[2])
    last = mix.outputs[0]
    if alpha is not None and art_alpha:
        clear = N(nt, 'ShaderNodeBsdfTransparent')
        am = N(nt, 'ShaderNodeMixShader')
        nt.links.new(alpha, am.inputs[0])
        nt.links.new(clear.outputs[0], am.inputs[1])
        nt.links.new(last, am.inputs[2])
        last = am.outputs[0]
    nt.links.new(last, out.inputs['Surface'])
    return m


def plain(name, colr, rough=0.5, metallic=0.0, emit=None, strength=1.0):
    m, nt, out = mat(name)
    b = N(nt, 'ShaderNodeBsdfPrincipled')
    b.inputs['Base Color'].default_value = colr
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metallic
    if emit:
        b.inputs['Emission Color'].default_value = emit
        b.inputs['Emission Strength'].default_value = strength
    nt.links.new(b.outputs[0], out.inputs['Surface'])
    return m


def table_mat(glow_img, strength=1.0):
    """The lit acrylic: it gives off light, and it also reflects the room, so paper can cast a shadow on it."""
    m, nt, out = mat('table')
    uv = N(nt, 'ShaderNodeTexCoord')
    tex = N(nt, 'ShaderNodeTexImage', image=image(glow_img, data=True), interpolation='Cubic', extension='EXTEND')
    nt.links.new(uv.outputs['UV'], tex.inputs['Vector'])
    tint = N(nt, 'ShaderNodeMixRGB', blend_type='MULTIPLY')
    tint.inputs['Fac'].default_value = 1.0
    nt.links.new(tex.outputs['Color'], tint.inputs['Color1'])
    tint.inputs['Color2'].default_value = (*GLOW, 1)
    em = N(nt, 'ShaderNodeEmission')
    em.inputs['Strength'].default_value = strength
    nt.links.new(tint.outputs[0], em.inputs['Color'])
    sur = N(nt, 'ShaderNodeBsdfPrincipled')
    sur.inputs['Base Color'].default_value = (0.30, 0.29, 0.27, 1)
    sur.inputs['Roughness'].default_value = 0.16
    sur.inputs['Coat Weight'].default_value = 0.5
    sur.inputs['Coat Roughness'].default_value = 0.05
    add = N(nt, 'ShaderNodeAddShader')
    nt.links.new(em.outputs[0], add.inputs[0])
    nt.links.new(sur.outputs[0], add.inputs[1])
    nt.links.new(add.outputs[0], out.inputs['Surface'])
    return m


# ---- geometry ---------------------------------------------------------------------------------------------------------
def grid(name, w, h, material, loc=(0, 0, 0), rot=0.0, lift=None, nx=64, ny=48, uv=(0, 0, 1, 1), shift=None):
    """A sheet w x h metres, centred, turned by rot (radians) about z and moved to loc.

    lift(u, v) -> height above loc[2] in metres (u across, v up the sheet, both 0..1); shift(u, v) -> (dx, dy)."""
    co, si = math.cos(rot), math.sin(rot)
    verts, faces, uvs = [], [], []
    for j in range(ny + 1):
        v = j / ny
        for i in range(nx + 1):
            u = i / nx
            x, y = (u - 0.5) * w, (v - 0.5) * h
            if shift:
                dx, dy = shift(u, v)
                x, y = x + dx, y + dy
            z = lift(u, v) if lift else 0.0
            verts.append((loc[0] + co * x - si * y, loc[1] + si * x + co * y, loc[2] + z))
            uvs.append((uv[0] + (uv[2] - uv[0]) * u, uv[1] + (uv[3] - uv[1]) * v))
    for j in range(ny):
        for i in range(nx):
            a = j * (nx + 1) + i
            faces.append((a, a + 1, a + nx + 2, a + nx + 1))
    return mesh(name, verts, faces, uvs, material)


def mesh(name, verts, faces, uvs, material, smooth=True):
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    if uvs is not None:
        layer = me.uv_layers.new(name='uv')
        for poly in me.polygons:
            for li, vi in zip(poly.loop_indices, poly.vertices):
                layer.data[li].uv = uvs[vi]
    if smooth:
        for p in me.polygons:
            p.use_smooth = True
    me.update()
    o = bpy.data.objects.new(name, me)
    if material:
        o.data.materials.append(material)
    return link(o)


def table(glow_img, size=(2.6, 2.0), centre=(0.0, 0.3), strength=1.0, frame=(0.04, 0.035, 0.03, 1)):
    """The lit panel, its dark frame, and the floor of the room around it."""
    w, h = size
    panel = grid('panel', w, h, table_mat(glow_img, strength), loc=(centre[0], centre[1], 0.0), nx=2, ny=2)
    fm = plain('frame', frame, rough=0.35, metallic=0.6)
    b = 0.07
    for k, (cx, cy, sx, sy) in enumerate(((0, h / 2 + b / 2, w + 2 * b, b), (0, -h / 2 - b / 2, w + 2 * b, b), (w / 2 + b / 2, 0, b, h), (-w / 2 - b / 2, 0, b, h))):
        box('frame%d' % k, (centre[0] + cx, centre[1] + cy, 0.004), (sx, sy, 0.02), fm)
    grid('desk', 9, 9, plain('desk', (0.035, 0.028, 0.024, 1), rough=0.6), loc=(centre[0], centre[1], -0.012), nx=1, ny=1)
    return panel


def box(name, centre, size, material):
    x, y, z = (s / 2 for s in size)
    v = [(-x, -y, -z), (x, -y, -z), (x, y, -z), (-x, y, -z), (-x, -y, z), (x, -y, z), (x, y, z), (-x, y, z)]
    f = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    o = mesh(name, v, f, None, material, smooth=False)
    o.location = centre
    return o


def area(name, loc, target, size, energy, colr=(1, 1, 1), shape='DISK', spread=math.pi):
    L = bpy.data.lights.new(name, 'AREA')
    L.shape = shape
    L.size = size
    L.energy = energy
    L.color = colr
    L.spread = spread
    o = link(bpy.data.objects.new(name, L))
    o.location = loc
    aim(o, target)
    return o


def aim(o, target):
    from mathutils import Vector
    d = Vector(target) - Vector(o.location)
    o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()


def camera(loc, target, lens=40.0, fstop=8.0, focus=None, sensor=36.0, shift_y=0.0):
    from mathutils import Vector
    cd = bpy.data.cameras.new('cam')
    cd.lens = lens
    cd.sensor_width = sensor
    cd.clip_start, cd.clip_end = 0.02, 60.0
    cd.shift_y = shift_y
    cd.dof.use_dof = True
    cd.dof.aperture_fstop = fstop
    cd.dof.aperture_blades = 7
    cd.dof.focus_distance = (Vector(focus if focus is not None else target) - Vector(loc)).length
    o = link(bpy.data.objects.new('cam', cd))
    o.location = loc
    aim(o, target)
    bpy.context.scene.camera = o
    return o


def bokeh(points):
    """Small lamps far behind the table: out of focus they become soft discs. points: (x, y, z, radius, colour, strength)."""
    for k, (x, y, z, r, colr, st) in enumerate(points):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=8, radius=r, location=(x, y, z))
        o = bpy.context.active_object
        m, nt, out = mat('lamp%d' % k)
        e = N(nt, 'ShaderNodeEmission')
        e.inputs['Color'].default_value = (*colr, 1)
        e.inputs['Strength'].default_value = st
        nt.links.new(e.outputs[0], out.inputs['Surface'])
        o.data.materials.append(m)


def pencil(tip, angle, length=0.168, body=(0.018, 0.020, 0.024, 1)):
    """A hexagonal pencil lying on the table, its point at `tip` (x, y), its length running off at `angle` (radians)."""
    from mathutils import Euler, Vector
    r = 0.0036
    z = r * 0.866 + 0.0002
    ax = Vector((math.cos(angle), math.sin(angle), 0.0))
    parts = (('graphite', 'cone', 0.0000, 0.0030, 0.0001, 0.0009, plain('lead', (0.03, 0.03, 0.035, 1), rough=0.35, metallic=0.6)),
             ('wood', 'cone', 0.0030, 0.0150, 0.0009, r, plain('cedar', (0.62, 0.40, 0.22, 1), rough=0.7)),
             ('body', 'hex', 0.0150, length - 0.018, r, r, plain('lacquer', body, rough=0.18)),
             ('ferrule', 'cyl', length - 0.018, length - 0.007, r * 1.04, r * 1.04, plain('ferrule', (0.80, 0.56, 0.22, 1), rough=0.25, metallic=1.0)),
             ('rubber', 'cyl', length - 0.007, length, r * 0.97, r * 0.97, plain('rubber', (0.55, 0.20, 0.16, 1), rough=0.8)))
    for name, kind, a, b, r1, r2, m in parts:
        mid = Vector((tip[0], tip[1], z)) + ax * ((a + b) / 2)
        if kind == 'cone':
            bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=r1, radius2=r2, depth=b - a, location=mid)
        else:
            bpy.ops.mesh.primitive_cylinder_add(vertices=6 if kind == 'hex' else 32, radius=r1, depth=b - a, location=mid)
        o = bpy.context.active_object
        o.rotation_euler = Euler((0.0, math.pi / 2, angle), 'XYZ')
        o.data.materials.append(m)
        if kind != 'hex':
            for pl in o.data.polygons:
                pl.use_smooth = True


# ---- render -----------------------------------------------------------------------------------------------------------
def render(path_npy, res=None, spp=None, noise=None):
    """Render to linear EXR beside path_npy and save the frame as a float32 array (h, w, 3). Returns seconds."""
    import time
    S = bpy.context.scene
    if res:
        S.render.resolution_x, S.render.resolution_y = res
    if spp:
        S.cycles.samples = spp
    if noise is not None:
        S.cycles.adaptive_threshold = noise
    exr = path_npy[:-4] + '.exr'
    S.render.filepath = exr
    t0 = time.time()
    bpy.ops.render.render(write_still=True)
    dt = time.time() - t0
    im = bpy.data.images.load(exr)
    w, h = im.size
    a = np.empty(w * h * 4, np.float32)
    im.pixels.foreach_get(a)
    a = a.reshape(h, w, 4)[::-1, :, :3]
    np.save(path_npy, np.ascontiguousarray(a))
    bpy.data.images.remove(im)
    print('rendered %dx%d, %d samples max, %d threads: %.1f s -> %s' % (w, h, S.cycles.samples, S.render.threads, dt, path_npy), flush=True)
    return dt
