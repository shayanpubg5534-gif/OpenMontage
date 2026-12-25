"""Chapters 2 to 6 on the low light table: one stage, the same glass, paper, brass, lamp and lens as chapter 1.

Every chapter module subclasses Stage and gives: KEYS (camera keys, ch1/lowtable.py format), flat(c, t, through) for
what lies on the glass, items(cam, t) for what stands on it, and look(t) for the lamp. Table units are millimetres,
y towards the viewer, z up (ch1/lowtable.py). Figures come only from the locked narration; each label appears on or
just before the word that says it.
"""
import json
import math
import os
import sys

import numpy as np
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
PROD = os.path.dirname(HERE)
for _p in (PROD, os.path.join(PROD, 'opening'), os.path.join(PROD, 'ch1')):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import common                              # noqa: E402
import craft                               # noqa: E402
import lightbox as lb                      # noqa: E402
import lowtable as LT                      # noqa: E402
import rd                                  # noqa: E402
import table_shots as ts                   # noqa: E402

FPS = common.FPS
ss, ramp, lerp, clamp, eout, ein = lb.ss, lb.ramp, lb.lerp, lb.clamp, lb.eout, lb.ein
F_CUT, F_FIG, F_LABB = LT.F_CUT, LT.F_FIG, LT.F_LABB
lin4, fill, stroke, soft = craft.lin4, craft.fill, craft.stroke, craft.soft
_e, _b4 = ts._e, ts._b4
DOT = LT.DOT
ERA = dict(craft.ERA)
ERA['2020'] = (0.98, 0.96, 0.92)
AMB = dict(LT.AMB)
AMB['2020'] = (0.94, 0.94, 0.96)
GEL = dict(LT.GEL)
GEL['2020'] = (0.97, 0.97, 0.95)
ACCENT = dict(LT.ACCENT)
ACCENT['2020'] = (0.30, 0.30, 0.32)
ACCENT['neutral'] = (0.30, 0.22, 0.12)
for _new, (_p, _q, _u) in (('1987', ('1981', 'neutral', 0.45)), ('1975', ('1970', '1981', 0.5))):   # in-between years
    for _d in (ERA, AMB, GEL, ACCENT):
        _qq = _q if _q in _d else '1970'
        _d[_new] = tuple(lerp(x, y, _u if _q in _d else 0.15) for x, y in zip(_d[_p], _d[_qq]))
for _d, _s in ((LT.ACCENT, ACCENT), (LT.GEL, GEL), (LT.AMB, AMB)):    # the engine's own tables learn 2020 too
    for _k, _v in _s.items():
        _d.setdefault(_k, _v)
INK = {'1970': (122, 104, 20), '1981': (170, 78, 14), '1987': (150, 86, 30), '1975': (146, 92, 18), '2025': (8, 104, 108), '2020': (60, 60, 66), 'neutral': (40, 36, 32),
       'red': (150, 40, 30), 'ink': (34, 32, 30)}
CARD = tuple(v / 255.0 for v in rd.CARD)
LEDGER = tuple(v / 255.0 for v in rd.LEDGER)
ARCH = '/home/user/OpenMontage/projects/american-housing-affordability/phase9/arch'
P_CHECKOUT = os.path.join(ARCH, '98247_full.jpg')
P_VOLCKER = os.path.join(ARCH, '87454_full.jpg')

_WORDS = json.load(open(os.path.join(HERE, 'words_b.json')))


def _norm(s):
    return s.lower().strip('.,:;!?"\u201c\u201d')


def wt(word, after=0.0, end=False):
    """Start (or end) of the first spoken `word` at or after `after` seconds (locked narration word times)."""
    w = _norm(word)
    for a, b, s in _WORDS:
        if a >= after - 1e-3 and _norm(s) == w:
            return b if end else a
    raise KeyError('%s after %.2f' % (word, after))


def keys(t, ks):
    return LT._keys(t, ks)


def win(t, a, b, fi=0.35, fo=0.35):
    """1 inside [a, b], easing in over fi before a and out over fo after b."""
    if t < a - fi or t > b + fo:
        return 0.0
    u = 1.0 if fi <= 0 else ss(clamp((t - (a - fi)) / fi))
    v = 1.0 if fo <= 0 else ss(clamp(((b + fo) - t) / fo))
    return min(u, v)


