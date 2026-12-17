"""Shared helpers for the creative-challenge Blender scenes.

Experimental and separate from the production pipeline. Runs with the `bpy`
Python module (Blender 4.2 LTS, Cycles on CPU) from an isolated virtualenv:
    /home/user/el_lab/venv/bin/python <script>.py
"""
import bpy, bmesh, math, os, glob, random, json
import numpy as np
from mathutils import Vector, Matrix, Euler

ASSETS = os.environ.get('EL_ASSETS', '/home/user/el_lab/assets')


# ---------------------------------------------------------------- scene
def reset(spp=64, res=(1920, 1080)):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    S = bpy.context.scene
    S.render.engine = 'CYCLES'
    C = S.cycles
    C.device = 'CPU'
    C.samples = spp
    C.use_denoising = True
    C.denoiser = 'OPENIMAGEDENOISE'
    C.denoising_input_passes = 'RGB_ALBEDO_NORMAL'
    C.max_bounces = 6
    C.diffuse_bounces = 3
    C.glossy_bounces = 3
    C.transmission_bounces = 4
    C.transparent_max_bounces = 16
    C.use_adaptive_sampling = True
    C.adaptive_threshold = 0.02
    C.caustics_reflective = False
    C.caustics_refractive = False
    C.sample_clamp_indirect = 8.0
    S.render.resolution_x, S.render.resolution_y = res
    S.render.resolution_percentage = 100
    S.render.use_persistent_data = True
    S.view_settings.view_transform = 'AgX'
    S.render.image_settings.file_format = 'PNG'
    S.render.image_settings.color_depth = '8'
    return S


def link(o, col=None):
    (col or bpy.context.scene.collection).objects.link(o)
    return o


def collection(name, parent=None):
    c = bpy.data.collections.new(name)
    (parent or bpy.context.scene.collection).children.link(c)
    return c


# ---------------------------------------------------------------- nodes
def new_mat(name):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    return m, nt, nt.nodes['Principled BSDF']


def N(nt, typ, **kw):
    """Create a node; keyword names that match an input socket set its default,
    anything else is set as a node attribute."""
    n = nt.nodes.new(typ)
    for k, v in kw.items():
        if k in n.inputs:
            n.inputs[k].default_value = v
        else:
            setattr(n, k, v)
    return n


def L(nt, a, b):
    nt.links.new(a, b)


def rgb(h, a=1.0):
    """sRGB hex -> linear RGBA tuple."""
    h = h.lstrip('#')
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4) for x in c]
    return (*c, a)


def simple_mat(name, col, rough=0.6, metal=0.0, bump_scale=None, bump=0.2, spec=0.5, noise_col=0.0):
    m, nt, b = new_mat(name)
    b.inputs['Base Color'].default_value = col if len(col) == 4 else (*col, 1)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    b.inputs['Specular IOR Level'].default_value = spec
    if bump_scale:
        tc = N(nt, 'ShaderNodeTexCoord')
        n = N(nt, 'ShaderNodeTexNoise', Scale=bump_scale, Detail=6.0, Roughness=0.6)
        L(nt, tc.outputs['Object'], n.inputs['Vector'])
        bp = N(nt, 'ShaderNodeBump', Strength=bump, Distance=0.01)
        L(nt, n.outputs['Fac'], bp.inputs['Height'])
        L(nt, bp.outputs['Normal'], b.inputs['Normal'])
        if noise_col:
            mx = N(nt, 'ShaderNodeMix', data_type='RGBA', blend_type='MULTIPLY')
            mx.inputs['Factor'].default_value = noise_col
            mx.inputs['A'].default_value = b.inputs['Base Color'].default_value
            n2 = N(nt, 'ShaderNodeTexNoise', Scale=bump_scale * 0.07, Detail=4.0)
            L(nt, tc.outputs['Object'], n2.inputs['Vector'])
            cr = N(nt, 'ShaderNodeValToRGB')
            cr.color_ramp.elements[0].position = 0.3
            cr.color_ramp.elements[0].color = (0.45, 0.45, 0.45, 1)
            cr.color_ramp.elements[1].position = 0.7
            L(nt, n2.outputs['Fac'], cr.inputs['Fac'])
            L(nt, cr.outputs['Color'], mx.inputs['B'])
            L(nt, mx.outputs['Result'], b.inputs['Base Color'])
    return m


