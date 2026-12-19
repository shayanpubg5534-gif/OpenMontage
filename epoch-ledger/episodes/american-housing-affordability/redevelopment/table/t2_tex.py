"""T2, "The pop-up bust": the printing on the book's spread, a hand-drawn subdivision plat on ledger-cream paper.
Two page images (left and right of the fold), drawn at twice the size and reduced.

    python3 t2_tex.py            (system Python: Pillow only)

Words and numbers on the page: the four lines of the title block and the lot numbers 1 to 17. Nothing else.
"""
import math
import os
import random
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..'))
import rd
import t2_plat as P
from tlib_b import SCRATCH

PXMM = 12           # final pixels per millimetre
SS = 2              # drawn at twice that
INK = (40, 36, 32)
BLUE = (92, 122, 152)
FAINT = (150, 170, 190)
PAPER = rd.LEDGER


class Page:
    """One page: x from x0 to x0 + 330 mm, y from -175 to 175 mm (+y up the image)."""

    def __init__(self, x0):
        self.x0 = x0
        self.s = PXMM * SS
        self.im = Image.new('RGB', (int(P.HALF_W * self.s), int(2 * P.HALF_H * self.s)), PAPER)
        self.d = ImageDraw.Draw(self.im)

    def pt(self, x, y):
        return ((x - self.x0) * self.s, (P.HALF_H - y) * self.s)

    def line(self, pts, w=0.3, fill=INK, dash=None):
        if dash:
            for seg in dashes(pts, *dash):
                self.line(seg, w, fill)
            return
        q = [self.pt(*p) for p in pts]
        self.d.line(q, fill=fill, width=max(1, int(round(w * self.s))), joint='curve')

    def circle(self, x, y, r, w=0.3, fill=INK, solid=None):
        cx, cy = self.pt(x, y)
        rr = r * self.s
        self.d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=fill, width=max(1, int(round(w * self.s))), fill=solid)

    def poly(self, pts, fill):
        self.d.polygon([self.pt(*p) for p in pts], fill=fill)

    def font(self, path, cap_mm):
        f = ImageFont.truetype(path, 400)
        b = f.getbbox('H')
        return ImageFont.truetype(path, int(round(400 * cap_mm * self.s / (b[3] - b[1]))))

    def text(self, x, y, s, path, cap_mm, fill=INK, track=0.0, anchor='l'):
        """Baseline-left at (x, y) in mm. track: extra letter space, in parts of the cap height."""
        f = self.font(path, cap_mm)
        tr = track * cap_mm * self.s
        wdt = sum(f.getlength(c) + tr for c in s) - tr
        px, py = self.pt(x, y)
        if anchor == 'r':
            px -= wdt
        elif anchor == 'c':
            px -= wdt / 2
        for c in s:
            self.d.text((px, py), c, font=f, fill=fill, anchor='ls')
            px += f.getlength(c) + tr
        return wdt / self.s

    def width(self, s, path, cap_mm, track=0.0):
        f = self.font(path, cap_mm)
        tr = track * cap_mm * self.s
        return (sum(f.getlength(c) + tr for c in s) - tr) / self.s

    def save(self, name):
        out = self.im.resize((self.im.width // SS, self.im.height // SS), Image.LANCZOS)
        out.save(os.path.join(SCRATCH, name))
        return out


def dashes(pts, on, off):
    """Cut a polyline into dashes (mm)."""
    out, cur, left, draw = [], [pts[0]], on, True
    for a, b in zip(pts, pts[1:]):
        seg = math.hypot(b[0] - a[0], b[1] - a[1])
        pos = 0.0
        while seg - pos > left:
            pos += left
            t = pos / seg
            p = (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
            if draw:
                cur.append(p)
                out.append(cur)
            cur = [p]
            draw = not draw
            left = on if draw else off
        left -= seg - pos
        if draw:
            cur.append(b)
    if draw and len(cur) > 1:
        out.append(cur)
    return out


def curve(fn, x0, x1, step=3.0):
    n = max(2, int(abs(x1 - x0) / step))
    return [(x0 + (x1 - x0) * i / n, fn(x0 + (x1 - x0) * i / n)) for i in range(n + 1)]


def tree(pg, x, y, r, rnd):
    pts = []
    for i in range(19):
        a = 2 * math.pi * i / 18
        rr = r * (1 + 0.13 * math.sin(a * 5 + rnd.uniform(0, 6)) + rnd.uniform(-0.05, 0.05))
        pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    pts[-1] = pts[0]
    pg.line(pts, 0.22, BLUE)
    pg.circle(x, y, 0.35, 0.2, BLUE, solid=BLUE)


def draw_page(pg):
    hs = {h['n']: h for h in P.houses()}
    # the sheet border: a heavy rule and a fine one
    for inset, w in ((7.0, 0.75), (9.6, 0.22)):
        a, b = P.HALF_W - inset, P.HALF_H - inset
        pg.line([(-a, -b), (a, -b), (a, b), (-a, b), (-a, -b)], w)
    A, B, C = P.HALF_ST['A'], P.HALF_ST['B'], P.HALF_ST['C']
    lim = P.HALF_W - 9.6
    # streets B and C run across the whole sheet; the spine road joins them and street A
    for fn, hw in ((P.sB, B), (P.sC, C)):
        for sgn in (-1, 1):
            for x0, x1 in ((-lim, -11.0), (11.0, lim)):
                if fn is P.sB and sgn == 1 or fn is P.sC and sgn == -1 or fn is P.sB and sgn == -1:
                    pg.line(curve(lambda x: fn(x) + sgn * hw, x0, x1), 0.32)
                else:
                    pg.line(curve(lambda x: fn(x) + sgn * hw, x0, x1), 0.32)
        pg.line(curve(fn, -lim, lim), 0.2, BLUE, dash=(5.0, 3.0))
    pg.line(curve(lambda x: P.sC(x) + C, -11.0, 11.0), 0.32)                 # street C closes the spine road
    # street A: on the left page, ending in a turning circle
    xa = -252.0
    pg.line(curve(lambda x: P.sA(x) + A, xa, -11.0), 0.32)
    pg.line(curve(lambda x: P.sA(x) - A, xa, 11.0), 0.32)
    pg.line([(xa + A * math.cos(math.radians(a)), P.sA(xa) + A * math.sin(math.radians(a))) for a in range(90, 271, 6)], 0.32)
    pg.line(curve(P.sA, xa, -1.0), 0.2, BLUE, dash=(5.0, 3.0))
    # the spine road (the fold runs down its middle)
    pg.line([(-11.0, P.sA(-11) + A), (-11.0, P.sB(-11) - B)], 0.32)
    pg.line([(11.0, P.sA(11) - A), (11.0, P.sB(11) - B)], 0.32)
    pg.line([(-11.0, P.sB(-11) + B), (-11.0, P.sC(-11) - C)], 0.32)
    pg.line([(11.0, P.sB(11) + B), (11.0, P.sC(11) - C)], 0.32)
    # lots
    for n, (row, col) in P.LOTS.items():
        x0, x1 = P.COLS[col]
        front, back = P.ROWS[row]
        pg.line(curve(front, x0, x1), 0.32)
        pg.line(curve(back, x0, x1), 0.3)
        for x in (x0, x1):
            pg.line([(x, front(x)), (x, back(x))], 0.3)
            for y in (front(x), back(x)):
                pg.circle(x, y, 0.9, 0.22, INK, solid=PAPER)                  # corner monuments
        pg.line(curve(lambda x: front(x) + P.SETBACK, x0 + 2.5, x1 - 2.5), 0.18, FAINT, dash=(2.2, 1.6))   # building line
        # the footprint the house is glued to
        h = hs[n]
        w, e, p, d = h['dims']
        ca, sa = math.cos(math.radians(h['yaw'])), math.sin(math.radians(h['yaw']))
        q = [(h['x'] + a * ca - b * sa, h['y'] + a * sa + b * ca) for a, b in ((-w / 2, 0), (w / 2, 0), (w / 2, d), (-w / 2, d), (-w / 2, 0))]
        pg.line(q, 0.2, BLUE)
        pg.line([q[0], q[2]], 0.14, FAINT)
        pg.line([q[1], q[3]], 0.14, FAINT)
        pg.text(x0 + 3.2, front(x0 + 6) + 3.4, str(n), rd.F_LABEL_B, 4.6, INK)
    # open ground: trees, a pond, the north point
    rnd = random.Random(77)
    for _ in range(13):
        x, y = rnd.uniform(-312, -258), rnd.uniform(-128, 40)
        if abs(y - P.sB(x)) > 17 and math.hypot(x + 285, y + 88) > 22:
            tree(pg, x, y, rnd.uniform(2.6, 4.4), rnd)
    for k, r in enumerate((15.0, 11.0, 6.5)):
        pts = []
        for i in range(41):
            a = 2 * math.pi * i / 40
            rr = r * (1 + 0.16 * math.sin(a * 3 + 0.7 + k * 0.4) + 0.08 * math.sin(a * 5 + 2.0))
            pts.append((-285 + rr * 1.15 * math.cos(a), -88 + rr * math.sin(a)))
        pg.line(pts, 0.2, BLUE)
    for x, y, r in ((262, -22, 3.6), (303, -12, 3.0), (258, 34, 4.0), (306, 40, 3.2), (296, 12, 2.6)):
        tree(pg, x, y, r, rnd)
    nx, ny = 281.0, 6.0
    pg.circle(nx, ny, 11.0, 0.3)
    pg.poly([(nx, ny + 15.0), (nx - 3.4, ny - 7.0), (nx, ny - 3.5)], INK)
    pg.line([(nx, ny + 15.0), (nx + 3.4, ny - 7.0), (nx, ny - 3.5), (nx, ny + 15.0)], 0.3)
    pg.text(nx, ny + 17.5, 'N', rd.F_LABEL_B, 4.2, INK, anchor='c')
    # the title block
    tx0, ty0, tx1, ty1 = P.TITLE
    for inset, w in ((0.0, 0.7), (2.4, 0.22)):
        pg.line([(tx0 + inset, ty0 + inset), (tx1 - inset, ty0 + inset), (tx1 - inset, ty1 - inset), (tx0 + inset, ty1 - inset),
                 (tx0 + inset, ty0 + inset)], w)
    left, right = tx0 + 12.0, tx1 - 12.0
    inner = right - left
    y = ty1 - 10.5 - 6.4
    pg.text(left, y, 'SINGLE-FAMILY HOMES STARTED', rd.F_LABEL_B, 6.4, INK, track=0.16)
    y -= 6.0
    pg.line([(left, y), (right, y)], 0.25, BLUE)
    s1, s2 = '2005  \u00b7  ABOUT 1.7 MILLION', '2011  \u00b7  ABOUT 430,000'
    c1 = inner * 0.93 / pg.width(s1, rd.F_FIGURE, 1.0)
    c2 = inner / pg.width(s2, rd.F_FIGURE, 1.0)
    y -= 7.5 + c1
    pg.text(left, y, s1, rd.F_FIGURE, c1, (84, 104, 128))
    y -= 9.0 + c2
    pg.text(left, y, s2, rd.F_FIGURE, c2, INK)
    y -= 6.5
    pg.line([(left, y), (right, y)], 0.25, BLUE)
    y -= 6.5 + 5.6
    # a small house mark, then the key
    hx = left + 4.6
    pg.line([(hx - 4.2, y), (hx + 4.2, y), (hx + 4.2, y + 4.4), (hx, y + 7.8), (hx - 4.2, y + 4.4), (hx - 4.2, y)], 0.45)
    pg.text(left + 13.0, y, 'EACH HOUSE: 100,000 HOMES', rd.F_LABEL, 5.6, INK, track=0.12)
    return c1, c2, y - ty0


def main():
    os.makedirs(SCRATCH, exist_ok=True)
    for name, x0 in (('plat_L.png', -P.HALF_W), ('plat_R.png', 0.0)):
        pg = Page(x0)
        info = draw_page(pg)
        out = pg.save(name)
        print(name, out.size, 'cap heights %.1f %.1f mm, room under the key %.1f mm' % info)
    # a reduced view of the whole spread, to proof the drawing
    L = Image.open(os.path.join(SCRATCH, 'plat_L.png'))
    R = Image.open(os.path.join(SCRATCH, 'plat_R.png'))
    both = Image.new('RGB', (L.width * 2, L.height))
    both.paste(L, (0, 0))
    both.paste(R, (L.width, 0))
    both.resize((1980, 1050), Image.LANCZOS).save(os.path.join(SCRATCH, 't2_plat_proof.png'))


if __name__ == '__main__':
    main()
