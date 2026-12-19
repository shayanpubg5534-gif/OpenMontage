#!/usr/bin/env python3
"""Direction C, "The ledger plate": the two walls as an engraved axonometric plate.

An original line illustration drawn entirely by this script. The 1981 state is
engraved in black; the 2025 state is overprinted in vermilion on the same plate.
Nothing here is archival and nothing is machine-generated imagery: every line is
placed by the code below.

  python3 direction_c.py svg  WORK_DIR             # writes WORK_DIR/plate.html
  node    snap_c.js WORK_DIR                       # black.png, red.png (5120x2880)
  python3 direction_c.py compose WORK_DIR OUT.png  # 2560x1440 finished plate

Scale: each wall is drawn to its own scale (0.2 m of wall per year of saving;
0.0515 m per percentage point of income), the same convention as directions A and B.
"""
import math
import os
import random
import sys

W, H = 2560, 1440
S = 155.0                     # screen px per metre
OX, OY = 900.0, 1110.0
UX = (S * 0.8660254, S * 0.5)     # world +x on screen (along the walls)
UY = (S * 0.8660254, -S * 0.5)    # world +y on screen (toward the house)
FR = (84, 84, 2476, 1300)         # picture frame
HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, 'fonts')

# verified figures and the shared wall scale
E81, E25 = 1.442, 1.911           # 7.2 and 9.5 years of saving
P81, P25 = 2.112, 1.442           # 41% and 28% of income
WX0, WX1 = -2.5, 2.5
W1Y, W2Y, TH = 1.2, 4.1, 0.2
HY = 7.6                          # house front
SUN = (1.0, 0.33)                 # ground offset of a shadow per metre of height
QUAL = 'Each wall drawn to its own scale  \u00b7  Model: 20% down, 30-year loan, median household income  \u00b7  Census, FHFA'

R = random.Random(11)


def P(x, y, z=0.0):
    return (OX + UX[0] * x + UY[0] * y, OY + UX[1] * x + UY[1] * y - S * z)


def unP(X, Y):
    """Ground point under a screen position."""
    u = (X - OX) / UX[0]          # x + y
    v = (Y - OY) / UX[1]          # x - y
    return ((u + v) / 2, (u - v) / 2)


class Layer:
    def __init__(self):
        self.s = []

    def add(self, t):
        self.s.append(t)

    def poly(self, pts, fill='#fff', sw=1.5, op=None, stroke=True, fop=None):
        a = f'<polygon points="{" ".join("%.1f,%.1f" % p for p in pts)}" fill="{fill}"'
        if fop is not None:
            a += f' fill-opacity="{fop}"'
        if stroke and sw > 0:
            a += f' stroke="currentColor" stroke-width="{sw}" stroke-linejoin="round"'
        if op is not None:
            a += f' opacity="{op}"'
        self.s.append(a + '/>')

    def lines(self, segs, sw=0.9, op=None, cap='round', dash=None):
        if not segs:
            return
        d = ''.join('M%.1f %.1fL%.1f %.1f' % (a[0], a[1], b[0], b[1]) for a, b in segs)
        a = f'<path d="{d}" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="{cap}"'
        if op is not None:
            a += f' stroke-opacity="{op}"'
        if dash:
            a += f' stroke-dasharray="{dash}"'
        self.s.append(a + '/>')

    def pline(self, pts, sw=1.0, op=None, closed=False, fill='none', dash=None):
        d = 'M' + 'L'.join('%.1f %.1f' % p for p in pts) + ('Z' if closed else '')
        a = f'<path d="{d}" fill="{fill}" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"'
        if op is not None:
            a += f' stroke-opacity="{op}"'
        if dash:
            a += f' stroke-dasharray="{dash}"'
        self.s.append(a + '/>')

    def text(self, x, y, s, size, fam, anchor='start', ls=0.0, fill='currentColor', op=None, tf=None,
             halo=0.0, stroke=None, sw=0.0, weight=None, style=None, tlen=None):
        s = s.replace('&', '&amp;').replace('<', '&lt;')
        a = f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fam}" font-size="{size}" text-anchor="{anchor}" fill="{fill}"'
        if ls:
            a += f' letter-spacing="{ls}"'
        if weight:
            a += f' font-weight="{weight}"'
        if style:
            a += f' font-style="{style}"'
        if op is not None:
            a += f' opacity="{op}"'
        if tf:
            a += f' transform="{tf}"'
        if tlen:
            a += f' textLength="{tlen}" lengthAdjust="spacing"'
        if halo:
            a += f' stroke="#fff" stroke-width="{halo}" stroke-linejoin="round" paint-order="stroke"'
        elif stroke:
            a += f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" paint-order="stroke"'
        self.s.append(a + f'>{s}</text>')

    def circle(self, c, r, fill='currentColor', sw=0.0, op=None):
        a = f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{r:.1f}" fill="{fill}"'
        if sw:
            a += f' stroke="currentColor" stroke-width="{sw}"'
        if op is not None:
            a += f' opacity="{op}"'
        self.s.append(a + '/>')


BL, RD = Layer(), Layer()         # black plate, vermilion plate
RD_KNOCK = []


def hatch(poly, ang_deg, gap, phase=0.0, trim=0.0, breaks=0.0):
    """Parallel engraving lines clipped to a simple polygon (even-odd)."""
    ang = math.radians(ang_deg)
    c, s = math.cos(ang), math.sin(ang)
    rp = [(x * c + y * s, -x * s + y * c) for x, y in poly]
    ys = [p[1] for p in rp]
    y = math.floor(min(ys) / gap) * gap + phase
    segs = []
    n = len(rp)
    top = max(ys)
    while y < top:
        xs = []
        for i in range(n):
            (x1, y1), (x2, y2) = rp[i], rp[(i + 1) % n]
            if (y1 <= y < y2) or (y2 <= y < y1):
                xs.append(x1 + (y - y1) * (x2 - x1) / (y2 - y1))
        xs.sort()
        for i in range(0, len(xs) - 1, 2):
            a, b = xs[i], xs[i + 1]
            if trim:
                a += R.random() * trim
                b -= R.random() * trim
            if b - a < 1.2:
                continue
            cuts = [a, b]
            if breaks and b - a > 26 and R.random() < breaks:
                m = a + (b - a) * (0.2 + 0.6 * R.random())
                cuts = [a, m - 2.2, m + 2.2, b]
            for k in range(0, len(cuts), 2):
                p, q = cuts[k], cuts[k + 1]
                segs.append(((p * c - y * s, p * s + y * c), (q * c - y * s, q * s + y * c)))
        y += gap
    return segs


AX = 30.0       # screen angle of world x lines
AY = -30.0      # screen angle of world y lines


def front_tf(x0, y0, z0=0.0):
    """Matrix for the vertical plane facing the street: local u = cm along x, v = cm down."""
    e, f = P(x0, y0, z0)
    return f'matrix({UX[0] / 100:.5f} {UX[1] / 100:.5f} 0 {S / 100:.5f} {e:.2f} {f:.2f})'


