"""The paper world: sky panel, scenery sheets, the house, trees, props. Everything is drawn in metres, y up."""
import math

import numpy as np
import skia

from lightbox import clamp, col, eout, lerp, ramp, spring, ss

# depths of the sheets, metres behind (+) or in front of (-) the action plane
Z_SKY, Z_CLOUD, Z_HILLS, Z_TOWN, Z_TREES, Z_HOUSE, Z_YARD, Z_ACT, Z_NEAR, Z_FRONT = 34.0, 27.0, 20.0, 13.0, 6.0, 3.0, 1.4, 0.0, -3.2, -6.5

# two skies: (height in metres, linear rgb). 1981 is a late gold evening, 2025 a clear blue morning.
SKY_1981 = [(-3, (3.3, 1.75, 0.50)), (1.5, (3.0, 1.35, 0.36)), (5.5, (2.1, 0.66, 0.24)), (10, (1.15, 0.30, 0.24)), (16, (0.46, 0.13, 0.22)), (26, (0.16, 0.05, 0.14))]
SKY_2025 = [(-3, (2.0, 2.9, 2.6)), (1.5, (1.45, 2.50, 2.60)), (5.5, (0.85, 1.80, 2.35)), (10, (0.46, 1.12, 1.92)), (16, (0.27, 0.72, 1.48)), (26, (0.15, 0.44, 1.05))]
SKY_NIGHT = [(-3, (0.19, 0.30, 0.60)), (1.5, (0.13, 0.21, 0.48)), (5.5, (0.075, 0.13, 0.36)), (10, (0.045, 0.075, 0.24)), (16, (0.027, 0.04, 0.15)), (26, (0.015, 0.02, 0.08))]
AMBER = (1.0, 0.54, 0.13)
TEAL = (0.07, 0.88, 0.84)
CREAM = (1.0, 0.90, 0.72)


def _grad(stops, y):
    hs = np.array([s[0] for s in stops], np.float32)
    cs = np.array([s[1] for s in stops], np.float32)
    return np.stack([np.interp(y, hs, cs[:, i]) for i in range(3)], -1).astype(np.float32)


def _reach(xw, yw, a, b):
    """Distance from every point of the panel to the stretch a-b: a disc that moved while the shutter was open."""
    X, Y = xw[None, :], yw[:, None]
    dx, dy = b[0] - a[0], b[1] - a[1]
    d2 = dx * dx + dy * dy
    if d2 < 1e-9:
        return np.sqrt((X - a[0]) ** 2 + (Y - a[1]) ** 2)
    u = np.clip(((X - a[0]) * dx + (Y - a[1]) * dy) / d2, 0, 1)
    return np.sqrt((X - a[0] - u * dx) ** 2 + (Y - a[1] - u * dy) ** 2)


def _exposure(xw, yw, a, b, R, soft=0.06):
    """How long, as a share of the open shutter, a disc of radius R travelling from a to b covers each point."""
    X, Y = xw[None, :], yw[:, None]
    dx, dy = b[0] - a[0], b[1] - a[1]
    Ls = math.sqrt(dx * dx + dy * dy)
    if Ls < 0.02:
        return np.clip((R - np.sqrt((X - a[0]) ** 2 + (Y - a[1]) ** 2)) / soft, 0, 1)
    ux, uy = dx / Ls, dy / Ls
    along = (X - a[0]) * ux + (Y - a[1]) * uy
    across = np.abs(-(X - a[0]) * uy + (Y - a[1]) * ux)
    half = np.sqrt(np.maximum(R * R - across * across, 0))            # half the chord the point cuts through the disc
    cover = np.clip(np.minimum(along + half, Ls) - np.maximum(along - half, 0), 0, None) / Ls
    return cover * np.clip((R - across) / soft, 0, 1)


def sky(stage, cam, era=0.0, night=0.0, sun=(6.6, 1.5), sun_gain=1.0, moon=None, power=1.0, sun_to=None, moon_to=None):
    """The light panel. era 0 = 1981, 1 = 2025; night 0..1 dims it to moonlight. Returns linear light, H x W x 3.

    sun_to, moon_to: where each has got to by the time the shutter closes, if it is moving."""
    W, H = stage.W, stage.H
    s = cam.scale(Z_SKY)
    yw = cam.eye + (H / 2 + cam.sy + cam.rise - np.arange(H, dtype=np.float32)) / s
    xw = cam.cx + (np.arange(W, dtype=np.float32) - W / 2 - cam.sx) / s
    g = _grad(SKY_1981, yw) * (1 - era) + _grad(SKY_2025, yw) * era
    g = g * (1 - night) + _grad(SKY_NIGHT, yw) * night
    L = np.repeat(g[:, None, :], W, 1)
    # the panel is brighter where its lamp sits, behind the low sky
    hot = np.exp(-(((xw[None, :] - sun[0]) / 15.0) ** 2 + ((yw[:, None] - sun[1]) / 7.0) ** 2))
    L *= (0.62 + 0.62 * hot)[..., None]
    above = np.clip((yw - cam.eye + 0.25) / 0.35, 0, 1)[:, None]      # nothing in the sky shows below the horizon
    if sun_gain > 0:
        r = _reach(xw, yw, sun, sun_to or sun)
        disc = _exposure(xw, yw, sun, sun_to or sun, 1.75) * above
        halo = (np.exp(-r / 2.6) * 0.55 + np.exp(-r / 7.0) * 0.22) * (0.35 + 0.65 * above)
        sc = np.array([lerp(7.5, 3.9, era), lerp(4.6, 4.2, era), lerp(1.5, 3.7, era)], np.float32)
        L += (disc[..., None] * sc + halo[..., None] * sc * 0.42) * sun_gain * (1 - night)
    if moon is not None and night > 0:
        r = _reach(xw, yw, moon, moon_to or moon)
        L += ((_exposure(xw, yw, moon, moon_to or moon, 0.9, 0.05) * above)[..., None] * np.array([1.7, 1.9, 2.3], np.float32) + (np.exp(-r / 2.2) * 0.25 * above)[..., None] * np.array([0.5, 0.6, 0.9], np.float32)) * night
    return L * np.float32(power)