def tex_files(asset):
    d = f'{ASSETS}/textures/{asset}'
    out = {}
    for key in ('Diffuse', 'nor_gl', 'Rough', 'Displacement', 'AO', 'arm'):
        g = glob.glob(f'{d}/{asset}_{key}_*')
        if g:
            out[key] = g[0]
    return out


def img(path, non_color=False):
    im = bpy.data.images.load(path, check_existing=True)
    if non_color:
        im.colorspace_settings.name = 'Non-Color'
    return im


def tex_mat(name, asset, size=1.0, coords='Object', box=True, tint=None, tint_fac=0.0,
            rough_mul=1.0, bump=1.0, vary=0.0, rot=0.0, sat=1.0, val=1.0):
    """PBR material from a Poly Haven texture set. `size` is the real-world
    width in metres that one repeat of the texture covers."""
    f = tex_files(asset)
    m, nt, b = new_mat(name)
    tc = N(nt, 'ShaderNodeTexCoord')
    mp = N(nt, 'ShaderNodeMapping')
    mp.inputs['Scale'].default_value = (1 / size,) * 3
    mp.inputs['Rotation'].default_value = (0, 0, rot)
    L(nt, tc.outputs[coords], mp.inputs['Vector'])

    def tex(key, nc):
        t = N(nt, 'ShaderNodeTexImage')
        t.image = img(f[key], nc)
        if box:
            t.projection = 'BOX'
            t.projection_blend = 0.15
        L(nt, mp.outputs['Vector'], t.inputs['Vector'])
        return t
    d = tex('Diffuse', False)
    col = d.outputs['Color']
    hs = N(nt, 'ShaderNodeHueSaturation', Saturation=sat, Value=val)
    L(nt, col, hs.inputs['Color'])
    col = hs.outputs['Color']
    if vary:
        n = N(nt, 'ShaderNodeTexNoise', Scale=0.35 / size, Detail=3.0)
        L(nt, tc.outputs[coords], n.inputs['Vector'])
        cr = N(nt, 'ShaderNodeValToRGB')
        cr.color_ramp.elements[0].position = 0.3
        cr.color_ramp.elements[0].color = (1 - vary, 1 - vary, 1 - vary, 1)
        cr.color_ramp.elements[1].position = 0.7
        L(nt, n.outputs['Fac'], cr.inputs['Fac'])
        mx = N(nt, 'ShaderNodeMix', data_type='RGBA', blend_type='MULTIPLY')
        mx.inputs['Factor'].default_value = 1.0
        L(nt, col, mx.inputs['A'])
        L(nt, cr.outputs['Color'], mx.inputs['B'])
        col = mx.outputs['Result']
    if tint is not None and tint_fac:
        mx = N(nt, 'ShaderNodeMix', data_type='RGBA', blend_type='MIX')
        mx.inputs['Factor'].default_value = tint_fac
        mx.inputs['B'].default_value = tint
        L(nt, col, mx.inputs['A'])
        col = mx.outputs['Result']
    L(nt, col, b.inputs['Base Color'])
    if 'Rough' in f:
        r = tex('Rough', True)
        mm = N(nt, 'ShaderNodeMath', operation='MULTIPLY')
        mm.inputs[1].default_value = rough_mul
        mm.use_clamp = True
        L(nt, r.outputs['Color'], mm.inputs[0])
        L(nt, mm.outputs[0], b.inputs['Roughness'])
    if 'nor_gl' in f and bump:
        nr = tex('nor_gl', True)
        nm = N(nt, 'ShaderNodeNormalMap', Strength=bump)
        L(nt, nr.outputs['Color'], nm.inputs['Color'])
        L(nt, nm.outputs['Normal'], b.inputs['Normal'])
    return m


