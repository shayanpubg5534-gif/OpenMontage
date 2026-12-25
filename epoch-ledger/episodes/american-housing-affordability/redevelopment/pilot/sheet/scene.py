"""Pilot B, "The sheet of one hundred" (film 274.30 to 294.30 s): the scene, the render loop, the film.

    taskset -c 2,3 /home/user/el_lab/venv/bin/python scene.py still --pic 190 --out /path/still.jpg [--res 960 540] [--spp 12]
    taskset -c 2,3 /home/user/el_lab/venv/bin/python scene.py run --a 0 --b 300 --res 480 270 --spp 4 --out /path/test.mp4
    taskset -c 2,3 /home/user/el_lab/venv/bin/python scene.py final            # resumable: finished chunks are skipped; writes /dev/shm/pl_sheet/sheet_video.mp4

A light table in a dark room, at real size in metres, path traced (Blender 4.2, Cycles on CPU, 2 threads). Two
windows in the dark glass are lit from below: amber for 1981, teal for 2025. Paper passes the lamp's light and
reflects the room's; what is printed comes from tex.py (ink in colour, perforation holes in alpha). Each sheet is one
lattice of vertices cut into pieces along its perforations; anim.py says where every vertex is in every picture.

Each picture is rendered once into three light groups (amber lamp, teal lamp, room), each denoised on its own. Lamp
flicker, the teal lamp starting and the footer are mixed afterwards, per frame, then the lens and film are applied
(bloom, vignette, film curve, grain: the curve of table/tfin_a.py) and the frame goes straight into the encoder.
Pictures that do not differ from the one before are not rendered again.
"""
import argparse
import hashlib
import math
import os
import subprocess
import sys
import time

import bpy
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import anim as A
import layout as Y

SCRATCH = '/tmp/claude-0/-home-user-OpenMontage/92250858-2334-5f2c-a5f5-e0f89b5b6510/scratchpad/pl/sheet'
RAM = '/dev/shm/pl_sheet'                        # the disk is nearly full: every render intermediate and chunk lives in memory
VIDEO = os.path.join(RAM, 'sheet_video.mp4')     # the one finished file: 1920x1080, 30 fps, 600 frames, video only
# Memory is lost when the machine restarts (it happened once, with every chunk in it). Finished chunks are therefore
# written to disk, already at the viewing copy's bit rate, and the viewing copy is made by joining them without
# encoding again (pilot/assemble.py).
KEEP = '/home/user/OpenMontage/projects/american-housing-affordability/redevelopment/pilot/work/sheet_chunks'
MBIT = 13.5
GROUPS = ('amber', 'teal', 'key')
CHUNK = 30

# camera: position, target, lens (mm), f-stop, focus point
CAMS = {
    'B1': ((-0.560, -0.330, 0.400), (-0.300, 0.045, 0.0), 50.0, 9.0, (-0.310, 0.03, 0.0)),
    'B2': ((-0.130, -0.004, 0.040), (-0.229, -0.0210, 0.0), 40.0, 8.0, (-0.212, -0.0215, 0.0)),
    'B3': ((-0.221, -0.335, 0.600), (-0.221, -0.062, 0.0), 45.5, 9.0, (-0.221, -0.06, 0.0)),
    'B4': ((0.010, -0.291, 1.238), (0.010, -0.028, 0.0), 45.0, 11.0, (0.010, -0.03, 0.0)),
}
# samples per pixel at full size, per shot (the macro has depth of field to resolve)
SPP = {'B1': 20, 'B2': 40, 'B3': 20, 'B4': 20}
EXPOSURE = {'B1': 1.0, 'B2': 1.0, 'B3': 1.0, 'B4': 1.0}
LOOK = dict(lamp=0.74, key=1.0, desk=6.5)


def srgb(c):
    def f(v):
        v /= 255.0
        return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    return (f(c[0]), f(c[1]), f(c[2]), 1.0)


def tex(name):
    return os.path.join(SCRATCH, name + '.png')


# ---- Blender helpers ---------------------------------------------------------------------------------------------------------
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
    return m, nt, nt.nodes.new('ShaderNodeOutputMaterial')


def N(nt, kind, **kw):
    n = nt.nodes.new(kind)
    for k, v in kw.items():
        setattr(n, k, v)
    return n


def mul(nt, a, b, fac=1.0):
    n = N(nt, 'ShaderNodeMixRGB', blend_type='MULTIPLY')
    n.inputs['Fac'].default_value = fac
    for sock, v in ((n.inputs['Color1'], a), (n.inputs['Color2'], b)):
        if isinstance(v, tuple):
            sock.default_value = v
        else:
            nt.links.new(v, sock)
    return n.outputs[0]