def mix3(a, b, u):
    return tuple(lerp(p, q, u) for p, q in zip(a, b))


class Stage:
    """The low table for one chapter. Subclasses set KEYS and RANGE and override flat, items and look."""
    KEYS = []
    RANGE = (0.0, 0.0)

    def __init__(self, W=1920, H=1080):
        self.W, self.H = W, H
        self.ck = LT._Clock(W, H)
        self.lt = self.ck.lt
        self.kit = self.lt.kit
        self._tp = {}
        self._ph = {}
        self._tag_paths = ts._tag_build(self.kit)

    # ---- text --------------------------------------------------------------------------------------------------
    def tp(self, s, cap, font=None, align='c', track=0.06, wght=None):
        """(path at the origin's baseline, width) of a line of type, cached."""
        font = font or F_LABB
        k = (s, cap, font, align, track, wght)
        if k not in self._tp:
            if font == F_CUT and wght is None:
                wght = 800
            self._tp[k] = self.kit.text(s, 0, 0, cap, font, wght, align, track)
        return self._tp[k]

    def ink(self, through, rgb, a=0.95):
        return self.ck.ink(through, rgb, a)

    def lines_on(self, c, lines, through, y0, align='c', x=0.0, gap=1.45, default_rgb=INK['ink']):
        """lines: [(text, cap, font, rgb)] set one under another from baseline y0. Returns the last baseline."""
        y = y0
        for i, ln in enumerate(lines):
            s, cap = ln[0], ln[1]
            font = ln[2] if len(ln) > 2 and ln[2] else F_LABB
            rgb = ln[3] if len(ln) > 3 and ln[3] else default_rgb
            if i:
                y += cap * gap
            p, _ = self.tp(s, cap, font, align)
            c.save()
            c.translate(x, y)
            c.drawPath(p, self.ink(through, rgb))
            c.restore()
        return y

    # ---- things lying on the glass -----------------------------------------------------------------------------
    def card_flat(self, c, through, x, y, deg, w, h, lines=(), seed=11, stock=None, lift=0.0, ledger=False, y0=None, shadow=0.45,
                  curl=None, after=None):
        """A card lying on the glass, centred at (x, y), turned deg; lines set from the top. Paper is never narrower than its words."""
        w = max([w] + [self.tp(ln[0], ln[1], ln[2] if len(ln) > 2 and ln[2] else None)[1] + 44.0 for ln in lines
                       if self.tp(ln[0], ln[1], ln[2] if len(ln) > 2 and ln[2] else None)[1] > w - 14.0])
        c.save()
        c.translate(x, y)
        c.rotate(deg)
        r = craft.rect_path(-w / 2, -h / 2, w / 2, h / 2)
        st = stock or CARD
        stock_t = (_e(0.11), _e(0.10), _e(0.08)) if through else st
        craft.paper(c, self.kit, r, through, stock_t, tile=300, grain=0.5, seed=seed, curl=curl or ((1.0, -1.0), 0.4), lift=lift, shadow=shadow)
        if ledger:
            c.drawLine(-w / 2 + 24, -h / 2 + 58, w / 2 - 24, -h / 2 + 58, stroke(skia.Color4f(0, 0, 0, 0.35) if through else _b4(rd.RULE_RED, 0.6), 1.4))
        if lines:
            first = lines[0][1]
            self.lines_on(c, lines, through, (y0 if y0 is not None else -h / 2 + 18 + first))
        if after:
            after(c, through)
        c.restore()

    def photo(self, c, through, path, x, y, deg, w, lift=0.0, seed=21, border=14.0):
        """An authentic photograph as a print on the glass, whole, with a white border. It stops the lamp."""
        if path not in self._ph:
            self._ph[path] = ts._photo(path)
        ph = self._ph[path]
        h = w * ph.h / ph.w
        c.save()
        c.translate(x, y)
        c.rotate(deg)
        r = craft.rect_path(-w / 2 - border, -h / 2 - border, w / 2 + border, h / 2 + border)
        if through:
            craft.paper(c, self.kit, r, True, (_e(0.015), _e(0.014), _e(0.012)), tile=300, grain=0.3, seed=seed, lift=lift, shadow=0.55)
        else:
            craft.paper(c, self.kit, r, False, (0.90, 0.88, 0.84), tile=300, grain=0.35, seed=seed, lift=lift, shadow=0.55)
            ph.draw(c, skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2), 3.0 * self.W / 1920.0)
        c.restore()
        return h

    def slip(self, c, through, x, y, deg, lines, w=None, cap=15.0, seed=31):
        """An archive slip: the record's date, maker and source, typed."""
        if w is None:
            w = max(self.tp(s, cap, F_LABB, 'l', 0.04)[1] for s in lines) + 44.0
        h = cap * 1.6 * len(lines) + 30.0
        c.save()
        c.translate(x, y)
        c.rotate(deg)
        r = craft.rect_path(-w / 2, -h / 2, w / 2, h / 2)
        craft.paper(c, self.kit, r, through, (_e(0.12), _e(0.11), _e(0.09)) if through else LEDGER, tile=260, grain=0.5, seed=seed, shadow=0.4)
        yy = -h / 2 + 15 + cap
        for s in lines:
            p, _ = self.tp(s, cap, F_LABB, 'l', 0.04)
            c.save()
            c.translate(-w / 2 + 22, yy)
            c.drawPath(p, self.ink(through, (40, 36, 32), 0.9))
            c.restore()
            yy += cap * 1.6
        c.restore()

    def gel(self, c, through, era, rect, a=1.0, blur=26.0, oval=True):
        """A pool of coloured light under something (the lamp through a gel)."""
        if not through or a <= 0:
            return
        p = fill(skia.Color4f(*[lerp(1.0, v, a) for v in GEL[era]], 1.0), skia.BlendMode.kModulate)
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
        (c.drawOval if oval else c.drawRect)(rect, p)

    def coupons(self, c, through, x, y, deg, cols, rows, n_lit, era, cell=(46.0, 30.0), label=None, tear=0.0, lift_lit=0.0, seed=41,
                lit_from=0, wash=1.0):
        """A perforated sheet of coupons; the first n_lit (row by row) carry the era's gel (the lamp shows through them).
        wash: how much of that color is left, for a sheet that is cleared."""
        cw, chh = cell
        w, h = cols * cw, rows * chh
        c.save()
        c.translate(x, y)
        c.rotate(deg)
        r = craft.rect_path(-w / 2, -h / 2, w / 2, h / 2)
        craft.paper(c, self.kit, r, through, (_e(0.30), _e(0.28), _e(0.24)) if through else (0.93, 0.90, 0.82), tile=280, grain=0.5, seed=seed, shadow=0.35)
        nf = n_lit
        n_full = int(math.floor(nf + 1e-6))
        frac = nf - n_full
        for k in range(cols * rows):
            i, j = k % cols, k // cols
            cx0, cy0 = -w / 2 + i * cw, -h / 2 + j * chh
            rr = skia.Rect.MakeLTRB(cx0 + 2.5, cy0 + 2.5, cx0 + cw - 2.5, cy0 + chh - 2.5)
            kk = k - lit_from
            if 0 <= kk < n_full or (kk == n_full and frac > 0.02):
                f = (1.0 if kk < n_full else frac) * wash
                if through:
                    c.drawRect(rr, fill(skia.Color4f(*[lerp(1.0, v, f) for v in GEL[era]], 1.0), skia.BlendMode.kModulate))
                else:
                    c.drawRect(rr, fill(_b4(INK[era], 0.30 * f)))
        perf = stroke(skia.Color4f(0, 0, 0, 0.55) if through else _b4((90, 80, 66), 0.55), 1.0)
        perf.setPathEffect(skia.DashPathEffect.Make([3.0, 3.0], 0))
        for i in range(1, cols):
            c.drawLine(-w / 2 + i * cw, -h / 2, -w / 2 + i * cw, h / 2, perf)
        for j in range(1, rows):
            c.drawLine(-w / 2, -h / 2 + j * chh, w / 2, -h / 2 + j * chh, perf)
        c.restore()
        return w, h

    def dashed(self, c, through, rect, rgb=(120, 60, 20), a=0.8, wd=2.2, dash=(10.0, 7.0)):
        p = stroke(skia.Color4f(0, 0, 0, 0.75 * a) if through else _b4(rgb, a), wd)
        p.setPathEffect(skia.DashPathEffect.Make(list(dash), 0))
        c.drawRect(rect, p)

    def chapter_card(self, c, through, t, t0, l1, l2, head, at=(0.0, 40.0, -2.0), w=640.0, h=250.0):
        """The next chapter's question, set down on the glass (the card of ch1/lowtable.py's chapter two)."""
        u = eout(clamp((t - t0) / 0.55), 3.0)
        x, y, d = at
        c.save()
        c.translate(x + 760 * (1 - u), y + 90 * (1 - u))
        c.rotate(d + 7 * (1 - u))
        r = craft.rect_path(-w / 2, -h / 2, w / 2, h / 2)
        stock = (_e(0.11), _e(0.10), _e(0.08)) if through else CARD
        craft.paper(c, self.kit, r, through, stock, tile=300, grain=0.45, seed=71, curl=((1.0, -1.0), 0.5), lift=10.0 * (1 - u), shadow=0.5)
        c.drawLine(-w / 2 + 30, -h / 2 + 66, w / 2 - 30, -h / 2 + 66, stroke(skia.Color4f(0, 0, 0, 0.4) if through else _b4(rd.RULE_RED, 0.6), 1.4))
        ph, _ = self.tp(head, 15.0, F_LABB, 'c', 0.34)
        c.save()
        c.translate(0, -h / 2 + 46)
        c.drawPath(ph, fill(skia.Color4f(0.2, 0.0, 0.0, 0.85)) if through else craft.ink_paint(_b4(rd.RULE_RED, 0.95), 36.0))
        c.restore()
        cap = min(36.0, self.kit.fit(l1, w - 80, F_FIG), self.kit.fit(l2, w - 80, F_FIG))
        for s, yy in ((l1, -h / 2 + 124), (l2, -h / 2 + 188)):
            p, _ = self.tp(s, cap, F_FIG, 'c', 0.0)
            c.save()
            c.translate(0, yy)
            c.drawPath(p, self.ink(through, (34, 32, 30), 0.96))
            c.restore()
        c.restore()

    # ---- things that stand ---------------------------------------------------------------------------------------
    def stand(self, cam, x, y, deg, w, h, lines, albedo=None, lean=9.0, y0=None, rule=None, extra=None, up=1.0):
        """A card standing on the glass (it stands up as up goes 0 -> 1), lines set from its top."""
        alb = albedo or tuple(v * 0.96 for v in CARD)
        path = craft.rect_path(0, 0, w, h, 4.0)
        cached = []
        for ln in lines:
            s, cap = ln[0], ln[1]
            font = ln[2] if len(ln) > 2 and ln[2] else F_LABB
            cached.append((self.tp(s, cap, font, 'c')[0], cap, ln[3] if len(ln) > 3 and ln[3] else INK['ink']))

        def ink_fn(c, rgb):
            yy = y0 if y0 is not None else (cached[0][1] + 22.0 if cached else 0.0)
            for i, (p, cap, col) in enumerate(cached):
                if i:
                    yy += cap * 1.45
                c.save()
                c.translate(w / 2, yy)
                c.drawPath(p, fill(lin4(*(np.asarray(col) / 255.0) ** 2.2 * rgb * 1.25)))
                c.restore()
            if rule is not None:
                c.drawLine(30.0, rule, w - 30.0, rule, stroke(lin4(*(np.asarray(rd.RULE_RED) / 255.0 * rgb * 0.9), 0.9), 1.6))
            if extra is not None:
                extra(c, rgb)
        return LT.card_item(cam, self.kit, (x, y), deg, w, h, path, alb, lean=lerp(84.0, lean, up), ink_fn=ink_fn)

    def tab(self, rows, at, era, appear, land, **kw):
        return LT.Tab(self.kit, rows, at, era, appear, land, **kw)

    def two(self, a, b, ca=40.0, cb=15.0):
        return [(a, ca, F_CUT, 800, 0.06), (b, cb, F_LABB, None, 0.10)]

    def house(self, cam, x, y, w, slide=0.0, albedo=(0.86, 0.80, 0.68)):
        return LT.house_item(cam, x, y, w, self.kit, slide=slide, albedo=albedo)

    def bundle(self, cam, x, y, z, frac=1.0, deg=0.0, seed=0, size=None, wood=False):
        return LT.bundle_item(cam, self.kit, x, y, z, frac, deg, seed, size=size, wood=wood)

    def stack(self, cam, x, y, years, t_land, t, seed=0, gap=0.30, size=None):
        """Bundles of a year's pay falling into a stack; the last lands on t_land."""
        out = []
        n = int(math.ceil(years - 1e-6))
        z = 0.0
        bh = (size or LT.BUNDLE)[2]
        for k in range(n):
            frac = min(1.0, years - k)
            tk = t_land - gap * (n - 1 - k)
            if t < tk - 0.30:
                break
            fall = 160.0 * (1 - ein(clamp((t - (tk - 0.30)) / 0.30), 2.2))
            bounce = 2.0 * math.sin(clamp((t - tk) / 0.12) * math.pi) if t > tk else 0.0
            rng = np.random.default_rng(seed * 31 + k)
            dx, dy, dd = rng.uniform(-4, 4), rng.uniform(-3, 3), rng.uniform(-3.0, 3.0)
            out.append(self.bundle(cam, x + dx, y + dy, z + fall + bounce, frac, dd, k, size=size))
            z += bh * frac
        return out

    def buyer(self, cam, x, y, deg, h, rise=0.0, k=0, press=0.0):
        return LT.Scene.buyer_item(self, cam, x, y, deg, h, rise, k, press)

    def flag(self, cam, x, y, z):
        return LT.Scene.flag_item(self, cam, x, y, z)

    def bar(self, cam, x, y, deg, w, h, rgb, lean=0.0, label=None, cap=26.0):
        """A standing bar of card, h mm tall (heights carry the comparison), its value lettered at the top."""
        h = max(2.0, h)
        p = craft.rect_path(0, 0, w, h, 2.0)
        lab = self.tp(label, cap, F_CUT, 'c', 0.04)[0] if label else None

        def ink_fn(c, rgb_, lab=lab):
            if lab is not None and h > cap * 1.8:
                c.save()
                c.translate(w / 2, cap + 12.0)
                c.drawPath(lab, fill(lin4(0.97, 0.94, 0.86)))
                c.restore()
        return LT.card_item(cam, self.kit, (x, y), deg, w, h, p, rgb, lean=lean, ink_fn=ink_fn)

    # ---- the frame ------------------------------------------------------------------------------------------------
    def look_era(self, era_from, era_to, u, gain=0.90, dark=1.0):
        lamp = mix3(ERA[era_from], ERA[era_to], u)
        amb = mix3(AMB[era_from], AMB[era_to], u)
        return craft.Look(lamp=lamp, gain=gain * dark, amb=amb, amb_gain=0.62 * (0.08 + 0.92 * dark), window=3.5 * (0.1 + 0.9 * dark))

    def flat(self, c, t, through):
        pass

    def items(self, cam, t):
        return []

    def look(self, t):
        return self.look_era('neutral', 'neutral', 0.0)

    def post(self, L, cam, t):
        return L

    HOLD_ITEMS_AT = ()

    def frame(self, f):
        t = f / FPS
        th = cut_hold(t, self.KEYS)
        eye, target, lens = keys(th, self.KEYS)
        cam = craft.Cam.look(self.W, self.H, eye, target[:2], lens, target[2] if len(target) > 2 else 0.0)
        s, dy = lift_at(self.__class__.__module__, th)
        if s != 1.0 or dy != 0.0:
            cam = cam.lifted(s, dy)
        # Dec 21: at the cuts listed in HOLD_ITEMS_AT (outgoing key times) the gap frame holds the items, the flat
        # pictures and the light as well, so no thing of the next shot shows in the old shot (c2's cut at 5:24.20)
        ti = th - 1e-3 if any(abs(th - k) < 1e-6 for k in self.HOLD_ITEMS_AT) else t     # just before: c2 switches on the key
        its = [it for it in self.items(cam, ti) if it is not None]
        L = self.lt.light(cam, lambda c, th: self.flat(c, ti, th), its, self.look(ti))
        L = self.post(L, cam, ti)
        tg = np.array((target[0], target[1], target[2] if len(target) > 2 else 0.0))
        fz = float((tg - cam.E) @ cam.f)
        return self.lt.finish(L, f, fz)


