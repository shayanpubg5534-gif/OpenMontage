#!/usr/bin/env python3
"""Styleframe S1, "The walk": the cold open (narration 0.1 to 24 s).

"Nine and a half years. Not to pay off a house. Just to save the down payment. ... For 1970, the same model gives
five point four years."

The down-payment clock as a distance. Each paving stone on the front walk is one year of the model's saving, so the
door of 2025 stands nine and a half stones from the gate. A card door frame stands where the door stood in 1970.

    python3 s1_the_walk.py OUT.png
"""
import math
import sys

import numpy as np
import skia
from PIL import Image

from dio import Dio, Rng, Tree, poly, tree_on
import rd

TEAL = rd.LAMP_2025_LIN
GOLD = rd.LAMP_1970_LIN
CREAM = (1.0, 0.86, 0.62)
P = 1.7                      # metres of walk per year
Z0 = 2.3                     # where the first stone starts
ZD = Z0 + 9.5 * P            # the door of 2025
Z70 = Z0 + 5.4 * P           # where the door stood in 1970


def grad(pts, stops):
    cols = [skia.Color4f(*[max(0.0, min(1.0, v)) ** (1 / 2.2) for v in c], 1.0).toColor() for _, c in stops]
    return skia.GradientShader.MakeLinear(points=pts, colors=cols, positions=[p for p, _ in stops])


def radial(cx, cy, r, stops):
    cols = [skia.Color4f(*[max(0.0, min(1.0, v)) ** (1 / 2.2) for v in c], 1.0).toColor() for _, c in stops]
    return skia.GradientShader.MakeRadial(center=(cx, cy), radius=r, colors=cols, positions=[p for p, _ in stops])


def on_plane(path, w, h, dst):
    """Map a path drawn in a w x h box onto the screen quad dst (tl, tr, br, bl)."""
    m = skia.Matrix()
    m.setPolyToPoly([skia.Point(0, 0), skia.Point(w, 0), skia.Point(w, h), skia.Point(0, h)], [skia.Point(*q) for q in dst])
    out = skia.Path()
    path.transform(m, out)
    return out


