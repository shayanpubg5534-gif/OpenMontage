"""Shared helpers for the path-traced "table" styleframes T2 and T3 (Blender 4.2 bpy, Cycles on CPU).

Run with the isolated interpreter:  /home/user/el_lab/venv/bin/python t2_render.py ...
All lengths are metres in the scene; the scripts think in millimetres and multiply by MM.
"""
import math
import os
import random

try:                                    # the finishing helpers at the foot of this file run without Blender
    import bpy
    from mathutils import Matrix, Vector
except ImportError:
    bpy = Matrix = Vector = None

MM = 0.001
SCRATCH = '/tmp/claude-0/-home-user-OpenMontage/92250858-2334-5f2c-a5f5-e0f89b5b6510/scratchpad/fork_b'


def lin(c):
    """sRGB 0..255 -> linear RGBA."""
    out = []
    for v in c[:3]:
        v = v / 255.0
        out.append(v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4)
    return (out[0], out[1], out[2], 1.0)


# ---------------------------------------------------------------- scene
def reset(res=(2560, 1440), spp=128, threads=2, seed=7, final=True):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    S = bpy.context.scene
    S.render.engine = 'CYCLES'
    S.render.threads_mode = 'FIXED'
    S.render.threads = threads
    C = S.cycles
    C.device = 'CPU'
    C.seed = seed
    C.samples = spp
    C.use_adaptive_sampling = True
    C.adaptive_threshold = 0.012 if final else 0.04
    C.use_denoising = True
    C.denoiser = 'OPENIMAGEDENOISE'
    C.denoising_input_passes = 'RGB_ALBEDO_NORMAL'
    C.denoising_prefilter = 'ACCURATE' if final else 'FAST'
    C.max_bounces = 10
    C.diffuse_bounces = 4
    C.glossy_bounces = 4
    C.transmission_bounces = 8
    C.transparent_max_bounces = 24
    C.caustics_reflective = False
    C.caustics_refractive = False
    C.sample_clamp_indirect = 6.0
    C.filter_width = 1.5
    S.render.resolution_x, S.render.resolution_y = res
    S.render.resolution_percentage = 100
    S.view_settings.view_transform = 'AgX'
    S.view_settings.look = 'AgX - Medium High Contrast'
    S.render.image_settings.file_format = 'PNG'
    S.render.image_settings.color_depth = '16'
    S.render.image_settings.compression = 20
    w = bpy.data.worlds.new('World')
    w.use_nodes = True
    S.world = w
    return S


def world(color=(0.02, 0.02, 0.025), strength=1.0):
    bg = bpy.context.scene.world.node_tree.nodes['Background']
    bg.inputs['Color'].default_value = (*color, 1.0)
    bg.inputs['Strength'].default_value = strength


def link(o):
    bpy.context.scene.collection.objects.link(o)
    return o


# ---------------------------------------------------------------- nodes
def new_mat(name):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    return m, nt, out


def N(nt, typ, **kw):
    n = nt.nodes.new(typ)
    for k, v in kw.items():
        if k in n.inputs:
            n.inputs[k].default_value = v
        else:
            setattr(n, k, v)
    return n


def image(path, colorspace='sRGB'):
    img = bpy.data.images.load(path, check_existing=True)
    img.colorspace_settings.name = colorspace
    return img


