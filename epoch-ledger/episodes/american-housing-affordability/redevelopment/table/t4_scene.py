"""Styleframe T4, "Eighteen against ten" (narration c6_06, 945 to 965 s), path traced.

    /home/user/el_lab/venv/bin/python t4_scene.py OUT.npy [--res 2560 1440] [--spp 128] [--noise 0.012]

Two adding-machine tapes are pulled out across the light table from two rolls that sit side by side at a brass pin
flagged 1970. One segment of tape is the 1970 amount, once. The income tape stops after 10 segments; the price tape
runs on to almost 18, toward the lens. A second and third pin flag the two ends: 2025. Textures come from t4_tex.py. Sizes are metres.
"""
import argparse
import math
import os
import sys

import bpy

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import tlib_a as T
import t4_tex as X

MM = 0.001
R = math.radians
PIN = (0.0, 0.45)                      # the 1970 line, between the two tapes
GAP = 9.0                              # millimetres between the tapes at the pin


def ss(x):
    x = 0.0 if x < 0 else 1.0 if x > 1 else x
    return x * x * (3 - 2 * x)


def tex(name):
    return os.path.join(T.SCRATCH, name + '.png')


def frame_of(side, rot):
    """Where a tape's 1970 line crosses its centre line, and the direction in which it runs out from the pin."""
    a = (PIN[0] + side * (X.W / 2 + GAP / 2) * MM, PIN[1])
    return a, (math.sin(rot), -math.cos(rot))


def at(side, rot, s_mm, across_mm=0.0):
    a, d = frame_of(side, rot)
    return (a[0] + d[0] * s_mm * MM + math.cos(rot) * across_mm * MM, a[1] + d[1] * s_mm * MM + math.sin(rot) * across_mm * MM)


def tape(name, side, rot, seed, curl_mm, curl_h, hump_at):
    d = X.TAPES[name]
    L = X.total(name)
    s_end = d['length'] * X.SEG
    y0 = (L / 2 - (X.LEAD + X.TAB)) * MM                  # the 1970 line, measured from the middle of the strip
    a, _ = frame_of(side, rot)
    loc = (a[0] + math.sin(rot) * y0, a[1] - math.cos(rot) * y0, 0.0)

    def s_of(v):
        return (1 - v) * L - (X.LEAD + X.TAB)

    def lift(u, v):
        s = s_of(v)
        z = 0.00025 + 0.0007 * (2 * u - 1) ** 2 * ss(s / 80)                           # the strip cups a little across its width
        z += 0.0019 * (0.5 + 0.5 * math.sin(s / 71.0 + seed)) * ss(s / 120)             # and does not lie quite flat
        z += 0.0062 * math.exp(-((s - hump_at) / 52.0) ** 2)                            # one bow where it was pulled off the roll
        e = s_end - s
        if e < curl_mm:
            z += curl_h * ((curl_mm - e) / curl_mm) ** 2.3                              # the free end still remembers the roll
        return z

    def shift(u, v):
        s = s_of(v)
        return (0.0035 * math.sin(s / 230.0 + seed * 1.3) * ss(s / 200), 0.0)

    m = T.paper_mat('tape_' + name, tex('t4_tape_' + name), FIB, through=0.66, density=1.32, tint=(1.0, 0.985, 0.94), formation=2.2)
    T.grid('tape_' + name, X.W * MM, L * MM, m, loc=loc, rot=rot, lift=lift, shift=shift, nx=14, ny=int(L / 2.5))


def roll(name, side, rot, radius):
    """What is left of the roll: it sits on its own tape, just behind the title."""
    cx, cy = at(side, rot, -(X.TAB + radius / MM + 1.5))
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=radius, depth=X.W * MM, location=(cx, cy, radius + 0.0004))
    o = bpy.context.active_object
    o.name = 'roll_' + name
    o.rotation_euler = (0.0, math.pi / 2, rot)
    m, nt, out = T.mat('roll_' + name)
    t = T.N(nt, 'ShaderNodeTexImage', image=T.image(tex('t4_roll')), interpolation='Cubic')
    b = T.N(nt, 'ShaderNodeBsdfPrincipled')
    b.inputs['Roughness'].default_value = 0.62
    b.inputs['Sheen Weight'].default_value = 0.2
    nt.links.new(t.outputs['Color'], b.inputs['Base Color'])
    nt.links.new(b.outputs[0], out.inputs['Surface'])
    o.data.materials.append(m)
    for pl in o.data.polygons:
        pl.use_smooth = len(pl.vertices) == 4