def figure_back(d, x, z, h, kind, lean=0.0):
    """A jointed card figure seen from behind. Returns [(path, colour255, edge)] back to front, and brads."""
    s = d.scale(z)
    bx, by = d.proj(x, 0, z)

    def pt(u, v):
        return bx + (u + lean * v) * s, by - v * s

    def shape(pts):
        return poly([pt(*q) for q in pts])

    k = h / 1.80
    parts, brads = [], []
    if kind == 'man':
        coat, legs, skin, hair = (38, 52, 62), (24, 30, 38), (120, 92, 74), (20, 18, 18)
        for sx in (-1, 1):
            parts.append((shape([(sx * 0.03 * k, 0.92 * k), (sx * 0.20 * k, 0.92 * k), (sx * 0.19 * k, 0.07 * k), (sx * 0.06 * k, 0.07 * k)]), legs))
            parts.append((shape([(sx * 0.04 * k, 0.08 * k), (sx * 0.21 * k, 0.08 * k), (sx * 0.23 * k, 0.0), (sx * 0.04 * k, 0.0)]), (16, 14, 14)))
        parts.append((shape([(-0.25 * k, 1.50 * k), (0.25 * k, 1.50 * k), (0.27 * k, 1.40 * k), (0.235 * k, 0.86 * k), (-0.235 * k, 0.86 * k), (-0.27 * k, 1.40 * k)]), coat))
        for sx in (-1, 1):
            parts.append((shape([(sx * 0.22 * k, 1.47 * k), (sx * 0.33 * k, 1.42 * k), (sx * 0.345 * k, 0.86 * k), (sx * 0.25 * k, 0.86 * k)]), tuple(int(c * 0.86) for c in coat)))
            parts.append((shape([(sx * 0.255 * k, 0.88 * k), (sx * 0.34 * k, 0.88 * k), (sx * 0.33 * k, 0.77 * k), (sx * 0.265 * k, 0.77 * k)]), skin))
            brads.append(pt(sx * 0.275 * k, 1.42 * k))
        parts.append((shape([(-0.055 * k, 1.58 * k), (0.055 * k, 1.58 * k), (0.07 * k, 1.49 * k), (-0.07 * k, 1.49 * k)]), skin))
        head = skia.Path()
        cx, cy = pt(0.0, 1.685 * k)
        head.addOval(skia.Rect.MakeXYWH(cx - 0.098 * k * s, cy - 0.118 * k * s, 0.196 * k * s, 0.236 * k * s))
        parts.append((head, hair))
        ear = skia.Path()
        for sx in (-1, 1):
            ex, ey = pt(sx * 0.10 * k, 1.66 * k)
            ear.addOval(skia.Rect.MakeXYWH(ex - 0.016 * k * s, ey - 0.03 * k * s, 0.032 * k * s, 0.06 * k * s))
        parts.insert(len(parts) - 1, (ear, skin))
    else:
        coat, legs, skin, hair = (98, 44, 34), (30, 26, 30), (126, 96, 78), (46, 26, 16)
        for sx in (-1, 1):
            parts.append((shape([(sx * 0.03 * k, 0.60 * k), (sx * 0.125 * k, 0.60 * k), (sx * 0.105 * k, 0.07 * k), (sx * 0.04 * k, 0.07 * k)]), legs))
            parts.append((shape([(sx * 0.03 * k, 0.075 * k), (sx * 0.12 * k, 0.075 * k), (sx * 0.13 * k, 0.0), (sx * 0.03 * k, 0.0)]), (20, 14, 14)))
        parts.append((shape([(-0.205 * k, 1.50 * k), (0.205 * k, 1.50 * k), (0.215 * k, 1.36 * k), (0.185 * k, 1.12 * k), (0.30 * k, 0.56 * k), (-0.30 * k, 0.56 * k), (-0.185 * k, 1.12 * k), (-0.215 * k, 1.36 * k)]), coat))
        parts.append((shape([(-0.20 * k, 1.13 * k), (0.20 * k, 1.13 * k), (0.205 * k, 1.085 * k), (-0.205 * k, 1.085 * k)]), tuple(int(c * 0.6) for c in coat)))
        for sx in (-1, 1):
            parts.append((shape([(sx * 0.18 * k, 1.47 * k), (sx * 0.275 * k, 1.42 * k), (sx * 0.30 * k, 0.90 * k), (sx * 0.22 * k, 0.90 * k)]), tuple(int(c * 0.84) for c in coat)))
            parts.append((shape([(sx * 0.225 * k, 0.92 * k), (sx * 0.295 * k, 0.92 * k), (sx * 0.285 * k, 0.82 * k), (sx * 0.235 * k, 0.82 * k)]), skin))
            brads.append(pt(sx * 0.228 * k, 1.42 * k))
        parts.append((shape([(-0.045 * k, 1.58 * k), (0.045 * k, 1.58 * k), (0.055 * k, 1.49 * k), (-0.055 * k, 1.49 * k)]), skin))
        hd = skia.Path()
        cx, cy = pt(0.0, 1.69 * k)
        hd.addOval(skia.Rect.MakeXYWH(cx - 0.10 * k * s, cy - 0.118 * k * s, 0.20 * k * s, 0.236 * k * s))
        bob = shape([(-0.115 * k, 1.72 * k), (0.115 * k, 1.72 * k), (0.135 * k, 1.50 * k), (0.05 * k, 1.455 * k), (-0.05 * k, 1.455 * k), (-0.135 * k, 1.50 * k)])
        parts.append((bob, hair))
        parts.append((hd, hair))
        parts.append((shape([(0.17 * k, 1.47 * k), (0.215 * k, 1.47 * k), (0.31 * k, 0.98 * k), (0.265 * k, 0.98 * k)]), (58, 40, 26)))      # bag strap
        parts.append((shape([(0.20 * k, 1.02 * k), (0.40 * k, 1.02 * k), (0.41 * k, 0.76 * k), (0.21 * k, 0.76 * k)]), (72, 50, 32)))        # bag
    return parts, brads