# ---- small drawing helpers ------------------------------------------------------------------------------------
def poly(pts, close=True):
    """Closed polygon, always wound the same way as Skia's own rectangles and ovals, so merged shapes never cancel."""
    if close and sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:] + pts[:1])) < 0:
        pts = pts[::-1]
    p = skia.Path()
    p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    if close:
        p.close()
    return p


def smooth(pts, close=True, k=0.5):
    """Catmull-Rom through the points, as cubics. Closed shapes are wound the same way as poly()."""
    if close and sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:] + pts[:1])) < 0:
        pts = pts[::-1]
    n = len(pts)
    p = skia.Path()
    p.moveTo(*pts[0])
    rng = range(n if close else n - 1)
    for i in rng:
        p0, p1, p2, p3 = pts[(i - 1) % n] if (close or i > 0) else pts[0], pts[i], pts[(i + 1) % n], pts[(i + 2) % n] if (close or i + 2 < n) else pts[-1]
        c1 = (p1[0] + (p2[0] - p0[0]) * k / 3, p1[1] + (p2[1] - p0[1]) * k / 3)
        c2 = (p2[0] - (p3[0] - p1[0]) * k / 3, p2[1] - (p3[1] - p1[1]) * k / 3)
        p.cubicTo(c1[0], c1[1], c2[0], c2[1], p2[0], p2[1])
    if close:
        p.close()
    return p


def rect(x0, y0, x1, y1):
    return skia.Rect.MakeLTRB(min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))


class Rng:
    def __init__(self, seed):
        self.r = np.random.default_rng(seed)

    def u(self, a=0.0, b=1.0):
        return float(self.r.uniform(a, b))

    def n(self, s=1.0):
        return float(self.r.normal(0, s))


# ---- trees --------------------------------------------------------------------------------------------------
class Tree:
    """A cut-paper tree: a branching trunk and loose clouds of leaves. Built once, bent by the wind each frame."""

    def __init__(self, x, h, seed, spread=1.0, leaf=0.085, lean=0.0, density=1.0):
        self.x, self.h = x, h
        rng = Rng(seed)
        self.seg = []      # (parent, length, angle offset, width0, width1, depth)
        self.leaves = []   # (segment, along, offset angle, distance, size, phase)

        def grow(parent, length, ang, w, depth):
            i = len(self.seg)
            self.seg.append((parent, length, ang, w, w * 0.68, depth))
            if depth >= 5 or length < 0.16 * h / 5:
                n = int((9 + rng.u(0, 5)) * density)
                for _ in range(n):
                    self.leaves.append((i, rng.u(0.2, 1.15), rng.u(0, 2 * math.pi), abs(rng.n(0.20)) * h / 5, leaf * rng.u(0.7, 1.4), rng.u(0, 6.28)))
                return
            if depth >= 3:
                for _ in range(int(3 * density)):
                    self.leaves.append((i, rng.u(0.3, 1.0), rng.u(0, 2 * math.pi), abs(rng.n(0.16)) * h / 5, leaf * rng.u(0.7, 1.3), rng.u(0, 6.28)))
            kids = 2 if rng.u() < 0.72 else 3
            for k in range(kids):
                a = (rng.u(0.28, 0.62) * spread) * (1 if k % 2 == 0 else -1) + rng.n(0.10)
                if kids == 3 and k == 2:
                    a = rng.n(0.12)
                grow(i, length * rng.u(0.66, 0.80), a, w * 0.68, depth + 1)

        grow(-1, h * 0.30, lean, h * 0.050, 0)

    def paths(self, t, wind=1.0):
        trunk, leaves = skia.Path(), skia.Path()
        base, ang = {}, {}
        for i, (par, ln, a, w0, w1, d) in enumerate(self.seg):
            sway = wind * (0.012 + 0.010 * d) * math.sin(t * (1.1 + 0.23 * d) + i * 0.7 + self.x) + wind * 0.02 * d * math.sin(t * 0.47 + self.x)
            if par < 0:
                bx, by, ba = self.x, 0.0, math.pi / 2 + a + sway * 0.3
            else:
                px, py, pa, pl = base[par]
                bx, by, ba = px + math.cos(pa) * pl, py + math.sin(pa) * pl, ang[par] + a + sway
            base[i] = (bx, by, ba, ln)
            ang[i] = ba
            ex, ey = bx + math.cos(ba) * ln, by + math.sin(ba) * ln
            nx, ny = -math.sin(ba), math.cos(ba)
            trunk.addPath(poly([(bx + nx * w0, by + ny * w0), (ex + nx * w1, ey + ny * w1), (ex - nx * w1, ey - ny * w1), (bx - nx * w0, by - ny * w0)]))
            trunk.addCircle(ex, ey, w1)
        for (i, al, oa, dist, size, ph) in self.leaves:
            bx, by, ba, ln = base[i]
            fl = wind * 0.05 * math.sin(t * 2.6 + ph)
            cx = bx + math.cos(ba) * ln * al + math.cos(oa) * dist + fl * 0.4
            cy = by + math.sin(ba) * ln * al + math.sin(oa) * dist + fl * 0.25
            la = oa + ph + wind * 0.5 * math.sin(t * 3.1 + ph)
            m = skia.Matrix()
            m.setRotate(math.degrees(la))
            m.postTranslate(cx, cy)
            lp = skia.Path()
            lp.moveTo(-size * 1.25, 0)
            lp.quadTo(0, size * 0.85, size * 1.25, 0)
            lp.quadTo(0, -size * 0.85, -size * 1.25, 0)
            leaves.addPath(lp, m)
        return trunk, leaves