# ---------------------------------------------------------------- geometry
def box_mesh(name, sx, sy, sz, bevel=0.0, seg=2, origin='center'):
    """Box of the given size. origin: 'center' or 'base' (z=0 at the bottom)."""
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co.x *= sx
        v.co.y *= sy
        v.co.z *= sz
        if origin == 'base':
            v.co.z += sz / 2
    if bevel > 0:
        bmesh.ops.bevel(bm, geom=list(bm.edges), offset=bevel, segments=seg, profile=0.5, affect='EDGES')
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    return me


def box(name, size, loc, mat=None, bevel=0.0, rot=(0, 0, 0), origin='center', col=None, seg=2):
    me = box_mesh(name, *size, bevel=bevel, origin=origin, seg=seg)
    o = bpy.data.objects.new(name, me)
    o.location = loc
    o.rotation_euler = rot
    if mat:
        me.materials.append(mat)
    return link(o, col)


def boxes(name, items, mat=None, bevel=0.0, col=None, attr=None):
    """Many boxes merged into one mesh. items: iterable of
    (cx, cy, cz, sx, sy, sz[, rotz[, rotx]]). Optional per-box float attribute."""
    bm = bmesh.new()
    vals = []
    for k, it in enumerate(items):
        cx, cy, cz, sx, sy, sz = it[:6]
        rz = it[6] if len(it) > 6 else 0.0
        rx = it[7] if len(it) > 7 else 0.0
        r = bmesh.ops.create_cube(bm, size=1.0)
        vs = r['verts']
        M = Matrix.Translation((cx, cy, cz)) @ Euler((rx, 0, rz)).to_matrix().to_4x4() @ Matrix.Diagonal((sx, sy, sz, 1))
        bmesh.ops.transform(bm, matrix=M, verts=vs)
        if bevel > 0:
            es = list({e for v in vs for e in v.link_edges})
            bmesh.ops.bevel(bm, geom=es, offset=bevel, segments=1, profile=0.5, affect='EDGES')
        if attr is not None:
            vals.append(attr[k])
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new(name, me)
    if mat:
        me.materials.append(mat)
    return link(o, col)


def plane(name, x0, y0, x1, y1, z=0.0, mat=None, col=None, sub=0):
    bm = bmesh.new()
    vs = [bm.verts.new(p) for p in ((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z))]
    bm.faces.new(vs)
    if sub:
        bmesh.ops.subdivide_edges(bm, edges=list(bm.edges), cuts=sub, use_grid_fill=True)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new(name, me)
    if mat:
        me.materials.append(mat)
    return link(o, col)


def quad(name, pts, mat=None, uv=True, col=None):
    """Single quad from four points (counter-clockwise), UV 0..1."""
    bm = bmesh.new()
    vs = [bm.verts.new(p) for p in pts]
    f = bm.faces.new(vs)
    if uv:
        lay = bm.loops.layers.uv.new('UVMap')
        for lp, c in zip(f.loops, ((0, 0), (1, 0), (1, 1), (0, 1))):
            lp[lay].uv = c
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new(name, me)
    if mat:
        me.materials.append(mat)
    return link(o, col)


def tube(name, pts, radius, mat=None, col=None, res=6):
    cu = bpy.data.curves.new(name, 'CURVE')
    cu.dimensions = '3D'
    sp = cu.splines.new('POLY')
    sp.points.add(len(pts) - 1)
    for p, c in zip(sp.points, pts):
        p.co = (*c, 1)
    cu.bevel_depth = radius
    cu.bevel_resolution = res
    cu.use_fill_caps = True
    o = bpy.data.objects.new(name, cu)
    if mat:
        cu.materials.append(mat)
    return link(o, col)