def paper_mat(year, through=0.72, density=1.45, deepen=0.85):
    """Coupon paper. Reflected: the print. Passed from below: the print deepened (ink absorbs on the way through)
    times the sheet's own cloudy density. Fibres ride on the sheet's own coordinates, so they move with the paper."""
    m, nt, out = mat('paper' + year)
    uv = N(nt, 'ShaderNodeUVMap')
    art = N(nt, 'ShaderNodeTexImage', image=image(tex('sheet_' + year)), interpolation='Cubic', extension='EXTEND')
    nt.links.new(uv.outputs[0], art.inputs['Vector'])
    fim = image(tex('fibre'), data=True)
    f = []
    for mm, rot, off in ((46.0, 0.31, 0.13), (170.0, 1.9, 0.57)):
        mp = N(nt, 'ShaderNodeMapping')
        mp.inputs['Scale'].default_value = (Y.WM / mm, Y.HMM / mm, 1.0)
        mp.inputs['Rotation'].default_value = (0, 0, rot)
        mp.inputs['Location'].default_value = (off + (0.31 if year == '2025' else 0.0), off * 0.7, 0)
        nt.links.new(uv.outputs[0], mp.inputs['Vector'])
        t = N(nt, 'ShaderNodeTexImage', image=fim, interpolation='Linear')
        nt.links.new(mp.outputs[0], t.inputs['Vector'])
        f.append(t.outputs['Color'])
    refl = mul(nt, art.outputs['Color'], f[0], 0.25)
    deep = mul(nt, art.outputs['Color'], art.outputs['Color'], deepen)
    form = N(nt, 'ShaderNodeMath', operation='POWER')
    nt.links.new(f[1], form.inputs[0])
    form.inputs[1].default_value = 1.3
    dens = N(nt, 'ShaderNodeMath', operation='MULTIPLY')
    nt.links.new(f[0], dens.inputs[0])
    nt.links.new(form.outputs[0], dens.inputs[1])
    thru = mul(nt, mul(nt, deep, dens.outputs[0]), (1.0 * density, 0.98 * density, 0.93 * density, 1))
    bump = N(nt, 'ShaderNodeBump')
    bump.inputs['Strength'].default_value = 0.30
    bump.inputs['Distance'].default_value = 0.00004
    nt.links.new(f[0], bump.inputs['Height'])
    top = N(nt, 'ShaderNodeBsdfPrincipled')
    top.inputs['Roughness'].default_value = 0.78
    top.inputs['Specular IOR Level'].default_value = 0.30
    nt.links.new(refl, top.inputs['Base Color'])
    nt.links.new(bump.outputs[0], top.inputs['Normal'])
    tr = N(nt, 'ShaderNodeBsdfTranslucent')
    nt.links.new(thru, tr.inputs['Color'])
    mix = N(nt, 'ShaderNodeMixShader')
    mix.inputs[0].default_value = through
    nt.links.new(top.outputs[0], mix.inputs[1])
    nt.links.new(tr.outputs[0], mix.inputs[2])
    clear = N(nt, 'ShaderNodeBsdfTransparent')
    am = N(nt, 'ShaderNodeMixShader')
    nt.links.new(art.outputs['Alpha'], am.inputs[0])
    nt.links.new(clear.outputs[0], am.inputs[1])
    nt.links.new(mix.outputs[0], am.inputs[2])
    nt.links.new(am.outputs[0], out.inputs['Surface'])
    return m


def card_mat(year):
    """White card, printed on the face, ruled on the back. Opaque."""
    m, nt, out = mat('card' + year)
    uv = N(nt, 'ShaderNodeUVMap')
    face = N(nt, 'ShaderNodeTexImage', image=image(tex('card_face_' + year)), interpolation='Cubic', extension='EXTEND')
    nt.links.new(uv.outputs[0], face.inputs['Vector'])
    flip = N(nt, 'ShaderNodeMapping')
    flip.inputs['Scale'].default_value = (1, -1, 1)
    flip.inputs['Location'].default_value = (0, 1, 0)
    nt.links.new(uv.outputs[0], flip.inputs['Vector'])
    back = N(nt, 'ShaderNodeTexImage', image=image(tex('card_back_' + year)), interpolation='Cubic', extension='EXTEND')
    nt.links.new(flip.outputs[0], back.inputs['Vector'])
    geo = N(nt, 'ShaderNodeNewGeometry')
    pick = N(nt, 'ShaderNodeMixRGB', blend_type='MIX')
    nt.links.new(geo.outputs['Backfacing'], pick.inputs['Fac'])
    nt.links.new(face.outputs['Color'], pick.inputs['Color1'])
    nt.links.new(back.outputs['Color'], pick.inputs['Color2'])
    b = N(nt, 'ShaderNodeBsdfPrincipled')
    b.inputs['Roughness'].default_value = 0.62
    b.inputs['Specular IOR Level'].default_value = 0.35
    nt.links.new(pick.outputs[0], b.inputs['Base Color'])
    nt.links.new(b.outputs[0], out.inputs['Surface'])
    return m