def grass(x0, x1, y, seed, t, h=0.22, n_per_m=26, wind=1.0, lean=0.0):
    """A row of cut grass blades standing on y."""
    rng = Rng(seed)
    p = skia.Path()
    n = int((x1 - x0) * n_per_m)
    for i in range(n):
        x = x0 + (x1 - x0) * (i + rng.u()) / n
        hh = h * rng.u(0.45, 1.25) * (1.6 if rng.u() < 0.08 else 1.0)
        w = rng.u(0.012, 0.028)
        a = lean + rng.n(0.22) + wind * 0.16 * math.sin(t * 1.7 + x * 2.3 + rng.u(0, 3))
        tx, ty = x + math.sin(a) * hh, y + math.cos(a) * hh
        mx, my = x + math.sin(a * 0.4) * hh * 0.55, y + hh * 0.55
        p.moveTo(x - w, y - 0.02)
        p.quadTo(mx - w * 0.6, my, tx, ty)
        p.quadTo(mx + w * 0.6, my, x + w, y - 0.02)
        p.close()
    return p


def hills(x0, x1, base, amp, seed, step=0.5, floor=-6.0):
    rng = Rng(seed)
    ph = [rng.u(0, 6.28) for _ in range(4)]
    pts = [(x0, floor)]
    x = x0
    while x <= x1:
        y = base + amp * (0.55 * math.sin(x * 0.11 + ph[0]) + 0.3 * math.sin(x * 0.23 + ph[1]) + 0.15 * math.sin(x * 0.57 + ph[2]))
        pts.append((x, y))
        x += step
    pts.append((x1, floor))
    return poly(pts)


def cloud(cx, cy, w, h, seed):
    rng = Rng(seed)
    p = skia.Path()
    n = 7
    for i in range(n):
        u = i / (n - 1)
        r = h * (0.45 + 0.55 * math.sin(math.pi * u)) * rng.u(0.75, 1.15)
        p.addOval(rect(cx - w / 2 + u * w - r * 1.5, cy - r * 0.55 + rng.n(0.05) * h, cx - w / 2 + u * w + r * 1.5, cy + r * 0.75))
    p.addRect(rect(cx - w / 2, cy - h * 0.42, cx + w / 2, cy))
    return p


def small_house(x, w, h, roof, seed, chimney=True):
    """A neighbour seen far off: a plain gabled outline."""
    rng = Rng(seed)
    p = skia.Path()
    p.addPath(poly([(x, -1), (x, h), (x - 0.25, h), (x + w * rng.u(0.38, 0.62), h + roof), (x + w + 0.25, h), (x + w, h), (x + w, -1)]))
    if chimney:
        cx = x + w * rng.u(0.62, 0.8)
        p.addRect(rect(cx, h, cx + 0.42, h + roof * 0.95))
    return p


def poles(xs, h, t, sag=0.55):
    """Utility poles and the wires between them."""
    p = skia.Path()
    for x in xs:
        p.addRect(rect(x - 0.07, -1, x + 0.07, h))
        p.addRect(rect(x - 0.95, h - 0.55, x + 0.95, h - 0.45))
        p.addRect(rect(x - 0.7, h - 1.05, x + 0.7, h - 0.96))
        for dx in (-0.85, -0.45, 0.45, 0.85):
            p.addRect(rect(x + dx - 0.03, h - 0.45, x + dx + 0.03, h - 0.33))
    w = skia.Path()
    for a, b in zip(xs[:-1], xs[1:]):
        for dx, hh, sg in ((-0.85, h - 0.36, sag), (0.85, h - 0.36, sag * 1.1), (-0.6, h - 0.9, sag * 0.9), (0.6, h - 0.9, sag)):
            sw = 0.03 * math.sin(t * 0.8 + a + dx)
            w.moveTo(a + dx, hh)
            w.quadTo((a + b) / 2 + sw, hh - sg * 2, b + dx, hh)
    return p, w


# ---- papers and lights -----------------------------------------------------------------------------------------
INK = (0.020, 0.013, 0.015)        # the darkest card: action plane, puppets
CARD = (0.015, 0.010, 0.010)       # placards and flags: dense enough that the sun and moon do not show through
WALLP = (0.050, 0.031, 0.028)      # the walls: a brown card that lets a little light through


def era_light(era):
    """The colour of lit lettering for the era: amber in 1981, teal in 2025."""
    return tuple(lerp(a, b, ss(era)) for a, b in zip(AMBER, TEAL))


def lamp(rgb, a=1.0):
    p = skia.Paint(AntiAlias=True)
    p.setColor4f(col(rgb[0] * a, rgb[1] * a, rgb[2] * a))
    return p


def stroke(rgb, width, a=1.0, cap=skia.Paint.kRound_Cap):
    p = lamp(rgb, a)
    p.setStyle(skia.Paint.kStroke_Style)
    p.setStrokeWidth(width)
    p.setStrokeCap(cap)
    return p


