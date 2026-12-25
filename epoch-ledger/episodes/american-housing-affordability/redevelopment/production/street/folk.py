#!/usr/bin/env python3
"""Paper people with a skeleton in space (experiment, December 22, 2026). Separate from opening/people.py, which stays.

The film's puppets are flat: a side and a front that slide into each other, limbs that turn in one plane, no back. Here
a person is a jointed skeleton in three dimensions with a body, clothes, head, hair and hands built around it. Every
frame each piece is projected through the scene's own camera and cut again as a sheet of the same paper, with the same
light edge and the same shadow on the sheet behind. So the look stays the film's, and a person can turn round, walk
into the picture, bend a wrist, close a hand.

Axes: x right, y up, z away from the camera, metres. A heading of 0 looks at the camera, 90 degrees looks to the right of
the picture, 180 looks away. A local frame is a matrix whose columns are the person's own right, up and forward.
"""
import atexit
import math
import sys

import numpy as np
import skia

import people as P
from people import ss, lerp, clamp, bump

PI = math.pi


def V(*a):
    return np.array(a, float)


def unit(v):
    n = math.sqrt(float(v @ v))
    return v / n if n > 1e-9 else v


def heading(h):
    s, c = math.sin(h), math.cos(h)
    return np.array(((-c, 0, s), (0, 1, 0), (-s, 0, -c)), float)


def yaw(a):                                   # towards one's own right
    s, c = math.sin(a), math.cos(a)
    return np.array(((c, 0, s), (0, 1, 0), (-s, 0, c)), float)


def pitch(a):                                 # bowing forward
    s, c = math.sin(a), math.cos(a)
    return np.array(((1, 0, 0), (0, c, -s), (0, s, c)), float)


def roll(a):                                  # leaning to one's own right
    s, c = math.sin(a), math.cos(a)
    return np.array(((c, s, 0), (-s, c, 0), (0, 0, 1)), float)


def ik(a, t, l1, l2, pole):
    """Two bones from a towards t; the joint between them bulges towards pole. -> joint, end"""
    d = t - a
    n = math.sqrt(float(d @ d))
    u = d / max(n, 1e-9)
    n = clamp(n, abs(l1 - l2) + 1e-3, (l1 + l2) * 0.9985)
    x = (n * n + l1 * l1 - l2 * l2) / (2 * n)
    h = math.sqrt(max(0.0, l1 * l1 - x * x))
    q = unit(pole - u * float(pole @ u))
    return a + u * x + q * h, a + u * n


def table(rows, n):
    """Rows (v, a, b, c...) resampled at n even steps of v through a Catmull-Rom curve."""
    R = np.array(rows, float)
    v = np.linspace(R[0, 0], R[-1, 0], n)
    out = np.zeros((n, R.shape[1]))
    m = np.gradient(R[:, 1:], R[:, 0], axis=0)
    i = np.clip(np.searchsorted(R[:, 0], v, side='right') - 1, 0, len(R) - 2)
    h = (R[i + 1, 0] - R[i, 0])[:, None]
    u = ((v - R[i, 0]) / h[:, 0])[:, None]
    p0, p1, m0, m1 = R[i, 1:], R[i + 1, 1:], m[i] * h, m[i + 1] * h
    out[:, 0] = v
    out[:, 1:] = (2 * u ** 3 - 3 * u ** 2 + 1) * p0 + (u ** 3 - 2 * u ** 2 + u) * m0 + (-2 * u ** 3 + 3 * u ** 2) * p1 + (u ** 3 - u ** 2) * m1
    return out


def hull(p):
    """Convex hull of an (n, 2) array, counter-clockwise."""
    p = p[np.lexsort((p[:, 1], p[:, 0]))]
    q = [tuple(v) for v in p]
    lo, up = [], []
    for part, seq in ((lo, q), (up, q[::-1])):
        for r in seq:
            while len(part) >= 2 and (part[-1][0] - part[-2][0]) * (r[1] - part[-2][1]) - (part[-1][1] - part[-2][1]) * (r[0] - part[-2][0]) <= 0:
                part.pop()
            part.append(r)
    return lo[:-1] + up[:-1]


def ppath(pts, close=True):
    p = skia.Path()
    p.addPoly([skia.Point(float(x), float(y)) for x, y in pts], close)
    return p


def area(q):
    x, y = q[:, 0], q[:, 1]
    return 0.5 * float(np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y))


CIRC = np.linspace(0, 2 * PI, 18, endpoint=False)
CS, SN = np.cos(CIRC), np.sin(CIRC)
dark = P.dark


def mixc(a, b, u):
    return tuple(int(clamp(p + (q - p) * u, 0, 255)) for p, q in zip(a, b))


# =====================================================================================================================
# who they are. Colours of coat, hair, skin and tie are the established couple's (opening/people.py KINDS).
# =====================================================================================================================
def _kind(name, **k):
    d = dict(P.KINDS[name])
    d.update(k)
    return d


#        height, half-width, front, back: the shell of the coat over the hips (0 = hip joints)
SUIT = [(-0.185, .188, .128, .138), (-0.09, .190, .130, .140), (0.02, .178, .124, .122), (0.12, .166, .118, .108), (0.24, .180, .134, .118),
        (0.36, .196, .140, .128), (0.43, .200, .126, .126), (0.485, .188, .096, .106), (0.520, .142, .076, .090), (0.550, .088, .062, .074), (0.572, .064, .056, .064)]
COAT = [(-0.47, .222, .178, .190), (-0.34, .208, .160, .176), (-0.18, .190, .140, .158), (-0.05, .172, .126, .140), (0.05, .138, .108, .104), (0.10, .126, .100, .092),
        (0.16, .134, .108, .096), (0.25, .150, .128, .106), (0.33, .158, .134, .112), (0.39, .160, .112, .110), (0.435, .148, .086, .094), (0.468, .106, .064, .076), (0.495, .064, .050, .060), (0.512, .048, .044, .052)]
#         height on the head (0 chin, 1 crown), half-width, front, back, all in head heights
HEAD_M = [(0.0, .070, .300, -.170), (.04, .150, .366, -.070), (.10, .205, .380, .030), (.17, .250, .378, .130), (.25, .284, .370, .240), (.40, .305, .378, .370), (.55, .318, .386, .430),
          (.68, .322, .390, .450), (.80, .305, .372, .440), (.90, .250, .300, .370), (.97, .150, .180, .225), (1.0, .02, .02, .03)]
HEAD_F = [(0.0, .050, .280, -.190), (.04, .115, .345, -.080), (.10, .175, .362, .020), (.17, .230, .366, .120), (.25, .276, .368, .230), (.38, .311, .376, .360), (.55, .322, .382, .430),
          (.68, .322, .386, .450), (.80, .305, .366, .440), (.90, .250, .296, .370), (.97, .150, .180, .225), (1.0, .02, .02, .03)]

KINDS = {
    'man': _kind('man', H=1.80, fem=False, coat_rows=SUIT, head=HEAD_M, hh=0.262, sh=0.166, sh_y=0.424, hip=0.093, neck=0.056, skin=(200, 150, 116), lip=(158, 100, 82),
                 thigh=.445, shin=.430, upper=.288, fore=.258, eye=(.0195, .0108), brow_t=.0105, nose=1.10, iris=(70, 46, 30)),
    'woman': _kind('woman', H=1.67, fem=True, coat_rows=COAT, head=HEAD_F, hh=0.252, sh=0.136, sh_y=0.372, hip=0.088, neck=0.043, skin=(156, 106, 78), lip=(158, 56, 54),
                   thigh=.415, shin=.402, upper=.262, fore=.236, eye=(.0215, .0128), brow_t=.0075, nose=0.88, iris=(58, 34, 22)),
}


def face0():
    return dict(gaze=(0.0, 0.0), lid=0.0, blink=0.0, smile=0.0, smile_r=None, open=0.0, bin=0.0, bout=0.0, press=0.0)


_N = 40
_BUF = np.zeros((_N, _N, 4), np.uint8)
_SURF = skia.Surface(_BUF)
_WHITE = skia.Paint(AntiAlias=True, Color=skia.ColorWHITE)
FAULTS = {'simplify': 0, 'op': 0, 'kept': 0}                                                 # 'kept' is an outline no way could merge: render.py reports it


@atexit.register
def _report():
    if FAULTS['kept']:
        print('OUTLINES KEPT AS THEY WERE: %d' % FAULTS['kept'], file=sys.stderr)


def _mask(p, b):
    """The shape as a small picture of itself inside the box b."""
    c = _SURF.getCanvas()
    c.save()
    c.clear(0)
    c.scale(_N / max(b.width(), 1e-3), _N / max(b.height(), 1e-3))
    c.translate(-b.left(), -b.top())
    c.drawPath(p, _WHITE)
    c.restore()
    return _BUF[..., 3].astype(np.float32) / 255


def _same(m, p, b):
    """Is the outline p the shape m? (a lost piece shows as whole cells that differ)"""
    return float((np.abs(_mask(p, b) - m) > 0.6).sum()) <= 3


def _nudge(p, k):
    return p if k == 0 else P.tpath(p, skia.Matrix.Scale(1 + 1.3e-4 * k, 1 - 0.9e-4 * k))


def simp(p):
    """skia.Simplify gives up on some nearly touching outlines, and now and then loses a piece without saying so: so the
    result is compared with what went in. Then the same outline moved by a hair, or as it is."""
    b = p.getBounds()
    m = None
    for k in range(6):
        try:
            r = skia.Simplify(_nudge(p, k))
        except RuntimeError:
            r = None
        if r is not None:
            if m is None:
                m = _mask(p, b)
            if _same(m, r, b):
                return r
        FAULTS['simplify'] += 1
    r = _pieces(_contours(p), p)
    if r is not None:
        return r
    FAULTS['kept'] += 1
    p.setFillType(skia.PathFillType.kWinding)
    return p


