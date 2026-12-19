"""T2, "The pop-up bust": an open pop-up book on the light table. Its spread is a drawn plat of seventeen lots; each
white-card house stands for 100,000 single-family homes started. The frame shows 2011: four stand, one is about a third
raised, twelve lie folded flat. Path traced.

    python3 t2_tex.py                                            (the printing, once)
    /home/user/el_lab/venv/bin/python t2_render.py OUT.png [--res 2560 1440] [--spp 160] [--preview]

The paper engineering is a real mechanism: a front card and a back card hinged to the page and joined by a strip at
eave height (a parallel fold), with the side walls and roof panels hinged to the front card only, so every piece can
lie flat without stretching.
"""
import argparse
import math
import os
import random
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Vector

import t2_plat as P
import tlib_b as T
from tlib_b import MM

TEX = T.SCRATCH
GLOW = (1.00, 0.93, 0.82)          # the table's own light (rd.TABLE_GLOW_LIN)
COVER_T, LEAF_T, PAGE_T, LEAVES = 2.6, 1.15, 1.0, 3
ZP = 0.05 + COVER_T + LEAVES * LEAF_T + PAGE_T          # the printed surface, mm above the table
CARD_T = 0.30
DIP = 1.8
PANEL, PANEL_Y = (940.0, 465.0), 27.5       # the lit panel, mm, and how far it sits beyond the book's centre


def dip(x):
    """The pages run down into the fold."""
    return -DIP * math.exp(-(x / 8.0) ** 2)


# ---------------------------------------------------------------- card panels
def clip_half(poly, nx, ny, c):
    out = []
    for i, a in enumerate(poly):
        b = poly[(i + 1) % len(poly)]
        da, db = nx * a[0] + ny * a[1] - c, nx * b[0] + ny * b[1] - c
        if da <= 1e-9:
            out.append(a)
        if (da < -1e-9 and db > 1e-9) or (da > 1e-9 and db < -1e-9):
            t = da / (da - db)
            out.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
    return out


def area(poly):
    return 0.5 * abs(sum(poly[i][0] * poly[(i + 1) % len(poly)][1] - poly[(i + 1) % len(poly)][0] * poly[i][1] for i in range(len(poly))))


def cells(x0, x1, y0, y1, holes=(), step=6.0, clip=(), extra_x=(), extra_y=()):
    """A rectangle cut into cells along every opening edge, minus the openings, clipped to the outline."""
    def lines(lo, hi, must):
        must = sorted(set([lo, hi] + [m for m in must if lo < m < hi]))
        out = list(must)
        n = max(1, int(round((hi - lo) / step)))
        for i in range(1, n):
            g = lo + (hi - lo) * i / n
            if all(abs(g - m) > 1.2 for m in must):
                out.append(g)
        return sorted(out)
    xs = lines(x0, x1, list(extra_x) + [h[0] for h in holes] + [h[1] for h in holes])
    ys = lines(y0, y1, list(extra_y) + [h[2] for h in holes] + [h[3] for h in holes])
    polys = []
    for i in range(len(xs) - 1):
        for j in range(len(ys) - 1):
            xa, xb, ya, yb = xs[i], xs[i + 1], ys[j], ys[j + 1]
            cx, cy = (xa + xb) / 2, (ya + yb) / 2
            if any(h[0] < cx < h[1] and h[2] < cy < h[3] for h in holes):
                continue
            poly = [(xa, ya), (xb, ya), (xb, yb), (xa, yb)]
            for nx, ny, c in clip:
                poly = clip_half(poly, nx, ny, c)
                if len(poly) < 3:
                    break
            if len(poly) >= 3 and area(poly) > 1e-4:
                polys.append(poly)
    return polys


class Net:
    def __init__(self):
        self.verts, self.faces = [], []

    def island(self, polys, f, bow=None, up=False):
        """polys in panel coordinates; f maps them into the house; bow lifts the sheet along its normal."""
        idx = {}
        for poly in polys:
            face = []
            for a, b in poly:
                key = (round(a, 3), round(b, 3))
                if key not in idx:
                    p = f(a, b)
                    if bow:
                        n = (f(a + 0.01, b) - p).cross(f(a, b + 0.01) - p)
                        n.normalize()
                        if up and n.z < 0:
                            n = -n
                        p = p + n * bow(a, b)
                    idx[key] = len(self.verts)
                    self.verts.append(p)
                if not face or face[-1] != idx[key]:
                    face.append(idx[key])
            if len(face) > 1 and face[0] == face[-1]:
                face.pop()
            if len(face) >= 3:
                self.faces.append(face)