def paperline(st, rgb, width):
    p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=width)
    p.setColor4f(col(*rgb))
    p.setStrokeCap(skia.Paint.kRound_Cap)
    return p


# ---- the house -------------------------------------------------------------------------------------------------
class House:
    """A modest cross-gabled house, seen from the street. x0 is its left corner."""

    def __init__(self, x0=7.4):
        self.x0 = x0
        x = x0
        self.bay = (x, x + 3.5)                 # front-gabled bay
        self.wing = (x + 3.5, x + 8.6)          # side-gabled wing with the porch
        self.wall_h, self.bay_top, self.ridge = 3.0, 5.55, 4.55
        self.windows = [  # (x0, y0, x1, y1, columns, rows)
            (x + 0.95, 1.05, x + 2.55, 2.45, 3, 2),
            (x + 5.7, 1.15, x + 6.75, 2.4, 2, 2),
            (x + 7.15, 1.15, x + 8.2, 2.4, 2, 2)]
        self.door = (x + 4.15, 0.28, x + 5.05, 2.35)
        self.attic = (x + 1.75, 3.75, 0.36)

    def outline(self):
        x, (b0, b1), (w0, w1) = self.x0, self.bay, self.wing
        p = skia.Path()
        p.addRect(rect(b0, -1, b1, self.wall_h))
        p.addPath(poly([(b0 - 0.38, self.wall_h - 0.12), ((b0 + b1) / 2, self.bay_top), (b1 + 0.38, self.wall_h - 0.12), (b1 + 0.38, self.wall_h - 0.02), (b0 - 0.38, self.wall_h - 0.02)]))
        p.addRect(rect(w0, -1, w1, self.wall_h - 0.1))
        p.addPath(poly([(w0 - 0.2, self.wall_h - 0.2), (w0 + 0.5, self.ridge), (w1 - 0.35, self.ridge), (w1 + 0.4, self.wall_h - 0.2)]))
        p.addRect(rect(w1 - 1.9, self.ridge - 0.3, w1 - 1.25, self.ridge + 0.95))            # chimney
        p.addRect(rect(w1 - 1.98, self.ridge + 0.95, w1 - 1.17, self.ridge + 1.07))
        # porch: roof, posts, steps
        d0, d1 = self.door[0] - 0.55, self.door[2] + 0.75
        p.addPath(poly([(d0 - 0.25, 2.62), (d0 + 0.1, 2.95), (d1 - 0.1, 2.95), (d1 + 0.25, 2.62), (d1 + 0.25, 2.54), (d0 - 0.25, 2.54)]))
        for px in (d0, d1 - 0.1):
            p.addRect(rect(px, 0.28, px + 0.1, 2.6))
        p.addRect(rect(d0 - 0.2, 0.14, d1 + 0.2, 0.28))
        p.addRect(rect(d0 - 0.45, 0.0, d1 + 0.45, 0.14))
        return p

    def paper(self, c, st, S):
        c.drawPath(self.outline(), st.paper(0.050, 0.030, 0.034))
        # siding and shingle lines: hairline cuts that let a little light through
        cut = paperline(st, (0.16, 0.10, 0.10), 0.014)
        (b0, b1), (w0, w1) = self.bay, self.wing
        y = 0.45
        while y < self.wall_h - 0.2:
            c.drawLine(b0 + 0.12, y, b1 - 0.12, y, cut)
            c.drawLine(w0 + 0.12, y, w1 - 0.12, y, cut)
            y += 0.24
        for k in range(1, 6):
            yy = self.wall_h - 0.2 + (self.ridge - self.wall_h + 0.2) * k / 6
            u = k / 6
            c.drawLine(lerp(w0 - 0.2, w0 + 0.5, u) + 0.12, yy, lerp(w1 + 0.4, w1 - 0.35, u) - 0.12, yy, cut)
        # things on the roof change with the years
        yr = S['year']
        ant = 1 - ramp(yr, 1991, 1996)
        if ant > 0.02:                                           # rooftop television antenna
            ax, ay = w1 - 1.58, self.ridge + 1.07
            pp = paperline(st, tuple(lerp(1.0, v, ant) for v in (0.05, 0.03, 0.035)), 0.035)
            c.drawLine(ax, ay, ax, ay + 1.5, pp)
            c.drawLine(ax - 0.75, ay + 1.28, ax + 0.75, ay + 1.28, pp)
            for i, dx in enumerate((-0.6, -0.35, -0.1, 0.15, 0.4, 0.65)):
                c.drawLine(ax + dx, ay + 1.28 - 0.16 - 0.03 * i, ax + dx, ay + 1.28 + 0.16 + 0.03 * i, pp)
        dish = ramp(yr, 1997, 2000) * (1 - ramp(yr, 2013, 2016))
        if dish > 0.02:                                          # small satellite dish on the wing's eave
            pp = st.paper(*[lerp(1.0, v, dish) for v in (0.05, 0.03, 0.035)])
            c.save(); c.translate(w1 + 0.1, self.wall_h + 0.5); c.rotate(-35)
            c.drawOval(rect(-0.34, -0.09, 0.34, 0.09), pp); c.restore()
            c.drawLine(w1 + 0.1, self.wall_h + 0.5, w1 + 0.05, self.wall_h - 0.1, paperline(st, (0.05, 0.03, 0.035), 0.03))
        sol = ramp(yr, 2016, 2019)
        if sol > 0.02:                                           # solar panels lying on the wing roof
            pp = paperline(st, tuple(lerp(0.050, v, sol) for v in (0.20, 0.30, 0.42)), 0.02)
            for i in range(5):
                xa = w0 + 1.15 + i * 0.62
                c.drawRect(rect(xa, self.wall_h + 0.3, xa + 0.5, self.ridge - 0.42), pp)
                c.drawLine(xa, (self.wall_h + 0.3 + self.ridge - 0.42) / 2, xa + 0.5, (self.wall_h + 0.3 + self.ridge - 0.42) / 2, pp)

    def lamps(self, c, st, S):
        on = S['windows']
        warm = (1.0, 0.60, 0.22)
        if on > 0.01:
            dark = lamp((0, 0, 0))
            for i, (x0, y0, x1, y1, nc, nr) in enumerate(self.windows):
                g = on * (0.85 + 0.15 * math.sin(S['t'] * 7.0 + i * 2.1) * S.get('flicker', 0.0))
                c.drawRect(rect(x0, y0, x1, y1), lamp(warm, g))
                # curtains: the light is dimmer behind the gathered cloth
                cur = lamp((0, 0, 0), 1.0); cur.setAlphaf(0.42)
                c.drawPath(poly([(x0, y1), (x0 + (x1 - x0) * 0.30, y1), (x0 + (x1 - x0) * 0.10, y0), (x0, y0)]), cur)
                c.drawPath(poly([(x1, y1), (x1 - (x1 - x0) * 0.30, y1), (x1 - (x1 - x0) * 0.10, y0), (x1, y0)]), cur)
                bar = stroke((0, 0, 0), 0.05, cap=skia.Paint.kButt_Cap)
                for k in range(1, nc):
                    xx = x0 + (x1 - x0) * k / nc
                    c.drawLine(xx, y0, xx, y1, bar)
                for k in range(1, nr):
                    yy = y0 + (y1 - y0) * k / nr
                    c.drawLine(x0, yy, x1, yy, bar)
            ax, ay, ar = self.attic
            c.drawCircle(ax, ay, ar, lamp(warm, on * 0.8))
            bar = stroke((0, 0, 0), 0.045)
            c.drawLine(ax - ar, ay, ax + ar, ay, bar); c.drawLine(ax, ay - ar, ax, ay + ar, bar)
            dx0, dy0, dx1, dy1 = self.door
            c.drawRect(rect(dx0 + 0.22, dy1 - 0.62, dx1 - 0.22, dy1 - 0.2), lamp(warm, on * 0.75))
            c.drawCircle(dx1 + 0.32, 2.2, 0.075, lamp((1.0, 0.72, 0.36), on * 1.3))           # porch lamp