# ---- caption band: per-shot lifts (Dec 21) --------------------------------------------------------------------------
# The film's contact sheets showed plaques and labels under the captions in some shots. Each such shot, from cut to cut,
# is drawn smaller about the top edge and/or moved up (craft.Cam.lifted) so that nothing sits in the caption band;
# other shots are untouched. lifts.json: {module: [[t0, t1, s, dy], ...]} (film seconds), written by tools/band_fit.py.
_LIFTS = None


def lift_at(module, t):
    global _LIFTS
    if _LIFTS is None:
        p = os.path.join(HERE, 'lifts.json')
        _LIFTS = json.load(open(p)) if os.path.exists(p) else {}
    for row in _LIFTS.get(module.split('.')[-1], ()):
        t0, t1, s, dy = row[:4]
        ein, eout = (row[4], row[5]) if len(row) > 5 else (0.0, 0.0)   # eased in / out (s) inside a shot, 0 at a cut
        if t0 <= t < t1:
            u = 1.0
            if ein > 0:
                u = min(u, (t - t0) / ein)
            if eout > 0:
                u = min(u, (t1 - t) / eout)
            u = u * u * (3 - 2 * u)
            s0 = row[6] if len(row) > 6 else 1.0                    # Dec 21: a row may ease from an earlier row's lift
            return s0 + (s - s0) * u, dy * u
    return 1.0, 0.0