def spline(pts, steps=7):
    out = []
    n = len(pts)
    for i in range(n):
        p0, p1, p2, p3 = pts[(i - 1) % n], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        for k in range(steps):
            t = k / steps
            t2, t3 = t * t, t * t * t
            out.append(tuple(
                0.5 * (2 * p1[j] + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2
                       + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in (0, 1)))
    return out


def inside(p, rect):
    return rect[0] <= p[0] <= rect[2] and rect[1] <= p[1] <= rect[3]


def clear_of(p, soft=46.0):
    """False inside a lettering area; thins out gradually over `soft` px around it."""
    for k in KEEP_OUT:
        dx = max(k[0] - p[0], 0.0, p[0] - k[2])
        dy = max(k[1] - p[1], 0.0, p[1] - k[3])
        d = math.hypot(dx, dy)
        if d < soft and R.random() > (d / soft) ** 1.5:
            return False
    return True


# --------------------------------------------------------------------------- layout of the lettering
CART = (118, 118, 792, 468)                 # title cartouche
KEEP_OUT = []                               # lettering areas the lawn thins out around (filled in below)


# --------------------------------------------------------------------------- ground
def ground():
    # street, curb and sidewalk in the near corner
    st = [P(-12, -2.55, -0.15), P(8, -2.55, -0.15), P(8, -7, -0.15), P(-12, -7, -0.15)]
    BL.poly(st, sw=0)
    BL.lines(hatch(st, AX, 6.0, trim=5, breaks=0.25), sw=0.85, op=0.8)
    BL.lines(hatch(st, AX, 18.0, phase=3.0, trim=30), sw=0.7, op=0.45)
    curb_f = [P(-12, -2.55, -0.15), P(8, -2.55, -0.15), P(8, -2.55, 0), P(-12, -2.55, 0)]
    BL.poly(curb_f, sw=1.2)
    BL.lines(hatch(curb_f, 90, 4.0), sw=0.7, op=0.7)
    curb_t = [P(-12, -2.55), P(8, -2.55), P(8, -2.4), P(-12, -2.4)]
    BL.poly(curb_t, sw=1.2)
    sw_ = [P(-12, -2.4), P(8, -2.4), P(8, -1.2), P(-12, -1.2)]
    BL.poly(sw_, sw=1.3)
    BL.lines([(P(x, -2.4), P(x, -1.2)) for x in [k * 1.25 - 11.875 for k in range(16)]], sw=0.9, op=0.8)
    # front walk
    wk = [P(-0.6, -1.2), P(0.6, -1.2), P(0.6, 6.65), P(-0.6, 6.65)]
    BL.poly(wk, sw=1.3)
    BL.lines([(P(-0.6, y), P(0.6, y)) for y in [-0.1 + 1.1 * k for k in range(7)]], sw=0.9, op=0.8)
    # concrete stipple
    dots = []
    for _ in range(1500):
        x, y = R.uniform(-9, 6), R.uniform(-2.38, -1.22)
        dots.append(P(x, y))
    for _ in range(520):
        dots.append(P(R.uniform(-0.56, 0.56), R.uniform(-1.2, 6.6)))
    for d in dots:
        if inside(d, FR):
            BL.circle(d, R.choice((0.6, 0.7, 0.9)), op=0.55)
    # the line of travel up the walk
    BL.lines([(P(0, -0.85), P(0, 6.35))], sw=1.5, op=0.75, dash='3 11', cap='round')


def lawn_lines():
    """A light tone of broken lines along the ground, so pale concrete and wall faces stand clear of the lawn."""
    c, s_ = math.cos(math.radians(AX)), math.sin(math.radians(AX))
    segs = []
    v = -2600.0
    while v < 2600:
        u = -200.0 + R.uniform(0, 40)
        while u < 3400:
            ln = R.uniform(16, 52)
            a = (u * c - v * s_, u * s_ + v * c)
            b = ((u + ln) * c - v * s_, (u + ln) * s_ + v * c)
            m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
            u += ln + R.uniform(7, 26)
            if not inside(m, FR):
                continue
            if not clear_of(m):
                continue
            segs.append((a, b))
        v += 8.5
    BL.lines(segs, sw=0.6, op=0.4)


def tufts():
    """Lawn: rows of small grass tufts on the ground grid."""
    segs = []
    step = 0.27
    y = -1.05
    row = 0
    while y < 14:
        x = -11 + (row % 2) * step * 0.5
        while x < 9:
            gx, gy = x + R.uniform(-0.09, 0.09), y + R.uniform(-0.09, 0.09)
            x += step
            if abs(gx) < 0.72 and gy < 6.7:
                continue                      # the walk
            if gy > HY - 0.05 and gx > -4.25:
                continue                      # under the house
            p = P(gx, gy)
            if not inside(p, (FR[0] + 4, FR[1] + 4, FR[2] - 4, FR[3] - 4)):
                continue
            if not clear_of((p[0], p[1] - 4), soft=30.0):
                continue
            if R.random() < 0.16:
                continue
            h = R.uniform(4.5, 8.5)
            for dx in R.sample((-3.2, -1.4, 0.3, 1.9, 3.4), R.choice((2, 3, 3, 4))):
                segs.append(((p[0] + dx * 0.35, p[1]), (p[0] + dx, p[1] - h * R.uniform(0.7, 1.0))))
        y += step
        row += 1
    BL.lines(segs, sw=0.8, op=0.62)


def grass_edge(a, b, n=None, h=(4, 9), op=0.9):
    """Blades overlapping the foot of something so it sits in the lawn."""
    L = math.hypot(b[0] - a[0], b[1] - a[1])
    n = n or int(L / 7)
    segs = []
    for i in range(n):
        t = (i + R.random()) / n
        x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
        hh = R.uniform(*h)
        segs.append(((x, y + 1.5), (x + R.uniform(-2.5, 2.5), y - hh)))
    BL.lines(segs, sw=0.85, op=op)


def shadow_poly(base, h):
    """Ground shadow of a vertical prism standing on the polygon `base` (world x, y)."""
    sh = [(x + SUN[0] * h, y + SUN[1] * h) for x, y in base]
    pts = base + sh
    # convex hull
    pts = sorted(set(pts))

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0:
            lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cross(up[-2], up[-1], p) <= 0:
            up.pop()
        up.append(p)
    return [P(x, y) for x, y in lo[:-1] + up[:-1]]


def cast(base, h, gap=3.6, op=0.9):
    sp = shadow_poly(base, h)
    BL.lines(hatch(sp, AX, gap, trim=2.5, breaks=0.12), sw=0.95, op=op)
    BL.lines(hatch(sp, AY + 8, gap * 2.6, trim=3), sw=0.7, op=op * 0.6)


# --------------------------------------------------------------------------- house
def house():
    X0, X1, WT, F = -4.2, 7.2, 2.75, 0.28
    # stoop shadow, house contact shadow
    cast([(-0.95, 6.65), (0.95, 6.65), (0.95, HY), (-0.95, HY)], 0.2, gap=3.2)
    fac = [P(X0, HY), P(X1, HY), P(X1, HY, WT), P(X0, HY, WT)]
    BL.poly(fac, sw=1.6)
    # lap siding
    z = F + 0.19
    sid = []
    while z < WT - 0.02:
        sid.append((P(X0, HY, z), P(X1, HY, z)))
        z += 0.19
    BL.lines(sid, sw=0.75, op=0.72)
    # foundation
    fnd = [P(X0, HY), P(X1, HY), P(X1, HY, F), P(X0, HY, F)]
    BL.poly(fnd, sw=1.1)
    for _ in range(420):
        BL.circle(P(R.uniform(X0, X1), HY, R.uniform(0.02, F - 0.02)), 0.75, op=0.6)
    # corner board
    BL.poly([P(X0, HY, F), P(X0 + 0.11, HY, F), P(X0 + 0.11, HY, WT), P(X0, HY, WT)], sw=1.1)

    def rect(xa, xb, za, zb, sw=1.2, fill='#fff'):
        pts = [P(xa, HY, za), P(xb, HY, za), P(xb, HY, zb), P(xa, HY, zb)]
        BL.poly(pts, sw=sw, fill=fill)
        return pts

    def window(xa, xb, za, zb, mull):
        rect(xa - 0.09, xb + 0.09, za - 0.12, zb + 0.09, sw=1.3)       # casing and sill
        g = rect(xa, xb, za, zb, sw=1.1)
        BL.lines(hatch(g, AX, 2.7), sw=0.9, op=0.95)                    # dark glass
        BL.lines(hatch(g, 90, 5.4, trim=6), sw=0.7, op=0.7)
        # a pale reflection band
        w = xb - xa
        band = [P(xa + w * 0.18, HY, za), P(xa + w * 0.34, HY, za), P(xa + w * 0.72, HY, zb), P(xa + w * 0.56, HY, zb)]
        BL.poly(band, sw=0)
        BL.lines(hatch(band, AX, 5.4), sw=0.6, op=0.6)
        for m in mull:
            xm = xa + w * m
            BL.poly([P(xm - 0.025, HY, za), P(xm + 0.025, HY, za), P(xm + 0.025, HY, zb), P(xm - 0.025, HY, zb)], sw=0.9)
        # shutters with louvres
        for sa, sb in ((xa - 0.09 - 0.36, xa - 0.09), (xb + 0.09, xb + 0.09 + 0.36)):
            sh = rect(sa, sb, za - 0.04, zb + 0.04, sw=1.1)
            lv = []
            zz = za
            while zz < zb:
                lv.append((P(sa + 0.04, HY, zz), P(sb - 0.04, HY, zz)))
                zz += 0.045
            BL.lines(lv, sw=0.8, op=0.9)
            BL.lines(hatch(sh, 90, 6.5), sw=0.5, op=0.5)

    window(-3.45, -1.55, 0.78, 2.12, (1 / 3, 2 / 3))
    window(1.85, 3.05, 1.05, 2.1, (0.5,))
    window(5.0, 6.2, 1.05, 2.1, (0.5,))
    # door: casing, six panels, knob, lamp
    rect(-0.57, 0.57, F, F + 2.04 + 0.11, sw=1.3)
    d = rect(-0.46, 0.46, F, F + 2.04, sw=1.2)
    BL.lines(hatch(d, 90, 3.4), sw=0.7, op=0.78)
    for (px, pz, pw, ph) in [(-0.2, 1.62, 0.3, 0.52), (0.2, 1.62, 0.3, 0.52), (-0.2, 0.98, 0.3, 0.56), (0.2, 0.98, 0.3, 0.56),
                             (-0.2, 0.36, 0.3, 0.46), (0.2, 0.36, 0.3, 0.46)]:
        pp = rect(px - pw / 2, px + pw / 2, F + pz - ph / 2, F + pz + ph / 2, sw=0.9)
        BL.lines(hatch(pp, 90, 3.4, phase=1.7), sw=0.6, op=0.6)
        BL.pline([P(px - pw / 2 + 0.03, HY, F + pz - ph / 2 + 0.03), P(px + pw / 2 - 0.03, HY, F + pz - ph / 2 + 0.03),
                  P(px + pw / 2 - 0.03, HY, F + pz + ph / 2 - 0.03), P(px - pw / 2 + 0.03, HY, F + pz + ph / 2 - 0.03)],
                 sw=0.6, closed=True, op=0.8)
    BL.circle(P(0.36, HY, F + 1.0), 3.4, fill='#fff', sw=1.1)
    lamp = [P(0.78, HY, 1.62), P(0.9, HY, 1.62), P(0.9, HY, 1.86), P(0.78, HY, 1.86)]
    BL.poly(lamp, sw=1.0)
    BL.lines(hatch(lamp, 90, 3.0), sw=0.6)
    # stoop: two steps
    for (ya, yb, zt) in ((6.65, 6.95, 0.14), (6.95, HY, 0.28)):
        fr = [P(-0.95, ya), P(0.95, ya), P(0.95, ya, zt), P(-0.95, ya, zt)]
        tp = [P(-0.95, ya, zt), P(0.95, ya, zt), P(0.95, yb, zt), P(-0.95, yb, zt)]
        sd = [P(0.95, ya), P(0.95, yb), P(0.95, yb, zt), P(0.95, ya, zt)]
        BL.poly(tp, sw=1.2)
        BL.poly(fr, sw=1.2)
        BL.lines(hatch(fr, AX, 4.6, trim=3), sw=0.6, op=0.55)
        BL.poly(sd, sw=1.2)
        BL.lines(hatch(sd, 90, 2.6), sw=0.8, op=0.9)
    # eave shadow across the top of the wall
    sh = [P(X0, HY, WT - 0.46), P(X1, HY, WT - 0.46), P(X1, HY, WT), P(X0, HY, WT)]
    BL.lines(hatch(sh, AX, 2.9, trim=1.5), sw=0.9, op=0.85)
    BL.lines(hatch(sh, 90, 5.0, trim=4), sw=0.6, op=0.6)
    # roof: fascia, shingle courses with tabs
    EY, EZ, sl = HY - 0.45, 2.72, 0.5
    cs, sn = 0.8944, 0.4472
    rx0, rx1, tmax = X0 - 0.45, X1 + 0.3, 6.2

    def RP(x, t):
        return P(x, EY + cs * t, EZ + sn * t)
    roof = [RP(rx0, 0), RP(rx1, 0), RP(rx1, tmax), RP(rx0, tmax)]
    BL.poly(roof, sw=1.6)
    crs, tabs, tone = [], [], []
    k = 1
    while k * 0.145 < tmax:
        t = k * 0.145
        crs.append((RP(rx0, t), RP(rx1, t)))
        tone.append((RP(rx0, t + 0.022), RP(rx1, t + 0.022)))
        x = rx0 + (0.155 if k % 2 else 0.0) + R.uniform(-0.01, 0.01)
        while x < rx1:
            a, b = RP(x, t - 0.145), RP(x, t - 0.02)
            if inside(a, (FR[0] - 40, FR[1] - 40, FR[2] + 40, FR[3])) or inside(b, (FR[0] - 40, FR[1] - 40, FR[2] + 40, FR[3])):
                tabs.append((a, b))
            x += 0.31
        k += 1
    BL.lines(crs, sw=1.0, op=0.95)
    BL.lines(tone, sw=0.7, op=0.7)
    BL.lines(tabs, sw=0.75, op=0.85)
    fas = [P(rx0, EY, EZ - 0.16), P(rx1, EY, EZ - 0.16), P(rx1, EY, EZ), P(rx0, EY, EZ)]
    BL.poly(fas, sw=1.4)
    BL.lines([(P(rx0, EY, EZ - 0.08), P(rx1, EY, EZ - 0.08))], sw=0.6, op=0.6)
    # foundation shrubs
    for (x, r) in ((-3.8, 0.5), (-3.1, 0.62), (-2.35, 0.5), (-1.7, 0.52), (1.55, 0.5), (2.25, 0.64), (3.05, 0.52), (3.8, 0.6),
                   (4.7, 0.5), (5.5, 0.62)):
        shrub(x, HY - 0.42, r)
    grass_edge(P(X0, HY), P(-0.95, HY), h=(3, 7))
    grass_edge(P(0.95, HY), P(X1, HY), h=(3, 7))


def shrub(x, y, r):
    """A clipped foundation shrub: scalloped leaf clumps, shaded on the right."""
    b = P(x, y)
    rr = r * S
    cx, cy = b[0], b[1] - rr * 0.62
    cast([(x - r * 0.6, y - 0.1), (x + r * 0.75, y - 0.1), (x + r * 0.75, y + 0.1), (x - r * 0.6, y + 0.1)], r * 0.55, gap=3.4, op=0.75)
    blob = [(cx + rr * 0.98 * math.cos(a) * (1 + 0.07 * math.sin(5 * a + x)), cy + rr * 0.74 * math.sin(a) * (1 + 0.06 * math.cos(4 * a)))
            for a in [i * math.pi / 14 for i in range(28)]]
    BL.poly(blob, sw=0)
    arcs = []
    n = int(34 * r / 0.5)
    for _ in range(n):
        a, d = R.uniform(0, 6.283), math.sqrt(R.random())
        px, py = cx + rr * 0.9 * d * math.cos(a), cy + rr * 0.66 * d * math.sin(a)
        ar = R.uniform(5.5, 9.5)
        rot = R.uniform(-0.6, 0.6)
        pts = [(px + ar * math.cos(math.pi + rot + t * math.pi / 5 * 1.25), py + ar * 0.8 * math.sin(math.pi + rot + t * math.pi / 5 * 1.25))
               for t in range(6)]
        arcs.append((pts, (px - cx) / rr))
    for pts, side in arcs:
        BL.pline(pts, sw=1.0 if side > 0.1 else 0.8, op=0.95 if side > 0.1 else 0.75)
    # outline scallops and shade on the lee side
    for i in range(22):
        a = math.pi + i * math.pi / 21
        px, py = cx + rr * 0.98 * math.cos(a), cy + rr * 0.74 * math.sin(a)
        ar = R.uniform(7, 10)
        BL.pline([(px + ar * math.cos(a - 1.2 + t * 0.6), py + ar * math.sin(a - 1.2 + t * 0.6)) for t in range(5)], sw=1.1)
    shade = [(cx + rr * (0.25 + 0.75 * math.cos(a)) if math.cos(a) > 0 else cx + rr * 0.25, cy + rr * 0.74 * math.sin(a))
             for a in [-math.pi / 2 + i * math.pi / 12 for i in range(13)]]
    BL.lines(hatch(shade, 60, 3.3, trim=3), sw=0.75, op=0.8)


# --------------------------------------------------------------------------- the walls
COURSE, BRICK, CAP = 0.067, 0.21, 0.102


def brick_face(L, x0, x1, y, z0, z1, op=1.0, tone=0.3, seed=1):
    """Running-bond brickwork on a street-facing plane between heights z0 and z1."""
    rr = random.Random(seed)
    crs, jts, tn = [], [], []
    n = int(round((z1 - z0) / COURSE))
    for j in range(n):
        za = z0 + j * COURSE
        if j:
            crs.append((P(x0, y, za), P(x1, y, za)))
        off = BRICK / 2 if (j + int(round(z0 / COURSE))) % 2 else 0.0
        x = x0 + off
        first = True
        while x < x1 - 0.01:
            if x > x0 + 0.01:
                jts.append((P(x, y, za + 0.004), P(x, y, za + COURSE - 0.004)))
            xb = min(x + BRICK, x1)
            xa = x if not first or off == 0 else x
            if rr.random() < tone:
                k = rr.choice((1, 2, 2, 3))
                for i in range(k):
                    zz = za + COURSE * (i + 1) / (k + 1)
                    tn.append((P(xa + 0.018, y, zz), P(xb - 0.018, y, zz)))
            first = False
            x += BRICK
        if off:
            if rr.random() < tone:
                tn.append((P(x0 + 0.015, y, za + COURSE / 2), P(x0 + off - 0.015, y, za + COURSE / 2)))
    L.lines(crs, sw=0.85, op=op)
    L.lines(jts, sw=0.8, op=op)
    L.lines(tn, sw=0.55, op=op * 0.8)


def wall(y, h, name, seed):
    """One 1981 wall in black: shadow, faces, brickwork, cap course, lettering."""
    x0, x1 = WX0, WX1
    cast([(x0, y), (x1, y), (x1, y + TH), (x0, y + TH)], h)
    body = h - CAP
    front = [P(x0, y), P(x1, y), P(x1, y, h), P(x0, y, h)]
    BL.poly(front, sw=1.9)
    brick_face(BL, x0, x1, y, 0.0, body, tone=0.62, seed=seed)
    # rowlock cap
    BL.lines([(P(x0, y, body), P(x1, y, body))], sw=1.2)
    cj = []
    x = x0 + 0.072
    while x < x1 - 0.01:
        cj.append((P(x, y, body + 0.006), P(x, y, h - 0.004)))
        x += 0.072
    BL.lines(cj, sw=0.75, op=0.95)
    top = [P(x0, y, h), P(x1, y, h), P(x1, y + TH, h), P(x0, y + TH, h)]
    BL.poly(top, sw=1.7)
    tj = []
    x = x0 + 0.072
    while x < x1 - 0.01:
        tj.append((P(x, y, h), P(x, y + TH, h)))
        x += 0.072
    BL.lines(tj, sw=0.6, op=0.8)
    end = [P(x1, y), P(x1, y + TH), P(x1, y + TH, h), P(x1, y, h)]
    BL.poly(end, sw=1.8)
    ec = [(P(x1, y, k * COURSE), P(x1, y + TH, k * COURSE)) for k in range(1, int(body / COURSE) + 1)]
    BL.lines(ec, sw=0.8)
    BL.lines(hatch(end, 90, 2.5), sw=0.85, op=0.95)
    BL.lines(hatch(end, AY, 5.0), sw=0.6, op=0.7)
    # painted lettering, knocked out of the brickwork
    tf = front_tf(x0, y)
    base = -52 if h < 1.6 else -58
    BL.text(250, base, name, 44, 'Big Shoulders', anchor='middle', fill='#fff', stroke='#fff', sw=7.5, tf=tf, ls=2.2, weight=700)
    BL.text(250, base, name, 44, 'Big Shoulders', anchor='middle', fill='#fff', stroke='currentColor', sw=2.1, tf=tf, ls=2.2, weight=700)
    # keep the letters paper-white under the vermilion tint block as well
    RD_KNOCK.append((250, base, name, tf))
    grass_edge(P(x0, y), P(x1, y))
    grass_edge(P(x1, y), P(x1, y + TH), n=4)


def overprint(y, h81, h25, seed):
    """The 2025 wall on the vermilion plate: a tint block and its outline, new brickwork where it stands higher."""
    x0, x1 = WX0, WX1
    front = [P(x0, y), P(x1, y), P(x1, y, h25), P(x0, y, h25)]
    RD.poly(front, fill='currentColor', fop=0.15, stroke=False)
    if h25 > h81:
        RD.poly([P(x0, y, h81), P(x1, y, h81), P(x1, y, h25), P(x0, y, h25)], fill='currentColor', fop=0.13, stroke=False)
        brick_face(RD, x0, x1, y, h81, h25 - CAP, tone=0.62, seed=seed)
        RD.lines([(P(x0, y, h25 - CAP), P(x1, y, h25 - CAP))], sw=1.2)
        cj = []
        x = x0 + 0.072
        while x < x1 - 0.01:
            cj.append((P(x, y, h25 - CAP + 0.006), P(x, y, h25 - 0.004)))
            x += 0.072
        RD.lines(cj, sw=0.75)
        end = [P(x1, y, h81), P(x1, y + TH, h81), P(x1, y + TH, h25), P(x1, y, h25)]
        RD.poly(end, fill='currentColor', fop=0.2, sw=1.8)
        RD.lines(hatch(end, 90, 2.9), sw=0.8)
        back = [(P(x0, y + TH, h81), P(x0, y + TH, h25))]
        RD.lines(back, sw=1.4)
    else:
        end = [P(x1, y), P(x1, y + TH), P(x1, y + TH, h25), P(x1, y, h25)]
        RD.poly(end, fill='currentColor', fop=0.2, sw=0, stroke=False)
        RD.lines([(P(x1, y, h25), P(x1, y + TH, h25))], sw=2.2)
    top = [P(x0, y, h25), P(x1, y, h25), P(x1, y + TH, h25), P(x0, y + TH, h25)]
    if h25 > h81:
        RD.poly(top, fill='currentColor', fop=0.08, sw=1.8)
    RD.pline(front, sw=2.4, closed=True)
    for (u, v, name, tf) in RD_KNOCK:
        RD.text(u, v, name, 44, 'Big Shoulders', anchor='middle', fill='#fff', tf=tf, ls=2.2, weight=700)
    RD_KNOCK.clear()


def dim(L, x, y, h, unit, nunit, num, cap, year, side, wall_x):
    """A graduated dimension string beside a wall end, with its figure."""
    a, b = P(x, y), P(x, y, h)
    L.lines([(a, b)], sw=1.9)
    # extension lines from the wall
    L.lines([(P(wall_x + (0.07 if side > 0 else -0.07), y, h), P(x + side * 0.13, y, h)),
             (P(wall_x + (0.07 if side > 0 else -0.07), y), P(x + side * 0.13, y))], sw=1.0, op=0.9)
    # terminators and graduations
    for p in (a, b):
        L.lines([((p[0] - 8, p[1] + 5), (p[0] + 8, p[1] - 5))], sw=2.2)
    tk = []
    for i in range(1, nunit + 1):
        z = i * unit
        if z > h - 0.02:
            break
        q = P(x, y, z)
        ln = 9 if i % 5 else 15
        tk.append((q, (q[0] + side * ln, q[1] + side * ln * 0.577)))
    L.lines(tk, sw=1.0)
    # figure
    mid = P(x, y, h * (0.5 if side < 0 else 0.66))
    lx = mid[0] + side * 26
    L.lines([((mid[0] + side * 3, mid[1]), (lx + side * 8, mid[1]))], sw=1.2)
    anchor = 'start' if side > 0 else 'end'
    tx = lx + side * 18
    L.text(tx, mid[1] - 46, year, 37, 'Gloock', anchor=anchor, ls=4.0, halo=9)
    L.text(tx, mid[1] + 44, num, 100, 'Fraunces', anchor=anchor, halo=12, weight=600)
    L.text(tx, mid[1] + 80, cap, 23.5, 'Crimson Pro', anchor=anchor, ls=2.8, weight=700, halo=8)
    w = 245
    KEEP_OUT.append((min(tx, tx + side * w), mid[1] - 88, max(tx, tx + side * w), mid[1] + 92))


# --------------------------------------------------------------------------- staffage
def fig_shape(base, pts, hatches=(), sw=1.3, solid=False, smooth=True, shade=None):
    loc = spline(pts) if smooth else pts
    scr = [(base[0] + x * S, base[1] - y * S) for x, y in loc]
    if solid:
        BL.poly(scr, fill='currentColor', sw=sw)
        return scr
    BL.poly(scr, sw=sw)
    for (ang, gap, w, op) in hatches:
        BL.lines(hatch(scr, ang, gap), sw=w, op=op)
    if shade:
        x_cut, ang, gap, w = shade
        xs = base[0] + x_cut * S
        clip = [(max(p[0], xs), p[1]) for p in scr]
        BL.lines(hatch(clip, ang, gap), sw=w, op=0.9)
    return scr


def mir(h):
    return [(-x, y) for x, y in h] + [(x, y) for x, y in reversed(h)]


def fig_shadow(base, pts_list):
    for pts in pts_list:
        loc = spline(pts)
        sh = [(base[0] + x * S + (UX[0] * SUN[0] + UY[0] * SUN[1]) * y, base[1] + (UX[1] * SUN[0] + UY[1] * SUN[1]) * y) for x, y in loc]
        BL.lines(hatch(sh, AX, 3.3, trim=2), sw=0.95, op=0.9)


def buyers():
    """The couple at the head of the walk, seen from behind: plain hatched scale figures."""
    m = (650.0, 1238.0)
    w = (m[0] + 0.62 * S, 1238.0)
    # man
    m_tr = [(-0.195, 0.96), (0.195, 0.96), (0.19, 0.62), (0.168, 0.33), (0.152, 0.07), (0.056, 0.07), (0.052, 0.33), (0.028, 0.6),
            (0.0, 0.8), (-0.028, 0.6), (-0.052, 0.33), (-0.056, 0.07), (-0.152, 0.07), (-0.168, 0.33), (-0.19, 0.62)]
    m_to = mir([(0.055, 1.535), (0.088, 1.5), (0.17, 1.475), (0.228, 1.44), (0.242, 1.36), (0.215, 1.25), (0.197, 1.12), (0.192, 1.0),
                (0.202, 0.9)])
    m_al = [(-0.215, 1.445), (-0.255, 1.4), (-0.277, 1.25), (-0.289, 1.07), (-0.287, 0.93), (-0.294, 0.85), (-0.277, 0.8), (-0.252, 0.8),
            (-0.24, 0.86), (-0.234, 0.95), (-0.224, 1.1), (-0.207, 1.27)]
    m_ar = [(0.215, 1.45), (0.262, 1.4), (0.3, 1.25), (0.318, 1.12), (0.335, 0.98), (0.346, 0.9), (0.342, 0.835), (0.317, 0.812),
            (0.292, 0.84), (0.286, 0.92), (0.273, 1.02), (0.256, 1.14), (0.226, 1.28)]
    m_hd = [(0.0, 1.782), (0.052, 1.768), (0.082, 1.725), (0.087, 1.668), (0.08, 1.622), (0.055, 1.598), (0.0, 1.59), (-0.055, 1.598),
            (-0.08, 1.622), (-0.087, 1.668), (-0.082, 1.725), (-0.052, 1.768)]
    # woman
    w_sk = [(-0.148, 1.0), (0.148, 1.0), (0.192, 0.88), (0.228, 0.7), (0.248, 0.52), (0.0, 0.5), (-0.248, 0.52), (-0.228, 0.7), (-0.192, 0.88)]
    w_to = mir([(0.05, 1.41), (0.11, 1.39), (0.182, 1.36), (0.198, 1.29), (0.172, 1.2), (0.147, 1.08), (0.142, 1.02), (0.16, 0.96)])
    w_ar = [(0.172, 1.365), (0.205, 1.33), (0.225, 1.2), (0.238, 1.05), (0.24, 0.93), (0.245, 0.86), (0.232, 0.82), (0.212, 0.82), (0.203, 0.88),
            (0.198, 0.98), (0.19, 1.1), (0.168, 1.24)]
    w_al = [(-0.172, 1.365), (-0.215, 1.32), (-0.255, 1.17), (-0.285, 1.03), (-0.31, 0.92), (-0.327, 0.86), (-0.312, 0.82), (-0.286, 0.83),
            (-0.276, 0.92), (-0.25, 1.04), (-0.22, 1.16), (-0.176, 1.27)]
    w_hr = mir([(0.0, 1.668), (0.052, 1.657), (0.087, 1.615), (0.097, 1.55), (0.103, 1.47), (0.097, 1.415), (0.055, 1.4)])
    w_ll = [(-0.126, 0.53), (-0.034, 0.53), (-0.031, 0.38), (-0.044, 0.2), (-0.05, 0.09), (-0.096, 0.09), (-0.119, 0.22), (-0.129, 0.38)]
    w_lr = [(-x, y) for x, y in reversed(w_ll)]
    fig_shadow(m, [m_tr, m_to, m_hd, m_al])
    fig_shadow(w, [w_sk, w_to, w_hr, w_ll, w_lr])
    # woman first (she stands a little further from us on the right)
    for leg in (w_ll, w_lr):
        fig_shape(w, leg, hatches=((90, 4.6, 0.55, 0.7),), shade=(0.06 if leg is w_lr else -0.07, 90, 2.3, 0.6))
    for sx in (-1, 1):
        fig_shape(w, [(sx * 0.04, 0.1), (sx * 0.1, 0.1), (sx * 0.106, 0.03), (sx * 0.096, 0.0), (sx * 0.05, 0.0), (sx * 0.04, 0.03)], solid=True,
                  smooth=False)
    fig_shape(w, w_sk, hatches=((60, 3.1, 0.8, 0.95),), shade=(0.1, -60, 3.1, 0.7))
    # skirt pleats
    BL.lines([((w[0] + a * S, w[1] - 0.985 * S), (w[0] + a * 1.62 * S, w[1] - 0.525 * S)) for a in (-0.1, -0.05, 0.0, 0.05, 0.1)], sw=1.0)
    bag = [(0.2, 0.8), (0.335, 0.8), (0.342, 0.985), (0.193, 0.985)]
    BL.lines([((w[0] + 0.15 * S, w[1] - 1.37 * S), (w[0] + 0.215 * S, w[1] - 0.985 * S)),
              ((w[0] + 0.17 * S, w[1] - 1.37 * S), (w[0] + 0.32 * S, w[1] - 0.985 * S))], sw=1.2)
    fig_shape(w, bag, hatches=((0, 2.6, 0.9, 1.0), (90, 2.6, 0.7, 0.9)), smooth=False)
    fig_shape(w, w_to, hatches=((0, 4.4, 0.65, 0.8),), shade=(0.1, 60, 2.8, 0.7))
    fig_shape(w, w_ar, hatches=((0, 4.4, 0.65, 0.8),), shade=(0.2, 60, 2.6, 0.7))
    fig_shape(w, w_al, hatches=((0, 4.4, 0.65, 0.8),))
    hr = fig_shape(w, w_hr, solid=True)
    BL.add('<path d="%s" fill="none" stroke="#fff" stroke-width="0.9" stroke-linecap="round"/>' % ''.join(
        'M%.1f %.1fQ%.1f %.1f %.1f %.1f' % (w[0] + a * S, w[1] - 1.655 * S, w[0] + a * 1.5 * S, w[1] - 1.56 * S, w[0] + a * 1.25 * S, w[1] - 1.43 * S)
        for a in (-0.058, -0.036)))
    # man
    fig_shape(m, m_tr, hatches=((90, 3.0, 0.85, 0.95),), shade=(0.11, 60, 2.8, 0.7))
    BL.lines([((m[0], m[1] - 0.8 * S), (m[0], m[1] - 0.93 * S))], sw=1.1)
    for sx in (-1, 1):
        fig_shape(m, [(sx * 0.05, 0.078), (sx * 0.156, 0.078), (sx * 0.162, 0.02), (sx * 0.152, 0.0), (sx * 0.056, 0.0), (sx * 0.046, 0.02)],
                  solid=True, smooth=False)
    fig_shape(m, m_al, hatches=((45, 2.7, 0.85, 0.95),))
    fig_shape(m, m_ar, hatches=((45, 2.7, 0.85, 0.95),), shade=(0.27, -45, 2.7, 0.7))
    fig_shape(m, m_to, hatches=((45, 2.7, 0.85, 0.95),), shade=(0.11, -45, 2.7, 0.75))
    # vent and collar
    BL.lines([((m[0], m[1] - 0.9 * S), (m[0], m[1] - 1.12 * S))], sw=1.6)
    fig_shape(m, [(-0.066, 1.512), (0.066, 1.512), (0.058, 1.56), (-0.058, 1.56)], smooth=False, sw=1.1)
    fig_shape(m, [(-0.043, 1.535), (0.043, 1.535), (0.043, 1.61), (-0.043, 1.61)], smooth=False, sw=1.1)
    for sx in (-1, 1):
        BL.add('<ellipse cx="%.1f" cy="%.1f" rx="1.7" ry="3.8" fill="#fff" stroke="currentColor" stroke-width="0.9"/>' % (m[0] + sx * 0.088 * S, m[1] - 1.652 * S))
    fig_shape(m, m_hd, solid=True)
    BL.add('<path d="%s" fill="none" stroke="#fff" stroke-width="0.9" stroke-linecap="round"/>' % ''.join(
        'M%.1f %.1fQ%.1f %.1f %.1f %.1f' % (m[0] + a * S, m[1] - 1.765 * S, m[0] + a * 1.7 * S, m[1] - 1.69 * S, m[0] + a * 1.5 * S, m[1] - 1.6 * S)
        for a in (-0.05, -0.03)))
    # joined hands
    hx, hy = m[0] + 0.318 * S, m[1] - 0.845 * S
    BL.add(f'<ellipse cx="{hx:.1f}" cy="{hy:.1f}" rx="6.6" ry="7.6" fill="#fff" stroke="currentColor" stroke-width="1.2"/>')
    BL.lines([((hx - 4, hy - 2), (hx + 4, hy - 1)), ((hx - 4, hy + 2), (hx + 4, hy + 3))], sw=0.7)


def for_sale():
    x, y = -4.75, -1.0
    cast([(x, y), (x + 0.09, y), (x + 0.09, y + 0.09), (x, y + 0.09)], 1.55, gap=3.0)
    post = [P(x, y), P(x + 0.09, y), P(x + 0.09, y, 1.55), P(x, y, 1.55)]
    BL.poly(post, sw=1.3)
    BL.lines(hatch(post, 90, 3.2), sw=0.6, op=0.7)
    side = [P(x + 0.09, y), P(x + 0.09, y + 0.09), P(x + 0.09, y + 0.09, 1.55), P(x + 0.09, y, 1.55)]
    BL.poly(side, sw=1.2)
    BL.lines(hatch(side, 90, 2.0), sw=0.8)
    arm = [P(x - 0.12, y, 1.38), P(x + 0.95, y, 1.38), P(x + 0.95, y, 1.46), P(x - 0.12, y, 1.46)]
    BL.poly(arm, sw=1.2)
    BL.lines([(P(x + 0.26, y, 1.38), P(x + 0.26, y, 1.3)), (P(x + 0.84, y, 1.38), P(x + 0.84, y, 1.3))], sw=1.0)
    bd = [P(x + 0.18, y, 0.78), P(x + 0.92, y, 0.78), P(x + 0.92, y, 1.3), P(x + 0.18, y, 1.3)]
    BL.poly(bd, sw=1.5)
    tf = front_tf(x + 0.18, y, 0.78)
    BL.text(37, -30, 'FOR', 15, 'Gloock', anchor='middle', tf=tf, ls=1.5)
    BL.text(37, -11, 'SALE', 15, 'Gloock', anchor='middle', tf=tf, ls=1.5)
    BL.pline([P(x + 0.22, y, 0.82), P(x + 0.88, y, 0.82), P(x + 0.88, y, 1.26), P(x + 0.22, y, 1.26)], sw=0.6, closed=True)
    grass_edge(P(x - 0.05, y), P(x + 0.15, y), n=4)


# --------------------------------------------------------------------------- border, cartouche, captions
def guilloche_band(L, a, b, amp=13.0, lam=58.0, strands=6, sw=0.6, op=0.62):
    """A woven sine ribbon from a to b."""
    Ln = math.hypot(b[0] - a[0], b[1] - a[1])
    n = max(2, int(round(Ln / lam)))
    lam = Ln / n
    ux, uy = (b[0] - a[0]) / Ln, (b[1] - a[1]) / Ln
    nx, ny = -uy, ux
    steps = int(Ln / 2.0)
    for k in range(strands):
        ph = 2 * math.pi * k / strands
        pts = []
        for i in range(steps + 1):
            t = Ln * i / steps
            o = amp * math.sin(2 * math.pi * t / lam + ph) * (0.72 + 0.28 * math.cos(4 * math.pi * t / lam + 2 * ph))
            pts.append((a[0] + ux * t + nx * o, a[1] + uy * t + ny * o))
        L.pline(pts, sw=sw, op=op)


def rosette(L, c, r, petals=10, strands=7, sw=0.55, op=0.55, depth=0.36):
    for k in range(strands):
        ph = 2 * math.pi * k / strands
        pts = []
        for i in range(361):
            a = 2 * math.pi * i / 360
            rr = r * (1 - depth + depth * math.cos(petals * a + ph)) * (0.9 + 0.1 * math.cos(2 * petals * a - ph))
            pts.append((c[0] + rr * math.cos(a), c[1] + rr * math.sin(a)))
        L.pline(pts, sw=sw, op=op, closed=True)


def border():
    # guilloche ribbon round the plate, rosettes at the corners
    t, b_, l, r = 46, H - 46, 46, W - 46
    for a, b in (((l + 44, t), (r - 44, t)), ((l + 44, b_), (r - 44, b_)), ((l, t + 44), (l, b_ - 44)), ((r, t + 44), (r, b_ - 44))):
        guilloche_band(BL, a, b)
    for c in ((l, t), (r, t), (l, b_), (r, b_)):
        BL.circle(c, 30, fill='#fff')
        rosette(BL, c, 30)
        BL.circle(c, 5.2, fill='#fff', sw=0.9)
    BL.add(f'<rect x="22" y="22" width="{W - 44}" height="{H - 44}" fill="none" stroke="currentColor" stroke-width="2.2"/>')
    BL.add(f'<rect x="27.5" y="27.5" width="{W - 55}" height="{H - 55}" fill="none" stroke="currentColor" stroke-width="0.8"/>')
    BL.add(f'<rect x="69" y="69" width="{W - 138}" height="{H - 138}" fill="none" stroke="currentColor" stroke-width="0.8"/>')


def frame_and_caption():
    x0, y0, x1, y1 = FR
    BL.add(f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="none" stroke="currentColor" stroke-width="2.4"/>')
    BL.add(f'<rect x="{x0 + 6}" y="{y0 + 6}" width="{x1 - x0 - 12}" height="{y1 - y0 - 12}" fill="none" stroke="currentColor" stroke-width="0.8"/>')
    cy = (y1 + H - 69) / 2 + 9
    x = x0 + 10
    for tag in ('ILLUSTRATION', 'MODEL'):
        tw = len(tag) * 13.9 + 26
        BL.add(f'<rect x="{x}" y="{cy - 27}" width="{tw:.0f}" height="36" fill="none" stroke="currentColor" stroke-width="1.6"/>')
        BL.text(x + tw / 2, cy - 1.5, tag, 19, 'Inter', anchor='middle', ls=2.6, weight=600)
        x += tw + 12
    BL.text(x + 10, cy, QUAL, 25, 'Inter', weight=500)
    BL.text(x1 - 10, cy, 'ILLUSTRATIVE HOUSE AND YARD', 19, 'Inter', anchor='end', ls=3.2, weight=600, op=0.85)


def cartouche():
    x0, y0, x1, y1 = CART
    BL.add(f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="#fff" stroke="currentColor" stroke-width="2"/>')
    BL.add(f'<rect x="{x0 + 7}" y="{y0 + 7}" width="{x1 - x0 - 14}" height="{y1 - y0 - 14}" fill="none" stroke="currentColor" stroke-width="0.8"/>')
    for c in ((x0 + 7, y0 + 7), (x1 - 7, y0 + 7), (x0 + 7, y1 - 7), (x1 - 7, y1 - 7)):
        BL.circle(c, 4.2, fill='#fff', sw=0.9)
    cx = (x0 + x1) / 2
    BL.text(cx, y0 + 52, 'THE EPOCH LEDGER   \u00b7   PLATE II', 19.5, 'Crimson Pro', anchor='middle', ls=5.2, weight=700)
    BL.lines([((cx - 250, y0 + 70), (cx + 250, y0 + 70))], sw=0.9)
    BL.text(cx, y0 + 165, 'The Two Walls', 96, 'Gloock', anchor='middle', ls=1.0)
    BL.text(cx, y0 + 216, 'every buyer has to get past', 38, 'Crimson Pro', anchor='middle', style='italic')
    # ornamental rule
    ry = y0 + 248
    BL.lines([((cx - 250, ry), (cx - 16, ry)), ((cx + 16, ry), (cx + 250, ry))], sw=0.9)
    BL.add(f'<path d="M{cx - 9} {ry}L{cx} {ry - 6}L{cx + 9} {ry}L{cx} {ry + 6}Z" fill="currentColor"/>')
    # key to the two inks
    ky = y0 + 292
    BL.add(f'<rect x="{x0 + 62}" y="{ky - 15}" width="58" height="15" fill="currentColor"/>')
    BL.text(x0 + 140, ky, '1981', 31, 'Gloock', ls=2.5)
    BL.text(x0 + 244, ky, 'engraved in black', 31, 'Crimson Pro', style='italic')
    ky += 44
    RD.add(f'<rect x="{x0 + 62}" y="{ky - 15}" width="58" height="15" fill="currentColor"/>')
    RD.text(x0 + 140, ky, '2025', 31, 'Gloock', ls=2.5)
    RD.text(x0 + 244, ky, 'overprinted in vermilion', 31, 'Crimson Pro', style='italic')


def build():
    # figures for the lettering first, so the lawn can keep clear of them
    labels = []
    labels.append((BL, WX0 - 0.42, W1Y, E81, 0.2, 12, '7.2', 'YEARS OF SAVING', '1981', -1, WX0))
    labels.append((BL, WX0 - 0.42, W2Y, P81, 0.0515 * 5, 9, '41%', 'OF INCOME', '1981', -1, WX0))
    labels.append((RD, WX1 + 0.5, W1Y, E25, 0.2, 12, '9.5', 'YEARS OF SAVING', '2025', 1, WX1))
    labels.append((RD, WX1 + 0.5, W2Y, P25, 0.0515 * 5, 9, '28%', 'OF INCOME', '2025', 1, WX1))
    hold_b, hold_r = Layer(), Layer()
    nx, ny = FR[2] - 44, FR[3] - 46
    hold_r.text(nx, ny, 'By 2025, the two had reversed.', 45, 'Crimson Pro', anchor='end', style='italic')
    hold_r.lines([((nx - 520, ny - 52), (nx, ny - 52))], sw=1.3)
    hold_r.add(f'<path d="M{nx - 520} {ny - 52}l9 -6l9 6l-9 6Z" fill="currentColor"/>')
    KEEP_OUT.append((nx - 540, ny - 66, nx + 20, ny + 22))
    for (L, *a) in labels:
        dim(hold_b if L is BL else hold_r, *a)
    BL.add('<g clip-path="url(#frame)">')
    RD.add('<g clip-path="url(#frame)">')
    lawn_lines()
    ground()
    tufts()
    house()
    wall(W2Y, P81, 'THE PAYMENT TO STAY IN', 5)
    overprint(W2Y, P81, P25, 15)
    wall(W1Y, E81, 'THE MONEY TO GET IN', 3)
    overprint(W1Y, E81, E25, 13)
    for_sale()
    buyers()
    BL.s += hold_b.s
    RD.s += hold_r.s
    cartouche()
    BL.add('</g>')
    RD.add('</g>')
    frame_and_caption()
    border()


def html():
    def face(fam, fn, w=400, st='normal'):
        return ("@font-face{font-family:'%s';src:url('file://%s/%s');font-weight:%d;font-style:%s;}" % (fam, FONTS, fn, w, st))
    css = ''.join([
        face('Gloock', 'Gloock-Regular.ttf'), face('Crimson Pro', 'CrimsonPro-Regular.ttf'),
        face('Crimson Pro', 'CrimsonPro-Bold.ttf', 700), face('Crimson Pro', 'CrimsonPro-Italic.ttf', 400, 'italic'),
        face('Fraunces', 'Fraunces-600.ttf', 600), face('Big Shoulders', 'BigShoulders-Bold.ttf', 700), face('Inter', 'Inter-Medium.otf', 500), face('Inter', 'Inter-SemiBold.otf', 600),
        'html,body{margin:0;background:#fff;}svg{display:block;}',
        '#black{color:#000;}#red{color:#000;}body.both #red{color:#d8421f;mix-blend-mode:multiply;}',
        'body.black #red{display:none;}body.red #black{display:none;}',
    ])
    x0, y0, x1, y1 = FR
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body class="both">'
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            f'<defs><clipPath id="frame"><rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}"/></clipPath></defs>'
            f'<g id="black">{"".join(BL.s)}</g><g id="red">{"".join(RD.s)}</g></svg></body></html>')


# --------------------------------------------------------------------------- printing: paper and two inks
def compose(work, out):
    import numpy as np
    from PIL import Image, ImageDraw, ImageFilter
    rng = np.random.default_rng(5)

    def ink(fn):
        im = Image.open(os.path.join(work, fn)).convert('L').resize((W, H), Image.LANCZOS)
        a = 1.0 - np.asarray(im, dtype=np.float32) / 255.0
        return a

    def blur(a, r):
        return np.asarray(Image.fromarray(np.clip(a * 255, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)), dtype=np.float32) / 255.0

    def field(sig, amp):
        n = rng.standard_normal((H // 4 + 2, W // 4 + 2)).astype(np.float32)
        im = Image.fromarray(np.clip(n * 40 + 128, 0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(sig))
        f = np.asarray(im, dtype=np.float32)
        f = (f - f.mean()) / (f.std() + 1e-6)
        return f * amp

    k, v = ink('black.png'), ink('red.png')
    # ink spreads a little into the paper, and takes unevenly
    k = np.clip(0.95 * k + 0.36 * blur(k, 0.9), 0, 1)
    v = np.clip(0.92 * v + 0.34 * blur(v, 0.9), 0, 1)
    take = 1.0 + field(22, 0.055) + field(1.2, 0.05)
    k = np.clip(k * take, 0, 1) ** 0.82
    v = np.clip(v * (take + field(40, 0.05)), 0, 1) ** 0.95
    # paper: warm laid stock with fibres and a faint chain-line pattern
    paper = np.empty((H, W, 3), np.float32)
    paper[:] = (239, 230, 208)
    tone = 1.0 + field(90, 0.012) + field(9, 0.008) + rng.standard_normal((H, W)).astype(np.float32) * 0.010
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    tone += 0.0035 * np.sin(yy * (2 * np.pi / 3.2)) + 0.004 * (np.abs(((xx + 40) % 172) - 86) < 1.1)
    fib = Image.new('L', (W, H), 128)
    d = ImageDraw.Draw(fib)
    for _ in range(2600):
        x, y = rng.uniform(0, W), rng.uniform(0, H)
        a = rng.uniform(0, np.pi)
        ln = rng.uniform(6, 26)
        d.line([(x, y), (x + ln * np.cos(a), y + ln * np.sin(a))], fill=int(128 + rng.choice((-1, 1)) * rng.uniform(5, 13)), width=1)
    tone += (np.asarray(fib.filter(ImageFilter.GaussianBlur(0.6)), dtype=np.float32) - 128) / 255.0 * 0.5
    edge = np.minimum(np.minimum(xx, W - 1 - xx) / (W * 0.5), np.minimum(yy, H - 1 - yy) / (H * 0.5))
    tone *= 0.93 + 0.07 * np.clip(edge * 3.2, 0, 1) ** 0.7
    paper *= tone[..., None]
    paper[..., 2] *= (0.975 + 0.025 * np.clip(edge * 3.2, 0, 1))[...]          # warmer toward the edges
    # two impressions, multiplied onto the sheet
    K = np.array((27, 24, 22), np.float32) / 255.0
    V = np.array((205, 58, 30), np.float32) / 255.0
    img = paper * (1 - v[..., None] * (1 - V)) * (1 - k[..., None] * (1 - K))
    img += rng.standard_normal((H, W, 1)).astype(np.float32) * 1.1
    Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).save(out)
    print('wrote', out)


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'svg':
        build()
        os.makedirs(sys.argv[2], exist_ok=True)
        with open(os.path.join(sys.argv[2], 'plate.html'), 'w') as f:
            f.write(html())
        print('items', len(BL.s), len(RD.s))
    elif mode == 'compose':
        compose(sys.argv[2], sys.argv[3])