def house(H, mat):
    w, e, p, d = H['dims']
    r = random.Random(H['seed'])
    th, bs, br = math.radians(H['theta']), math.radians(H['beta_side']), math.radians(H['beta_roof'])
    flat = H['state'] != 'standing'
    U = Vector((1, 0, 0))
    V = Vector((0, math.cos(th), math.sin(th)))             # up the card
    Nb = Vector((0, math.sin(th), -math.cos(th)))           # out of the back of the card

    def card(a, b, back=0.0):
        return U * a + V * b + Vector((0, back, 0))

    gable = [(-(p - e), w / 2, (w / 2) * p), ((p - e), w / 2, (w / 2) * p)]
    L = math.hypot(w / 2, p - e)
    k1, k2 = r.uniform(-0.3, 0.45), r.uniform(0.0, 0.5)
    amp = 0.6 if flat else 0.35
    if flat:
        k1 = abs(k1) + 0.1
    N = Net()
    # the front card, with its door and windows cut out
    N.island(cells(-w / 2, w / 2, 0, p, holes=H['holes'], step=5.0, clip=gable, extra_x=[0.0], extra_y=[e]), card,
             bow=lambda a, b: amp * (k1 * (1 - (2 * a / w) ** 2) + k2 * (b / p) ** 2), up=flat)
    # the back card, with the chimney
    N.island(cells(-w / 2, w / 2, 0, p, step=7.0, clip=gable, extra_x=[0.0], extra_y=[e]), lambda a, b: card(a, b, d))
    slope = lambda a: p - (p - e) * abs(a) / (w / 2)
    c0 = H['chimney'] * w
    c1 = c0 + (5.0 if c0 > 0 else -5.0)
    c0, c1 = min(c0, c1), max(c0, c1)
    ct = max(slope(c0), slope(c1)) + 4.2
    N.island([[(c0, slope(c0)), (c1, slope(c1)), (c1, ct), (c0, ct)]], lambda a, b: card(a, b, d))
    # the strip that joins the two cards at eave height: with the page it makes the parallel fold
    N.island(cells(-w / 2 + 3, w / 2 - 3, 0, d, step=8.0), lambda a, t: card(a, e) + Vector((0, t, 0)))
    # glue tabs on the page
    N.island([[(-w / 2 + 1.5, 0), (-w / 2 + 4.5, 6.0), (w / 2 - 4.5, 6.0), (w / 2 - 1.5, 0)]], lambda a, t: Vector((a, -t, 0.02)))
    N.island([[(-w / 2 + 2.0, 0), (-w / 2 + 4.5, 5.0), (w / 2 - 4.5, 5.0), (w / 2 - 2.0, 0)]], lambda a, t: Vector((a, d - t, 0.02)))
    # side walls and roof panels, hinged to the front card only
    dw = d - 0.6
    for s in (-1, 1):
        kw = r.uniform(0.25, 0.9) * amp
        side_holes = H['side'] if (s == 1 or H['variant'] == 'C') else []
        N.island(cells(0, dw, 1.2, e - 0.6, holes=side_holes, step=5.0),
                 lambda t, b, s=s: card(s * w / 2, b) + (U * (s * math.cos(bs)) + Nb * math.sin(bs)) * t,
                 bow=lambda t, b, kw=kw: kw * (t / dw) ** 2, up=flat)
        g = Vector((-s * (w / 2) / L, (p - e) / L))
        m = Vector((s * (p - e) / L, (w / 2) / L))
        kr = r.uniform(0.25, 0.9) * amp
        N.island(cells(0, L, 0, dw, step=5.0),
                 lambda q, t, s=s, g=g, m=m: card(s * w / 2 + q * g.x + t * math.cos(br) * m.x, e + q * g.y + t * math.cos(br) * m.y) + Nb * (t * math.sin(br)),
                 bow=lambda q, t, kr=kr: kr * (t / dw) ** 2, up=flat)
    ya = math.radians(H['yaw'])
    ca, sa = math.cos(ya), math.sin(ya)
    verts = [((H['x'] + v.x * ca - v.y * sa) * MM, (H['y'] + v.x * sa + v.y * ca) * MM, (ZP + 0.2 + v.z) * MM) for v in N.verts]
    o = T.mesh_obj('house%02d' % H['n'], verts, N.faces, None, mat, smooth=True)
    md = o.modifiers.new('solid', 'SOLIDIFY')
    md.thickness = CARD_T * MM
    md.offset = 0.0
    es = o.modifiers.new('es', 'EDGE_SPLIT')
    es.split_angle = math.radians(28)
    return o


# ---------------------------------------------------------------- the book
def panel_mat():
    """The lit panel: brightest in the middle, falling away toward its frame, as an edge-lit sheet does."""
    m, nt, out = T.new_mat('glow')
    tc = T.N(nt, 'ShaderNodeTexCoord')
    ln = T.N(nt, 'ShaderNodeVectorMath', operation='LENGTH')
    nt.links.new(tc.outputs['Object'], ln.inputs[0])
    mr = T.N(nt, 'ShaderNodeMapRange', interpolation_type='SMOOTHSTEP')
    mr.inputs['From Min'].default_value = 0.24
    mr.inputs['From Max'].default_value = 0.56
    mr.inputs['To Min'].default_value = 1.2
    mr.inputs['To Max'].default_value = 0.62
    nt.links.new(ln.outputs['Value'], mr.inputs['Value'])
    e = T.N(nt, 'ShaderNodeEmission')
    e.inputs['Color'].default_value = (*GLOW, 1.0)
    nt.links.new(mr.outputs['Result'], e.inputs['Strength'])
    nt.links.new(e.outputs['Emission'], out.inputs['Surface'])
    return m