def pin(cam, pos, flag, z0, fly, size=None):
    """A brass pin and its card flag, turned to face the lens; cam is the direction from the scene back to the lens. fly 0: the flag is centred on the pin; -1 or +1: it
    flies to the left or to the right of the pin, as the lens sees it."""
    brass = T.plain('brass_' + flag, (0.80, 0.56, 0.22, 1), rough=0.22, metallic=1.0)
    x, y = pos
    w, hh = ((size or X.FLAG)[0] * MM, (size or X.FLAG)[1] * MM)
    h = z0 + hh + 0.007
    for kind, r, depth, z in (('cyl', 0.0012, h, h / 2), ('cyl', 0.0070, 0.0022, 0.0011), ('ball', 0.0044, 0, h + 0.002)):
        if kind == 'cyl':
            bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=r, depth=depth, location=(x, y, z))
        else:
            bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=r, location=(x, y, z))
        o = bpy.context.active_object
        o.data.materials.append(brass)
        for pl in o.data.polygons:
            pl.use_smooth = True
    k = math.hypot(cam[0], cam[1])
    n = (cam[0] / k, cam[1] / k)                            # every flag is square to the lens's axis, so its type sits level
    r = (-n[1], n[0])                                       # to the right, as the lens sees it
    c = (x + n[0] * 0.0016, y + n[1] * 0.0016)
    u0 = -0.5 if fly == 0 else (-1.0 + 0.004 / w if fly < 0 else -0.004 / w)
    nx = 12
    verts, faces, uvs = [], [], []
    for j in range(2):
        for i in range(nx + 1):
            u = i / nx
            bow = 0.0028 * (1 - (2 * u - 1) ** 2) * (1 if fly == 0 else -1)      # the card is not quite flat
            verts.append((c[0] + r[0] * (u0 + u) * w + n[0] * bow, c[1] + r[1] * (u0 + u) * w + n[1] * bow, z0 + j * hh))
            uvs.append((u, j))
    for i in range(nx):
        faces.append((i, i + 1, i + nx + 2, i + nx + 1))
    m = T.paper_mat('flag_' + flag, tex('t4_flag_' + flag), FIB, through=0.50, density=1.25, art_alpha=False, formation=1.5, tint=(1.0, 0.96, 0.86))
    T.mesh('flag_' + flag, verts, faces, uvs, m)


def sheet(name, art, w, h, loc, rot, through, density, corner=0.006):
    def lift(u, v):
        return 0.0003 + corner * ss((u - 0.6) / 0.4) * ss((0.4 - v) / 0.4) + 0.0008 * (1 + math.sin(5 * u + 3 * v))

    m = T.paper_mat(name, tex(art), FIB, through=through, density=density, art_alpha=False)
    T.grid(name, w, h, m, loc=(loc[0], loc[1], 0.0), rot=rot, lift=lift, nx=40, ny=40)


def build(a):
    global FIB
    FIB = tex('fibre')
    S = T.reset(res=tuple(a.res), spp=a.spp, noise=a.noise, threads=a.threads)
    T.table(tex('t4_glow'), size=X.PANEL, centre=X.PANEL_C, strength=a.table)

    ri, rp = R(-3.2), R(3.2)
    tape('income', -1, ri, 0.6, 11.0, 0.0060, 190.0)
    tape('price', +1, rp, 2.1, 11.0, 0.0060, 430.0)
    roll('income', -1, ri, 0.031)
    roll('price', +1, rp, 0.025)
    back = (a.cam[0] - a.target[0], a.cam[1] - a.target[1])
    pin(back, PIN, '1970', 0.081, 0, X.FLAG0)                    # high enough to clear the two rolls behind it
    for name, side, rot in (('income', -1, ri), ('price', +1, rp)):               # each end's pin stands at the outer edge of its tape
        pin(back, at(side, rot, X.TAPES[name]['length'] * X.SEG - 1.0, side * (X.W / 2 + 5.0)), name, 0.026, side)

    # other paper from the film, at the edges
    sheet('ledger', 't4_ledger', 0.200, 0.280, (-0.235, -0.335), R(14), 0.56, 1.25)
    sheet('blueprint', 't4_blue', 0.300, 0.220, (0.375, 0.20), R(-21), 0.50, 1.6, corner=0.012)
    brass = T.plain('weight', (0.80, 0.56, 0.22, 1), rough=0.22, metallic=1.0)
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=0.021, depth=0.017, location=(0.335, 0.255, 0.0095))
    o = bpy.context.active_object
    o.data.materials.append(brass)
    for pl in o.data.polygons:
        pl.use_smooth = len(pl.vertices) == 4
    T.pencil((-0.035, -0.125), R(198))
    T.bokeh([(0.47, 0.787, 0.017, 0.0028, (1.0, 0.45, 0.12), 55)])

    # the room: one soft lamp above and behind the left shoulder, a cool fill from the far right
    T.area('key', (-0.95, -0.80, 1.05), (0.0, 0.0, 0.0), 0.9, a.key, (1.0, 0.86, 0.70))
    T.area('fill', (1.2, 1.2, 0.8), (0.0, 0.2, 0.0), 1.4, a.key * 0.25, (0.72, 0.84, 1.0))
    focus = at(+1, rp, a.focus * X.SEG)
    T.camera(tuple(a.cam), tuple(a.target), lens=a.lens, fstop=a.fstop, focus=(focus[0], focus[1], 0.002))
    return S


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('out')
    ap.add_argument('--res', type=int, nargs=2, default=[2560, 1440])
    ap.add_argument('--spp', type=int, default=128)
    ap.add_argument('--noise', type=float, default=0.012)
    ap.add_argument('--threads', type=int, default=2)
    ap.add_argument('--key', type=float, default=11.0)
    ap.add_argument('--table', type=float, default=1.0)
    ap.add_argument('--lens', type=float, default=35.0)
    ap.add_argument('--fstop', type=float, default=7.0)
    ap.add_argument('--cam', type=float, nargs=3, default=[-0.16, -0.72, 0.36])
    ap.add_argument('--target', type=float, nargs=3, default=[0.12, -0.065, 0.0])
    ap.add_argument('--focus', type=float, default=15.5, help='where along the price tape the lens is focused, in segments')
    a = ap.parse_args()
    build(a)
    T.render(a.out)


if __name__ == '__main__':
    main()