def mat_paper(name, tex=None, color=(242, 232, 208), translucency=0.0, rough=0.88, bump=0.25, fibre=2600.0, mottle=0.05,
              alpha_from_tex=False, tint_through=(1.0, 0.86, 0.66), sheen=0.15):
    """Paper or card. Light that enters the back of a sheet leaves through the front (thin-sheet translucency on a
    solid mesh: faces seen from inside are clear). tex: printed artwork (sRGB), multiplied by nothing: it is the paper."""
    m, nt, out = new_mat(name)
    geo = N(nt, 'ShaderNodeNewGeometry')
    tc = N(nt, 'ShaderNodeTexCoord')
    pb = N(nt, 'ShaderNodeBsdfPrincipled')
    pb.inputs['Roughness'].default_value = rough
    pb.inputs['Specular IOR Level'].default_value = 0.25
    pb.inputs['Sheen Weight'].default_value = sheen
    pb.inputs['Sheen Roughness'].default_value = 0.6
    # fibres: a fine noise for mottle and relief
    no = N(nt, 'ShaderNodeTexNoise')
    no.inputs['Scale'].default_value = fibre
    no.inputs['Detail'].default_value = 6.0
    no.inputs['Roughness'].default_value = 0.62
    nt.links.new(tc.outputs['Object'], no.inputs['Vector'])
    no2 = N(nt, 'ShaderNodeTexNoise')
    no2.inputs['Scale'].default_value = fibre / 22.0
    no2.inputs['Detail'].default_value = 3.0
    nt.links.new(tc.outputs['Object'], no2.inputs['Vector'])
    mixn = N(nt, 'ShaderNodeMath', operation='ADD')
    nt.links.new(no.outputs['Fac'], mixn.inputs[0])
    nt.links.new(no2.outputs['Fac'], mixn.inputs[1])
    ramp = N(nt, 'ShaderNodeMapRange')
    ramp.inputs['From Min'].default_value = 0.6
    ramp.inputs['From Max'].default_value = 1.4
    ramp.inputs['To Min'].default_value = 1.0 - mottle
    ramp.inputs['To Max'].default_value = 1.0 + mottle * 0.4
    nt.links.new(mixn.outputs[0], ramp.inputs['Value'])
    mul = N(nt, 'ShaderNodeMixRGB', blend_type='MULTIPLY')
    mul.inputs['Fac'].default_value = 1.0
    if tex:
        it = N(nt, 'ShaderNodeTexImage')
        it.image = image(tex)
        it.interpolation = 'Cubic'
        it.extension = 'EXTEND'
        nt.links.new(tc.outputs['UV'], it.inputs['Vector'])
        nt.links.new(it.outputs['Color'], mul.inputs['Color1'])
    else:
        mul.inputs['Color1'].default_value = lin(color)
    nt.links.new(ramp.outputs['Result'], mul.inputs['Color2'])
    nt.links.new(mul.outputs['Color'], pb.inputs['Base Color'])
    bp = N(nt, 'ShaderNodeBump')
    bp.inputs['Strength'].default_value = bump
    bp.inputs['Distance'].default_value = 0.00006
    nt.links.new(mixn.outputs[0], bp.inputs['Height'])
    nt.links.new(bp.outputs['Normal'], pb.inputs['Normal'])
    front = pb.outputs['BSDF']
    if translucency > 0:
        tr = N(nt, 'ShaderNodeBsdfTranslucent')
        tm = N(nt, 'ShaderNodeMixRGB', blend_type='MULTIPLY')
        tm.inputs['Fac'].default_value = 1.0
        tm.inputs['Color2'].default_value = (*tint_through, 1.0)
        nt.links.new(mul.outputs['Color'], tm.inputs['Color1'])
        nt.links.new(tm.outputs['Color'], tr.inputs['Color'])
        nt.links.new(bp.outputs['Normal'], tr.inputs['Normal'])
        ms = N(nt, 'ShaderNodeMixShader')
        ms.inputs['Fac'].default_value = translucency
        nt.links.new(pb.outputs['BSDF'], ms.inputs[1])
        nt.links.new(tr.outputs['BSDF'], ms.inputs[2])
        clear = N(nt, 'ShaderNodeBsdfTransparent')
        bf = N(nt, 'ShaderNodeMixShader')
        nt.links.new(geo.outputs['Backfacing'], bf.inputs['Fac'])
        nt.links.new(ms.outputs['Shader'], bf.inputs[1])
        nt.links.new(clear.outputs['BSDF'], bf.inputs[2])
        front = bf.outputs['Shader']
    if tex and alpha_from_tex:
        clear2 = N(nt, 'ShaderNodeBsdfTransparent')
        am = N(nt, 'ShaderNodeMixShader')
        nt.links.new(it.outputs['Alpha'], am.inputs['Fac'])
        nt.links.new(clear2.outputs['BSDF'], am.inputs[1])
        nt.links.new(front, am.inputs[2])
        front = am.outputs['Shader']
    nt.links.new(front, out.inputs['Surface'])
    return m