def build():
    # the light table: a lit panel in a dark metal frame, on a dark bench
    T.sheet('bench', 3.0, 3.0, T.mat_simple('bench', (20, 19, 18), rough=0.55, spec=0.3), nx=1, ny=1, loc=(0, 0, -0.004))
    T.sheet('table', PANEL[0] * MM, PANEL[1] * MM, panel_mat(), nx=1, ny=1, loc=(0, PANEL_Y * MM, 0))
    metal = T.mat_simple('frame', (132, 132, 136), rough=0.32, metallic=1.0)
    bw = 16.0
    for name, cx, cy, sx, sy in (('n', 0, -PANEL[1] / 2 - bw / 2, PANEL[0] + 2 * bw, bw), ('f', 0, PANEL[1] / 2 + bw / 2, PANEL[0] + 2 * bw, bw),
                                 ('l', -PANEL[0] / 2 - bw / 2, 0, bw, PANEL[1]), ('r', PANEL[0] / 2 + bw / 2, 0, bw, PANEL[1])):
        T.sheet('frame_' + name, sx * MM, sy * MM, metal, nx=1, ny=1, thickness=0.005, loc=(cx * MM, (cy + PANEL_Y) * MM, -0.001))
    cloth = T.mat_paper('cloth', color=(30, 44, 66), rough=0.82, bump=1.0, fibre=1100.0, mottle=0.3, sheen=0.5)
    T.sheet('cover', (2 * P.HALF_W + 9) * MM, (2 * P.HALF_H + 9) * MM, cloth, nx=2, ny=2, thickness=COVER_T * MM, loc=(0, 0, 0.05 * MM))
    leaf = T.mat_paper('leaf', color=(236, 226, 203), rough=0.9, bump=0.3, mottle=0.06)
    for k in range(LEAVES):
        ext = 0.7 * (LEAVES - k)
        wdt = P.HALF_W + ext
        for s in (-1, 1):
            T.sheet('leaf%d%s' % (k, 'LR'[s > 0]), wdt * MM, (2 * P.HALF_H + 2 * ext) * MM, leaf, nx=90, ny=2,
                    zfn=(lambda u, v, s=s, wdt=wdt: dip((u - 1) * wdt if s < 0 else u * wdt) * MM), thickness=LEAF_T * MM,
                    loc=(s * wdt / 2 * MM, 0, (0.05 + COVER_T + k * LEAF_T) * MM))
    zpage = (0.05 + COVER_T + LEAVES * LEAF_T) * MM
    for s, name in ((-1, 'plat_L.png'), (1, 'plat_R.png')):
        mat = T.mat_paper('page' + name[5], tex=os.path.join(TEX, name), rough=0.86, bump=0.35, mottle=0.05, fibre=2200.0)
        T.sheet('page' + name[5], P.HALF_W * MM, 2 * P.HALF_H * MM, mat, nx=120, ny=6,
                zfn=(lambda u, v, s=s: dip((u - 1) * P.HALF_W if s < 0 else u * P.HALF_W) * MM), thickness=PAGE_T * MM,
                loc=(s * P.HALF_W / 2 * MM, 0, zpage))
    card = T.mat_paper('card', color=(250, 247, 240), translucency=float(os.environ.get('T2_TRANSL', '0.12')), rough=0.8, bump=0.35, fibre=2400.0, mottle=0.035, sheen=0.2)
    hs = P.houses()
    for H in hs:
        house(H, card)
    return {h['n']: h for h in hs}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('out')
    ap.add_argument('--res', type=int, nargs=2, default=[2560, 1440])
    ap.add_argument('--spp', type=int, default=160)
    ap.add_argument('--preview', action='store_true')
    ap.add_argument('--threads', type=int, default=2)
    a = ap.parse_args(sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:])
    S = T.reset(tuple(a.res), a.spp, threads=a.threads, seed=7, final=not a.preview)
    hs = build()
    # a low, warm, raking key from the reader's left; the table and a dim cool room fill the shadows
    T.sun('key', 20.0, 52.0, 4.8, color=(1.0, 0.78, 0.55), angle=2.2)
    T.world((0.070, 0.076, 0.090), 1.0)
    hero = hs[P.HERO]
    tgt = (38 * MM, -62 * MM, 8 * MM)
    loc = T.orbit(tgt, 0.66, 46.0, 5.0)
    T.camera(loc, tgt, lens=34.0, fstop=2.8, focus=(hero['x'] * MM, hero['y'] * MM, (ZP + 18) * MM), roll=0.0)
    S.view_settings.exposure = 0.15
    S.render.image_settings.color_depth = '8'
    S.render.dither_intensity = 1.0
    T.glare(threshold=1.0, size=7, mix=-0.8)
    t0 = time.time()
    T.render(a.out)
    print('RENDER_SECONDS %.1f spp %d res %dx%d threads %d' % (time.time() - t0, a.spp, a.res[0], a.res[1], a.threads))


if __name__ == '__main__':
    main()