def cyl(name, r, h, loc, mat=None, verts=24, rot=(0, 0, 0), col=None, r2=None):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=verts, radius1=r, radius2=r if r2 is None else r2, depth=h)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    for p in me.polygons:
        p.use_smooth = len(p.vertices) == 4
    o = bpy.data.objects.new(name, me)
    o.location = loc
    o.rotation_euler = rot
    if mat:
        me.materials.append(mat)
    return link(o, col)


def boxes_m(name, items, mat=None, col=None, bevel=0.0):
    """Many boxes merged into one mesh. items: iterable of (Matrix4x4, (sx, sy, sz))."""
    bm = bmesh.new()
    for M, sz in items:
        r = bmesh.ops.create_cube(bm, size=1.0)
        vs = r['verts']
        bmesh.ops.transform(bm, matrix=M @ Matrix.Diagonal((sz[0], sz[1], sz[2], 1)), verts=vs)
        if bevel > 0:
            es = list({e for v in vs for e in v.link_edges})
            bmesh.ops.bevel(bm, geom=es, offset=bevel, segments=1, profile=0.5, affect='EDGES')
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new(name, me)
    if mat:
        me.materials.append(mat)
    return link(o, col)


def frame(origin, ax, ay, az=None):
    """4x4 matrix whose local x, y (and z) axes are the given unit vectors."""
    ax = Vector(ax).normalized()
    ay = Vector(ay).normalized()
    az = Vector(az).normalized() if az is not None else ax.cross(ay).normalized()
    M = Matrix.Identity(4)
    for i in range(3):
        M[i][0], M[i][1], M[i][2], M[i][3] = ax[i], ay[i], az[i], origin[i]
    return M