def cut_hold(t, keys):
    """A frame that falls between the two keys of a cut (less than 0.1 s apart) holds the outgoing shot's last pose,
    so no frame is drawn from a camera halfway between two shots."""
    for a, b in zip(keys, keys[1:]):
        if a[0] < t < b[0] and b[0] - a[0] < 0.1:
            return a[0]
    return t


def shots(keys, rng):
    """(t0, t1) of each shot: a cut is a key less than 0.1 s after the one before it."""
    cuts = [rng[0]] + [b[0] for a, b in zip(keys, keys[1:]) if 0 < b[0] - a[0] < 0.1] + [rng[1] + 1.0]
    return [(a, b) for a, b in zip(cuts, cuts[1:]) if b > a]


# ---- shared pieces for chapters 3 to 6 ---------------------------------------------------------------------------------
def alb(rgb255):
    return tuple((v / 255.0) ** 2.2 for v in rgb255)


WALL_ALB = {'1981': (0.62, 0.36, 0.20), '2025': (0.30, 0.48, 0.48), '2020': (0.62, 0.62, 0.64), '1970': (0.66, 0.54, 0.22)}


def wall_item(st, cam, x, y, w, h, era):
    """A wall of card drawn in courses of brick (chapter 2's two walls)."""
    h = max(h, 2.0)
    p = craft.rect_path(0, 0, w, h, 2.0)

    def ink_fn(c, rgb):
        for k in range(int(h / 24.0)):
            yy = h - (k + 1) * 24.0
            c.drawLine(0, yy, w, yy, stroke(lin4(*(rgb * 0.55)), 1.0))
            off = 0 if k % 2 else 32.0
            for xx in np.arange(off, w, 64.0):
                c.drawLine(xx, yy, xx, yy + 24.0, stroke(lin4(*(rgb * 0.55)), 1.0))
    return LT.card_item(cam, st.kit, (x, y), 0.0, w, h, p, WALL_ALB[era], lean=0.0, ink_fn=ink_fn)