def _contours(p):
    out, cur = [], []
    for v, pts in p:
        if v == skia.Path.kMove_Verb:
            cur = [pts[0]]
        elif v == skia.Path.kLine_Verb:
            cur.append(pts[1])
        elif v == skia.Path.kClose_Verb and len(cur) > 2:
            out.append(np.array([(q.x(), q.y()) for q in cur]))
            cur = []
    return out


def _path(us):
    p = skia.Path()
    for u in us:
        p.addPoly([skia.Point(float(x), float(y)) for x, y in u], True)
    return p


def _blocks(us, n):
    rs = [skia.Simplify(_path(us[i:i + n])) for i in range(0, len(us), n)]
    while len(rs) > 1:
        rs = [skia.Op(rs[i], rs[i + 1], skia.PathOp.kUnion_PathOp) if i + 1 < len(rs) else rs[i] for i in range(0, len(rs), 2)]
    return rs[0]


def _one(us):
    b = skia.OpBuilder()
    for u in us:
        b.add(_path([u]), skia.PathOp.kUnion_PathOp)
    return b.resolve()


def _pieces(ps, raw):
    """One outline out of many small polygons, by the first of six ways whose result is what went in; None if none is."""
    if not ps:
        return None
    b = raw.getBounds()
    m = _mask(raw, b)
    grid = lambda k: [np.round(u * k) / k for u in ps]
    for fn in (lambda: _blocks(ps, 48), lambda: _blocks(ps, 17), lambda: _blocks(grid(16), 48), lambda: _blocks(grid(8), 31), lambda: _one(ps), lambda: _one(grid(16))):
        try:
            r = fn()
        except RuntimeError:
            r = None
        if r is not None and _same(m, r, b):
            return r
        FAULTS['simplify'] += 1
    return None


def merge(ps):
    """One outline out of many small polygons (screen points, all wound the same way). In blocks, then the blocks: quicker
    than one big Simplify, and it does not choke on the seams."""
    ps = [np.asarray(u, float) for u in ps]
    raw = _path(ps)
    r = _pieces(ps, raw)
    return simp(raw) if r is None else r


def op_(a, b, how):
    """The same care for one shape cut by another."""
    q = a.getBounds()
    box = skia.Rect.MakeLTRB(q.left(), q.top(), q.right(), q.bottom())
    if how == skia.PathOp.kUnion_PathOp:
        box.join(b.getBounds())
    if box.isEmpty():
        return skia.Path()
    ma, mb = _mask(a, box), _mask(b, box)
    m = {skia.PathOp.kIntersect_PathOp: ma * mb, skia.PathOp.kDifference_PathOp: ma * (1 - mb), skia.PathOp.kUnion_PathOp: np.maximum(ma, mb)}.get(how)
    for k in range(6):
        try:
            r = skia.Op(a, _nudge(b, k), how)
        except RuntimeError:
            r = None
        if r is not None and (m is None or _same(m, r, box)):
            return r
        FAULTS['op'] += 1
    FAULTS['kept'] += 1
    return skia.Path() if how == skia.PathOp.kDifference_PathOp else a