def lamp_mat(year):
    """A window in the table: light of the year's colour, uneven the way a lightbox is."""
    m, nt, out = mat('lamp' + year)
    uv = N(nt, 'ShaderNodeUVMap')
    t = N(nt, 'ShaderNodeTexImage', image=image(tex('lamp'), data=True), interpolation='Cubic', extension='EXTEND')
    nt.links.new(uv.outputs[0], t.inputs['Vector'])
    em = N(nt, 'ShaderNodeEmission')
    em.inputs['Strength'].default_value = LOOK['lamp']
    nt.links.new(mul(nt, t.outputs['Color'], (*Y.LAMP[year], 1)), em.inputs['Color'])
    nt.links.new(em.outputs[0], out.inputs['Surface'])
    return m


def glass_mat():
    m, nt, out = mat('glass')
    b = N(nt, 'ShaderNodeBsdfPrincipled')
    b.inputs['Base Color'].default_value = (0.012, 0.012, 0.014, 1)
    b.inputs['Roughness'].default_value = 0.20
    b.inputs['Coat Weight'].default_value = 0.4
    b.inputs['Coat Roughness'].default_value = 0.06
    nt.links.new(b.outputs[0], out.inputs['Surface'])
    return m


def mesh(name, verts, faces, uvs, material):
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    if uvs is not None:
        layer = me.uv_layers.new(name='uv')
        flat = np.empty(len(me.loops) * 2, np.float32)
        li = np.empty(len(me.loops), np.int32)
        me.loops.foreach_get('vertex_index', li)
        flat[:] = np.asarray(uvs, np.float32)[li].ravel()
        layer.data.foreach_set('uv', flat)
    me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    me.update()
    o = bpy.data.objects.new(name, me)
    o.data.materials.append(material)
    return link(o)


def plane(name, w, h, material, loc):
    x, y = w / 2, h / 2
    o = mesh(name, [(-x, -y, 0), (x, -y, 0), (x, y, 0), (-x, y, 0)], [(0, 1, 2, 3)], [(0, 0), (1, 0), (1, 1), (0, 1)], material)
    o.location = loc
    return o


def aim(o, target):
    from mathutils import Vector
    o.rotation_euler = (Vector(target) - Vector(o.location)).to_track_quat('-Z', 'Y').to_euler()