def clock_flat(st, c, t, through, years, era, ghosts=()):
    """The down-payment clock's dial lying on the glass: a wedge of `years` in the era's gel; ghosts: [(years, rgb)] outlines."""
    kit, b = st.kit, st.ck.b
    if through:
        craft.paper(c, kit, b['disc'], True, (_e(0.62), _e(0.55), _e(0.44)), tile=360, grain=0.55, seed=9, shadow=0.0)
    else:
        craft.paper(c, kit, b['disc'], False, LEDGER, tile=360, grain=0.6, seed=9, shadow=0.0)
    r = LT.R - 26.0
    box = skia.Rect.MakeLTRB(-r, -r, r, r)

    def wedge(yy):
        p = skia.Path()
        p.moveTo(0, 0)
        p.arcTo(box, -90.0, 30.0 * min(yy, 11.99), False)
        p.close()
        return p
    if years > 0.01:
        g = wedge(years)
        if through:
            c.drawPath(g, fill(skia.Color4f(*GEL[era], 1.0), skia.BlendMode.kModulate))
        else:
            c.drawPath(g, fill(_b4(INK[era], 0.22)))
    for yy, rgb in ghosts:
        c.drawPath(wedge(yy), stroke(skia.Color4f(0.02, 0.01, 0.0, 0.9) if through else skia.Color4f(*rgb, 1.0), 3.4))
    st.ck.years = lambda tt, v=years: v
    st.ck.dial_print(c, t, through)