# ---- the yard in front of the house ------------------------------------------------------------------------------
def fence(x0, x1, gap=None):
    p = skia.Path()
    x = x0
    while x < x1:
        if not gap or not (gap[0] < x < gap[1]):
            p.addPath(poly([(x, -0.2), (x, 0.82), (x + 0.045, 0.95), (x + 0.09, 0.82), (x + 0.09, -0.2)]))
        x += 0.185
    for seg in ([(x0, gap[0]), (gap[1], x1)] if gap else [(x0, x1)]):
        p.addRect(rect(seg[0], 0.24, seg[1] + 0.09, 0.31))
        p.addRect(rect(seg[0], 0.60, seg[1] + 0.09, 0.67))
    return p


def shrub(cx, w, h, seed):
    rng = Rng(seed)
    p = skia.Path()
    n = 9
    for i in range(n):
        u = i / (n - 1)
        r = h * (0.35 + 0.65 * math.sin(math.pi * u) ** 0.7) * rng.u(0.8, 1.1)
        p.addCircle(cx - w / 2 + u * w, r * 0.55, r * 0.62)
    p.addRect(rect(cx - w / 2, -0.2, cx + w / 2, h * 0.3))
    return p


def car(x, yr):
    """A car in the drive, in the shape of its decade: a long three-box saloon, then taller and rounder."""
    k = clamp((yr - 1981) / 44.0)
    L, hb, hr = lerp(4.9, 4.5, k), lerp(0.80, 0.98, k), lerp(1.36, 1.62, k)
    a0, a1 = lerp(0.24, 0.20, k), lerp(0.70, 0.84, k)          # where the cabin starts and ends, along the length
    rake = lerp(0.07, 0.13, k)
    pts = [(0, 0.32), (0.02 * L, hb - 0.10), (0.10 * L, hb), (a0 * L, hb + 0.02), ((a0 + rake) * L, hr), ((a1 - rake * lerp(1.0, 0.5, k)) * L, hr),
           (a1 * L, lerp(hb + 0.02, hb + 0.32, k)), (0.97 * L, lerp(hb, hb + 0.10, k)), (L, hb - 0.16), (L, 0.32)]
    body = smooth([(x + px, py) for px, py in pts], close=True, k=0.45) if k > 0.5 else poly([(x + px, py) for px, py in pts])
    p = skia.Path()
    p.addPath(body)
    r = lerp(0.33, 0.38, k)
    for wx in (0.185 * L, 0.80 * L):
        p.addCircle(x + wx, r, r)
    glass = skia.Path()
    g0, g1 = (a0 + rake) * L + 0.12, (a1 - rake * lerp(1.0, 0.5, k)) * L - 0.10
    glass.addPath(poly([(x + a0 * L + 0.16, hb + 0.08), (x + g0, hr - 0.09), (x + g1, hr - 0.09), (x + a1 * L - lerp(0.12, 0.3, k), hb + 0.08)]))
    return p, glass