# ---- the scene ---------------------------------------------------------------------------------------------------------------
class Scene:
    def __init__(self, res, threads=2, tag='still'):
        os.makedirs(RAM, exist_ok=True)
        self.tag = tag
        bpy.ops.wm.read_factory_settings(use_empty=True)
        S = self.S = bpy.context.scene
        S.render.engine = 'CYCLES'
        C = S.cycles
        C.device = 'CPU'
        C.seed = 11
        C.use_animated_seed = False
        C.use_adaptive_sampling = True
        C.adaptive_threshold = 0.02
        C.use_denoising = False                      # each light group is denoised on its own, in the compositor
        C.max_bounces = 5
        C.diffuse_bounces = 2
        C.glossy_bounces = 2
        C.transmission_bounces = 3
        C.transparent_max_bounces = 12
        C.caustics_reflective = False
        C.caustics_refractive = False
        C.sample_clamp_indirect = 8.0
        C.sample_clamp_direct = 0.0
        S.render.threads_mode = 'FIXED'
        S.render.threads = threads
        S.render.resolution_x, S.render.resolution_y = res
        S.render.resolution_percentage = 100
        S.render.use_persistent_data = True
        S.render.film_transparent = False
        S.frame_set(1)
        w = bpy.data.worlds.new('room')
        w.use_nodes = True
        w.node_tree.nodes['Background'].inputs[0].default_value = (0.010, 0.009, 0.012, 1)
        w.node_tree.nodes['Background'].inputs[1].default_value = 0.6
        S.world = w
        vl = S.view_layers[0]
        for g in GROUPS:
            vl.lightgroups.add(name=g)
        w.lightgroup = 'key'
        vl.cycles.denoising_store_passes = True

        plane('glass', 3.2, 3.2, glass_mat(), (0, 0.3, 0.0))
        self.lamp = {}
        for year, g in (('1981', 'amber'), ('2025', 'teal')):
            zx, zy = Y.ZONE[year]
            o = plane('lamp' + year, Y.WIN_W[year], Y.WIN_H, lamp_mat(year), (zx, zy, 0.00006))
            o.lightgroup = g
            self.lamp[year] = o

        # paper: one lattice a sheet, cut into pieces along the perforations
        us, vs = Y.lattice()
        nu, nv = len(us), len(vs)
        self.parts = []                              # (year, name, rect, object, x mm, y mm, order)
        for year in ('1981', '2025'):
            pm = paper_mat(year)
            torn = Y.pieces(year)
            owner = np.full((nv - 1, nu - 1), -1, np.int32)
            uc = (np.asarray(us[:-1]) + np.asarray(us[1:])) / 2
            vc = (np.asarray(vs[:-1]) + np.asarray(vs[1:])) / 2
            for k, (name, xa, ya, xb, yb) in enumerate(torn):
                owner[np.ix_((vc > ya) & (vc < yb), (uc > xa) & (uc < xb))] = k
            for k, (name, rect) in enumerate([('main', (0.0, 0.0, Y.WM, Y.HMM))] + [(p[0], p[1:]) for p in torn]):
                cells = np.argwhere(owner == k - 1)
                ids = {}
                verts, faces = [], []
                for j, i in cells:
                    quad = []
                    for (jj, ii) in ((j + 1, i), (j + 1, i + 1), (j, i + 1), (j, i)):
                        key = jj * nu + ii
                        if key not in ids:
                            ids[key] = len(verts)
                            verts.append((us[ii], vs[jj]))
                        quad.append(ids[key])
                    faces.append(quad)
                xy = np.asarray(verts, np.float64)
                o = mesh('%s_%s' % (name, year), [(x / 1000.0, -y / 1000.0, 0.0) for x, y in verts], faces,
                         [(x / Y.WM, 1.0 - y / Y.HMM) for x, y in verts], pm)
                self.parts.append((year, name, rect, o, xy[:, 0].copy(), xy[:, 1].copy(), max(k - 1, 0)))
        self.cards = {}
        for year in ('1981', '2025'):
            o = plane('card' + year, Y.CARD_W / 1000.0, Y.CARD_H / 1000.0, card_mat(year), (0, 0, 0))
            self.cards[year] = o

        # the room: one soft lamp above and behind the camera, kept low so the paper glows from below, and a small
        # desk lamp on each figure card (the cards lie on dark glass and have no light of their own)
        L = bpy.data.lights.new('key', 'AREA')
        L.shape = 'DISK'
        L.size = 1.1
        L.energy = 8.0 * LOOK['key']
        L.color = (1.0, 0.90, 0.78)
        o = link(bpy.data.objects.new('key', L))
        o.location = (-0.35, -1.25, 1.35)
        aim(o, (0.0, -0.02, 0.0))
        o.lightgroup = 'key'
        for year in ('1981', '2025'):
            cx, cy = Y.ZONE[year][0] + Y.CARD_C[year][0], Y.ZONE[year][1] + Y.CARD_C[year][1]
            L = bpy.data.lights.new('desk' + year, 'SPOT')
            L.energy = LOOK['desk']
            L.color = (1.0, 0.93, 0.82)
            L.spot_size = math.radians(21.0)
            L.spot_blend = 0.75
            L.shadow_soft_size = 0.02
            o = link(bpy.data.objects.new('desk' + year, L))
            o.location = (cx + 0.01, -0.52, 0.76)
            aim(o, (cx + 0.004, cy, 0.0))
            o.lightgroup = 'key'

        self.cams = {}
        from mathutils import Vector
        for name, (loc, target, lens, fstop, focus) in CAMS.items():
            cd = bpy.data.cameras.new(name)
            cd.lens = lens
            cd.sensor_width = 36.0
            cd.clip_start, cd.clip_end = 0.01, 30.0
            cd.dof.use_dof = True
            cd.dof.aperture_fstop = fstop
            cd.dof.aperture_blades = 7
            cd.dof.focus_distance = (Vector(focus) - Vector(loc)).length
            o = link(bpy.data.objects.new(name, cd))
            o.location = loc
            aim(o, target)
            self.cams[name] = o

        # compositor: denoise each light group with the scene's albedo and normal, write three half-float EXRs
        S.use_nodes = True
        S.render.use_compositing = True
        nt = S.node_tree
        for n in list(nt.nodes):
            nt.nodes.remove(n)
        rl = nt.nodes.new('CompositorNodeRLayers')
        fo = nt.nodes.new('CompositorNodeOutputFile')
        fo.base_path = RAM
        fo.format.file_format = 'OPEN_EXR'
        fo.format.color_depth = '16'
        fo.format.exr_codec = 'ZIP'
        fo.file_slots.clear()
        self.dn = {}
        for g in GROUPS:
            dn = nt.nodes.new('CompositorNodeDenoise')
            dn.use_hdr = True
            dn.prefilter = 'FAST'
            nt.links.new(rl.outputs['Combined_' + g], dn.inputs['Image'])
            nt.links.new(rl.outputs['Denoising Normal'], dn.inputs['Normal'])
            nt.links.new(rl.outputs['Denoising Albedo'], dn.inputs['Albedo'])
            fo.file_slots.new('lg_%s_%s' % (tag, g))
            nt.links.new(dn.outputs[0], fo.inputs[len(fo.file_slots) - 1])
            self.dn[g] = dn
        comp = nt.nodes.new('CompositorNodeComposite')
        nt.links.new(self.dn['key'].outputs[0], comp.inputs[0])
        self.last_key, self.last = None, None

    # ---- one picture ---------------------------------------------------------------------------------------------------------
    def pose(self, p):
        """Put everything where picture p has it. Returns a digest: equal digests mean an identical picture."""
        t = A.when(p)
        sh = A.shot(p)
        h = hashlib.md5(sh.encode())
        for year, name, rect, o, x, y, order in self.parts:
            vis = A.sheet_visible(year, t)
            o.hide_render = not vis
            co = A.piece(year, name, rect, x, y, t, order) if vis else np.zeros((len(x), 3), np.float32)
            o.data.vertices.foreach_set('co', co.ravel())
            o.data.update()
            h.update(co.tobytes())
        for year, o in self.cards.items():
            x, y, z, yaw, psi = A.card(year, t)
            o.location = (x, y, z)
            o.rotation_euler = (psi, 0.0, yaw)
            h.update(np.asarray([x, y, z, yaw, psi], np.float32).tobytes())
        self.S.camera = self.cams[sh]
        self.lamp['2025'].hide_render = sh != 'B4'      # the teal lamp is dark until the wide shot; nothing to trace
        self.cards['1981'].hide_render = sh == 'B1'     # B1 is the sheet alone: the card would only be a cut-off corner at the frame edge
        return h.hexdigest()

    def render(self, p, spp_scale=1.0):
        """Light-group images for picture p: {group: float32 (h, w, 3)} and the seconds it took (0 if reused)."""
        key = self.pose(p)
        if key == self.last_key:
            return self.last, 0.0
        sh = A.shot(p)
        self.S.cycles.samples = max(2, int(round(SPP[sh] * spp_scale)))
        self.S.cycles.adaptive_min_samples = max(2, self.S.cycles.samples // 3)
        self.dn['teal'].mute = sh != 'B4'
        t0 = time.time()
        bpy.ops.render.render(write_still=False)
        out = {}
        for g in GROUPS:
            if g == 'teal' and sh != 'B4':
                continue
            im = bpy.data.images.load(os.path.join(RAM, 'lg_%s_%s0001.exr' % (self.tag, g)), check_existing=False)
            w, h = im.size
            a = np.empty(w * h * 4, np.float32)
            im.pixels.foreach_get(a)
            out[g] = np.ascontiguousarray(a.reshape(h, w, 4)[::-1, :, :3])
            bpy.data.images.remove(im)
        self.last_key, self.last = key, out
        return out, time.time() - t0


# ---- the lens and the film ---------------------------------------------------------------------------------------------------
def box(a, r):
    if r < 1:
        return a
    for ax in (0, 1):
        pad = [(0, 0)] * a.ndim
        pad[ax] = (r + 1, r)
        c = np.cumsum(np.pad(a, pad, mode='edge'), axis=ax, dtype=np.float32)
        n = a.shape[ax]
        a = (c.take(range(2 * r + 1, 2 * r + 1 + n), ax) - c.take(range(0, n), ax)) / (2 * r + 1)
    return a


def up(a, w, h, k):
    b = np.repeat(np.repeat(a, k, axis=0), k, axis=1)
    b = np.pad(b, ((0, max(0, h - b.shape[0])), (0, max(0, w - b.shape[1])), (0, 0)), mode='edge')[:h, :w]
    return box(b, k // 2)


_VIG = {}


def develop(L, exposure=1.0, bloom=0.45, thresh=0.62, grain=0.014, vig=0.50, seed=5, tone=1.0):
    """table/tfin_a.develop without PIL: bloom, vignette, film curve, split tone, grain. Linear float in, uint8 out."""
    h, w = L.shape[:2]
    L = L * exposure
    k = 4
    hh, ww = h // k, w // k
    small = L[:hh * k, :ww * k].reshape(hh, k, ww, k, 3).mean((1, 3))
    peak = small.max(axis=2, keepdims=True)
    hot = small * (np.maximum(peak - thresh, 0) / (peak + 1e-6))
    r = max(1, int(round(3 * w / 1920)))
    tight = box(box(hot, r), r)
    wide = box(box(box(hot, r * 5), r * 5), r * 4)
    veil = box(box(small, r * 14), r * 12)
    L = L + up((tight * 0.55 + wide * 0.65) * bloom + veil * (0.04 * bloom), w, h, k)
    if (w, h) not in _VIG:
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        r2 = ((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (w / 2)) ** 2
        _VIG[(w, h)] = (1.0 / (1.0 + vig * r2) ** 2)[..., None]
    x = np.maximum(L * _VIG[(w, h)], 0)
    y = (x * (2.51 * x + 0.03)) / (x * (2.43 * x + 0.59) + 0.14)
    y = np.clip(y, 0, 1) ** (1 / 2.2)
    if tone:
        lum = (y @ np.array([0.2126, 0.7152, 0.0722], np.float32))[..., None]
        y = lum + (y - lum) * (1.0 + 0.16 * tone)
        q = lum * lum * (3 - 2 * lum)
        y = y * (1 + tone * (q * np.array([0.035, 0.0, -0.075], np.float32) + (1 - q) * np.array([-0.05, 0.0, 0.055], np.float32)))
    g = np.random.default_rng(seed).standard_normal((h, w), dtype=np.float32)
    y = y + (g * grain * (0.35 + 0.65 * (1 - y.mean(axis=2))))[..., None]
    return (np.clip(y, 0, 1) * 255 + 0.5).astype(np.uint8)


_FOOT, _MASK = {}, {}
TEAL_GRADE = (0.80, 0.80, (1.0, 1.0, 0.86))   # saturation, gain, tint applied to the teal lamp's light group in the mix
_LUM = np.array([0.2126, 0.7152, 0.0722], np.float32)


def teal_grade(t):
    """The 2025 lamp at the design system's full value reads as neon cyan beside the amber window in the wide shot.
    This takes a fifth off its saturation and brightness and a little blue out, so both windows carry the same weight
    and the teal matches the 2025 light of the opening. Only the lamp's own light group is touched."""
    sat, gain, tint = TEAL_GRADE
    lum = (t @ _LUM)[..., None]
    return (lum + (t - lum) * sat) * (np.array(tint, np.float32) * gain)


# ---- camera ----------------------------------------------------------------------------------------------------------------
# A held picture with only grain moving reads as a still. Where the paper comes to rest the camera leans in: a slow push
# made in the mix. The table is flat, so a small enlargement about a point and a dolly toward that point look alike. It
# moves on ones while the paper moves on twos. The B3 push starts on a chunk boundary (frame 300 is picture 150), so
# every picture rendered before it is unchanged.
#   shot: (first frame, end frame, end scale, centre as a fraction of the frame, share of the move spent easing in)
PUSH = {'B3': (300, 420, 1.040, (0.56, 0.60), 0.35),
        'B4': (420, 600, 1.040, (0.50, 0.46), 0.0)}


def push(f):
    """(scale, centre x, centre y) for film frame f; scale 1 where the camera is locked."""
    for a, b, s1, c, ease in PUSH.values():
        if a <= f < b:
            u = (f - a) / float(b - a)
            if ease > 0:
                u = (u * u / (2 * ease) if u < ease else u - ease / 2) / (1 - ease / 2)
            return 1.0 + (s1 - 1.0) * u, c[0], c[1]
    return 1.0, 0.5, 0.5


def _taps(n, s, c):
    """Catmull-Rom taps that enlarge a line of n samples by s about the fraction c: indices and weights, (n, 4) each."""
    x = c * n + (np.arange(n, dtype=np.float64) + 0.5 - c * n) / s - 0.5
    i = np.floor(x)
    d = np.abs((x - i)[:, None] - np.arange(-1, 3)[None, :])
    wgt = np.where(d < 1, 1.5 * d ** 3 - 2.5 * d ** 2 + 1, np.where(d < 2, -0.5 * d ** 3 + 2.5 * d ** 2 - 4 * d + 2, 0.0))
    return np.clip(i[:, None].astype(np.int64) + np.arange(-1, 3)[None, :], 0, n - 1), wgt.astype(np.float32)


def zoom(L, s, cx, cy):
    """Scene light enlarged by s about (cx, cy), before the lens and the film, so vignette, grain and footer stay put."""
    if s <= 1.0 + 1e-7:
        return L
    h, w = L.shape[:2]
    ix, wx = _taps(w, s, cx)
    iy, wy = _taps(h, s, cy)
    a = L[:, ix[:, 0]] * wx[None, :, 0, None]
    for k in (1, 2, 3):
        a += L[:, ix[:, k]] * wx[None, :, k, None]
    b = a[iy[:, 0]] * wy[:, 0, None, None]
    for k in (1, 2, 3):
        b += a[iy[:, k]] * wy[:, k, None, None]
    return b


def frame(passes, p, f, grain=0.014):
    """One finished frame (uint8) of picture p for film frame f (0..599): mix the lamps, develop, add the footer."""
    sh = A.shot(p)
    g = A.lamps(f)
    key = passes['key']
    h, w = key.shape[:2]
    L = passes['amber'] * g['amber']
    if sh == 'B4':
        if w not in _MASK:
            u = np.clip((np.arange(w, dtype=np.float32) / w - 0.504) / 0.115, 0, 1)   # from the 1981 card's right edge, falling off across the dark window
            _MASK[w] = (u * u * (3 - 2 * u))[None, :, None]
        L = L + teal_grade(passes['teal']) * g['teal'] + key * (1 - _MASK[w] * (1 - g['room_right']))
    else:
        L = L + key
    out = develop(zoom(L, *push(f)), EXPOSURE[sh], seed=1000 + f, grain=grain)
    a = A.footer_alpha(f)
    if a > 0.004:
        if w not in _FOOT:
            z = np.load(os.path.join(SCRATCH, 'footer_%d.npz' % w))
            _FOOT[w] = (z['m'].astype(np.float32), z['c'].astype(np.float32))
        m, c = _FOOT[w]
        n = m.shape[0]
        band = out[h - n:].astype(np.float32)
        out[h - n:] = np.clip(band * (1 - a) + (band * m + c) * a + 0.5, 0, 255).astype(np.uint8)
    return out


class Encoder:
    """pilot/common.Encoder, repeated here because that module needs PIL and Blender's Python has none."""

    def __init__(self, path, w, h, fps=30, crf=14, preset='slow'):
        self.p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (w, h), '-r', str(fps), '-i', '-',
                                   '-c:v', 'libx264', '-preset', preset, '-crf', str(crf), '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                                   '-colorspace', 'bt709', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-movflags', '+faststart', path], stdin=subprocess.PIPE)

    def write(self, arr):
        self.p.stdin.write(np.ascontiguousarray(arr).tobytes())

    def close(self):
        self.p.stdin.close()
        return self.p.wait()


def encode_chunk(frames, path, w, h, tag, fps=30):
    """One chunk's frames (uint8 arrays) to H.264 at the viewing copy's bit rate, in two passes, one key frame a chunk."""
    raw = b''.join(np.ascontiguousarray(f).tobytes() for f in frames)
    base = ['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (w, h), '-r', str(fps), '-i', '-',
            '-c:v', 'libx264', '-preset', 'slow', '-b:v', '%dk' % round(MBIT * 1000), '-g', str(len(frames)), '-pix_fmt', 'yuv420p', '-profile:v', 'high',
            '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-vf', 'scale=out_color_matrix=bt709:out_range=tv',
            '-passlogfile', os.path.join(RAM, 'x264_' + tag)]
    subprocess.run(base + ['-pass', '1', '-an', '-f', 'null', '/dev/null'], input=raw, check=True)
    subprocess.run(base + ['-pass', '2', '-an', path], input=raw, check=True)


def save(arr, path):
    h, w = arr.shape[:2]
    p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (w, h), '-i', '-', '-frames:v', '1', '-q:v', '2', path], stdin=subprocess.PIPE)
    p.stdin.write(np.ascontiguousarray(arr).tobytes())
    p.stdin.close()
    p.wait()