def town(st, c, through, x, y, cols, rows, lit, era_lit, teal=0, cell=(56.0, 52.0), sheet=True, a=1.0):
    """A sheet of small paper houses at night, one house per mortgage. The first `lit` windows (house by house, in a
    fixed shuffled order) show warm light (a rate under 4%); `teal` of the others show the teal of 6% or more."""
    cw, ch = cell
    W, H = cols * cw, rows * ch
    if sheet:
        r = craft.rect_path(x - W / 2 - 18, y - H / 2 - 18, x + W / 2 + 18, y + H / 2 + 18)
        craft.paper(c, st.kit, r, through, (_e(0.02), _e(0.02), _e(0.02)) if through else (0.11, 0.12, 0.15), tile=300, grain=0.4, seed=171, shadow=0.4)
    n = cols * rows
    order = np.random.default_rng(5).permutation(n)
    rank = np.empty(n, int)
    rank[order] = np.arange(n)
    n_lit = int(math.floor(lit + 1e-6))
    f_lit = lit - n_lit
    n_teal = int(math.floor(teal + 1e-6))
    f_teal = teal - n_teal
    body = skia.Path()
    for k in range(n):
        i, j = k % cols, k // cols
        cx, cy = x - W / 2 + (i + 0.5) * cw, y - H / 2 + (j + 0.5) * ch
        body.moveTo(cx - 17, cy + 18)
        body.lineTo(cx + 17, cy + 18)
        body.lineTo(cx + 17, cy - 4)
        body.lineTo(cx, cy - 19)
        body.lineTo(cx - 17, cy - 4)
        body.close()
    c.drawPath(body, fill(skia.Color4f(0, 0, 0, 1)) if through else fill(skia.Color4f(0.16, 0.16, 0.19, a)))
    for k in range(n):
        i, j = k % cols, k // cols
        cx, cy = x - W / 2 + (i + 0.5) * cw, y - H / 2 + (j + 0.5) * ch
        rr = skia.Rect.MakeLTRB(cx - 6.5, cy + 1, cx + 6.5, cy + 12)
        rk = rank[k]
        g = None
        if rk < n_lit or (rk == n_lit and f_lit > 0.02):
            g, f = GEL[era_lit], (1.0 if rk < n_lit else f_lit)
            hue = (1.0, 0.86, 0.56)
        elif n - 1 - rk < n_teal or (n - 1 - rk == n_teal and f_teal > 0.02):
            g, f = GEL['2025'], (1.0 if n - 1 - rk < n_teal else f_teal)
            hue = (0.40, 0.92, 0.88)
        if g is None:
            continue
        if through:
            c.drawRect(rr, fill(skia.Color4f(*[0.95 * f * v for v in hue], 1.0)))
        else:
            c.drawRect(rr, fill(skia.Color4f(*[0.16 + (v - 0.16) * f for v in hue], a)))
    return W, H