class Folk:
    def __init__(self, kind, seed=1.0):
        self.kind, self.seed = kind, seed
        self.c = c = KINDS[kind]
        self.k = c['H'] / (1.80 if not c['fem'] else 1.67)
        self.hip_y = 0.082 + 0.993 * (c['thigh'] + c['shin'])
        self.rows = table(c['coat_rows'], 20)
        self.hd = table(c['head'], 22)
        self.hair = self._hair_rows()

    # ---- the skeleton ------------------------------------------------------------------------------------------------
    def rest(self, x, z, h):
        """Standing at (x, z), looking along heading h."""
        B = heading(h)
        c = self.c
        a = c['hip'] * 0.98
        at = lambda s, fw=0.0: V(x, 0.082, z) + B[:, 0] * s * a + B[:, 2] * fw
        return dict(pelvis=V(x, self.hip_y, z), h=h, pyaw=0.0, proll=0.0, ppitch=0.0, lean=0.03, side=0.0, twist=0.0, shrug=(0.0, 0.0), breath=0.0,
                    feet={'R': dict(at=at(1), h=h - 0.10, pitch=0.0, toe=0.0), 'L': dict(at=at(-1, 0.02), h=h + 0.10, pitch=0.0, toe=0.0)},
                    arms={s: dict(swing=0.04, out=0.10, bend=0.22, target=None, pole=None, hand=None, curl=0.35, spread=0.0, palm=None) for s in 'RL'},
                    head=dict(yaw=0.0, pitch=0.0, roll=0.0), face=face0(), swing=(0.0, 0.0), hairsw=0.0)

    def solve(self, po):
        c = self.c
        S = {}
        Bh = heading(po['h'])
        Bp = Bh @ yaw(po['pyaw']) @ pitch(po['ppitch']) @ roll(po['proll'])
        p0 = po['pelvis']
        S['Bp'], S['Bh'], S['p0'] = Bp, Bh, p0
        # the spine, from hips to neck, in even steps
        n = len(self.rows)
        ys = self.rows[:, 0]
        top = ys[-1]
        cen, bas = [], []
        base = p0.copy()
        for i, y in enumerate(ys):
            u = clamp(y / top)
            B = Bp @ yaw(po['twist'] * u ** 0.8) @ pitch(po['lean'] * (0.35 + 0.65 * u) if y > 0 else 0.0) @ roll((po['side'] - po['proll']) * u if y > 0 else 0.0)
            if i and ys[i - 1] >= 0:
                base = base + B[:, 1] * (y - ys[i - 1])
            elif i and y > 0:
                base = p0 + B[:, 1] * y
            cen.append(base.copy() if y >= 0 else p0 + Bp[:, 1] * y)
            bas.append(B)
        if po.get('sit'):
            self._lap(po, ys, cen, bas, Bp, Bh)
        S['cen'], S['bas'] = cen, bas
        Bc = bas[-1]
        S['Bc'] = Bc
        at = lambda y: self._spine(S, y)
        for i, s in enumerate('RL'):
            sg = 1 if s == 'R' else -1
            o, B = at(c['sh_y'] + 0.030 * po['shrug'][i] + 0.004 * po['breath'])
            S['sh' + s] = o + B[:, 0] * sg * c['sh']
        o, B = at(top)
        hp = po['head']
        Bn = B @ yaw(hp['yaw'] * 0.35) @ pitch(hp['pitch'] * 0.4 + 0.10) @ roll(hp['roll'] * 0.4)
        nk = 0.036 if not c['fem'] else 0.040
        S['neck0'], S['neck1'] = o - B[:, 1] * 0.05, o + Bn[:, 1] * nk
        Bhd = Bh @ yaw(po['pyaw'] + po['twist'] + hp['yaw']) @ pitch(hp['pitch']) @ roll(hp['roll'])
        S['Bhd'] = Bhd
        hh = c['hh']
        S['chin'] = S['neck1'] + Bhd[:, 1] * (-0.022) + Bhd[:, 2] * 0.012                   # the height of the chin, over the neck
        # legs
        for i, s in enumerate('RL'):
            sg = 1 if s == 'R' else -1
            F = po['feet'][s]
            hip = p0 + Bp[:, 0] * sg * c['hip'] - Bp[:, 1] * 0.0
            Bf = heading(F['h']) @ pitch(-F['pitch'])
            S['Bf' + s] = Bf
            pole = Bp[:, 2] * 0.6 + heading(F['h'])[:, 2] * 0.7 + Bp[:, 0] * sg * 0.05
            S['hip' + s] = hip
            S['kn' + s], S['an' + s] = ik(hip, F['at'], c['thigh'], c['shin'], pole)
        # arms
        for i, s in enumerate('RL'):
            sg = 1 if s == 'R' else -1
            A = po['arms'][s]
            sh = S['sh' + s]
            B = Bc
            if A['target'] is not None:
                pole = A['pole'] if A['pole'] is not None else -B[:, 2] * 0.8 + B[:, 0] * sg * 0.35 - B[:, 1] * 0.5
                el, wr = ik(sh, A['target'], c['upper'], c['fore'], pole)
            else:
                Ba = B @ roll(sg * -A['out'] * -1.0 * -1.0) if False else B
                d1 = -Ba[:, 1] * math.cos(A['swing']) * math.cos(A['out']) + Ba[:, 2] * math.sin(A['swing']) + Ba[:, 0] * sg * math.sin(A['out'])
                el = sh + unit(d1) * c['upper']
                a2 = A['swing'] + A['bend']
                d2 = -Ba[:, 1] * math.cos(a2) + Ba[:, 2] * math.sin(a2) + Ba[:, 0] * sg * math.sin(A['out'] * 0.25)
                wr = el + unit(d2) * c['fore']
            S['el' + s], S['wr' + s] = el, wr
        return S

    def _lap(self, po, ys, cen, bas, Bp, Bh):
        """Sitting: the rows of the coat below the hips go forward over the thighs, and hang from the knees."""
        c, p0 = self.c, po['pelvis']
        f = Bh[:, 2]
        fall = clamp((p0[1] - po.get('ground', 0.0) - c['shin'] - 0.082) / c['thigh'], -0.4, 0.8)
        th = unit(f * math.sqrt(1 - fall * fall) - V(0, 1, 0) * fall)
        o, last = p0.copy(), 0.0
        for i in range(len(ys) - 1, -1, -1):
            if ys[i] >= 0:
                continue
            q = -float(ys[i])
            u = clamp(q / 0.10)
            d = unit(-Bp[:, 1] * (1 - u) + th * u)
            v = clamp((q - c['thigh'] + 0.03) / 0.08)
            d = unit(d * (1 - v) - V(0, 1, 0) * v)
            o = o + d * (q - last)
            last = q
            x = Bp[:, 0]
            z = unit(np.cross(x, -d))
            cen[i] = o.copy()
            bas[i] = np.stack([unit(np.cross(-d, z)), -d, z], 1)

    def _spine(self, S, y):
        ys = self.rows[:, 0]
        i = int(np.clip(np.searchsorted(ys, y) - 1, 0, len(ys) - 2))
        u = (y - ys[i]) / (ys[i + 1] - ys[i])
        return S['cen'][i] * (1 - u) + S['cen'][i + 1] * u, S['bas'][i] * (1 - u) + S['bas'][i + 1] * u

    # ---- the hair, as a shell over the head ----------------------------------------------------------------------------
    def _hair_rows(self):
        if self.c.get('cut3'):                                                     # the supporting cast's own hair (street/cast.py)
            import cast
            return cast.hair(self)
        n, m = 56, 15
        ph = np.linspace(-PI, PI, n)
        q = np.abs(ph)
        if self.c['fem']:                                                          # a bob to the jaw, a fringe swept from a parting
            rows = table([(-.10, .345, .20, .43), (-.02, .385, .27, .485), (.10, .402, .33, .515), (.28, .408, .375, .53), (.46, .402, .405, .53), (.64, .386, .415, .52),
                          (.80, .352, .398, .49), (.92, .280, .318, .405), (1.0, .165, .185, .24), (1.045, .02, .02, .03)], 60)
            lo = np.interp(ph, [-PI, -1.30, -1.13, -1.02, -.80, -.50, -.20, .10, .45, .78, 1.00, 1.12, 1.30, PI], [-.07, -.10, -.02, .30, .58, .635, .665, .70, .755, .72, .44, .02, -.10, -.07])
        else:                                                                      # short at the sides, longer on top, parted on his left
            src = table(self.c['head'], 60)
            g = np.interp(src[:, 0], [0, .3, .5, .7, .85, 1.0], [.018, .020, .030, .046, .062, .075])
            rows = np.stack([src[:, 0], src[:, 1] + g, src[:, 2] + g, src[:, 3] + g], 1)
            rows[:, 0] = np.where(src[:, 0] > .6, src[:, 0] + (src[:, 0] - .6) * .17, src[:, 0])
            lo = np.interp(ph, [-PI, -2.2, -1.85, -1.72, -1.55, -1.40, -1.28, -1.10, -.72, -.45, .10, .60, .95, 1.18, 1.28, 1.40, 1.55, 1.72, 1.85, 2.2, PI],
                           [.17, .19, .30, .52, .50, .40, .60, .74, .785, .835, .80, .765, .735, .66, .58, .40, .50, .52, .30, .19, .17])
        hi = rows[-1, 0]
        s = np.linspace(0, 1, m) ** 0.85
        vv = lo[None, :] + (hi - lo[None, :]) * s[:, None]
        a, cf, cb = (np.interp(vv, rows[:, 0], rows[:, i]) for i in (1, 2, 3))
        if not self.c['fem']:                                                      # the lift over the forehead, swept to his right
            f = np.exp(-((ph[None, :] - .25) / .75) ** 2) * np.exp(-((vv - .93) / .16) ** 2)
            cf = cf + .040 * f
            vv = vv + .030 * f
            a = a * (1 + .03 * np.exp(-((ph[None, :] - 1.2) / .6) ** 2) * (vv > .75))
        x = a * np.sin(ph)[None, :]
        z = (cf - cb) / 2 + (cf + cb) / 2 * np.cos(ph)[None, :]
        return dict(x=x, y=vv, z=z, ph=ph, s=s)

    def _face_pt(self, ph, v, out=0.0):
        """Points on the head, local, metres: ph from the nose towards one's own right, v from chin (0) to crown (1)."""
        ph, v = np.asarray(ph, float), np.asarray(v, float)
        a, cf, cb = (np.interp(v, self.hd[:, 0], self.hd[:, i]) for i in (1, 2, 3))
        # a face is flatter than an egg: a rounded square in the front
        s, co = np.sin(ph), np.cos(ph)
        e = np.where(co > 0, 0.86, 1.0)
        x = a * np.sign(s) * np.abs(s) ** e
        z = (cf - cb) / 2 + (cf + cb) / 2 * np.sign(co) * np.abs(co) ** e
        h = self.c['hh']
        r = 1 + out / 0.36
        return np.stack([x * h * r, v * h, z * h * r], -1)

    # ---- drawing -------------------------------------------------------------------------------------------------------
    def draw(self, wd, po, light=(0.9, 0.86, 0.8), key=(-0.6, -0.8), rim=0.6, rimc=(255, 226, 176), contact=0.6, sheetsh=1.0, order=None, S=None):
        """key: towards the light, on the picture (x right, y down). Returns the solved skeleton."""
        S = S or self.solve(po)
        for name, z, items, box in self.parts(wd, po, S, key, rim, rimc, contact):
            lay(wd, items, box, light if name != 'shadow' else 0.0, name != 'shadow', self._sc, sheetsh)
        return S

    def pr(self, p):
        th = self._th
        p = np.asarray(p, float)
        d = p[..., 2] - th.ez
        return np.stack([th.W / 2 + th.sx + th.f * (p[..., 0] - th.ex) / d, th.hy - th.f * (p[..., 1] - th.ey) / d], -1)

    def ball(self, cs, rs, n=None):
        """A tube through round sections: centres (m, 3), radii in metres. -> a path."""
        cs = np.asarray(cs, float)
        c2 = self.pr(cs)
        r2 = np.asarray(rs, float) * self._th.f / (cs[:, 2] - self._th.ez)
        pts = c2[:, None, :] + r2[:, None, None] * np.stack([CS, SN], -1)[None]
        return self._pairs(pts)

    @staticmethod
    def _pairs(pts):
        p = skia.Path()
        for i in range(len(pts) - 1):
            q = hull(np.concatenate([pts[i], pts[i + 1]]))
            p.addPoly([skia.Point(*v) for v in q], True)
        out = simp(p)
        return out if out is not None else p

    def rings(self, cen, bas, a, cf, cb):
        """A shell through oval sections. -> (m, 24, 3) points"""
        ph = np.linspace(-PI, PI, 24, endpoint=False)
        s, co = np.sin(ph), np.cos(ph)
        out = []
        for o, B, a_, f_, b_ in zip(cen, bas, a, cf, cb):
            z = np.where(co > 0, f_, b_) * co
            out.append(o + np.outer(a_ * s, B[:, 0]) + np.outer(z, B[:, 2]))
        return np.array(out)

    def limb(self, a, b, c_, r0, r1, r2, n=7, bulge=0.0, soft=0.16):
        """An arm or a leg through its joint, the joint rounded as cloth is. radii at the root, the joint, the end."""
        pts, rad = [], []
        for i in range(n):
            u = i / (n - 1)
            pts.append(a + (b - a) * u)
            rad.append(lerp(r0, r1, u) + bulge * math.sin(PI * u))
        for i in range(1, n):
            u = i / (n - 1)
            pts.append(b + (c_ - b) * u)
            rad.append(lerp(r1, r2, u) + 0.4 * bulge * math.sin(PI * u))
        P_ = np.array(pts)
        # round the joint
        j = n - 1
        Q = P_.copy()
        for k_ in range(max(1, j - 2), min(len(P_) - 1, j + 3)):
            Q[k_] = P_[k_] * (1 - 2 * soft) + (P_[k_ - 1] + P_[k_ + 1]) * soft
        return Q, np.array(rad)

    # the pieces of a person, far to near ----------------------------------------------------------------------------------
    def parts(self, wd, po, S, key, rim, rimc, contact):
        th = self._th = wd.th
        c, k = self.c, self.k
        kx, ky = unit(V(*key))
        z0 = float(po['pelvis'][2])
        sc = self._sc = th.scale(z0)
        self.sty = dict(kx=kx, ky=ky, rim=rim, rimc=rimc, ew=max(0.8, min(0.0032 * sc, 1.5 * wd.k)), k=wd.k, sc=sc, th=th)
        eye = V(th.ex, th.ey, th.ez)
        out = []

        def boxof(items, pad=8):
            r = None
            for it in items:
                b = it[1].getBounds()
                r = b if r is None else skia.Rect.MakeLTRB(min(r.left(), b.left()), min(r.top(), b.top()), max(r.right(), b.right()), max(r.bottom(), b.bottom()))
            return skia.Rect.MakeLTRB(r.left() - pad, r.top() - pad, r.right() + pad, r.bottom() + pad)

        def put(name, z, items):
            if items:
                out.append((name, z, items, boxof(items)))
        # ---- shadows under the feet and the body
        if contact > 0:
            it = []
            g0 = po.get('ground', 0.0)
            for s in 'RL':
                F = po['feet'][s]
                up = max(0.0, float(S['an' + s][1]) - 0.082 - g0)
                g = contact * max(0.0, 1 - up / 0.13)
                f = heading(F['h'])[:, 2]
                o = V(S['an' + s][0], g0, S['an' + s][2]) + f * 0.05
                e = np.array([o + f * math.cos(a) * 0.155 + V(-f[2], 0, f[0]) * math.sin(a) * 0.065 for a in CIRC])
                if g > 0.02:
                    it.append(('soft', ppath(self.pr(e)), (0, 0, 0), g, 0.012 * sc))
            o = V(po['pelvis'][0], g0, po['pelvis'][2])
            e = np.array([o + V(math.cos(a) * 0.30, 0, math.sin(a) * 0.26) for a in CIRC])
            it.append(('soft', ppath(self.pr(e)), (0, 0, 0), contact * 0.42, 0.05 * sc))
            put('shadow', 1e3, it)
        # ---- legs
        depth = lambda p: float(p[2])
        for s in sorted('RL', key=lambda s: -depth(S['kn' + s]) - 0.5 * depth(S['an' + s])):
            put('leg', 500 + depth(S['kn' + s]), self._leg(S, po, s))
        # ---- arms: behind the body, or in front of it
        arms = {}
        for s in 'RL':
            m = 0.5 * (S['el' + s] + S['wr' + s])
            arms[s] = m
        ch, _ = self._spine(S, 0.22)
        behind = [s for s in 'RL' if po['arms'][s].get('layer', depth(arms[s]) > depth(ch) + (0.035 if abs(math.cos(po['h'])) > 0.5 else 0.0))]     # a scene may say which (layer=True: behind)
        for s in behind:
            put('arm' + s, 400, ([] if po['arms'][s].get('held') else self._hand(S, po, s)) + self._arm(S, po, s))
        head = self._head(S, po)
        put('hair', 350, head[:1])                                                        # the hair behind the neck
        put('body', 300, self._body(S, po))
        put('head', 200, head[1:])
        for s in 'RL':
            if s not in behind:
                put('arm' + s, 100, ([] if po['arms'][s].get('held') else self._hand(S, po, s)) + self._arm(S, po, s))
        return out

    # ---- small makers of items: a sheet with its shading ---------------------------------------------------------------------
    def piece(self, path, rgb, w, shade=0.22, lite=0.10, edge=0.42, soft=0.0):
        """One sheet of paper: the colour, the side turned from the light, the side turned to it, the cut edge.
        w: how wide the shaded strip is, metres."""
        Y = self.sty
        d = w * Y['sc']
        it = [('fill', path, rgb, edge)]
        m = skia.Matrix()
        m.setTranslate(Y['kx'] * d, Y['ky'] * d)
        sh = op_(path, P.tpath(path, m), skia.PathOp.kDifference_PathOp)
        it.append(('tone', sh, (0, 0, 0), shade, path, 0.30 * d if soft == 0 else soft * d))
        m = skia.Matrix()
        m.setTranslate(-Y['kx'] * d * 0.32, -Y['ky'] * d * 0.32)
        li = op_(path, P.tpath(path, m), skia.PathOp.kDifference_PathOp)
        it.append(('tone', li, Y['rimc'], lite + 0.30 * Y['rim'] * (lite > 0), path, 0.06 * d))
        return it

    def _leg(self, S, po, s):
        c = self.c
        hip, kn, an = S['hip' + s], S['kn' + s], S['an' + s]
        F, Bf = po['feet'][s], S['Bf' + s]
        it = []
        k = self.k
        # the shoe: sole points in the foot's frame; the toes stay on the ground when the heel comes up
        bt = pitch(F['toe'])
        ball = V(0, -0.066, 0.115)
        low = c['fem']
        w = 0.036 if low else 0.044
        side = []
        for (y, z, r) in ((-0.050, -0.058, w * .72), (-0.052, 0.0, w * .74), (-0.052, 0.06, w * .92), (-0.056, 0.115, w), (-0.060, 0.165, w * .82), (-0.066, 0.198, w * .50)):
            q = V(0, y, z)
            if z > 0.116:
                q = ball + bt @ (q - ball)
            side.append((an + Bf @ (q * k), r * k))
        cs, rs = np.array([p for p, _ in side]), [r * (0.62 if low else 0.72) for _, r in side]
        shoe = self.ball(cs, rs)
        # the sole's width from the front: a hull of the flat sole
        sole = []
        for (x, z) in ((-.74, -.075), (.74, -.075), (.70, .0), (1.0, .10), (.86, .17), (.35, .212), (-.35, .212), (-.86, .17), (-1.0, .10), (-.70, .0)):
            q = V(x * w, -0.080, z)
            if z > 0.116:
                q = ball + bt @ (q - ball)
            sole.append(an + Bf @ (q * k))
        sole = np.array(sole)
        up = sole + (Bf @ V(0, 0.030, 0)) * k
        pk = skia.Path()
        pk.addPoly([skia.Point(*v) for v in hull(self.pr(np.concatenate([sole, up])))], True)
        shoe = op_(shoe, pk, skia.PathOp.kUnion_PathOp)
        it += self.piece(shoe, c['shoe'], 0.020, 0.30, 0.10, 0.45)
        if c['fem']:
            Q, r = self.limb(hip, kn, an + V(0, -0.012, 0), 0.080, 0.054, 0.034, bulge=0.004)
            n = len(Q)
            r = r + np.array([0.013 * math.sin(PI * clamp((i / (n - 1) - 0.52) / 0.36)) if i / (n - 1) > 0.52 else 0.0 for i in range(n)])      # the calf
            it += self.piece(self.ball(Q, r), c['legs'], 0.030, 0.26, 0.05, 0.25)
        else:
            fold = heading(F['h'])[:, 2]
            Q, r = self.limb(hip, kn, an + V(0, -0.020, 0) + fold * 0.006, 0.090, 0.066, 0.064, bulge=0.002)
            leg = self.ball(Q, r)
            it += self.piece(leg, c['legs'], 0.045, 0.30, 0.06, 0.38)
            it += self._folds(kn, unit(kn - hip), unit(an - kn), 0.066, leg)
            # the crease down the front of the trousers
            f = unit(heading(F['h'])[:, 2] * 0.5 + S['Bp'][:, 2] * 0.5)
            if f[2] < 0.2 and c.get('crease', True):
                pts = np.array([hip * 0.45 + kn * 0.55 + f * 0.075, kn + f * 0.066, an * 0.5 + kn * 0.5 + f * 0.064, an + V(0, 0.02, 0) + f * 0.064])
                it.append(('line', ppath(self.pr(pts), False), dark(c['legs'], 0.55), 0.45, 0.0040 * self._sc, leg))
        return it

    def _folds(self, j, d1, d2, r, clip, n=3):
        """Creases on the inside of a bent joint."""
        bend = math.acos(clamp(float(d1 @ d2), -1, 1))
        a = clamp((bend - 0.18) / 0.9)
        if a <= 0.02:
            return []
        inn = unit(d2 - d1)
        ax = unit(np.cross(inn, d1 + d2))
        o = j + inn * r * 0.98
        it = []
        for i in range(n):
            t = (i - (n - 1) / 2) * 0.55
            dr = unit(-inn * math.cos(t) + unit(d1 + d2) * math.sin(t))
            L = r * (0.95, 0.70, 0.82)[i % 3]
            q = np.array([o + unit(d1 + d2) * r * 0.18 * (i - 1), o + dr * L * 0.55 + unit(d1 + d2) * r * 0.16 * (i - 1), o + dr * L])
            p2 = self.pr(q)
            nrm = unit(V(-(p2[2] - p2[0])[1], (p2[2] - p2[0])[0]))
            w = 0.0024 * self._sc * (0.6 + 0.5 * a)
            w = ppath([p2[0] + nrm * w, p2[1] + nrm * w * 0.6, p2[2], p2[1] - nrm * w * 0.6, p2[0] - nrm * w])
            it.append(('tone', w, (0, 0, 0), 0.26 * a, clip, 0.0022 * self._sc))
        return it

    def _arm(self, S, po, s):
        c = self.c
        sh, el, wr = S['sh' + s], S['el' + s], S['wr' + s]
        fem = c['fem']
        r0, r1, r2 = (0.058, 0.048, 0.041) if fem else (0.068, 0.055, 0.046)
        d2 = unit(wr - el)
        Q, r = self.limb(sh, el, wr + d2 * 0.02, r0, r1, r2, bulge=0.004)
        r[0], r[1] = r0 * 0.80, r0 * 0.97                                                # the sleeve head is eased into the shoulder
        sl = self.ball(Q, r)
        sg = 1 if s == 'R' else -1
        B = S['Bc']
        slope = sh - B[:, 0] * sg * r0 * 0.42 + B[:, 1] * r0 * 0.34            # and runs up the line towards the neck
        sl = op_(sl, self.ball([slope, sh + B[:, 1] * r0 * 0.30], [r0 * 0.50, r0 * 0.56]), skia.PathOp.kUnion_PathOp)
        w2, e2 = self.pr(wr), self.pr(el)
        u2 = w2 - e2
        L2 = float(np.hypot(*u2))
        flat = L2 > 0.25 * float(np.linalg.norm(wr - el)) * self._sc
        if flat:                                                                       # cut straight across at the wrist
            u2 = u2 / L2
            v2 = V(-u2[1], u2[0])
            R_ = 0.2 * self._sc
            sl = op_(sl, ppath([w2 - v2 * R_, w2 + v2 * R_, w2 + v2 * R_ + u2 * R_, w2 - v2 * R_ + u2 * R_]), skia.PathOp.kDifference_PathOp)
        it = []
        work = c['style'] == 'jacket'
        if not fem and not work:                                                       # the shirt's cuff, then the sleeve over it
            if flat:
                a_, b_ = 0.040 * self._sc, 0.013 * self._sc
                it += self.piece(ppath([w2 - v2 * a_ - u2 * b_, w2 + v2 * a_ - u2 * b_, w2 + v2 * a_ * 0.95 + u2 * b_, w2 - v2 * a_ * 0.95 + u2 * b_]), c['shirt'], 0.010, 0.16, 0.0, 0.3)
        c2 = self.pr(sh + B[:, 1] * r0 * 0.2 - B[:, 0] * sg * r0 * 0.35)
        cap = skia.Path()
        cR = 1.9 * r0 * self._sc
        cap.addCircle(float(c2[0]), float(c2[1]), 1.5 * r0 * self._sc)
        cc = (float(c2[0]), float(c2[1]), cR)
        pc = self.piece(sl, c['coat'], 0.036, 0.26, 0.09, 0.45)
        pc[0] = ('fill', sl, c['coat'], 0.45, cap)
        pc[1], pc[2] = ('low',) + pc[1][1:] + (cc,), ('low',) + pc[2][1:] + (cc,)
        it += pc
        it += self._folds(el, unit(el - sh), d2, r1, sl)
        if flat:                                                                       # the band round the end of the sleeve
            h_ = (0.052 if fem else 0.036 if work else 0.010) * self._sc
            w_ = 0.09 * self._sc
            if fem or work:
                bd = op_(ppath([w2 - v2 * w_ - u2 * h_, w2 + v2 * w_ - u2 * h_, w2 + v2 * w_, w2 - v2 * w_]), sl, skia.PathOp.kIntersect_PathOp)
                it += self.piece(bd, c['coat2'], 0.020, 0.20, 0.05, 0.38)
            else:
                for i in range(3):                                                       # three small buttons on the sleeve
                    q = wr - d2 * (0.022 + 0.017 * i) - B[:, 2] * 0.0 + B[:, 0] * sg * r2 * 0.55 - B[:, 2] * r2 * 0.55
                    if float((q - wr) @ V(0, 0, 1)) < 0.03:
                        it.append(('ink', self.ball([q, q + d2 * 0.0005], [0.0050, 0.0050]), dark(c['coat'], 0.45), 0.8))
        return it

    # ---- a hand: a palm, four fingers and a thumb --------------------------------------------------------------------------------
    def hand_frame(self, S, po, s):
        """(wrist, along, out of the palm, towards the thumb)"""
        A = po['arms'][s]
        wr, el = S['wr' + s], S['el' + s]
        d = unit(wr - el)
        sg = 1 if s == 'R' else -1
        B = S['Bc']
        n = -B[:, 0] * sg * 0.85 - B[:, 2] * 0.35                                       # hanging: the palm faces the thigh
        if A['hand'] is not None:
            d = unit(d * (1 - A['hand'][1]) + A['hand'][0] * A['hand'][1])
        if A['palm'] is not None:
            n = n * (1 - A['palm'][1]) + A['palm'][0] * A['palm'][1]
        n = unit(n - d * float(n @ d))
        t = np.cross(n, d) * sg                                                          # the thumb's side
        if float(t @ (B[:, 2] * 1.0 + B[:, 1] * 0.3)) < 0 and A['palm'] is None:
            t = -t
        return wr, d, n, unit(t)

    def _hand(self, S, po, s, which=None):
        c = self.c
        A = po['arms'][s]
        wr, d, n, t = self.hand_frame(S, po, s)
        g = (0.96 if c['fem'] else 1.08) * self.k
        cu, sp = A['curl'], A['spread']
        skin = c['skin']
        at = lambda a, b, e=0.0: wr + (d * a + t * b + n * e) * g
        view = unit(wr - V(self._th.ex, self._th.ey, self._th.ez))
        palm_seen = float(n @ view) < 0
        palm = np.array([at(a, b, e) for a, b in ((-.035, .021), (.0, .023), (.03, .034), (.075, .040), (.092, .030), (.094, .0), (.088, -.030), (.045, -.034), (.0, -.023), (-.035, -.021)) for e in (-.010, .011)])
        pal = ppath(hull(self.pr(palm)))
        fin = []
        for i, (b, L) in enumerate(((.031, .076), (.0105, .084), (-.0105, .078), (-.030, .060))):
            q = [at(.080, b, 0.0)]
            a = 0.10 + cu * 0.75
            dirn = d
            pos = at(.090, b, 0.0)
            q = [at(.072, b, 0.0), pos]
            side = t * (sp * (1.5 - i) * 0.16)
            for j, fr in enumerate((0.44, 0.31, 0.25)):
                v = unit(d * math.cos(a) + n * math.sin(a) + side)
                pos = pos + v * L * fr * g
                q.append(pos)
                a += cu * (1.05 if j == 0 else 0.8) + 0.06
            fin.append((float(np.mean([p[2] for p in q[2:]])), self.ball(q, np.array([.0098, .0102, .0096, .0088, .0076]) * g)))
        th0 = at(.022, .028, .004)
        ta = 0.55 + 0.35 * sp - 0.15 * cu
        v1 = unit(d * math.cos(ta) + t * math.sin(ta) + n * (0.25 + 0.5 * cu))
        v2 = unit(d * math.cos(ta * 0.5) + t * math.sin(ta * 0.35) + n * (0.25 + 0.9 * cu))
        thumb = self.ball([th0, th0 + v1 * .040 * g, th0 + v1 * .040 * g + v2 * .034 * g], np.array([.0130, .0110, .0085]) * g)
        zp = float(np.mean(palm[:, 2]))
        F = []
        for z, p in sorted(fin, key=lambda q: -q[0]):
            F.append((z, self.piece(p, skin, 0.006, 0.18, 0.05, 0.25)))
        P_ = self.piece(pal, skin, 0.014, 0.16, 0.05, 0.20)
        T_ = self.piece(thumb, skin, 0.007, 0.18, 0.05, 0.25)
        if which == 'apart':                                                             # for joined hands: the pieces, to be laid between another's
            return dict(palm=P_, thumb=T_, fingers=[q for _, q in F])
        far = [q for z, q in F if z > zp]
        near = [q for z, q in F if z <= zp]
        it = []
        tz = float((th0 + v1 * .05)[2])
        if tz > zp + 0.004:
            it += T_
        for q in far:
            it += q
        it += P_
        for q in near:
            it += q
        if tz <= zp + 0.004:
            it += T_
        return it

    # ---- the body and what is sewn on it -----------------------------------------------------------------------------------
    def _body(self, S, po):
        c = self.c
        R = self.rows
        ys, a, cf, cb = R[:, 0], R[:, 1].copy(), R[:, 2].copy(), R[:, 3].copy()
        cen, bas = [q.copy() for q in S['cen']], S['bas']
        Bp, p0 = S['Bp'], S['p0']
        br = po['breath']
        hem = ys[0]
        sw = po['swing']
        for i, y in enumerate(ys):
            if 0.15 < y < 0.45:
                cf[i] += 0.005 * br
            if y < 0.0:                                                                  # the skirt of the coat: over the legs, and a little late
                u = y / hem
                cen[i] = cen[i] + Bp[:, 0] * sw[0] * u ** 1.6 + Bp[:, 2] * sw[1] * u ** 1.6
                xs, zs = [], []
                for s in 'RL':
                    A0, A1 = S['hip' + s], S['kn' + s]
                    q = A0 + (A1 - A0) * clamp((-y) / c['thigh'])
                    q = q - cen[i]
                    xs.append(float(q @ bas[i][:, 0]))
                    zs.append(float(q @ bas[i][:, 2]))
                w = 0.078 if c['fem'] else 0.092
                m = 0.5 * (max(xs) + min(xs))
                if po.get('sit'):                                                        # cloth over the thighs, no wider than they are
                    v = clamp(u * 3)
                    a[i], cf[i], cb[i] = (lerp(q, r, v) for q, r in zip((a[i], cf[i], cb[i]), (0.150, 0.080, 0.080)))
                a[i] = max(a[i], 0.5 * (max(xs) - min(xs)) + w)
                cf[i] = max(cf[i], max(zs) + w * 0.9)
                cb[i] = max(cb[i], -min(zs) + w * 0.9)
        pts = self.rings(cen, bas, a, cf, cb)
        self._shell = (ys, cen, bas, a, cf, cb)
        body = self._pairs(self.pr(pts))
        it = []
        # the neck behind the collar
        n0, n1 = S['neck0'], S['neck1']
        nk = c['neck']
        neck = self.ball([n0, n0 * 0.5 + n1 * 0.5, n1 + S['Bhd'][:, 1] * 0.03], [nk * 1.12, nk, nk * 1.02])
        it += self.piece(neck, dark(c['skin'], 0.90), 0.030, 0.24, 0.04, 0.2)
        it += self.piece(body, c['coat'], 0.075, 0.26, 0.08, 0.50)
        eye = V(self._th.ex, self._th.ey, self._th.ez)
        fwd, cc = S['Bc'][:, 2], cen[int(np.searchsorted(ys, 0.25))]
        vf = float(unit(eye - cc) @ fwd)                                                  # 1: we see the front
        front = lambda q, b=1: np.array([self._on(x, y, b) for x, y in q])

        def sew(q, rgb, b=1, edge=0.35, tone=None):
            p2 = self.pr(front(q, b))
            if area(p2) <= 0:                                      # turned away from us
                return
            pt = ppath(p2)
            pt = op_(pt, body, skia.PathOp.kIntersect_PathOp)
            it.append(('fill', pt, rgb, edge))

        def stitch(q, rgb, w, al, b=1):
            p3 = front(q, b)
            for i in range(len(p3) - 1):
                pass
            p2 = self.pr(p3)
            it.append(('line', ppath(p2, False), rgb, al, w * self._sc, body))
        if c['style'] == 'suit':
            if vf > -0.15:
                vb = 0.265
                T = ys[-1]
                sew([(-.056, T), (.0, vb), (.056, T)], c['shirt'], 1, 0.2)
                sew([(-.019, T - .012), (-.014, T - .048), (-.026, vb + .035), (0, vb + .002), (.026, vb + .035), (.014, T - .048), (.019, T - .012)], c['tie'], 1, 0.35)
                for g in (-1, 1):
                    q = [(g * .044, T), (g * .082, T - .030), (g * .125, .440), (g * .098, .425), (g * .112, .400), (g * .052, .300), (g * .002, vb - .010), (g * .012, vb + .05)]
                    sew(q if g < 0 else q[::-1], c['coat2'], 1, 0.45)
                    q = [(g * .020, T + .001), (g * .058, T + .001), (g * .052, T - .052), (g * .030, T - .036)]                          # the shirt's collar
                    sew(q if g < 0 else q[::-1], (238, 238, 230), 1, 0.3)
                stitch([(.0, vb - .01), (.004, .12), (.006, .02)] + ([] if po.get('sit') else [(.006, .0), (-.012, -.10), (-.05, ys[0] + .004)]), dark(c['coat2'], .55), .0050, .85)
                for y in (.205, .105):
                    self._button(it, self._on(-.010, y, 1), .0105, dark(c['coat2'], .62), vf)
                for g in (() if po.get('sit') else (-1, 1)):
                    q = [(g * .072, .012), (g * .138, .006), (g * .138, -.030), (g * .072, -.024)]
                    sew(q if g > 0 else q[::-1], c['coat2'], 1, 0.4)
                sew([(-.128, .392), (-.082, .384), (-.082, .372), (-.128, .380)][::-1], c['coat2'], 1, 0.3)
            if vf < 0.15:                                                                   # the back: a collar, a seam, a vent
                T = ys[-1]
                stitch([(0, T - .035), (.002, .30), (0, .10), (0, -.02)], dark(c['coat2'], .62), .0036, .60, -1)
                if not po.get('sit'):
                    stitch([(0, -.02), (.003, -.10), (.006, ys[0] + .002)], dark(c['coat2'], .42), .0075, .90, -1)
                q = [(-.070, T + .004), (.070, T + .004), (.082, T - .032), (.045, T - .046), (0, T - .050), (-.045, T - .046), (-.082, T - .032)]
                sew(q, c['coat2'], -1, 0.45)
        elif c['style'] == 'jacket':
            import cast
            cast.jacket(self, it, S, po, body, vf, sew, stitch)
        else:
            T = ys[-1]
            wy = 0.105
            if vf > -0.15:
                stitch([(.0, T - .10), (.004, .2), (.004, wy)], dark(c['coat2'], .60), .0042, .75)
                stitch([(.004, wy - .02), (.010, -.15), (.022, ys[0] + .01)], dark(c['coat2'], .60), .0050, .80)
                sew([(-.040, T), (.0, T - .098), (.040, T)], c['shirt'], 1, 0.2)
                for g in (-1, 1):
                    q = [(g * .030, T + .002), (g * .070, T - .012), (g * .104, T - .078), (g * .070, T - .116), (g * .010, T - .110), (g * .006, T - .085)]
                    sew(q if g < 0 else q[::-1], c['coat2'], 1, 0.45)
                for y in (.330, .262, .194):
                    self._button(it, self._on(-.016, y, 1), .0100, P.BRASS, vf)
                for g in (() if po.get('sit') else (-1, 1)):                               # pockets, on the slant
                    q = [(g * .075, -.020), (g * .098, -.012), (g * .118, -.085), (g * .095, -.093)]
                    sew(q if g > 0 else q[::-1], c['coat2'], 1, 0.35)
            if vf < 0.15:
                q = [(-.060, T + .004), (.060, T + .004), (.088, T - .040), (.060, T - .072), (0, T - .082), (-.060, T - .072), (-.088, T - .040)]
                sew(q, c['coat2'], -1, 0.45)
                if not po.get('sit'):
                    stitch([(0, wy - .02), (.004, -.18), (.010, ys[0] + .006)], dark(c['coat2'], .45), .0070, .85, -1)
                stitch([(0, T - .09), (.0, .25), (0, wy + .02)], dark(c['coat2'], .60), .0034, .50, -1)
            # folds of the skirt, from the belt to the hem
            for (x0, x1, b) in ((-.055, -.115, 1), (.060, .125, 1), (-.065, -.105, -1), (.055, .12, -1)):
                if (b == 1) == (vf > 0):
                    p3 = front([(x0, wy - .03), ((x0 + x1) / 2, -.20), (x1 + .5 * sw[0], ys[0] + .01), (x1 + .5 * sw[0] + .026, ys[0] + .01)], b)
                    p2 = self.pr(p3)
                    it.append(('tone', op_(ppath(p2), body, skia.PathOp.kIntersect_PathOp), (0, 0, 0), 0.20, body, 0.003 * self._sc))
            # the belt goes all the way round
            i0 = [self._at(y) for y in (wy - .021, wy + .021)]
            band = self._pairs(self.pr(self.rings([q[0] for q in i0], [q[1] for q in i0], [q[2] + .003 for q in i0], [q[3] + .003 for q in i0], [q[4] + .003 for q in i0])))
            it += self.piece(band, c['coat2'], 0.03, 0.22, 0.05, 0.4)
            if vf > 0.05:
                p2 = self.pr(front([(-.024, wy + .026), (.024, wy + .026), (.024, wy - .026), (-.024, wy - .026)]))
                it.append(('fill', ppath(p2), P.BRASS, 0.7))
                p2 = self.pr(front([(-.013, wy + .014), (.013, wy + .014), (.013, wy - .014), (-.013, wy - .014)]))
                it.append(('fill', ppath(p2), c['coat2'], 0.0))
        return it

    def _at(self, y):
        ys, cen, bas, a, cf, cb = self._shell
        i = int(np.clip(np.searchsorted(ys, y) - 1, 0, len(ys) - 2))
        u = (y - ys[i]) / (ys[i + 1] - ys[i])
        m = lambda q: q[i] * (1 - u) + q[i + 1] * u
        return m(cen), m(bas), m(a), m(cf), m(cb)

    def _on(self, x, y, b=1):
        """A point on the coat: x metres to one's own right, y over the hips, on the front (b = 1) or the back."""
        o, B, a, cf, cb = self._at(y)
        s = clamp(x / a, -0.999, 0.999)
        z = math.sqrt(1 - s * s) * (cf if b == 1 else -cb)
        return o + B[:, 0] * x + B[:, 2] * z * 1.004

    def _button(self, it, p, r, rgb, vf):
        if vf < 0.05:
            return
        q = self.pr(p)
        rr = r * self._sc
        o = skia.Path()
        o.addOval(skia.Rect.MakeLTRB(q[0] - rr * (0.4 + 0.6 * vf), q[1] - rr, q[0] + rr * (0.4 + 0.6 * vf), q[1] + rr))
        it.append(('fill', o, rgb, 0.5))

    # ---- the head ---------------------------------------------------------------------------------------------------------
    def _head(self, S, po):
        c = self.c
        sc = self._sc
        B, o, hh = S['Bhd'], S['chin'], c['hh']
        W = lambda q: o + np.asarray(q) @ B.T
        F2 = lambda ph, v, out=0.0: self.pr(W(self._face_pt(ph, v, out)))
        eye = V(self._th.ex, self._th.ey, self._th.ez)
        fw = float(unit(eye - (o + B[:, 1] * hh / 2)) @ B[:, 2])                          # 1: looks at us, -1: away
        fc = po['face']
        skin, hair = c['skin'], c['hair']
        it = []
        # the hair's shell in the world, its quads and which way each one faces
        H = self.hair
        sw = po['hairsw'] * np.clip((0.62 - H['y']) / 0.7, 0, 1) ** 1.4 if c['fem'] and not c.get('bun') else 0.0
        q3 = W(np.stack([(H['x'] + sw) * hh, H['y'] * hh, H['z'] * hh], -1))
        q2 = self.pr(q3)
        A, B_, C, D = q3[:-1, :-1], q3[:-1, 1:], q3[1:, 1:], q3[1:, :-1]
        nr = np.cross(B_ - A, D - A)
        mid = (A + B_ + C + D) / 4
        cen = W(np.array((0, 0.55 * hh, -0.02)))
        flip = np.sign(np.sum(nr * (mid - cen), -1))[..., None]
        vis = np.sum(nr * flip * (eye - mid), -1) / (np.linalg.norm(nr, axis=-1) * np.linalg.norm(eye - mid, axis=-1) + 1e-12)

        def quads(mask):
            us = list(np.stack([q2[:-1, :-1][mask], q2[:-1, 1:][mask], q2[1:, 1:][mask], q2[1:, :-1][mask]], 1))
            if crown is not None:
                us.append(np.array(hull(crown)))
            return merge([u if area(u) >= 0 else u[::-1] for u in us])
        crown = q2[-1] if float((eye - q3[-1].mean(0)) @ B[:, 1]) > 0 else None
        allh = quads(np.ones(vis.shape, bool))
        it.append(('fill', allh, dark(hair, 0.80), 0.25))
        # the head itself
        R = self.hd
        ph = np.linspace(-PI, PI, 26, endpoint=False)
        pts = np.array([self.pr(W(self._face_pt(ph, np.full(26, v)))) for v in R[:, 0]])
        head = self._pairs(pts)
        ears = {}
        for g in (-1, 1):                                                                 # g = 1: one's own right
            if c['fem'] and not c.get('ears'):
                continue
            e = np.linspace(0, 2 * PI, 14, endpoint=False)
            y = 0.455 + 0.118 * np.sin(e) * (1 + 0.10 * np.cos(e))
            z = -0.045 + 0.062 * np.cos(e) + 0.02 * np.sin(e)
            x = g * (0.318 + 0.030 - 0.42 * (z + 0.02))
            loc = np.stack([x * hh, y * hh, z * hh], -1)
            p2 = self.pr(W(loc))
            inn = self.pr(W(np.stack([(x + g * .004) * hh, (0.455 + (y - .455) * .60) * hh, (-0.040 + (z + .045) * .55) * hh], -1)))
            seen = float(unit(eye - W(np.array((g * .34 * hh, .455 * hh, -.04 * hh)))) @ (B[:, 0] * g + B[:, 2] * 0.42))
            ears[g] = (seen, ppath(p2), ppath(inn))
        for g, (seen, p, q) in ears.items():
            if seen <= 0.02:
                it += [('fill', p, dark(skin, 0.86), 0.3)]
        tied = None
        if c.get('bun'):
            import cast
            tied = cast.bun(self, W, B, eye)
            if not tied[0]:
                it += tied[1]
        it += self.piece(head, skin, 0.040, 0.17, 0.05, 0.35, soft=0.5)
        if fw > -0.72:
            it.append(('clip', head))
            self._features(it, F2, W, fc, fw, S, po)
            it.append(('unclip', head))
            self._nose(it, W, fw, head)
        for g, (seen, p, q) in ears.items():
            if seen > 0.02:
                it += [('fill', p, dark(skin, 0.95), 0.4), ('tone', q, dark(skin, 0.45), 0.55, p, 0.0012 * sc)]
        # the hair that faces us
        near = quads(vis > -0.22)
        it += self.piece(near, hair, 0.030, 0.30, 0.0, 0.30)
        self._strands(it, q3, near, eye, cen)
        if tied and tied[0]:
            it += tied[1]
        if c.get('hat'):
            import cast
            it += cast.hat(self, W, B, eye, S)
        return it

    def _strands(self, it, q3, near, eye, cen):
        """Combed lines and a sheen on the hair."""
        c, sc = self.c, self._sc
        H = self.hair
        lit = mixc(c['hair'], (255, 236, 206), 0.30)
        deep = dark(c['hair'], 0.45)
        n = q3.shape[1]

        def curve(pts, rgb, al, w):
            seen = [float(unit(eye - p) @ unit(p - cen)) for p in pts]
            run = []
            for p, v in zip(pts, seen):
                if v > 0.10:
                    run.append(p)
                elif len(run) > 2:
                    it.append(('line', ppath(self.pr(np.array(run)), False), rgb, al, w * sc, near))
                    run = []
                else:
                    run = []
            if len(run) > 2:
                it.append(('line', ppath(self.pr(np.array(run)), False), rgb, al, w * sc, near))
        for j in range(1, n - 1, 3):                                                       # down from the crown
            wob = 0.4 * math.sin(j * 2.4)
            pts = [q3[i, int(clamp(j + round(wob * (i % 3 - 1)), 0, n - 1))] for i in range(q3.shape[0] - 1, -1, -1)]
            pts = [cen + (p - cen) * 1.004 for p in pts[2:]]
            curve(pts, deep if j % 2 else lit, 0.40 if j % 2 else 0.22, 0.0030 if j % 2 else 0.0024)


    def _features(self, it, F2, W, fc, fw, S, po):
        c, sc = self.c, self._sc
        skin, hair = c['skin'], c['hair']
        hh = c['hh']
        fem = c['fem']
        R_ = 0.36 * hh                                                                     # metres to radians across the face
        ew, eh = c['eye'][0] / R_, c['eye'][1] / hh
        gx, gy = fc['gaze']
        lid = clamp(max(fc['blink'], 0.16 + fc['lid'], 0.30 * -gy))
        sml = fc['smile']
        sR = sml if fc['smile_r'] is None else fc['smile_r']
        q = np.linspace(-1, 1, 11)

        # cheeks, and the shadow of the brow over the eyes
        for g in (-1, 1):
            e = CIRC[::2]
            p2 = F2(g * 0.66 + 0.17 * np.cos(e), 0.335 + 0.03 * sml + 0.060 * np.sin(e))
            if area(p2) > 0:
                it.append(('soft', ppath(p2), (214, 92, 74) if not fem else (204, 74, 60), 0.16 + 0.10 * max(0, sml), 0.010 * sc))
        for g in (-1, 1):
            sm = sR if g > 0 else sml
            fc_, vc = g * 0.405, 0.492
            up = eh * (1 - lid) * (1.06 + 0.10 * fc['bin'])
            lo = eh * (0.74 - 0.42 * clamp(sm))
            shape = np.maximum(0, 1 - np.abs(q) ** 2.2)
            ph = fc_ + g * ew * q                                                          # q = -1 at the nose, 1 at the temple
            tilt = 0.011 if fem else 0.004
            vmid = vc + tilt * q
            U = vmid + up * shape ** 0.75 * (1 - 0.10 * q)
            L_ = vmid - lo * shape ** 0.9 * (1 + 0.12 * q)
            U = np.maximum(U, L_ + 0.0004)
            loop = np.concatenate([np.stack([ph, U], 1), np.stack([ph, L_], 1)[::-1]])
            p2 = F2(loop[:, 0], loop[:, 1], 0.002)
            if area(p2) * g >= 0:                                                          # on the far side of the face
                continue
            white = ppath(p2)
            socket = F2(np.concatenate([ph, ph[::-1]]), np.concatenate([vmid + eh * 1.75 * shape ** 0.7, (vmid - lo * 1.5 * shape)[::-1]]))
            it.append(('soft', ppath(socket), dark(skin, 0.55), 0.34, 0.004 * sc))
            # the upper lid's fold
            cr = F2(ph, vmid + eh * (1.50 + 0.25 * lid * 0) * shape ** 0.62 * (1 - 0.06 * q))
            it.append(('line', ppath(cr, False), dark(skin, 0.50), 0.55, 0.0022 * sc, None))
            if lid < 0.93:
                it.append(('ink', white, (240, 234, 222), 1.0))
                it.append(('clip', white))
                ir = c['eye'][1] * 0.94
                a_ = CIRC
                icx, icy = fc_ + gx * ew * 0.52, vc - 0.0012 + gy * eh * 0.50 + 0.10 * eh
                iris = F2(icx + ir / R_ * np.cos(a_), icy + ir / hh * np.sin(a_), 0.002)
                it.append(('ink', ppath(iris), c['iris'], 1.0))
                pu = F2(icx + ir * 0.55 / R_ * np.cos(a_), icy + ir * 0.55 / hh * np.sin(a_), 0.002)
                it.append(('ink', ppath(pu), (16, 10, 10), 1.0))
                sh = F2(np.concatenate([ph, ph[::-1]]), np.concatenate([U + 0.02, (U - 0.24 * eh)[::-1]]), 0.002)       # the lid's shadow on the eye
                it.append(('ink', ppath(sh), (60, 40, 34), 0.35))
                s0 = 0.32 * ir
                kx = self.sty['kx']
                cl = F2(icx - 0.34 * ir / R_ * (1 if kx > 0 else -1) + s0 / R_ * np.cos(a_), icy + 0.36 * ir / hh + s0 / hh * np.sin(a_), 0.002)
                it.append(('ink', ppath(cl), (255, 252, 244), 0.95))
                it.append(('unclip', white))
            # the lashes: a dark line on the upper lid, heavier to the outside
            tk = (0.0030 if fem else 0.0024) / hh * (0.55 + 0.75 * (q + 1) / 2)
            ls = F2(np.concatenate([ph, ph[::-1]]), np.concatenate([U + tk, (U - 0.25 * tk)[::-1]]), 0.003)
            it.append(('ink', ppath(ls), dark(hair, 0.42), 1.0))
            if fem:
                fl = F2(np.array([ph[-2], ph[-1], ph[-1] + g * 0.045, ph[-1]]), np.array([U[-2] + tk[-2], U[-1] + tk[-1], U[-1] + 0.020, U[-1] - 0.004]), 0.003)
                it.append(('ink', ppath(fl), dark(hair, 0.42), 1.0))
            lw = F2(ph[2:], L_[2:] - 0.004)
            it.append(('line', ppath(lw, False), dark(skin, 0.48), 0.42, 0.0016 * sc, None))
            if sm > 0.25:                                                                  # a smile gathers the cheek under the eye
                bag = F2(ph[1:-1], (vmid - eh * 1.55 * shape)[1:-1])
                it.append(('line', ppath(bag, False), dark(skin, 0.55), 0.30 * clamp(sm), 0.0022 * sc, None))
            # the brow
            b = np.linspace(-1, 1, 9)
            bv = 0.612 + fc['bin'] * 0.040 * (1 - b) / 2 + fc['bout'] * 0.034 * (1 + b) / 2 + (0.022 if fem else 0.014) * (1 - (b - 0.25) ** 2)
            bp = g * (0.405 + (ew * 1.30) * b + 0.012)
            th_ = c['brow_t'] / hh * (1.0 - 0.62 * ((b + 1) / 2) ** 1.6) * (0.65 + 0.35 * np.minimum(1, (b + 1) * 3))
            br = F2(np.concatenate([bp, bp[::-1]]), np.concatenate([bv + th_ / 2, (bv - th_ / 2)[::-1]]), 0.004)
            it.append(('ink', ppath(br), dark(hair, 0.72), 0.96))
        if c.get('age'):
            import cast
            cast.lines(self, it, F2, fc, skin, sc)
        # the mouth
        m = np.linspace(-1, 1, 13)
        mw = (0.0265 if fem else 0.0275) / R_ * (1 + 0.16 * clamp(sml))
        op_ = fc['open']
        cr = np.where(m > 0, sR, sml)
        vm = 0.226 + 0.030 * cr * np.abs(m) ** 2.2 - 0.008 * np.clip(cr, 0, 1) - 0.006 * fc['press']
        tu = (0.036 if fem else 0.021) * np.maximum(0, 1 - np.abs(m) ** 2.4) * (1 - 0.30 * np.exp(-(m / 0.16) ** 2)) * (1 - 0.35 * fc['press'])
        tl = (0.046 if fem else 0.030) * np.maximum(0, 1 - np.abs(m) ** 2.2) ** 0.8 * (1 - 0.30 * fc['press'])
        gap = 0.075 * op_ * np.maximum(0, 1 - m ** 2)
        mp = m * mw
        up = F2(np.concatenate([mp, mp[::-1]]), np.concatenate([vm + tu, (vm + gap * 0.15)[::-1]]), 0.004)
        lo = F2(np.concatenate([mp, mp[::-1]]), np.concatenate([vm - gap * 0.85, (vm - gap * 0.85 - tl)[::-1]]), 0.004)
        if fw > -0.30 and abs(area(up)) > 0.1:
            it.append(('soft', ppath(F2(np.concatenate([mp, mp[::-1]]) * 0.8, np.concatenate([vm - gap - tl - 0.010, (vm - gap - tl - 0.036)[::-1]]))), dark(skin, 0.5), 0.34, 0.003 * sc))
            if op_ > 0.03:
                it.append(('ink', ppath(F2(np.concatenate([mp, mp[::-1]]), np.concatenate([vm + gap * 0.2, (vm - gap * 0.9)[::-1]]), 0.003)), (62, 24, 22), 1.0))
                te = F2(np.concatenate([mp, mp[::-1]]) * 0.82, np.concatenate([vm + gap * 0.18, (vm - gap * 0.22)[::-1]]), 0.003)
                it.append(('ink', ppath(te), (236, 228, 214), 0.9))
            it.append(('ink', ppath(up), dark(c['lip'], 0.86), 0.92))
            it.append(('ink', ppath(lo), c['lip'], 0.90))
            hl = F2(mp[4:9] * 0.7, (vm - gap * 0.85 - tl * 0.42)[4:9], 0.005)
            it.append(('line', ppath(hl, False), mixc(c['lip'], (255, 235, 220), 0.5), 0.45, 0.0024 * sc, None))
            if op_ <= 0.03:
                ml = F2(mp, vm, 0.005)
                it.append(('line', ppath(ml, False), dark(c['lip'], 0.36), 0.92, 0.0023 * sc, None))
            for g in (-1, 1):                                                              # the corners, and the fold a smile makes
                s_ = sR if g > 0 else sml
                p = F2(np.array([g * mw * 0.98, g * mw * 1.10]), np.array([0.226 + 0.030 * s_ - 0.008 * clamp(s_), 0.230 + 0.036 * s_]), 0.004)
                it.append(('line', ppath(p, False), dark(skin, 0.42), 0.55, 0.0022 * sc, None))
                if s_ > 0.2:
                    u = np.linspace(0, 1, 6)
                    p = F2(g * (0.27 + 0.19 * u + 0.05 * np.sin(PI * u)), 0.345 - 0.135 * u + 0.02 * s_, 0.002)
                    it.append(('line', ppath(p, False), dark(skin, 0.55), 0.34 * clamp(s_ * 1.2), 0.0026 * sc, None))

    def _nose(self, it, W, fw, head):
        c, sc = self.c, self._sc
        hh, g = c['hh'], c['nose']
        L = lambda x, y, z: W(np.array((x, y, z)) * hh)
        wd = 0.030 * g
        cs = [L(0, .520, .366), L(0, .46, .384), L(0, .405, .402 + .010 * g), L(0, .368, .412 + .018 * g), L(0, .345, .400)]
        rs = np.array([wd * .62, wd * .72, wd * .95, wd * 1.30, wd * .95]) * hh
        n = self.ball(cs, rs)
        al = [self.ball([L(s * wd * 1.05, .362, .392), L(s * wd * 1.10, .356, .418)], np.array([.024, .024]) * g * hh) for s in (-1, 1)]
        if fw < 0.12:                                                                      # past the profile: only what stands out from the face
            n = op_(n, head, skia.PathOp.kDifference_PathOp)
            it += [('fill', n, c['skin'], 0.3)]
            return
        skin = c['skin']
        for a in al:
            n = op_(n, a, skia.PathOp.kUnion_PathOp)
        it.append(('soft', P.tpath(n, _shift(0.0, 0.006 * sc)), dark(skin, 0.45), 0.30, 0.004 * sc))
        it += self.piece(n, mixc(skin, (255, 226, 196), 0.10), 0.013, 0.22, 0.10, 0.10, soft=0.4)
        for s in (-1, 1):
            o = self.pr(L(s * .017 * g, .340, .412))
            r = .0042 * g * sc
            p = skia.Path()
            p.addOval(skia.Rect.MakeLTRB(o[0] - r * 1.2, o[1] - r * 0.55, o[0] + r * 1.2, o[1] + r * 0.55))
            it.append(('soft', p, dark(skin, 0.30), 0.60, 0.0010 * sc))


