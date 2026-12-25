"""Styleframe T1, "The sheet of one hundred" (narration c2_05, 277 to 294 s), path traced.

    /home/user/el_lab/venv/bin/python t1_scene.py OUT.npy [--res 2560 1440] [--spp 160] [--noise 0.01]

Two sheets of 100 perforated coupons lie on the light table: median household income in 100 parts. From the 1981
sheet 41 coupons have been torn off, from the 2025 sheet 28. The torn-off rows lie in front of each sheet under a
band: PRINCIPAL AND INTEREST. Textures come from t1_tex.py. Sizes are metres.
"""
import argparse
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import tlib_a as T
import t1_tex as X

MM = 0.001
R = math.radians


def ss(x):
    x = 0.0 if x < 0 else 1.0 if x > 1 else x
    return x * x * (3 - 2 * x)


def tex(name):
    return os.path.join(T.SCRATCH, name + '.png')


def sheet(year, loc, rot, seed):
    """The sheet with its payment torn away. Its far right corner lifts, and the torn edge does not lie flat."""
    (rk, rem), pieces = X.layout(X.SHEETS[year]['torn'])
    v_tear = 1.0 - (X.Y0 + (rk + 1) * X.CH) / X.HMM            # v of the lowest kept edge
    ph = seed * 1.7

    def lift(u, v):
        z = 0.0003 + 0.0130 * ss((u - 0.55) / 0.45) * ss((v - 0.62) / 0.38)
        z += 0.0052 * ss(1 - (v - v_tear) / 0.20) * (0.55 + 0.45 * math.sin(6.0 * u + ph))
        z += 0.0012 * ss((0.12 - u) / 0.12) * (0.5 + 0.5 * math.sin(9 * v + ph))
        return z

    m = T.paper_mat('sheet' + year, tex('t1_sheet_' + year), FIB, through=0.62)
    T.grid('sheet' + year, (X.WM + 2 * X.PAD) * MM, (X.HMM + 2 * X.PAD) * MM, m, loc=(loc[0], loc[1], 0.0), rot=rot, lift=lift, nx=96, ny=80)
    return pieces


def piece(year, name, x_a, y_a, x_b, y_b, loc, rot, z0, arch, twist, seed):
    """One torn-off row. arch > 0 lifts its ends, arch < 0 lifts its middle; twist tips one long edge up."""
    def lift(u, v):
        a = arch * (2 * u - 1) ** 2 if arch > 0 else -arch * (1 - (2 * u - 1) ** 2)
        return z0 + a + twist * (2 * u - 1) * (v - 0.5) * 2 + 0.0006 * math.sin(11 * u + seed)

    w, h = (x_b - x_a + 2 * X.PAD) * MM, (y_b - y_a + 2 * X.PAD) * MM
    m = T.paper_mat('%s_%s' % (name, year), tex('t1_%s_%s' % (name, year)), FIB, through=0.62)
    T.grid('%s_%s' % (name, year), w, h, m, loc=(loc[0], loc[1], 0.0), rot=rot, lift=lift, nx=max(8, int(w / 0.004)), ny=6)


def band(year, loc, rot, z0, seed):
    def lift(u, v):
        return z0 + 0.0016 * (1 - (2 * u - 1) ** 2) + 0.0010 * (2 * v - 1) ** 2 + 0.0004 * math.sin(7 * u + seed)

    m = T.paper_mat('band' + year, tex('t1_band_' + year), FIB, through=0.55, density=1.30, rough=0.7, art_alpha=False, formation=1.6, tint=(1.0, 0.95, 0.85))
    T.grid('band' + year, X.BAND[0] * MM, X.BAND[1] * MM, m, loc=(loc[0], loc[1], 0.0), rot=rot, lift=lift, nx=64, ny=12)