def heading(st, cam, x, y, u):
    """Chapter 1's stacks heading (HOME PRICE IN YEARS OF HOUSEHOLD INCOME, one bundle = one year), standing behind stacks."""
    if u <= 0:
        return None
    if not hasattr(st, '_head'):
        st._head = LT.Scene._head_build(st)
    b = st._head
    w, h = b['w'], b['h']
    alb_ = tuple(v / 255.0 * 0.96 for v in rd.CARD)

    def ink_fn(c, rgb, b=b):
        ink = fill(lin4(*(np.asarray((0.13, 0.12, 0.11)) * rgb * 1.2)))
        c.drawPath(b['l1'], ink)
        c.drawLine(36.0, b['rule'], w - 36.0, b['rule'], stroke(lin4(*(np.asarray(rd.RULE_RED) / 255.0 * rgb * 0.9), 0.9), 1.6))
        for i in range(1, 6):
            yy = b['rule'] + 46.0 * i + 22.0
            c.drawLine(36.0, yy, w - 36.0, yy, stroke(lin4(*(np.asarray(rd.RULE_BLUE) / 255.0 * rgb), 0.30), 1.0))
        r = b['icon']
        for j in range(3):
            rr = skia.Rect.MakeLTRB(r.left(), r.top() + j * r.height() / 3 + 1.0, r.right(), r.top() + (j + 1) * r.height() / 3 - 1.0)
            c.drawRRect(skia.RRect.MakeRectXY(rr, 2.0, 2.0), fill(lin4(*(np.asarray((0.26, 0.34, 0.27)) * rgb * (1.0 + 0.1 * j)))))
        c.drawLine(r.centerX(), r.top(), r.centerX(), r.bottom(), stroke(lin4(*(np.asarray((0.96, 0.90, 0.74)) * rgb), 0.9), 3.0))
        c.drawPath(b['l2'], ink)
    path = craft.rect_path(0, 0, w, h, 4.0)
    return LT.card_item(cam, st.kit, (x, y - 90.0 * (1 - u)), 0.0, w, h, path, alb_, lean=lerp(84.0, 9.0, u), ink_fn=ink_fn)


