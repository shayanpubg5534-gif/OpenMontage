"""T3, "The record under glass": two registered photographs as backlit transparencies on the light table, a glass
dome magnifier on one of them, typeset caption slips. Path traced.

    /home/user/el_lab/venv/bin/python t3_render.py OUT.png [--res 2560 1440] [--spp 160] [--preview]
"""
import argparse
import math
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy

import tlib_b as T
from tlib_b import MM, N

TEX = T.SCRATCH
GLOW = (1.0, 1.0, 1.0)           # the camera is balanced for the table, so the photographs stay neutral and the lamp goes warm

# films: centre (mm), rotation (deg), size (mm); pixel sizes 3589 x 5296 and 3658 x 5340
F1 = dict(c=(-55.0, 2.0), rot=-3.0, size=(100.0, 100.0 * 5296 / 3589), tex='film_checkout.png')
F2 = dict(c=(56.0, 5.0), rot=3.2, size=(100.0, 100.0 * 5340 / 3658), tex='film_volcker.png')
DOME_UV = (0.645, 1 - 0.224)        # on the check-out frame: the banner "At Last the Price is Right"
DOME_R = 31.0


def film_mat(name, tex):
    m, nt, out = T.new_mat(name)
    tc = N(nt, 'ShaderNodeTexCoord')
    it = N(nt, 'ShaderNodeTexImage')
    it.image = T.image(os.path.join(TEX, tex), 'sRGB')       # decoded to linear: that is the film's transmission
    it.interpolation = 'Cubic'
    it.extension = 'EXTEND'
    nt.links.new(tc.outputs['UV'], it.inputs['Vector'])
    mx = N(nt, 'ShaderNodeMath', operation='MAXIMUM')
    mx.inputs[1].default_value = 0.004                       # no film is perfectly black
    nt.links.new(it.outputs['Color'], mx.inputs[0])
    tr = N(nt, 'ShaderNodeBsdfTransparent')
    nt.links.new(mx.outputs[0], tr.inputs['Color'])
    gl = N(nt, 'ShaderNodeBsdfGlossy')
    gl.inputs['Roughness'].default_value = 0.09
    fr = N(nt, 'ShaderNodeFresnel')
    fr.inputs['IOR'].default_value = 1.49
    ms = N(nt, 'ShaderNodeMixShader')
    nt.links.new(fr.outputs['Fac'], ms.inputs['Fac'])
    nt.links.new(tr.outputs['BSDF'], ms.inputs[1])
    nt.links.new(gl.outputs['BSDF'], ms.inputs[2])
    nt.links.new(ms.outputs['Shader'], out.inputs['Surface'])
    return m


def glass_mat():
    m, nt, out = T.new_mat('glass')
    g = N(nt, 'ShaderNodeBsdfGlass')
    g.inputs['IOR'].default_value = 1.52
    g.inputs['Roughness'].default_value = 0.0
    g.inputs['Color'].default_value = (0.985, 1.0, 0.995, 1.0)
    lp = N(nt, 'ShaderNodeLightPath')
    tr = N(nt, 'ShaderNodeBsdfTransparent')
    tr.inputs['Color'].default_value = (0.93, 0.96, 0.95, 1.0)
    ms = N(nt, 'ShaderNodeMixShader')
    nt.links.new(lp.outputs['Is Shadow Ray'], ms.inputs['Fac'])
    nt.links.new(g.outputs['BSDF'], ms.inputs[1])
    nt.links.new(tr.outputs['BSDF'], ms.inputs[2])
    nt.links.new(ms.outputs['Shader'], out.inputs['Surface'])
    return m


def dome(loc, radius, foot=7.0, mat=None, cap=False):
    """A solid glass dome magnifier: a short cylinder with a small chamfer, under a hemisphere. Flat face down."""
    r, f = radius * MM, foot * MM
    prof = [(0.0, 0.0), (r - 0.0022, 0.0), (r, 0.0022), (r, f)]
    n = 40
    for i in range(1, n + 1):
        a = math.pi / 2 * i / n
        prof.append((r * math.cos(a), f + r * math.sin(a)))
    seg = 128
    verts, faces = [], []
    for k in range(seg):
        th = 2 * math.pi * k / seg
        for x, z in prof[1:-1]:
            verts.append((x * math.cos(th), x * math.sin(th), z))
    m = len(prof) - 2
    bottom = len(verts)
    verts.append((0, 0, 0))
    top = len(verts)
    verts.append((0, 0, prof[-1][1]))
    for k in range(seg):
        k2 = (k + 1) % seg
        if cap:
            faces.append((bottom, k2 * m, k * m))
        for j in range(m - 1):
            faces.append((k * m + j, k2 * m + j, k2 * m + j + 1, k * m + j + 1))
        faces.append((k * m + m - 1, k2 * m + m - 1, top))
    o = T.mesh_obj('dome', verts, faces, None, mat, smooth=True)
    o.location = loc
    md = o.modifiers.new('es', 'EDGE_SPLIT')
    md.split_angle = math.radians(35)
    return o


def film_point(F, u, v):
    """World position (mm) of the point (u, v) of a film, v measured up from its bottom edge."""
    a = math.radians(F['rot'])
    x, y = (u - 0.5) * F['size'][0], (v - 0.5) * F['size'][1]
    return (F['c'][0] + x * math.cos(a) - y * math.sin(a), F['c'][1] + x * math.sin(a) + y * math.cos(a))