# ---- commands ----------------------------------------------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=('still', 'run', 'final'))
    ap.add_argument('--pic', type=int, nargs='+', default=[0])
    ap.add_argument('--a', type=int, default=0)
    ap.add_argument('--b', type=int, default=A.PICS)
    ap.add_argument('--res', type=int, nargs=2, default=[1920, 1080])
    ap.add_argument('--spp', type=float, default=1.0, help='multiplier on the per-shot sample counts')
    ap.add_argument('--out', default='')
    ap.add_argument('--raw', action='store_true', help='still: also save the light groups as .npy beside the image')
    ap.add_argument('--threads', type=int, default=2)
    ap.add_argument('--chunks', type=int, nargs='+', default=None,
                    help='final: a second worker that renders only these chunks, in this order, and does not join')
    a = ap.parse_args()
    w, h = a.res
    # a second worker keeps its light-group files and its unfinished chunk under its own name
    sc = Scene((w, h), a.threads, a.cmd if a.chunks is None else 'final_w%d' % os.getpid())
    if a.cmd == 'still':
        for p in a.pic:
            passes, dt = sc.render(p, a.spp)
            out = a.out if len(a.pic) == 1 else a.out.replace('.jpg', '_%03d.jpg' % p)
            save(frame(passes, p, 2 * p), out)
            if a.raw:
                np.savez(out[:-4] + '.npz', **passes)
            print('picture %d (%s) %dx%d spp %d: %.1f s -> %s' % (p, A.shot(p), w, h, sc.S.cycles.samples, dt, out), flush=True)
        return
    if a.cmd == 'run':
        enc = Encoder(a.out, w, h, crf=18, preset='medium')
        t0, n = time.time(), 0
        for p in range(a.a, a.b):
            passes, dt = sc.render(p, a.spp)
            n += dt > 0
            for f in (2 * p, 2 * p + 1):
                enc.write(frame(passes, p, f))
            if dt > 0 and n % 10 == 0:
                print('picture %d: %.1f s, %d rendered, %.0f s so far' % (p, dt, n, time.time() - t0), flush=True)
        enc.close()
        print('done: %d pictures, %d rendered, %.0f s -> %s' % (a.b - a.a, n, time.time() - t0, a.out), flush=True)
        return
    # final: chunks of CHUNK pictures, each its own file in memory; a finished chunk is never rendered again
    t0, n, secs = time.time(), 0, 0.0
    chunks = range(0, (A.PICS + CHUNK - 1) // CHUNK)
    os.makedirs(KEEP, exist_ok=True)
    paths = [os.path.join(KEEP, 'sheet_%02d.mp4' % c) for c in chunks]
    for c in (chunks if a.chunks is None else a.chunks):
        path = paths[c]
        if os.path.exists(path):
            print('chunk %02d exists, skipped' % c, flush=True)
            continue
        part = os.path.join(KEEP, 'sheet_%02d.part.mp4' % c)       # workers are given different chunks, so the name is theirs alone
        out = []
        for p in range(c * CHUNK, min((c + 1) * CHUNK, A.PICS)):
            passes, dt = sc.render(p, a.spp)
            if dt > 0:
                n += 1
                secs += dt
                print('picture %3d (%s): %5.1f s   [%d rendered, mean %.1f s, %.0f min elapsed]' % (p, A.shot(p), dt, n, secs / n, (time.time() - t0) / 60), flush=True)
            for f in (2 * p, 2 * p + 1):
                out.append(frame(passes, p, f))
        encode_chunk(out, part, w, h, 'c%02d' % c)
        os.replace(part, path)
        print('chunk %02d written: %s (%.1f MB)' % (c, path, os.path.getsize(path) / 1e6), flush=True)
    if a.chunks is not None:
        print('worker done: chunks %s, %d pictures rendered in %.0f min' % (a.chunks, n, (time.time() - t0) / 60), flush=True)
        return
    print('all chunks present: %d pictures rendered in %.0f min' % (n, (time.time() - t0) / 60), flush=True)
    # join the chunks without re-encoding into the one finished file
    lst = os.path.join(RAM, 'sheet_chunks.txt')
    open(lst, 'w').write(''.join("file '%s'\n" % p for p in paths))
    part = os.path.join(RAM, 'sheet_video.part.mp4')
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', '-movflags', '+faststart', part], check=True)
    frames = subprocess.run(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v:0', '-show_entries', 'stream=nb_read_frames,width,height,r_frame_rate,pix_fmt', '-of', 'csv=p=0', part],
                            capture_output=True, text=True).stdout.strip()
    print('joined:', frames, flush=True)
    if ',600' not in ',' + frames and not frames.endswith('600'):
        raise SystemExit('the joined file does not have 600 frames: ' + frames)
    os.replace(part, VIDEO)
    print('FINISHED: %s' % VIDEO, flush=True)


if __name__ == '__main__':
    main()