class Yard:
    def __init__(self, house):
        self.h = house
        self.shrubs = [(house.x0 + 0.5, 1.5, 0.75, 3), (house.x0 + 3.1, 1.3, 0.6, 4), (house.x0 + 6.3, 1.6, 0.7, 5), (house.x0 + 8.1, 1.1, 0.55, 6)]

    def paper(self, c, st, S):
        h = self.h
        ink = st.paper(0.036, 0.022, 0.024)
        c.drawRect(rect(-80, -4, 80, 0.0), ink)
        gate = (h.door[0] - 0.35, h.door[2] + 0.35)
        c.drawPath(fence(h.x0 - 1.7, h.x0 + 12.5, gate), ink)
        for (cx, w, hh, sd) in self.shrubs:
            c.drawPath(shrub(cx, w, hh, sd), st.paper(0.045, 0.060, 0.022))
        c.drawPath(grass(h.x0 - 9, h.x0 + 14, 0, 31, S['t'], h=0.16, n_per_m=22, wind=S['wind']), ink)
        # mailbox with its flag up
        mx = h.x0 - 2.35
        c.drawRect(rect(mx - 0.045, 0, mx + 0.045, 1.02), ink)
        c.drawPath(poly([(mx - 0.30, 1.02), (mx - 0.30, 1.22), (mx - 0.22, 1.32), (mx + 0.22, 1.32), (mx + 0.30, 1.22), (mx + 0.30, 1.02)]), ink)
        c.drawRect(rect(mx + 0.02, 1.30, mx + 0.06, 1.56), ink)
        c.drawRect(rect(mx + 0.06, 1.44, mx + 0.24, 1.56), st.paper(0.85, 0.10, 0.06))
        # for-sale sign: a post with an arm, the board swinging a little
        sx = h.x0 - 0.95
        c.drawRect(rect(sx - 0.05, 0, sx + 0.05, 1.95), ink)
        c.drawRect(rect(sx - 0.05, 1.83, sx + 1.05, 1.92), ink)
        sw = 2.2 * math.sin(S['t'] * 1.9) * S['wind']
        c.save(); c.translate(sx + 0.55, 1.83); c.rotate(sw)
        c.drawLine(-0.36, 0, -0.36, -0.14, paperline(st, (0.03, 0.02, 0.02), 0.018))
        c.drawLine(0.36, 0, 0.36, -0.14, paperline(st, (0.03, 0.02, 0.02), 0.018))
        c.drawRect(rect(-0.45, -0.14, 0.45, -0.80), ink)
        c.restore()
        # the car in the drive
        cv = S.get('car', 1.0)
        if cv > 0.02:
            body, glass = car(h.x0 + 10.1, S['car_year'])
            c.drawPath(body, st.paper(*[lerp(1.0, v, cv) for v in (0.036, 0.022, 0.024)]))
            c.drawPath(glass, st.paper(*[lerp(1.0, v, cv) for v in (0.30, 0.26, 0.24)]))

    def lamps(self, c, st, S):
        h = self.h
        sx = h.x0 - 0.95
        sw = 2.2 * math.sin(S['t'] * 1.9) * S['wind']
        c.save(); c.translate(sx + 0.55, 1.83); c.rotate(sw)
        a, _ = st.text('FOR', 0, -0.40, 0.17, wght=800)
        b, _ = st.text('SALE', 0, -0.68, 0.17, wght=800)
        lp = lamp(CREAM, 0.85 * S.get('sale', 1.0))
        c.drawPath(a, lp); c.drawPath(b, lp)
        c.restore()


# ---- the two walls -----------------------------------------------------------------------------------------------
G_FALL = 58.0          # how fast a paper block drops in this theatre, m/s^2