def build(preview):
    # the light table
    T.sheet('table', 1.6, 1.6, T.mat_emit('glow', GLOW, 1.0), nx=1, ny=1, loc=(0, 0, 0))
    # black card masks, laid by hand around the two frames
    black = T.mat_paper('blackcard', color=(38, 35, 32), rough=0.92, bump=0.6, fibre=1500.0, mottle=0.32, sheen=0.10)
    masks = [((0, -66.5 - 160), (640, 320), 0.9, 11), ((0, 74.5 + 160), (640, 320), -0.7, 12),
             ((-102.5 - 170, 0), (340, 520), 0.5, 13), ((103.5 + 170, 2), (340, 520), -0.8, 14)]
    for i, (c, s, r, seed) in enumerate(masks):
        T.sheet('mask%d' % i, s[0] * MM, s[1] * MM, black, nx=8, ny=8, zfn=lambda u, v: 0.0, thickness=0.0007,
                loc=(c[0] * MM, c[1] * MM, (0.9 + 0.75 * (i // 2)) * MM), rot=r)
    # the two transparencies
    for k, F in enumerate((F1, F2)):
        T.sheet('film%d' % k, F['size'][0] * MM, F['size'][1] * MM, film_mat('film%d' % k, F['tex']), nx=40, ny=56,
                zfn=T.curl(21 + k, lift=0.0010, corner=0.0032 if k else 0.0022, wave=0.00025), thickness=0.0,
                loc=(F['c'][0] * MM, F['c'][1] * MM, 2.5 * MM + k * 0.25 * MM), rot=F['rot'])
    # the glass dome on the check-out frame
    dx, dy = film_point(F1, *DOME_UV)
    dome((dx * MM, dy * MM, 2.95 * MM), DOME_R, mat=glass_mat())
    # caption slips on the mask below each frame
    for k, (tex, c, r) in enumerate((('slip_checkout.png', (-57.0, -89.0), -2.2), ('slip_volcker.png', (60.0, -87.0), 4.2))):
        T.sheet('slip%d' % k, 118 * MM, 21 * MM, T.mat_paper('slip%d' % k, tex=os.path.join(TEX, tex), rough=0.9, bump=0.2, mottle=0.03),
                nx=30, ny=8, zfn=T.curl(31 + k, lift=0.0004, corner=0.0014, wave=0.00018), thickness=0.00016,
                loc=(c[0] * MM, c[1] * MM, 2.75 * MM), rot=r)
    # drafting tape holds each frame by its top edge, on the film rebate only
    tape = T.mat_paper('tape', color=(226, 214, 180), translucency=0.35, rough=0.7, bump=0.5, fibre=900.0, mottle=0.08)
    k = 0
    for F in (F1, F2):
        for u, r in ((0.24, 96.0), (0.77, 84.0)):
            x, y = film_point(F, u, 1.0 + 4.0 / F['size'][1])
            T.sheet('tape%d' % k, 18 * MM, 9.5 * MM, tape, nx=6, ny=4, zfn=lambda a, b: 0.0, thickness=0.00012,
                    loc=(x * MM, y * MM, 3.15 * MM + (0.25 * MM if F is F2 else 0.0)), rot=F['rot'] + r + (k * 37 % 9 - 4))
            k += 1
    # a dim lamp from the upper left, so the card, the slips and the glass have a surface
    lamp = T.area('lamp', (-0.46, -0.20, 0.40), (-0.03, -0.06, 0.0), 0.14, 1.4, color=(1.0, 0.74, 0.50), spread=95.0)
    lamp.data.shape = 'DISK'
    T.area('rim', (0.45, 0.55, 0.30), (0.02, 0.0, 0.0), 0.5, 0.8, color=(0.62, 0.78, 1.0))
    T.world((0.010, 0.011, 0.014), 1.0)
    return (dx, dy)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('out')
    ap.add_argument('--res', type=int, nargs=2, default=[2560, 1440])
    ap.add_argument('--spp', type=int, default=160)
    ap.add_argument('--preview', action='store_true')
    ap.add_argument('--threads', type=int, default=2)
    a = ap.parse_args(sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:])
    S = T.reset(tuple(a.res), a.spp, threads=a.threads, seed=7, final=not a.preview)
    dx, dy = build(a.preview)
    tgt = (2 * MM, -23 * MM, 0.0)
    loc = T.orbit(tgt, 0.618, 53.0, 7.0)
    T.camera(loc, tgt, lens=62.0, fstop=8.0, focus=(0.0, -12 * MM, 0.003), roll=-1.2)
    S.view_settings.view_transform = 'Standard'
    S.view_settings.look = 'None'
    S.view_settings.exposure = 0.0
    S.render.image_settings.color_depth = '8'
    S.render.dither_intensity = 1.0
    T.glare(threshold=0.93, size=8, mix=-0.78)
    t0 = time.time()
    T.render(a.out)
    print('RENDER_SECONDS %.1f spp %d res %dx%d threads %d' % (time.time() - t0, a.spp, a.res[0], a.res[1], a.threads))


if __name__ == '__main__':
    main()