def build(out):
    d = Dio(rd.W, rd.H, f=0.80, eye=(-4.5, 5.6, -12.0), horizon=0.30, shift=-380)
    W, H, k = d.W, d.H, d.k
    hy = d.hy
    rng = Rng(7)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)

    # ---- sky: the hour before sunrise, in the colour of 2025 ------------------------------------------------------
    def sky(c):
        p = skia.Paint()
        p.setShader(grad([(0, 0), (0, hy + 30 * k)], [(0.0, (0.003, 0.012, 0.034)), (0.40, (0.008, 0.042, 0.085)), (0.78, (0.030, 0.165, 0.205)), (1.0, (0.11, 0.42, 0.40))]))
        c.drawRect(skia.Rect.MakeWH(W, hy + 40 * k), p)
    d.glow(sky)

    def dawn(c):
        p = skia.Paint()
        p.setShader(radial(W * 0.50, hy + 10 * k, 1000 * k, [(0.0, (0.34, 0.74, 0.60)), (0.30, (0.08, 0.24, 0.22)), (1.0, (0, 0, 0))]))
        c.drawRect(skia.Rect.MakeWH(W, hy + 40 * k), p)
    d.glow(dawn, gain=1.0)

    def stars(c):
        p = skia.Paint(AntiAlias=True)
        for _ in range(260):
            x, y = rng.u(0, W), rng.u(0, hy * 0.80)
            v = rng.u(0.15, 0.9) * (1 - y / hy) ** 0.8
            p.setColor4f(skia.Color4f(v, v, v * 0.95, 1))
            c.drawCircle(x, y, rng.u(0.7, 1.8) * k, p)
    d.glow(stars, blur=0.6 * k, gain=0.6)

    def clouds(c):                                               # torn strips of tissue lying across the dawn
        p = d.paper((60, 112, 120), tile_px=520, rough=1.8 * k, seed=3)
        for (cx, cy, w, h) in [(0.20, 0.150, 0.42, 0.010), (0.72, 0.105, 0.50, 0.012), (0.46, 0.215, 0.36, 0.008), (0.93, 0.225, 0.30, 0.008), (0.05, 0.245, 0.26, 0.007)]:
            c.drawOval(skia.Rect.MakeXYWH((cx - w / 2) * W, cy * H, w * W, h * H * 2.2), p)
    d.sheet(clouds, blur=4 * k, light=0.50)

    # ---- far land ---------------------------------------------------------------------------------------------------
    def hills(c):
        pts = [(0, hy + 20 * k)]
        for i in range(0, 65):
            pts.append((i / 64 * W, hy - (30 + 22 * math.sin(i * 0.37) + 12 * math.sin(i * 0.93 + 1)) * k))
        pts.append((W, hy + 20 * k))
        c.drawPath(poly(pts), d.paper((20, 50, 58), tile_px=600))
    d.sheet(hills, blur=2.0 * k, light=0.85)

    def town(c):
        p = skia.Paint(AntiAlias=True)
        for _ in range(90):
            x, y = rng.u(0, W), hy - rng.u(-2, 26) * k
            v = rng.u(0.3, 1.0)
            p.setColor4f(skia.Color4f(v, v * 0.82, v * 0.5, 1))
            c.drawRect(skia.Rect.MakeXYWH(x, y, 3.0 * k, 2.2 * k), p)
    d.glow(town, blur=0.9 * k, gain=0.8)
    d.veil((0.05, 0.20, 0.19), 0.20, hy - 150 * k, hy + 6 * k)

    FAR = [Tree(-31, 12, 1, spread=1.05, leaf=0.30, density=2.2), Tree(-21.5, 10.5, 2, leaf=0.28, density=2.2), Tree(-12.5, 13, 3, spread=1.1, leaf=0.30, density=2.4), Tree(13.0, 12.5, 4, spread=1.05, leaf=0.30, density=2.4),
           Tree(22, 14, 5, leaf=0.30, density=2.2), Tree(31, 11, 6, leaf=0.28, density=2.2), Tree(-41, 13, 8, leaf=0.30, density=2.0), Tree(40, 12, 9, leaf=0.30, density=2.0), Tree(50, 13, 10, leaf=0.30, density=2.0)]

    def far_trees(c):
        for T in FAR:
            tr, lv = tree_on(d, T, ZD + 14)
            c.drawPath(tr, d.paper((8, 20, 24)))
            c.drawPath(lv, d.paper((10, 30, 34), tile_px=300))
    d.sheet(far_trees, blur=1.3 * k, light=0.8)
    d.veil((0.04, 0.17, 0.16), 0.12, hy - 60 * k, hy + 30 * k)

    # ---- the lawn: one sheet from the horizon to the lens -------------------------------------------------------------------
    dxp, dyp = d.proj(0, 0, ZD - 1.2)
    pool = np.exp(-(((xx - dxp) / (300 * k)) ** 2 + ((yy - dyp) / (64 * k)) ** 2))
    depth = np.clip((yy - hy) / (H - hy), 0, 1)                      # 0 at the horizon, 1 at the lens
    lawn_light = 0.20 + 0.62 * (1 - depth) ** 1.7

    def lawn(c):
        c.drawRect(skia.Rect.MakeLTRB(0, hy - 2 * k, W, H), d.paper((34, 82, 66), tile_px=380))
        p = d.flat((0.0, 0.0, 0.0), 0.085, stroke=5.0 * k)              # mown stripes, in perspective
        for xs in np.arange(-60, 60.1, 2.2):
            a, b = d.proj(xs, 0, -11.0), d.proj(xs, 0, ZD + 30)
            c.drawLine(*a, *b, p)
    d.sheet(lawn, light=lawn_light)

    def long_shadows(c):                                                # the trees stand against the dawn: their shadows reach the gate
        p = d.flat((0, 0, 0), 0.34)
        for (x, wd) in [(-12.5, 3.4), (13.0, 3.2), (-21.5, 2.6), (22.0, 3.0)]:
            c.drawPath(d.quad([(x - wd / 2, 0, ZD + 12), (x + wd / 2, 0, ZD + 12), (x * 1.7 + wd * 1.6, 0, -8), (x * 1.7 - wd * 1.6, 0, -8)]), p)
    d.sheet(long_shadows, blur=20 * k)
    d.L += pool[..., None] * np.asarray((0.20, 0.125, 0.05), np.float32)

    # ---- neighbours along the street, dim ------------------------------------------------------------------------------------
    def neighbour(c, x0, w, seed):
        z = ZD + 0.8
        P_ = lambda x, y: d.proj(x0 + x, y, z)
        c.drawPath(poly([P_(-w * 0.18, 3.6), P_(-w * 0.10, 3.6), P_(-w * 0.10, 5.2), P_(-w * 0.18, 5.2)]), d.paper((40, 34, 34)))
        c.drawPath(poly([P_(-w / 2, 0), P_(w / 2, 0), P_(w / 2, 2.9), P_(-w / 2, 2.9)]), d.paper((96, 124, 126), tile_px=340))
        for i in range(1, 15):
            c.drawLine(*P_(-w / 2, 2.9 * i / 15), *P_(w / 2, 2.9 * i / 15), d.flat((0, 0, 0), 0.16, stroke=0.9 * k))
        rf = poly([P_(-w / 2 - 0.4, 2.82), P_(w / 2 + 0.4, 2.82), P_(w / 2 - 0.5, 4.6), P_(-w / 2 + 0.5, 4.6)])
        c.drawPath(rf, d.paper((16, 24, 32), tile_px=300))
        d.edge(c, rf, rgb255=(170, 236, 226), a=0.45)
        gx = w * (0.18 if seed % 2 else -0.2)
        gb = poly([P_(gx - 1.7, 2.8), P_(gx + 1.7, 2.8), P_(gx, 4.1)])
        c.drawPath(gb, d.paper((16, 24, 32), tile_px=300))
        c.drawPath(poly([P_(gx - 1.45, 2.8), P_(gx + 1.45, 2.8), P_(gx, 3.9)]), d.paper((104, 132, 132), tile_px=340))
        c.drawPath(poly([P_(gx - 0.45, 0.1), P_(gx + 0.45, 0.1), P_(gx + 0.45, 2.2), P_(gx - 0.45, 2.2)]), d.paper((30, 44, 50)))
    NB = [(-17.0, 8.6, 1), (-29.5, 9.4, 2), (17.5, 9.0, 3), (30.0, 8.4, 4), (42.0, 9.2, 5)]
    d.sheet(lambda c: [neighbour(c, x0, w, sd) for x0, w, sd in NB], blur=0.9 * k, shadow=(0, 8 * k, 12 * k, 0.4), light=0.20)

    def neighbour_lamps(c):
        p = skia.Paint(AntiAlias=True)
        p.setColor4f(skia.Color4f(1, 0.84, 0.58, 1))
        for (x0, wx, lit) in [(-17.0, 2.6, 1), (-29.5, -2.4, 1), (17.5, -2.7, 1), (30.0, 2.3, 0), (42.0, -2.5, 1)]:
            if not lit:
                continue
            for i in range(2):
                for j in range(2):
                    a_, b_ = d.proj(x0 + wx - 0.60 + i * 0.62, 1.02 + j * 0.62 + 0.58, ZD + 0.8), d.proj(x0 + wx - 0.60 + i * 0.62 + 0.58, 1.02 + j * 0.62, ZD + 0.8)
                    c.drawRect(skia.Rect.MakeLTRB(a_[0], a_[1], b_[0], b_[1]), p)
    d.glow(neighbour_lamps, blur=0.8 * k, gain=0.85)
    d.glow(neighbour_lamps, blur=14 * k, gain=0.25)

    YARD = [(Tree(-8.6, 9.2, 11, spread=1.05, leaf=0.24, density=2.6), ZD + 3.0), (Tree(9.6, 8.4, 12, spread=1.0, leaf=0.24, density=2.6), ZD + 2.2)]

    def yard_trees(c):
        for T, z in YARD:
            tr, lv = tree_on(d, T, z)
            c.drawPath(tr, d.paper((9, 13, 15)))
            c.drawPath(lv, d.paper((9, 34, 32), tile_px=260))
    d.sheet(yard_trees, blur=0.8 * k, shadow=(6 * k, 8 * k, 10 * k, 0.3), light=0.75)

    # ---- the house of 2025, at the end of nine and a half stones ----------------------------------------------------------------
    Hs = lambda x, y: d.proj(x, y, ZD)
    s = d.scale(ZD)
    wall = poly([Hs(-4.6, 0), Hs(4.6, 0), Hs(4.6, 2.9), Hs(-4.6, 2.9)])
    roof = poly([Hs(-5.0, 2.82), Hs(5.0, 2.82), Hs(4.25, 4.75), Hs(-4.25, 4.75)])
    gable = poly([Hs(-2.05, 2.78), Hs(2.05, 2.78), Hs(0, 4.28)])
    gable_face = poly([Hs(-1.78, 2.78), Hs(1.78, 2.78), Hs(0, 4.06)])
    chimney = poly([Hs(2.7, 4.3), Hs(3.35, 4.3), Hs(3.35, 5.45), Hs(2.7, 5.45)])
    porch = poly([Hs(-1.95, 0), Hs(1.95, 0), Hs(1.95, 0.26), Hs(-1.95, 0.26)])
    step = poly([Hs(-0.95, 0), Hs(0.95, 0), Hs(0.95, 0.13), Hs(-0.95, 0.13)])
    hx, hyc = Hs(0, 1.6)
    porch_light = 0.30 + 1.25 * np.exp(-(((xx - hx) / (2.1 * s)) ** 2 + ((yy - hyc) / (1.9 * s)) ** 2))

    def house(c):
        c.drawPath(chimney, d.paper((70, 52, 46)))
        c.drawPath(roof, d.paper((20, 30, 40), tile_px=300))
        pl = d.flat((0, 0, 0), 0.25, stroke=1.0 * k)
        for i in range(1, 9):
            y = 2.82 + (4.75 - 2.82) * i / 9
            xl = 5.0 - (5.0 - 4.25) * i / 9
            c.drawLine(*Hs(-xl, y), *Hs(xl, y), pl)
        d.edge(c, roof, rgb255=(170, 236, 226), a=0.55)
        c.drawPath(wall, d.paper((150, 176, 172), tile_px=340))
        for i in range(1, 15):                                                   # clapboard
            y = 2.9 * i / 15
            c.drawLine(*Hs(-4.6, y), *Hs(4.6, y), d.flat((0, 0, 0), 0.16, stroke=0.9 * k))
        for sx in (-1, 1):                                                       # shutters
            for xs in (2.12, 3.72):
                x = sx * xs
                c.drawPath(poly([Hs(x - 0.17, 0.98), Hs(x + 0.17, 0.98), Hs(x + 0.17, 2.27), Hs(x - 0.17, 2.27)]), d.paper((22, 44, 52)))
        c.drawPath(gable, d.paper((20, 30, 40), tile_px=300))
        c.drawPath(gable_face, d.paper((158, 184, 178), tile_px=340))
        d.edge(c, gable, rgb255=(170, 236, 226), a=0.5)
        for sx in (-1, 1):                                                       # porch posts
            c.drawPath(poly([Hs(sx * 1.62 - 0.07, 0.26), Hs(sx * 1.62 + 0.07, 0.26), Hs(sx * 1.62 + 0.07, 2.78), Hs(sx * 1.62 - 0.07, 2.78)]), d.paper((196, 214, 206)))
        c.drawPath(porch, d.paper((120, 140, 136)))
        c.drawPath(step, d.paper((150, 168, 160)))
        c.drawPath(poly([Hs(-0.92, 0.26), Hs(0.92, 0.26), Hs(0.92, 2.62), Hs(-0.92, 2.62)]), d.paper((214, 226, 216)))
        c.drawPath(poly([Hs(-0.47, 0.26), Hs(0.47, 0.26), Hs(0.47, 2.30), Hs(-0.47, 2.30)]), d.paper((150, 44, 30)))
        pp = d.flat((0, 0, 0), 0.32, stroke=1.0 * k)
        for (x0, y0, x1, y1) in [(-0.36, 1.45, -0.06, 2.16), (0.06, 1.45, 0.36, 2.16), (-0.36, 0.42, -0.06, 1.30), (0.06, 0.42, 0.36, 1.30)]:
            a, b = Hs(x0, y1), Hs(x1, y0)
            c.drawRect(skia.Rect.MakeLTRB(a[0], a[1], b[0], b[1]), pp)
    d.sheet(house, shadow=(0, 10 * k, 14 * k, 0.5), light=porch_light)

    def house_lamps(c):
        p = skia.Paint(AntiAlias=True)
        p.setColor4f(skia.Color4f(1.0, 0.84, 0.56, 1))
        for sx in (-1, 1):                                                       # windows, four panes
            for i in range(2):
                for j in range(2):
                    x0 = sx * 2.92 - 0.60 + i * 0.62
                    y0 = 1.02 + j * 0.62
                    a, b = Hs(x0, y0 + 0.58), Hs(x0 + 0.58, y0)
                    c.drawRect(skia.Rect.MakeLTRB(a[0], a[1], b[0], b[1]), p)
        for xs in (-0.80, 0.56):                                                 # sidelights
            for j in range(3):
                a, b = Hs(xs, 0.50 + j * 0.60 + 0.52), Hs(xs + 0.24, 0.50 + j * 0.60)
                c.drawRect(skia.Rect.MakeLTRB(a[0], a[1], b[0], b[1]), p)
        fan = skia.Path()                                                         # the fanlight over the door
        cx, cy = Hs(0, 2.34)
        fan.moveTo(cx - 0.47 * s, cy)
        fan.arcTo(skia.Rect.MakeLTRB(cx - 0.47 * s, cy - 0.24 * s, cx + 0.47 * s, cy + 0.24 * s), 180, 180, False)
        fan.close()
        c.drawPath(fan, p)
    d.glow(house_lamps, blur=0.7 * k, gain=2.3)
    d.glow(house_lamps, blur=16 * k, gain=0.55)
    d.glow(lambda c: c.drawCircle(*Hs(0, 2.86), 0.07 * s, d.flat((1.0, 0.9, 0.7))), blur=1.5 * k, gain=5.0)
    d.glow(lambda c: c.drawCircle(*Hs(0, 2.86), 0.16 * s, d.flat((1.0, 0.86, 0.62))), blur=30 * k, gain=3.0)

    def window_spill(c):                                                         # window light lying on the lawn
        p = skia.Paint(AntiAlias=True)
        p.setColor4f(skia.Color4f(1, 0.80, 0.50, 1))
        for sx in (-1, 1):
            c.drawPath(d.quad([(sx * 2.92 - 0.62, 0, ZD - 0.15), (sx * 2.92 + 0.62, 0, ZD - 0.15), (sx * 3.5 + 1.2, 0, ZD - 5.0), (sx * 3.5 - 1.2, 0, ZD - 5.0)]), p)
    d.glow(window_spill, blur=10 * k, gain=0.16)

    def shrubs(c):
        r2 = Rng(31)
        p = d.paper((12, 44, 38), tile_px=220, rough=1.0 * k, seed=4)
        for sx in (-1, 1):
            for xb in np.arange(1.5, 4.6, 0.40):
                cx, cy = d.proj(sx * xb, 0.30 + 0.22 * r2.u(), ZD - 0.35)
                c.drawCircle(cx, cy, (0.34 + 0.16 * r2.u()) * s, p)
    d.sheet(shrubs, shadow=(0, 5 * k, 7 * k, 0.45), light=0.55)

    # ---- the walk: one stone a year ------------------------------------------------------------------------------------------
    stones = [(i + 1, Z0 + i * P + 0.14, Z0 + (i + 1) * P - 0.14, str(i + 1)) for i in range(9)] + [(9.5, Z0 + 9 * P + 0.14, ZD - 0.20, '½')]
    hw = 0.80
    for n, za, zb, lab in reversed(stones):
        q = [d.proj(-hw, 0, zb), d.proj(hw, 0, zb), d.proj(hw, 0, za), d.proj(-hw, 0, za)]
        path = poly(q)
        warm = math.exp(-((ZD - zb) / 3.0) ** 2)
        far = (zb - Z0) / (ZD - Z0)
        d.sheet(lambda c: (c.drawPath(path, d.paper((176, 192, 182), tile_px=300, seed=int(n * 2))), d.edge(c, path, rgb255=(200, 248, 238), a=0.6)),
                shadow=(4 * k, 6 * k, 5 * k, 0.55), light=0.20 + 0.18 * far + 0.16 * warm)
        cap = (zb - za) * 0.52 * 100
        tp, tw = d.text(lab, hw * 100, 0, cap, font='Fraunces-600.ttf', wght=None)
        m = skia.Matrix()
        m.setTranslate(0, (zb - za) * 100 * 0.5 + cap * 0.5)
        tp.transform(m)
        num = on_plane(tp, 2 * hw * 100, (zb - za) * 100, q)
        d.glow(lambda c: c.drawPath(num, d.flat(TEAL)), blur=0.45 * k, gain=1.25 + 1.3 * warm)
        d.glow(lambda c: c.drawPath(num, d.flat(TEAL)), blur=8 * k, gain=0.40)

    # mist lying on the far half of the lawn
    d.veil((0.045, 0.16, 0.15), 0.085, d.proj(0, 0, ZD + 6)[1], d.proj(0, 0, 9)[1])

    # ---- where the door stood in 1970: a card door frame on the walk, five point four stones out ---------------------------------
    G = lambda x, y: d.proj(x, y, Z70)
    s70 = d.scale(Z70)
    fr_o = poly([G(-0.70, 0), G(0.70, 0), G(0.70, 2.50), G(-0.70, 2.50)])
    fr_i = poly([G(-0.52, 0), G(0.52, 0), G(0.52, 2.32), G(-0.52, 2.32)])
    frame = skia.Op(fr_o, fr_i, skia.PathOp.kDifference_PathOp)
    foot = poly([G(-1.0, 0), G(1.0, 0), G(1.0, 0.08), G(-1.0, 0.08)])
    pcx, pcy = G(5.5, 3.50)                                                      # its placard hangs on threads, as in the showcase
    pw, ph = 3.45 * s70, 1.28 * s70
    plac = skia.Path()
    plac.addRoundRect(skia.Rect.MakeXYWH(pcx - pw / 2, pcy - ph / 2, pw, ph), 5 * k, 5 * k)

    def frame70(c):
        th = d.flat((0.50, 0.42, 0.20), 0.9, stroke=1.6 * k)
        for sx in (-0.42, 0.42):
            c.drawLine(pcx + sx * pw, pcy - ph / 2, pcx + sx * pw * 0.96, -10, th)
        c.drawLine(pcx - pw / 2, pcy, *G(0.70, 2.20), th)
        c.drawPath(plac, d.paper((40, 36, 24)))
        d.edge(c, plac, rgb255=(255, 236, 170), a=0.6)
        c.drawPath(foot, d.paper((92, 84, 50)))
        c.drawPath(frame, d.paper((168, 146, 62), tile_px=260))
        d.edge(c, frame, rgb255=(255, 240, 180), a=0.9)
    d.sheet(frame70, shadow=(5 * k, 8 * k, 7 * k, 0.5), light=0.95)

    def frame70_lamps(c):
        c.drawPath(fr_i, d.flat(GOLD, 1, stroke=2.6 * k))
        t1, _ = d.text('1970', pcx, pcy - 0.06 * s70, 0.45 * s70, font='Fraunces-600.ttf', wght=None)
        t2, _ = d.text('5.4 YEARS', pcx, pcy + 0.45 * s70, 0.245 * s70, font='Inter-SemiBold.otf', wght=None, track=0.12)
        c.drawPath(t1, d.flat(GOLD))
        c.drawPath(t2, d.flat(GOLD))
    d.glow(frame70_lamps, blur=0.45 * k, gain=1.3)
    d.glow(frame70_lamps, blur=12 * k, gain=0.45)

    # ---- the gate -----------------------------------------------------------------------------------------------------------
    ZF = 1.5
    F = lambda x, y: d.proj(x, y, ZF)

    def fence(c):
        p = d.paper((150, 172, 166), tile_px=300)
        for sx in (-1, 1):
            c.drawPath(poly([F(sx * 1.75, 0.28), F(sx * 30, 0.28), F(sx * 30, 0.37), F(sx * 1.75, 0.37)]), p)
            c.drawPath(poly([F(sx * 1.75, 0.66), F(sx * 30, 0.66), F(sx * 30, 0.75), F(sx * 1.75, 0.75)]), p)
            for i in range(0, 112):
                x = sx * (1.96 + i * 0.25)
                pk = poly([F(x - 0.075, 0), F(x + 0.075, 0), F(x + 0.075, 0.86), F(x, 0.96), F(x - 0.075, 0.86)])
                c.drawPath(pk, p)
                d.edge(c, pk, rgb255=(190, 250, 240), width=1.0, a=0.55)
            post = poly([F(sx * 1.70 - 0.11, 0), F(sx * 1.70 + 0.11, 0), F(sx * 1.70 + 0.11, 1.20), F(sx * 1.70, 1.32), F(sx * 1.70 - 0.11, 1.20)])
            c.drawPath(post, p)
            d.edge(c, post, rgb255=(190, 250, 240), a=0.7)
    d.sheet(fence, shadow=(0, 12 * k, 10 * k, 0.55), light=0.115)

    def mailbox(c):
        M = lambda x, y: d.proj(2.62 + x, y, 1.1)
        sm = d.scale(1.1)
        c.drawPath(poly([M(-0.05, 0), M(0.05, 0), M(0.05, 1.05), M(-0.05, 1.05)]), d.paper((60, 50, 44)))
        box = skia.Path()
        x0, y0 = M(-0.30, 1.36)
        box.addRoundRect(skia.Rect.MakeXYWH(x0, y0, 0.60 * sm, 0.32 * sm), [0.15 * sm, 0.15 * sm, 0.15 * sm, 0.15 * sm, 0, 0, 0, 0])
        c.drawPath(box, d.paper((70, 86, 90), tile_px=240))
        d.edge(c, box, rgb255=(190, 250, 240), a=0.7)
        c.drawPath(poly([M(0.16, 1.20), M(0.19, 1.20), M(0.19, 1.50), M(0.16, 1.50)]), d.paper((170, 50, 36)))
        c.drawPath(poly([M(0.19, 1.40), M(0.31, 1.40), M(0.31, 1.50), M(0.19, 1.50)]), d.paper((170, 50, 36)))
    d.sheet(mailbox, shadow=(0, 10 * k, 9 * k, 0.5), light=0.30)

    # ---- the buyers, outside the gate ----------------------------------------------------------------------------------------------
    for (x, h, kind, lean) in [(-3.30, 1.66, 'woman', 0.014), (-4.00, 1.81, 'man', -0.010)]:
        parts, brads = figure_back(d, x, 0.85, h, kind, lean)

        def fig(c, parts=parts, brads=brads):
            for path, colr in parts:
                c.drawPath(path, d.paper(colr, tile_px=200))
                d.edge(c, path, rgb255=(170, 244, 232), width=1.1, a=0.55)
            for bx_, by_ in brads:
                c.drawCircle(bx_, by_, 2.4 * k, d.flat((0.30, 0.24, 0.10)))
        d.sheet(fig, shadow=(0, 12 * k, 12 * k, 0.55), light=0.50)

    # ---- the clock: a yard sign at the gate ---------------------------------------------------------------------------------------
    ZS = 1.0
    U = 1.32
    C = lambda x, y: d.proj(x, y, ZS)
    sc = d.scale(ZS)
    cx0, top = 3.62, 3.42
    bx0, by0 = C(cx0 - 0.95 * U, top)
    bx1, by1 = C(cx0 + 0.95 * U, top - 1.26 * U)
    sc = sc * U
    board = skia.Path()
    board.addRoundRect(skia.Rect.MakeLTRB(bx0, by0, bx1, by1), 7 * k, 7 * k)
    flaps = []
    for i, ch in enumerate(['9', '.', '5']):
        fw = (0.50 if ch != '.' else 0.20) * sc
        fx = (bx0 + bx1) / 2 + [-0.66, -0.10, 0.16][i] * sc
        flaps.append((ch, skia.Rect.MakeXYWH(fx, by0 + 0.30 * sc, fw, 0.64 * sc)))

    def clock(c):
        pst = d.paper((150, 172, 166), tile_px=300)
        post = poly([C(cx0 + 1.50, 0), C(cx0 + 1.66, 0), C(cx0 + 1.66, top + 0.46), C(cx0 + 1.50, top + 0.46)])
        arm = poly([C(cx0 - 1.38, top + 0.24), C(cx0 + 1.66, top + 0.24), C(cx0 + 1.66, top + 0.37), C(cx0 - 1.38, top + 0.37)])
        c.drawPath(post, pst)
        c.drawPath(arm, pst)
        d.edge(c, post, rgb255=(190, 250, 240), a=0.6)
        d.edge(c, arm, rgb255=(190, 250, 240), a=0.6)
        ch_ = d.flat((0.35, 0.40, 0.38), 1, stroke=2.2 * k)
        for sx in (-0.92, 0.92):
            c.drawLine(*C(cx0 + sx, top + 0.24), *C(cx0 + sx, top), ch_)
        c.drawPath(board, d.paper((44, 54, 56), tile_px=260))
        d.edge(c, board, rgb255=(190, 250, 240), a=0.55)
        for ch, r in flaps:
            fp = skia.Path()
            fp.addRoundRect(r, 4 * k, 4 * k)
            c.drawPath(fp, d.paper((10, 12, 13)))
    d.sheet(clock, shadow=(0, 14 * k, 12 * k, 0.5), light=0.34)

    def clock_lamps(c):
        for ch, r in flaps:
            tp, _ = d.text(ch, r.centerX(), r.centerY() + 0.20 * sc, 0.40 * sc, font='BigShouldersStencil-VF.ttf', wght=800)
            c.drawPath(tp, d.flat(TEAL))
            c.drawLine(r.left(), r.centerY(), r.right(), r.centerY(), d.flat((0.0, 0.0, 0.0), 1, stroke=2.2 * k))
        t1, _ = d.text('DOWN-PAYMENT CLOCK', (bx0 + bx1) / 2, by0 + 0.20 * sc, 0.078 * sc, font='Inter-SemiBold.otf', wght=None, track=0.14)
        t2, _ = d.text('YEARS  ·  2025', (bx0 + bx1) / 2, by1 - 0.10 * sc, 0.090 * sc, font='Inter-SemiBold.otf', wght=None, track=0.16)
        c.drawPath(t1, d.flat((0.62, 0.70, 0.66)))
        c.drawPath(t2, d.flat(TEAL))
    d.glow(clock_lamps, blur=0.45 * k, gain=1.25)
    d.glow(clock_lamps, blur=12 * k, gain=0.32)

    # ---- leaves close to the lens ------------------------------------------------------------------------------------------------
    def branch(c):
        r3 = Rng(5)
        p = d.paper((4, 10, 10))
        c.drawPath(poly([(0, 30 * k), (820 * k, 120 * k), (830 * k, 134 * k), (0, 84 * k)]), p)
        for _ in range(70):
            u = r3.u()
            x, y = u * 860 * k, 46 * k + u * 84 * k + r3.n(64 * k)
            c.save()
            c.translate(x, y)
            c.rotate(r3.u(-60, 60))
            c.drawOval(skia.Rect.MakeXYWH(-44 * k, -16 * k, 88 * k, 32 * k), p)
            c.restore()
    d.sheet(branch, blur=12 * k, light=1.0)

    img = Image.fromarray(d.develop(bloom=0.70, thresh=0.78, grain=0.014, exposure=1.55))
    img = rd.footer(img, 'MODEL', 'A tenth of median household income a year, toward 20% down on the median new home  ·  Census')
    img.save(out)
    return img


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else rd.OUT + '/S1_the_walk_2560x1440.png'
    im = build(out)
    prev = out.replace('.png', '_preview.jpg')
    im.resize((1600, 900), Image.LANCZOS).save(prev, quality=88)
    print('wrote', out, prev)