def glass_mat(name, tint=(0.82, 0.88, 0.9), rough=0.02):
    """Cheap architectural glass: fresnel-weighted mirror over a clear pass-through."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    out = N(nt, 'ShaderNodeOutputMaterial')
    fr = N(nt, 'ShaderNodeFresnel', IOR=1.5)
    mr = N(nt, 'ShaderNodeMapRange')
    mr.inputs['From Min'].default_value = 0.0
    mr.inputs['From Max'].default_value = 1.0
    mr.inputs['To Min'].default_value = 0.10
    mr.inputs['To Max'].default_value = 1.0
    L(nt, fr.outputs[0], mr.inputs['Value'])
    tp = N(nt, 'ShaderNodeBsdfTransparent')
    tp.inputs['Color'].default_value = (*tint, 1)
    gl = N(nt, 'ShaderNodeBsdfGlossy', Roughness=rough)
    mix = N(nt, 'ShaderNodeMixShader')
    L(nt, mr.outputs[0], mix.inputs[0])
    L(nt, tp.outputs[0], mix.inputs[1])
    L(nt, gl.outputs[0], mix.inputs[2])
    L(nt, mix.outputs[0], out.inputs['Surface'])
    return m


def emit_mat(name, col, strength):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col[:3], 1)
    b.inputs['Emission Color'].default_value = (*col[:3], 1)
    b.inputs['Emission Strength'].default_value = strength
    return m


# ---------------------------------------------------------------- assets
_asset_cache = {}


def load_asset(name):
    """Import a Poly Haven glTF once; objects are kept out of the scene and
    used as sources for linked copies. Returns {object name: object}."""
    if name in _asset_cache:
        return _asset_cache[name]
    before = set(bpy.data.objects)
    g = glob.glob(f'{ASSETS}/models/{name}/*.gltf')[0]
    bpy.ops.import_scene.gltf(filepath=g)
    objs = [o for o in bpy.data.objects if o not in before]
    lib = bpy.data.collections.get('LIB') or bpy.data.collections.new('LIB')
    out = {}
    for o in objs:
        for c in list(o.users_collection):
            c.objects.unlink(o)
        lib.objects.link(o)
        out[o.name] = o
    _apply_alpha(name, objs)
    _asset_cache[name] = out
    return out


def _apply_alpha(asset, objs, translucency=0.3):
    """Poly Haven ships opacity as a separate map that the glTF does not
    reference. Wire it into foliage materials and add back-lit translucency."""
    d = f'{ASSETS}/models/{asset}/textures'
    mats = {m for o in objs if o.type == 'MESH' for m in o.data.materials if m}
    for m in mats:
        base = m.name.split('.')[0]
        g = glob.glob(f'{d}/{base}_alpha_*.png')
        if not g and (m.blend_method == 'BLEND' or base == asset):
            g = glob.glob(f'{d}/{asset}_alpha_*.png')
        if not g:
            continue
        nt = m.node_tree
        b = nt.nodes.get('Principled BSDF')
        t = N(nt, 'ShaderNodeTexImage')
        t.image = img(g[0], True)
        ref = next((n for n in nt.nodes if n.type == 'TEX_IMAGE' and n.image and 'diff' in n.image.name.lower()), None)
        if ref and ref.inputs['Vector'].links:
            L(nt, ref.inputs['Vector'].links[0].from_socket, t.inputs['Vector'])
        for l in list(b.inputs['Alpha'].links):
            nt.links.remove(l)
        L(nt, t.outputs['Color'], b.inputs['Alpha'])
        leafify(m, translucency)


def place(src, loc=(0, 0, 0), rotz=0.0, scale=1.0, col=None, name=None, rot=None):
    o = src.copy()
    o.name = name or (src.name + '_i')
    o.parent = None
    o.location = loc
    o.rotation_mode = 'XYZ'
    o.rotation_euler = rot if rot is not None else (0, 0, rotz)
    o.scale = (scale,) * 3 if not hasattr(scale, '__len__') else scale
    return link(o, col)


def leafify(mat, amount=0.35):
    """Give an imported foliage material some back-lit translucency while
    keeping its alpha cut-out."""
    nt = mat.node_tree
    b = nt.nodes.get('Principled BSDF')
    out = next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL')
    if b is None:
        return
    col_in = b.inputs['Base Color']
    alpha_in = b.inputs['Alpha']
    tr = N(nt, 'ShaderNodeBsdfTranslucent')
    if col_in.links:
        L(nt, col_in.links[0].from_socket, tr.inputs['Color'])
    else:
        tr.inputs['Color'].default_value = col_in.default_value
    mix = N(nt, 'ShaderNodeMixShader')
    mix.inputs[0].default_value = amount
    tp = N(nt, 'ShaderNodeBsdfTransparent')
    mix2 = N(nt, 'ShaderNodeMixShader')
    if alpha_in.links:
        src = alpha_in.links[0].from_socket
        nt.links.remove(alpha_in.links[0])
        L(nt, src, mix2.inputs[0])
    else:
        mix2.inputs[0].default_value = 1.0
    alpha_in.default_value = 1.0
    L(nt, b.outputs[0], mix.inputs[1])
    L(nt, tr.outputs[0], mix.inputs[2])
    L(nt, tp.outputs[0], mix2.inputs[1])
    L(nt, mix.outputs[0], mix2.inputs[2])
    L(nt, mix2.outputs[0], out.inputs['Surface'])


# ---------------------------------------------------------------- light and camera
def sky(elev_deg, rot_deg, strength=1.0, sun_size_deg=0.545, sun_intensity=1.0, air=1.0, dust=1.0, ozone=1.0):
    S = bpy.context.scene
    W = bpy.data.worlds.new('sky')
    S.world = W
    W.use_nodes = True
    nt = W.node_tree
    bg = nt.nodes['Background']
    s = nt.nodes.new('ShaderNodeTexSky')
    s.sky_type = 'NISHITA'
    s.sun_elevation = math.radians(elev_deg)
    s.sun_rotation = math.radians(rot_deg)
    s.sun_size = math.radians(sun_size_deg)
    s.sun_intensity = sun_intensity
    s.air_density = air
    s.dust_density = dust
    s.ozone_density = ozone
    nt.links.new(s.outputs[0], bg.inputs[0])
    bg.inputs[1].default_value = strength
    return s, bg


def camera(name, loc, target, lens=50, fstop=None, focus=None, sensor=36.0):
    cd = bpy.data.cameras.new(name)
    cd.lens = lens
    cd.sensor_width = sensor
    cd.clip_start = 0.05
    cd.clip_end = 2000
    o = bpy.data.objects.new(name, cd)
    link(o)
    look(o, loc, target)
    if fstop:
        cd.dof.use_dof = True
        cd.dof.aperture_fstop = fstop
        cd.dof.focus_distance = focus if focus else (Vector(target) - Vector(loc)).length
    return o


def look(o, loc, target, roll=0.0):
    loc = Vector(loc)
    d = Vector(target) - loc
    q = d.to_track_quat('-Z', 'Y')
    o.rotation_mode = 'QUATERNION'
    o.rotation_quaternion = q @ Euler((0, 0, roll)).to_quaternion()
    o.location = loc


def render(path, cam=None, spp=None, res=None, pct=100):
    S = bpy.context.scene
    if cam:
        S.camera = cam
    if spp:
        S.cycles.samples = spp
    if res:
        S.render.resolution_x, S.render.resolution_y = res
    S.render.resolution_percentage = pct
    S.render.filepath = path
    bpy.ops.render.render(write_still=True)


# ---------------------------------------------------------------- scattering
def scatter(name, surface, sources, density, seed=0, scale=(0.8, 1.25), tilt=0.12, col=None):
    """Instance the `sources` objects over `surface` with a Geometry Nodes
    modifier (instances, so memory stays small). Density is per square metre."""
    src = bpy.data.collections.new(name + '_src')
    for o in sources:
        src.objects.link(o)
    ng = bpy.data.node_groups.new(name, 'GeometryNodeTree')
    ng.interface.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry')
    ng.interface.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry')
    n = ng.nodes
    nin = n.new('NodeGroupInput')
    nout = n.new('NodeGroupOutput')
    dp = n.new('GeometryNodeDistributePointsOnFaces')
    dp.distribute_method = 'RANDOM'
    dp.inputs['Density'].default_value = density
    dp.inputs['Seed'].default_value = seed
    ci = n.new('GeometryNodeCollectionInfo')
    ci.inputs['Collection'].default_value = src
    ci.inputs['Separate Children'].default_value = True
    ci.inputs['Reset Children'].default_value = True
    ip = n.new('GeometryNodeInstanceOnPoints')
    ip.inputs['Pick Instance'].default_value = True
    rv = n.new('FunctionNodeRandomValue')
    rv.data_type = 'FLOAT_VECTOR'
    rv.inputs[0].default_value = (-tilt, -tilt, 0.0)
    rv.inputs[1].default_value = (tilt, tilt, 6.2832)
    rv.inputs['Seed'].default_value = seed + 11
    rs = n.new('FunctionNodeRandomValue')
    rs.data_type = 'FLOAT'
    rs.inputs[2].default_value = scale[0]
    rs.inputs[3].default_value = scale[1]
    rs.inputs['Seed'].default_value = seed + 23
    jn = n.new('GeometryNodeJoinGeometry')
    lk = ng.links.new
    lk(nin.outputs[0], dp.inputs['Mesh'])
    lk(dp.outputs['Points'], ip.inputs['Points'])
    lk(ci.outputs[0], ip.inputs['Instance'])
    lk(rv.outputs[0], ip.inputs['Rotation'])
    lk(rs.outputs[1], ip.inputs['Scale'])
    lk(nin.outputs[0], jn.inputs[0])
    lk(ip.outputs[0], jn.inputs[0])
    lk(jn.outputs[0], nout.inputs[0])
    md = surface.modifiers.new(name, 'NODES')
    md.node_group = ng
    return md


def concrete_mat(name, base='#b4aea2', size=1.0, rough=0.9, stain=0.35, bump=0.5):
    """Broom-finished site concrete: mottled, lightly stained, fine relief.
    Shaded from the tileable noise pack (cheap on CPU)."""
    NOISE = os.environ.get('EL_TEX', '/home/user/OpenMontage/projects/american-housing-affordability/creative_challenge/work/tex') + '/noise_pack.png'
    m, nt, b = new_mat(name)
    tc = N(nt, 'ShaderNodeTexCoord')

    def look(scale):
        mp = N(nt, 'ShaderNodeMapping')
        mp.inputs['Scale'].default_value = (scale, scale, scale)
        L(nt, tc.outputs['Object'], mp.inputs['Vector'])
        t = N(nt, 'ShaderNodeTexImage')
        t.image = img(NOISE, True)
        t.projection = 'BOX'
        t.projection_blend = 0.2
        L(nt, mp.outputs['Vector'], t.inputs['Vector'])
        sp = N(nt, 'ShaderNodeSeparateColor')
        L(nt, t.outputs['Color'], sp.inputs[0])
        return sp
    a = look(0.23 / size)
    f = look(5.0 / size)
    cr = N(nt, 'ShaderNodeValToRGB')
    cr.color_ramp.elements[0].position = 0.2
    cr.color_ramp.elements[0].color = (1 - stain, 1 - stain, 1 - stain * 1.05, 1)
    cr.color_ramp.elements[1].position = 0.8
    cr.color_ramp.elements[1].color = (1.06, 1.05, 1.03, 1)
    L(nt, a.outputs[0], cr.inputs['Fac'])
    mx = N(nt, 'ShaderNodeMix', data_type='RGBA', blend_type='MULTIPLY')
    mx.inputs['Factor'].default_value = 1.0
    mx.inputs['A'].default_value = rgb(base)
    L(nt, cr.outputs['Color'], mx.inputs['B'])
    cr2 = N(nt, 'ShaderNodeValToRGB')
    cr2.color_ramp.elements[0].position = 0.2
    cr2.color_ramp.elements[0].color = (0.86, 0.86, 0.86, 1)
    cr2.color_ramp.elements[1].position = 0.8
    cr2.color_ramp.elements[1].color = (1.08, 1.08, 1.08, 1)
    L(nt, f.outputs[1], cr2.inputs['Fac'])
    mx2 = N(nt, 'ShaderNodeMix', data_type='RGBA', blend_type='MULTIPLY')
    mx2.inputs['Factor'].default_value = 1.0
    L(nt, mx.outputs['Result'], mx2.inputs['A'])
    L(nt, cr2.outputs['Color'], mx2.inputs['B'])
    L(nt, mx2.outputs['Result'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = rough
    b.inputs['Specular IOR Level'].default_value = 0.3
    bp = N(nt, 'ShaderNodeBump', Strength=bump, Distance=0.003)
    L(nt, f.outputs[1], bp.inputs['Height'])
    L(nt, bp.outputs['Normal'], b.inputs['Normal'])
    return m


def sheer_mat(name, col=(0.9, 0.87, 0.8), density=0.72):
    """Net curtain: mostly diffuse/translucent cloth with some see-through."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    out = N(nt, 'ShaderNodeOutputMaterial')
    df = N(nt, 'ShaderNodeBsdfDiffuse')
    df.inputs['Color'].default_value = (*col, 1)
    tl = N(nt, 'ShaderNodeBsdfTranslucent')
    tl.inputs['Color'].default_value = (*col, 1)
    tp = N(nt, 'ShaderNodeBsdfTransparent')
    m1 = N(nt, 'ShaderNodeMixShader')
    m1.inputs[0].default_value = 0.5
    L(nt, df.outputs[0], m1.inputs[1])
    L(nt, tl.outputs[0], m1.inputs[2])
    m2 = N(nt, 'ShaderNodeMixShader')
    m2.inputs[0].default_value = density
    L(nt, tp.outputs[0], m2.inputs[1])
    L(nt, m1.outputs[0], m2.inputs[2])
    L(nt, m2.outputs[0], out.inputs['Surface'])
    return m