def mat_emit(name, color, strength, tex=None):
    m, nt, out = new_mat(name)
    e = N(nt, 'ShaderNodeEmission')
    e.inputs['Color'].default_value = (*color, 1.0)
    e.inputs['Strength'].default_value = strength
    if tex:
        tc = N(nt, 'ShaderNodeTexCoord')
        it = N(nt, 'ShaderNodeTexImage')
        it.image = image(tex, 'Non-Color')
        it.extension = 'EXTEND'
        nt.links.new(tc.outputs['UV'], it.inputs['Vector'])
        mul = N(nt, 'ShaderNodeMath', operation='MULTIPLY')
        mul.inputs[1].default_value = strength
        nt.links.new(it.outputs['Color'], mul.inputs[0])
        nt.links.new(mul.outputs[0], e.inputs['Strength'])
    nt.links.new(e.outputs['Emission'], out.inputs['Surface'])
    return m


def mat_simple(name, color, rough=0.5, metallic=0.0, spec=0.5, coat=0.0):
    m, nt, out = new_mat(name)
    pb = N(nt, 'ShaderNodeBsdfPrincipled')
    pb.inputs['Base Color'].default_value = lin(color) if max(color) > 1.0 else (*color[:3], 1.0)
    pb.inputs['Roughness'].default_value = rough
    pb.inputs['Metallic'].default_value = metallic
    pb.inputs['Specular IOR Level'].default_value = spec
    pb.inputs['Coat Weight'].default_value = coat
    nt.links.new(pb.outputs['BSDF'], out.inputs['Surface'])
    return m


# ---------------------------------------------------------------- meshes
def mesh_obj(name, verts, faces, uvs=None, mat=None, smooth=False):
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(v) for v in verts], [], faces)
    me.update()
    if uvs is not None:
        uv = me.uv_layers.new(name='UVMap')
        for poly in me.polygons:
            for li in poly.loop_indices:
                uv.data[li].uv = uvs[me.loops[li].vertex_index]
    if smooth:
        for p in me.polygons:
            p.use_smooth = True
    o = bpy.data.objects.new(name, me)
    if mat:
        me.materials.append(mat)
    return link(o)


def sheet(name, w, h, mat, nx=24, ny=24, zfn=None, thickness=0.0, loc=(0, 0, 0), rot=0.0, uv_rect=(0, 0, 1, 1)):
    """A rectangular sheet (w x h metres) centred on its own origin, lying in XY, with relief zfn(u, v) -> metres.
    u, v run 0..1 across the sheet. rot: degrees about Z."""
    verts, uvs, faces = [], [], []
    for j in range(ny + 1):
        for i in range(nx + 1):
            u, v = i / nx, j / ny
            z = zfn(u, v) if zfn else 0.0
            verts.append(((u - 0.5) * w, (v - 0.5) * h, z))
            uvs.append((uv_rect[0] + u * (uv_rect[2] - uv_rect[0]), uv_rect[1] + v * (uv_rect[3] - uv_rect[1])))
    for j in range(ny):
        for i in range(nx):
            a = j * (nx + 1) + i
            faces.append((a, a + 1, a + nx + 2, a + nx + 1))
    o = mesh_obj(name, verts, faces, uvs, mat, smooth=True)
    o.location = loc
    o.rotation_euler = (0, 0, math.radians(rot))
    if thickness > 0:
        md = o.modifiers.new('solid', 'SOLIDIFY')
        md.thickness = thickness
        md.offset = 1.0
    return o


def curl(seed, lift=0.0012, corner=0.0025, wave=0.0004):
    """A believable resting shape for a loose sheet: a slow wave plus corners that lift."""
    r = random.Random(seed)
    a, b, c, d = [r.uniform(-1, 1) for _ in range(4)]
    cs = [r.uniform(0.2, 1.0) for _ in range(4)]

    def f(u, v):
        z = wave * (math.sin((u * 1.3 + a) * math.pi) * math.cos((v * 1.1 + b) * math.pi) + 0.5 * math.sin((u + v + c) * 2.2))
        z += lift * (abs(u - 0.5) * 2) ** 3 * (0.5 + 0.5 * d)
        for k, (cu, cv) in enumerate(((0, 0), (1, 0), (0, 1), (1, 1))):
            dd = math.hypot(u - cu, v - cv)
            z += corner * cs[k] * max(0.0, 1 - dd / 0.33) ** 2.4
        return max(z, 0.0) + 0.00003
    return f