class Wall:
    """A wall made of what it measures. Each course is one unit: a year of saving, or ten percent of income.

    unit: height of one course in metres. names: the numeral cut into each full course.
    The verified heights are given in units (7.2 or 9.5 years; 4.1 or 2.8 tenths of income)."""

    def __init__(self, x0, x1, unit, names, cap_num, seed):
        self.x0, self.x1, self.unit, self.names, self.cap_num, self.seed = x0, x1, unit, names, cap_num, seed
        self.cx = (x0 + x1) / 2
        rng = Rng(seed)
        self.tilt = [rng.n(2.2) for _ in range(12)]
        self.jit = [rng.n(0.012) for _ in range(12)]

    def courses(self, S, H, lands):
        """Yield (index, y0, height, dy, rotation, numeral alpha) for a wall H units tall at this moment."""
        t = S['t']
        n = int(math.ceil(H - 1e-6))
        for i in range(n):
            frac = min(1.0, H - i)
            dy, rot = 0.0, 0.0
            if lands is not None and i < len(lands):
                tau = t - lands[i]
                if tau < 0:
                    dy = 0.5 * G_FALL * tau * tau
                    if dy > 9:
                        continue
                    rot = self.tilt[i] * min(1.0, -tau / 0.25)
                else:
                    dy = -0.022 * math.exp(-tau * 16) * math.sin(tau * 46)       # the settle after landing
            yield i, i * self.unit, frac * self.unit, dy, rot, ramp(frac, 0.86, 1.0)

    def shake(self, S, lands):
        """Sideways shudder of the whole stack from the most recent landing."""
        if lands is None:
            return 0.0
        s = 0.0
        for L in lands:
            tau = S['t'] - L
            if 0 <= tau < 0.6:
                s += 0.016 * math.exp(-tau * 9) * math.sin(tau * 38)
        return s

    def paper(self, c, st, S, H, lands=None):
        pp = st.paper(*WALLP, tile=1.3)
        joint = paperline(st, (0.19, 0.12, 0.10), 0.013)
        sh = self.shake(S, lands)
        g = 0.014
        for i, y0, h, dy, rot, na in self.courses(S, H, lands):
            c.save()
            c.translate(self.cx + sh * (i + 1) * 0.5 + (self.jit[i % 12] if h >= self.unit * 0.5 else 0), y0 + dy)
            if rot:
                c.rotate(rot)
            w = (self.x1 - self.x0) / 2
            c.drawRRect(skia.RRect.MakeRectXY(rect(-w, g, w, max(g + 0.01, h - g * 0.2)), 0.018, 0.018), pp)
            if h > self.unit * 0.55:        # upright joints, staggered course to course, clear of the numeral
                xs = (0.66, ) if i % 2 == 0 else (0.42, 0.86)
                for xr in xs:
                    for sgn in (-1, 1):
                        c.drawLine(sgn * w * xr, g + 0.03, sgn * w * xr, h - 0.03, joint)
            c.restore()

    def lamps(self, c, st, S, H, color, lands=None, gain=1.0):
        sh = self.shake(S, lands)
        for i, y0, h, dy, rot, na in self.courses(S, H, lands):
            if na <= 0.01 or i >= len(self.names):
                continue
            c.save()
            c.translate(self.cx + sh * (i + 1) * 0.5 + self.jit[i % 12], y0 + dy)
            if rot:
                c.rotate(rot)
            cap = self.unit * self.cap_num
            a = gain * na
            if lands is not None and i < len(lands):          # each numeral lights as its block lands
                tau = S['t'] - lands[i]
                a *= clamp(0.18 + ramp(tau, 0.0, 0.10) * 0.82 + 1.6 * math.exp(-max(tau, 0) * 7) * (tau > 0))
            path, _ = st.text(self.names[i], 0, (self.unit - cap) / 2 + 0.006, cap, wght=800)
            c.drawPath(path, lamp(color, a))
            c.restore()

    def dust(self, c, st, S, lands):
        """Scraps of paper thrown up where a block lands."""
        if lands is None:
            return
        rng = Rng(self.seed * 7 + 1)
        for i, L in enumerate(lands):
            tau = S['t'] - L
            for k in range(7):
                a, v, sz, side = rng.u(0.25, 1.2), rng.u(1.2, 3.4), rng.u(0.018, 0.05), (-1 if k % 2 else 1)
                if not (0 <= tau < 0.75):
                    continue
                x = (self.x0 if side < 0 else self.x1) + side * v * math.cos(a) * tau * math.exp(-tau * 1.2)
                y = i * self.unit + v * math.sin(a) * tau - 0.5 * 9.0 * tau * tau
                if y < 0:
                    continue
                dens = 1 - (1 - 0.10) * (1 - tau / 0.75)
                c.save(); c.translate(x, y); c.rotate(tau * 900 * side + k * 40)
                c.drawRect(rect(-sz, -sz * 0.5, sz, sz * 0.5), st.paper(dens, dens * 0.9, dens * 0.85))
                c.restore()


class Staffs:
    """Two thin measuring staffs beside a wall, with a line stretched between them at each marked level."""

    def __init__(self, wall, side, top=4.15):
        self.w, self.side, self.top = wall, side, top
        self.xl, self.xr = wall.x0 - 0.20, wall.x1 + 0.20

    def paper(self, c, st, S, show=1.0):
        if show <= 0.01:
            return
        top = self.top * eout(show)
        ink = st.paper(*INK)
        for x in (self.xl, self.xr):
            c.drawRect(rect(x - 0.02, -0.1, x + 0.02, top), ink)
            c.drawCircle(x, top + 0.04, 0.05, ink)
            k = 1
            while k * self.w.unit < top - 0.1:                 # a notch at every unit of this wall's own scale
                c.drawRect(rect(x - 0.045, k * self.w.unit - 0.008, x + 0.045, k * self.w.unit + 0.008), ink)
                k += 1

    def flag_box(self, y, width):
        return rect(self.xl - 0.06 - width, y - 0.30, self.xl - 0.06, y + 0.30)

    def flag_paper(self, c, st, y, width, show):
        """The card of a flag, pinned to the outer staff at height y. show 0..1 unrolls it outward."""
        if show <= 0.01:
            return
        full = self.flag_box(y, width)
        r = rect(full.right() - width * eout(show), full.top(), full.right(), full.bottom())
        c.drawRRect(skia.RRect.MakeRectXY(r, 0.03, 0.03), st.paper(*CARD))

    def line_lamp(self, c, st, S, y, color, show, pluck=None, gain=1.0):
        """The level line. show 0..1 draws it from the outer staff across the wall; pluck: time it was last struck."""
        if show <= 0.01:
            return
        a, b = self.xl, self.xr
        end = lerp(a, b, eout(show, 2.2))
        amp = 0.0
        if pluck is not None:
            tau = S['t'] - pluck
            if 0 <= tau < 1.2:
                amp = 0.035 * math.exp(-tau * 4.5) * math.sin(tau * 52)
        p = skia.Path()
        p.moveTo(a, y)
        p.quadTo((a + end) / 2, y + amp * 2 - 0.006, end, y)
        c.drawPath(p, stroke(color, 0.020, gain))
        c.drawCircle(a, y, 0.035, lamp(color, gain))
        if show > 0.97:
            c.drawCircle(b, y, 0.035, lamp(color, gain))

    def flag_lamp(self, c, st, y, width, year, value, unit, color, show, gain=1.0):
        if show <= 0.6:
            return
        a = gain * ramp(show, 0.6, 1.0)
        r = self.flag_box(y, width)
        x = r.left() + 0.10
        p1, _ = st.text(year, x, y + 0.115, 0.105, wght=700, align='l', track=0.08)
        p2, w2 = st.text(value, x, y - 0.20, 0.245, wght=800, align='l')
        p3, _ = st.text(unit, x + w2 + 0.07, y - 0.20, 0.125, wght=700, align='l', track=0.04)
        c.drawPath(p1, lamp(color, a * 0.85))
        c.drawPath(p2, lamp(color, a * 1.25))
        c.drawPath(p3, lamp(color, a * 0.95))