def pile(year, pieces, centre, rot, spread, fan, seed):
    """The torn-off rows fanned like a hand of cards. A part row of five or more coupons goes on the fan too;
    a shorter one is returned to be placed by hand."""
    import random
    rnd = random.Random(seed)
    rows = [p for p in pieces if p[0] != 'part' or (p[3] - p[1]) > 5 * X.CW]
    rest = [p for p in pieces if p not in rows]
    n = len(rows)
    co, si = math.cos(rot), math.sin(rot)
    for k, (name, x_a, y_a, x_b, y_b, _) in enumerate(rows):
        off = (k - (n - 1) / 2) * spread
        dx = rnd.uniform(-0.010, 0.010) + (0.5 * (X.WM - (x_b - x_a)) * MM if name == 'part' else 0.0)
        loc = (centre[0] + co * dx - si * off, centre[1] + si * dx + co * off)
        piece(year, name, x_a, y_a, x_b, y_b, loc, rot + fan * (k - (n - 1) / 2) + R(rnd.uniform(-1.2, 1.2)), 0.0007 + 0.0007 * k,
              rnd.choice((1, 1, -1)) * rnd.uniform(0.0025, 0.0055), rnd.uniform(-0.0016, 0.0016), seed + k)
    return rest


def build(a):
    global FIB
    FIB = tex('fibre')
    S = T.reset(res=tuple(a.res), spp=a.spp, noise=a.noise)
    T.table(tex('glow'), size=(1.7, 0.83), centre=(0.06, -0.10), strength=a.table)
    # on the far rail of the table: its pilot lamp and two brass weights, far out of focus
    T.bokeh([(0.325, 0.352, 0.017, 0.0026, (1.0, 0.45, 0.12), 55)])
    T.pencil((0.118, -0.150), R(-14))
    brass = T.plain('brass', (0.80, 0.56, 0.22, 1), rough=0.22, metallic=1.0)
    for k, (x, y, r) in enumerate(((-0.22, 0.345, 0.021), (-0.165, 0.352, 0.015))):
        import bpy
        bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=r, depth=0.016, location=(x, y, 0.022))
        o = bpy.context.active_object
        o.data.materials.append(brass)
        for pl in o.data.polygons:
            pl.use_smooth = True

    # 1981: nearer, and in focus
    p81 = sheet('1981', (-0.085, 0.011), R(-4.0), 1)
    rest = pile('1981', p81, (-0.030, -0.108), R(3.0), 0.0125, R(2.3), 11)
    for name, x_a, y_a, x_b, y_b, _ in rest:
        piece('1981', name, x_a, y_a, x_b, y_b, (0.128, -0.078), R(-21), 0.0006, 0.0030, 0.0022, 5)
    band('1981', (-0.028, -0.111), R(1.0), 0.0052, 1)

    # 2025: farther
    p25 = sheet('2025', (0.200, 0.122), R(5.0), 2)
    pile('2025', p25, (0.186, 0.004), R(-6.0), 0.0135, R(-2.6), 23)
    band('2025', (0.190, 0.001), R(-7.5), 0.0050, 2)

    # the room: one soft lamp above and behind the left shoulder, a cool fill, no other light
    T.area('key', (-0.85, -0.25, 0.95), (0.02, 0.02, 0.0), 0.9, a.key, (1.0, 0.86, 0.70))
    T.area('fill', (1.1, 0.9, 0.8), (0.1, 0.1, 0.0), 1.4, a.key * 0.22, (0.72, 0.84, 1.0))
    T.camera((a.cam[0], a.cam[1], a.cam[2]), (0.055, 0.020, 0.0), lens=a.lens, fstop=a.fstop, focus=(-0.028, -0.111, 0.006))
    return S


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('out')
    ap.add_argument('--res', type=int, nargs=2, default=[2560, 1440])
    ap.add_argument('--spp', type=int, default=160)
    ap.add_argument('--noise', type=float, default=0.01)
    ap.add_argument('--key', type=float, default=9.0)
    ap.add_argument('--table', type=float, default=1.0)
    ap.add_argument('--lens', type=float, default=58.0)
    ap.add_argument('--fstop', type=float, default=13.0)
    ap.add_argument('--cam', type=float, nargs=3, default=[0.02, -0.66, 0.38])
    a = ap.parse_args()
    build(a)
    T.render(a.out)


if __name__ == '__main__':
    main()