def look_at(o, loc, target, roll=0.0):
    o.location = loc
    d = Vector(target) - Vector(loc)
    q = d.to_track_quat('-Z', 'Y')
    o.rotation_euler = (q.to_matrix().to_4x4() @ Matrix.Rotation(math.radians(roll), 4, 'Z')).to_euler()


def orbit(target, dist, el, az):
    """A point at distance dist from target, elevation el and azimuth az in degrees (az 0 looks along +Y)."""
    e, a = math.radians(el), math.radians(az)
    return (target[0] - dist * math.cos(e) * math.sin(a), target[1] - dist * math.cos(e) * math.cos(a), target[2] + dist * math.sin(e))


def camera(loc, target, lens=50.0, fstop=5.6, focus=None, roll=0.0, sensor=36.0):
    cd = bpy.data.cameras.new('cam')
    cd.lens = lens
    cd.sensor_width = sensor
    cd.clip_start = 0.01
    cd.clip_end = 50.0
    o = link(bpy.data.objects.new('cam', cd))
    look_at(o, loc, target, roll)
    cd.dof.use_dof = True
    cd.dof.aperture_fstop = fstop
    cd.dof.focus_distance = (Vector(focus if focus is not None else target) - Vector(loc)).length
    cd.dof.aperture_blades = 7
    bpy.context.scene.camera = o
    return o


def area(name, loc, target, size, power, color=(1.0, 0.9, 0.8), size_y=None, spread=180.0):
    ld = bpy.data.lights.new(name, 'AREA')
    ld.shape = 'RECTANGLE' if size_y else 'SQUARE'
    ld.size = size
    if size_y:
        ld.size_y = size_y
    ld.energy = power
    ld.color = color
    ld.spread = math.radians(spread)
    o = link(bpy.data.objects.new(name, ld))
    look_at(o, loc, target)
    return o


def sun(name, el, az, strength, color=(1.0, 0.82, 0.62), angle=1.2):
    """A distant light. el: elevation above the table; az: the compass direction the light travels toward (0 = +Y)."""
    ld = bpy.data.lights.new(name, 'SUN')
    ld.energy = strength
    ld.color = color
    ld.angle = math.radians(angle)
    o = link(bpy.data.objects.new(name, ld))
    e, a = math.radians(el), math.radians(az)
    d = Vector((math.cos(e) * math.sin(a), math.cos(e) * math.cos(a), -math.sin(e)))
    o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    return o


def render(path):
    S = bpy.context.scene
    S.render.filepath = path
    bpy.ops.render.render(write_still=True)


def glare(threshold=1.0, size=8, mix=-0.6):
    """Bloom in scene-linear light, before the view transform: what a lens does with a light table."""
    S = bpy.context.scene
    S.use_nodes = True
    nt = S.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    rl = nt.nodes.new('CompositorNodeRLayers')
    gl = nt.nodes.new('CompositorNodeGlare')
    gl.glare_type = 'FOG_GLOW'
    gl.quality = 'HIGH'
    gl.threshold = threshold
    gl.size = size
    gl.mix = mix
    co = nt.nodes.new('CompositorNodeComposite')
    nt.links.new(rl.outputs['Image'], gl.inputs['Image'])
    nt.links.new(gl.outputs['Image'], co.inputs['Image'])


# ---------------------------------------------------------------- finishing (plain Python: numpy and Pillow)
def finish(src, dst, tags, note, grain=0.016, vignette=0.34, seed=5, warm=0.0):
    """Vignette, a little grain and the footer line, on the rendered frame."""
    import sys
    import numpy as np
    from PIL import Image
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
    import rd
    im = Image.open(src).convert('RGB')
    a = np.asarray(im).astype(np.float32) / 255.0
    h, w = a.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    r2 = ((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (w / 2)) ** 2
    a *= (1.0 / (1.0 + vignette * r2) ** 2)[..., None]
    if warm:
        a *= np.array([1.0 + warm, 1.0, 1.0 - warm], np.float32)
    g = np.random.default_rng(seed).standard_normal((h, w)).astype(np.float32)
    a += (g * grain * (0.4 + 0.6 * (1 - a.mean(axis=2))))[..., None]
    out = Image.fromarray((np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8))
    out = rd.footer(out, tags, note)
    out.save(dst)
    return out