def hanging(c, x, y_top, drop, sway_deg):
    """Set the canvas so (0, 0) is the hanging point of a card `drop` metres below a thread fixed at (x, y_top)."""
    c.translate(x, y_top)
    c.rotate(sway_deg)
    c.translate(0, -drop)


class Placard:
    """A title card lowered on two threads."""

    def __init__(self, cx, y, w, h, title, sub, t_in, seed):
        self.cx, self.y, self.w, self.h, self.title, self.sub, self.t_in, self.seed = cx, y, w, h, title, sub, t_in, seed

    def pose(self, S):
        tau = S['t'] - self.t_in
        if tau < -0.05:
            return None
        d = spring(max(tau, 0), 1.5, 4.2) if tau < 3 else 1.0
        lift = (1 - d) * 3.4                                    # how far above its place it still is
        if lift < 0:
            lift *= 0.2                                         # the threads take up the slack: it dips only a little past
        sway = 3.2 * math.exp(-max(tau, 0) * 1.7) * math.sin(tau * 5.3 + self.seed) + 0.35 * math.sin(S['t'] * 1.1 + self.seed) * S['wind']
        return lift, sway

    def paper(self, c, st, S):
        ps = self.pose(S)
        if ps is None:
            return
        lift, sway = ps
        top = 12.0
        c.save()
        hanging(c, self.cx, top, top - (self.y + self.h) - lift, sway)
        th = paperline(st, (0.05, 0.035, 0.03), 0.012)
        for sx in (-self.w * 0.40, self.w * 0.40):
            c.drawLine(sx, 0, sx, top, th)
        c.drawRRect(skia.RRect.MakeRectXY(rect(-self.w / 2, 0, self.w / 2, -self.h), 0.035, 0.035), st.paper(*CARD))
        c.restore()

    def lamps(self, c, st, S, gain=1.0):
        ps = self.pose(S)
        if ps is None:
            return
        lift, sway = ps
        top = 12.0
        c.save()
        hanging(c, self.cx, top, top - (self.y + self.h) - lift, sway)
        a = gain * ramp(S['t'] - self.t_in, 0.12, 0.5)
        p1, _ = st.text(self.title, 0, -0.36, 0.215, wght=800, track=0.03)
        p2, _ = st.text(self.sub, 0, -0.62, 0.118, wght=600, track=0.05)
        c.drawPath(p1, lamp(CREAM, a * 1.15))
        c.drawPath(p2, lamp(CREAM, a * 0.72))
        c.restore()


class YearSign:
    """A small card on two threads that shows the year; its digits roll like a counter."""

    def __init__(self, cx, y, t_in, w=1.34, h=0.62):
        self.cx, self.y, self.t_in, self.w, self.h = cx, y, t_in, w, h

    def pose(self, S):
        tau = S['t'] - self.t_in
        if tau < -0.05:
            return None
        d = spring(max(tau, 0), 1.6, 4.4) if tau < 3 else 1.0
        sway = 4.0 * math.exp(-max(tau, 0) * 1.6) * math.sin(tau * 5.8) + 0.5 * math.sin(S['t'] * 1.3 + 2) * S['wind'] + S.get('sign_kick', 0.0)
        lift = (1 - d) * 3.0
        return (lift if lift > 0 else lift * 0.2), sway

    def paper(self, c, st, S):
        ps = self.pose(S)
        if ps is None:
            return
        lift, sway = ps
        top = 12.0
        c.save()
        hanging(c, self.cx, top, top - (self.y + self.h) - lift, sway)
        th = paperline(st, (0.05, 0.035, 0.03), 0.012)
        for sx in (-self.w * 0.36, self.w * 0.36):
            c.drawLine(sx, 0, sx, top, th)
        c.drawRRect(skia.RRect.MakeRectXY(rect(-self.w / 2, 0, self.w / 2, -self.h), 0.04, 0.04), st.paper(*CARD))
        c.restore()

    def lamps(self, c, st, S, color, gain=1.0):
        ps = self.pose(S)
        if ps is None:
            return
        lift, sway = ps
        top = 12.0
        c.save()
        hanging(c, self.cx, top, top - (self.y + self.h) - lift, sway)
        a = gain * ramp(S['t'] - self.t_in, 0.12, 0.5)
        yr = S['year']
        cap = 0.36
        c.clipRect(rect(-self.w / 2 + 0.05, -0.07, self.w / 2 - 0.05, -self.h + 0.07))
        # four wheels; each lower wheel turns ten times faster, as on a mechanical counter
        for k in range(4):
            m = 10 ** (3 - k)
            d0 = int(yr // m) % 10
            frac = (yr % 1.0) if k == 3 else ss(clamp((yr % m) - (m - 1)))
            x = (k - 1.5) * 0.212
            for dd, off in ((d0, frac), ((d0 + 1) % 10, frac - 1.0)):
                if abs(off) < 0.999:
                    path, _ = st.text(str(dd), x, -self.h / 2 - cap / 2 + off * 0.56, cap, wght=800)
                    c.drawPath(path, lamp(color, a * 1.2))
        c.restore()