def stack_tab(st, yrs, era, x, y, appear, land, gone, label=None, cap=21.0):
    return st.tab([(label or ('%.1f YEARS' % yrs), cap, F_CUT, 800, 0.06), ('OF PAY' + DOT + era, 11.5, F_LABB, None, 0.10)],
                  (x, y + 96.0, -3.0), era if era in GEL else '2025', appear, land, paper=True, gone=gone)


def stack_seq(st, cam, x, y, segs, t, seed=0, gap=0.30):
    """A stack built in steps: segs = [(years so far, t_land)]; each step's bundles fall in, its last landing on t_land."""
    out = []
    z = 0.0
    bh = LT.BUNDLE[2]
    lo = 0
    for yrs, t_land in segs:
        n = int(math.ceil(yrs - 1e-6))
        for k in range(lo, n):
            frac = min(1.0, yrs - k)
            tk = t_land - gap * (n - 1 - k)
            if t < tk - 0.30:
                return out
            fall = 160.0 * (1 - ein(clamp((t - (tk - 0.30)) / 0.30), 2.2))
            bounce = 2.0 * math.sin(clamp((t - tk) / 0.12) * math.pi) if t > tk else 0.0
            rng = np.random.default_rng(seed * 31 + k)
            dx, dy, dd = rng.uniform(-4, 4), rng.uniform(-3, 3), rng.uniform(-3.0, 3.0)
            out.append(st.bundle(cam, x + dx, y + dy, z + fall + bounce, frac, dd, k))
            z += bh * frac
        lo = n
    return out


def _make_house_z():
    """ch1's folded paper house, raised z0 mm (for houses dropped onto the glass); built from the engine's own source."""
    import inspect
    src = inspect.getsource(LT.house_item)
    src = src.replace('def house_item(cam, x, y, w, kit,', 'def house_z(cam, x, y, w, kit, z0=0.0,')
    for a in ('yf, 0.0)', 'yb, 0.0)'):
        assert a in src
        src = src.replace(a, a.replace('0.0)', 'z0)'))
    assert ', hw), (' in src
    src = src.replace(', hw), (', ', hw + z0), (')
    src = src.replace('centre = np.array((x, y, hw / 2))', 'centre = np.array((x, y, z0 + hw / 2))')
    exec(compile(src, '<house_z>', 'exec'), LT.__dict__)
    return LT.__dict__['house_z']


house_z = _make_house_z()