def _shift(x, y):
    m = skia.Matrix()
    m.setTranslate(x, y)
    return m


def lay(wd, items, box, light, shadow, sc, sheetsh=1.0):
    """Paint one group of pieces as a sheet that throws its shadow on what is behind it."""
    th = wd.th
    ew = max(0.8, min(0.0032 * sc, 1.6 * wd.k))

    def draw(cv):
        for it in items:
            kd = it[0]
            if kd == 'clip':
                cv.save()
                cv.clipPath(it[1], True)
                continue
            if kd == 'unclip':
                cv.restore()
                continue
            if kd == 'fill':
                p, rgb, ea = it[1:4]
                cv.drawPath(p, th.paper(tuple(int(v) for v in rgb), tile_px=170, seed=3))
                if len(it) > 4 and it[4] is not None:                                      # no edge over the shoulder
                    cv.save()
                    cv.clipPath(it[4], skia.ClipOp.kDifference, True)
                    th.edge(cv, p, rgb255=(255, 240, 218), width=ew / wd.k, a=ea)
                    cv.restore()
                elif ea > 0:
                    th.edge(cv, p, rgb255=(255, 240, 218), width=ew / wd.k, a=ea)
                continue
            pt = skia.Paint(AntiAlias=True)
            rgb, a = it[2], it[3]
            pt.setColor4f(skia.Color4f(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, clamp(a)))
            if kd in ('tone', 'low'):
                p, clip, bl = it[1], it[4], it[5]
                if bl > 0.4:
                    pt.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, bl))
                cv.save()
                if clip is not None:
                    cv.clipPath(clip, True)
                if kd == 'low':                                                           # the shading fades out towards the shoulder
                    cx, cy, R_ = it[6]
                    c0 = skia.Color4f(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, 0.0).toColor()
                    c1 = skia.Color4f(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, clamp(a)).toColor()
                    pt.setColor4f(skia.Color4f(1, 1, 1, 1))
                    pt.setShader(skia.GradientShader.MakeRadial(skia.Point(cx, cy), 1.5 * R_, [c0, c0, c1], [0.0, 0.35, 1.0]))
                cv.drawPath(p, pt)
                cv.restore()
            elif kd == 'soft':
                pt.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, max(0.5, it[4])))
                cv.drawPath(it[1], pt)
            elif kd == 'ink':
                cv.drawPath(it[1], pt)
            elif kd == 'line':
                _, p, _, _, w_, clip = it
                pt.setStyle(skia.Paint.kStroke_Style)
                pt.setStrokeWidth(max(0.5, w_))
                pt.setStrokeCap(skia.Paint.kRound_Cap)
                pt.setStrokeJoin(skia.Paint.kRound_Join)
                pt.setPathEffect(skia.CornerPathEffect.Make(max(1.0, 0.02 * sc)))
                cv.save()
                if clip is not None:
                    cv.clipPath(clip, True)
                cv.drawPath(p, pt)
                cv.restore()
    s = max(1.0, 0.010 * sc) * sheetsh
    th.sheet(draw, shadow=(0.5 * s, 0.9 * s, 1.6 * s, 0.42) if shadow else None, light=light, box=box)


def clasp(wd, A, B, pa, pb, sa, sb, SA, SB, light):
    """Two hands joined, palm to palm. A is the one nearer the camera: the back of A's hand is seen, A's fingers close behind
    B's hand, and B's fingers and thumb come round over A's."""
    a, b = A._hand(SA, pa, sa, 'apart'), B._hand(SB, pb, sb, 'apart')
    under = [i for q in a['fingers'] for i in q] + b['palm']
    over = [i for q in b['fingers'] for i in q] + b['thumb']
    box = None
    for i in under + a['palm'] + a['thumb'] + over:
        q = i[1].getBounds()
        box = q if box is None else skia.Rect.MakeLTRB(min(box.left(), q.left()), min(box.top(), q.top()), max(box.right(), q.right()), max(box.bottom(), q.bottom()))
    box = skia.Rect.MakeLTRB(box.left() - 8, box.top() - 8, box.right() + 8, box.bottom() + 8)
    lay(wd, under, box, light, True, A._sc, 0.5)
    lay(wd, a['palm'] + a['thumb'], box, light, True, A._sc, 0.5)
    lay(wd, over, box, light, True, A._sc, 0.35)
