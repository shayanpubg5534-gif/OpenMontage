#!/usr/bin/env python3
"""The supporting cast, on the couple's skeleton (street/folk.py): the same joints, hands, eyes and walk, and for each
person their own height, build, face, hair, age and clothes. December 24, 2026, final refinement.

Who they are is unchanged: coat, skin and hair colours, and the bun, the work jacket, the grey hair, are those the
viewer already knows (opening/people.py KINDS, street/world.py). What is new is what the flat puppets could not have.

    folk.py asks this module for: hair(F) by c['cut3'], jacket(...) for style 'jacket', bun(...), hat(...), lines(...)
    KINDS[...] are added to folk.KINDS on import; world.Actor then plays them with duo.Person
"""
import math

import numpy as np
import skia

import people as P
import folk as K
from people import clamp, dark

PI = math.pi

#         over the hips: hem, waist, chest, shoulders, collar; half-width, front, back
JACKET = [(-0.135, .184, .130, .138), (-0.06, .186, .131, .138), (0.02, .179, .129, .126), (0.12, .173, .127, .114), (0.24, .183, .139, .120), (0.36, .197, .142, .129),
          (0.43, .200, .128, .127), (0.485, .188, .096, .106), (0.520, .142, .076, .090), (0.550, .088, .062, .074), (0.572, .064, .056, .064)]


def head(base, jaw=1.0, cheek=1.0, chin=1.0, long_=1.0):
    """A face of its own: the width of the jaw, the cheeks and the chin, against the base."""
    out = []
    for v, a, f, b in base:
        q = 1 + (jaw - 1) * math.exp(-((v - .17) / .11) ** 2) + (cheek - 1) * math.exp(-((v - .42) / .14) ** 2) + (chin - 1) * math.exp(-((v - .03) / .06) ** 2)
        out.append((v, a * q, f, b))
    return out


def who(base, H, **k):
    """One person: the man's or the woman's build at another height (all lengths together), then what is theirs."""
    b = K.KINDS[base]
    s = H / b['H']
    d = dict(b)
    d.update(H=H, thigh=b['thigh'] * s, shin=b['shin'] * s, upper=b['upper'] * s, fore=b['fore'] * s, sh=b['sh'] * s, sh_y=b['sh_y'] * s, hip=b['hip'] * (0.5 + 0.5 * s))
    rows = k.pop('coat_rows', b['coat_rows'])
    g = k.pop('girth', 0.0)                                                              # fuller round the middle, more in front than at the side
    fill = lambda y: math.exp(-((y - .10) / .17) ** 2)
    d['coat_rows'] = [(y * s, a * (1 + .75 * g * fill(y)), f * (1 + 1.7 * g * fill(y)), c_ * (1 + .5 * g * fill(y))) for y, a, f, c_ in rows]
    d['base'] = base
    d.update(k)
    return d


def _cast():
    pk = P.KINDS
    man = dict(tie=None, style='jacket', coat_rows=JACKET, crease=False)
    M, W = K.HEAD_M, K.HEAD_F
    grey = (186, 182, 174)
    pale, tan, brown = (224, 180, 150), (192, 138, 104), (150, 104, 78)
    c = {}
    # ---- one paycheck
    c['single_m'] = who('man', 1.79, **{**pk['single_m'], **man, 'head': head(M, .97, 1.0, .95), 'skin': pale, 'lip': (186, 122, 104), 'iris': (70, 98, 112), 'nose': 1.02, 'cut3': 'tousle', 'brow_t': .0098, 'hh': .258})
    c['single_w'] = who('woman', 1.65, **{**pk['single_w'], 'head': head(W, 1.02, 1.03, 1.05), 'skin': tan, 'lip': (166, 74, 72), 'iris': (92, 66, 38), 'nose': .84, 'cut3': 'tied', 'bun': (0.0, 1.03, -.30, .185), 'ears': True})
    # ---- owners
    c['owner'] = who('man', 1.75, girth=.13, **{**pk['single_m'], **man, 'coat': (206, 146, 52), 'coat2': (160, 106, 34), 'legs': (58, 66, 84), 'shoe': (60, 40, 30), 'skin': (206, 156, 120), 'hair': grey,
                     'shirt': (232, 226, 212), 'head': head(M, 1.07, 1.0, 1.10), 'lip': (170, 112, 94), 'iris': (78, 74, 58), 'nose': 1.12, 'cut3': 'thin', 'age': 1.0, 'stoop': .055, 'brow_t': .0125, 'hh': .262})
    # ---- buyers, renters, neighbours
    c['p1'] = who('man', 1.83, **{**pk['single_m'], **man, 'coat': (92, 124, 92), 'coat2': (66, 92, 68), 'hair': (52, 38, 32), 'skin': brown, 'legs': (60, 60, 72), 'head': head(M, 1.05, 1.02, 1.04), 'lip': (126, 80, 68),
                  'iris': (54, 34, 24), 'nose': 1.26, 'cut3': 'crop', 'hh': .262, 'brow_t': .0110})
    c['owner2'] = dict(c['p1'])
    c['p2'] = who('woman', 1.69, **{**pk['single_w'], 'coat': (54, 112, 132), 'coat2': (38, 82, 98), 'head': head(W, .96, .99, .94), 'skin': tan, 'hair': (104, 50, 34), 'lip': (162, 74, 70), 'iris': (70, 88, 66),
                  'nose': .92, 'cut3': 'tied', 'part': -1, 'bun': (.03, .90, -.47, .180), 'ears': True})
    c['single_w2'] = dict(c['p2'])
    c['p3'] = who('woman', 1.62, **{**pk['single_w'], 'coat': (206, 148, 60), 'coat2': (160, 112, 44), 'hair': (44, 32, 30), 'skin': brown, 'head': head(W, 1.0, 1.05, 1.0), 'lip': (142, 62, 58), 'iris': (52, 32, 22),
                  'nose': 1.04, 'cut3': 'tied', 'bun': (0.0, 1.02, -.25, .235), 'puff': True, 'ears': True, 'brow_t': .0085})
    c['p4'] = who('man', 1.77, girth=.07, **{**pk['man'], 'coat': (120, 96, 78), 'coat2': (92, 72, 58), 'tie': (54, 92, 110), 'hair': (150, 146, 140), 'head': head(M, 1.0, .97, 1.0), 'lip': (156, 100, 84), 'iris': (74, 92, 104),
                  'nose': 1.16, 'cut3': 'swept', 'age': .75, 'stoop': .030, 'skin': (206, 158, 126)})
    c['p5'] = who('woman', 1.70, **{**pk['woman'], 'coat': (86, 116, 78), 'coat2': (64, 88, 58), 'skin': (222, 178, 150), 'hair': (146, 82, 42), 'head': head(W, .97, 1.0, .92), 'lip': (178, 88, 80), 'iris': (84, 110, 84), 'nose': .84})
    c['p6'] = who('man', 1.74, girth=.05, **{**pk['single_m'], **man, 'coat': (140, 60, 66), 'coat2': (108, 44, 50), 'hair': (46, 34, 32), 'legs': (70, 66, 62), 'skin': (212, 168, 132), 'head': head(M, 1.03, 1.03, 1.0), 'lip': (172, 110, 94),
                  'iris': (64, 44, 30), 'nose': 1.08, 'cut3': 'wavy', 'brow_t': .0120})
    # ---- the under-35s of chapter 4
    c['y1'] = who('man', 1.80, **{**pk['single_m'], **man, 'coat': (38, 116, 122), 'coat2': (26, 86, 92), 'hair': (40, 30, 27), 'skin': (196, 146, 112), 'head': head(M, .96, 1.0, .96), 'lip': (156, 100, 82), 'cut3': 'wavy'})
    c['y2'] = who('woman', 1.64, **{**pk['woman'], 'coat': (214, 122, 84), 'coat2': (168, 90, 60), 'hair': (62, 42, 34), 'skin': (214, 168, 134), 'head': head(W, 1.03, 1.03, 1.0), 'lip': (172, 82, 74), 'iris': (66, 44, 28)})
    c['y3'] = who('man', 1.84, **{**pk['man'], 'coat': (110, 74, 104), 'coat2': (84, 54, 80), 'tie': (196, 150, 70), 'hair': (86, 58, 40), 'skin': (222, 180, 150), 'head': head(M, .95, .98, .94), 'lip': (184, 120, 102), 'iris': (78, 98, 108), 'cut3': 'tousle'})
    # ---- who builds
    work = {**pk['single_m'], **man}
    c['builder'] = who('man', 1.80, girth=.09, **{**work, 'coat': (150, 88, 56), 'coat2': (116, 66, 42), 'legs': (62, 72, 92), 'skin': (214, 166, 130), 'hair': (104, 98, 92), 'head': head(M, 1.08, 1.0, 1.08), 'lip': (172, 112, 94),
                       'iris': (74, 88, 92), 'nose': 1.20, 'cut3': 'crop', 'age': .60, 'hat': (236, 176, 44), 'brow_t': .0125})
    c['crew1'] = who('man', 1.78, **{**work, 'coat': (226, 112, 38), 'coat2': (178, 82, 28), 'legs': (70, 82, 104), 'skin': pale, 'hair': (112, 78, 50), 'lip': (186, 122, 104), 'cut3': 'crop', 'hat': (236, 176, 44), 'band': True})
    c['crew2'] = who('man', 1.82, girth=.04, **{**work, 'coat': (222, 164, 46), 'coat2': (170, 120, 32), 'legs': (84, 78, 70), 'skin': brown, 'hair': (46, 34, 30), 'head': head(M, 1.04, 1.02, 1.02), 'lip': (126, 80, 68), 'nose': 1.24,
                     'iris': (54, 34, 24), 'cut3': 'crop', 'hat': (238, 234, 220), 'band': True})
    return c


CAST = _cast()
K.KINDS.update(CAST)
for _n, _c in CAST.items():                                                              # the walk's clock still asks the old table for its height and stride
    P.KINDS.setdefault(_n, dict(P.KINDS['man' if _c['base'] == 'man' else 'woman'], coat=_c['coat'], coat2=_c['coat2'], skin=_c['skin'], hair=_c['hair']))


# ---- hair -----------------------------------------------------------------------------------------------------------------
_PH = [-PI, -2.2, -1.85, -1.72, -1.55, -1.40, -1.28, -1.10, -.90, -.62, -.30, .0, .30, .62, .90, 1.10, 1.28, 1.40, 1.55, 1.72, 1.85, 2.2, PI]
_SIDE = ([.17, .19, .30, .52, .50, .40, .58, .73], [.73, .58, .40, .50, .52, .30, .19, .17])                     # nape, over the ear, sideburn, temple
_G = [0, .3, .5, .7, .85, 1.0]


def _men(cut):
    """(how far the hair stands off the head at six heights, its edge over the brow from one temple to the other, how it lifts)"""
    return {'crop': ([.010, .012, .017, .024, .030, .034], [.785, .815, .825, .825, .825, .815, .785], .05, 0.0),
            'thin': ([.018, .020, .028, .026, .022, .024], [.86, .935, .915, .900, .915, .935, .86], .05, 0.0),
            'swept': ([.017, .020, .030, .044, .056, .066], [.775, .845, .860, .850, .835, .810, .765], .13, .030),
            'tousle': ([.018, .022, .034, .054, .074, .088], [.735, .745, .765, .735, .775, .745, .735], .16, .050),
            'wavy': ([.020, .026, .040, .060, .078, .090], [.750, .785, .795, .775, .790, .780, .745], .16, .020)}[cut]


def hair(F):
    c, cut = F.c, F.c['cut3']
    n, m = 56, 15
    ph = np.linspace(-PI, PI, n)
    src = K.table(c['head'], 60)
    if cut == 'tied':                                                                    # drawn back tight, parted to one side, over the tops of the ears
        d = c.get('part', 1)
        g = np.interp(src[:, 0], _G, [.014, .024, .036, .050, .058, .062])
        x_ = [-PI, -2.4, -1.95, -1.72, -1.55, -1.38, -1.20, -1.00, -.70, -.35, -.05, .30, .65, 1.00, 1.20, 1.38, 1.55, 1.72, 1.95, 2.4, PI]
        y_ = [.10, .12, .26, .47, .53, .50, .56, .665, .745, .800, .835, .790, .725, .645, .55, .50, .53, .47, .26, .12, .10]
        lo = np.interp(ph * d, x_, y_)
        lift = .06
        fr = .012
    else:
        g_, top, lift, fr = _men(cut)
        g = np.interp(src[:, 0], _G, g_)
        lo = np.interp(ph, _PH, _SIDE[0] + top + _SIDE[1])
        if cut in ('tousle', 'wavy'):                                                    # locks, not a line
            lo = lo + (.016 if cut == 'tousle' else .024) * np.sin(ph * (9.0 if cut == 'tousle' else 7.0) + 1.1) * np.exp(-(ph / .95) ** 4)
    rows = np.stack([src[:, 0], src[:, 1] + g, src[:, 2] + g, src[:, 3] + g], 1)
    rows[:, 0] = np.where(src[:, 0] > .6, src[:, 0] + (src[:, 0] - .6) * lift, src[:, 0])
    hi = rows[-1, 0]
    s = np.linspace(0, 1, m) ** 0.85
    vv = lo[None, :] + (hi - lo[None, :]) * s[:, None]
    a, cf, cb = (np.interp(vv, rows[:, 0], rows[:, i]) for i in (1, 2, 3))
    f = np.exp(-((ph[None, :] - .25) / .75) ** 2) * np.exp(-((vv - .93) / .16) ** 2)
    cf = cf + fr * f
    vv = vv + .7 * fr * f
    if cut in ('wavy', 'tousle'):
        w = (.055 if cut == 'wavy' else .020) * np.sin(ph[None, :] * (8 if cut == 'wavy' else 7) + 11 * vv) * (vv > .62) * (vv < .99 * hi)
        a, cf, cb = a * (1 + w), cf * (1 + w), cb * (1 + w)
    x = a * np.sin(ph)[None, :]
    z = (cf - cb) / 2 + (cf + cb) / 2 * np.cos(ph)[None, :]
    return dict(x=x, y=vv, z=z, ph=ph, s=s)


def bun(F, W, B, eye):
    """The hair tied up: (in front of the head from here, items)."""
    c, sc = F.c, F._sc
    hh = c['hh']
    x, y, z, r = c['bun']
    o = W(np.array((x, y, z)) * hh)
    hc = W(np.array((0, .55, -.03)) * hh)
    p, R_ = F.pr(o), r * hh * sc
    puff = c.get('puff')
    A = np.linspace(0, 2 * PI, 40, endpoint=False)
    rr = R_ * (1 + (.045 * np.sin(11 * A + 1) + .03 * np.sin(17 * A + 2) if puff else .012 * np.sin(5 * A)))
    out = K.ppath(np.stack([p[0] + rr * np.cos(A), p[1] + rr * .95 * np.sin(A)], 1))
    root = F.pr(W(np.array((x, y * .93 + .03, z * .72)) * hh))                                   # where it is gathered
    it = [('fill', K.ppath(K.hull(np.concatenate([np.stack([p[0] + R_ * .62 * np.cos(A), p[1] + R_ * .62 * np.sin(A)], 1), np.stack([root[0] + R_ * .66 * np.cos(A), root[1] + R_ * .66 * np.sin(A)], 1)]))), dark(c['hair'], .78), .15)]
    it += F.piece(out, c['hair'], .026, .32, .0, .32)
    lit, deep = K.mixc(c['hair'], (255, 236, 206), .30), dark(c['hair'], .45)
    if puff:
        for i in range(16):
            a, q = i * 2.4, R_ * math.sqrt((i + .5) / 16) * .86
            u = p + np.array((math.cos(a), math.sin(a))) * q
            t = np.linspace(0, PI * 1.2, 6) + i
            it.append(('line', K.ppath(np.stack([u[0] + R_ * .10 * np.cos(t), u[1] + R_ * .10 * np.sin(t)], 1), False), deep if i % 3 else lit, .42 if i % 3 else .26, .0028 * sc, out))
    else:
        for i, (q, al) in enumerate(((.74, .5), (.46, .45), (.20, .4))):                 # the coil
            t = np.linspace(.3 + i, .3 + i + PI * 1.35, 10)
            it.append(('line', K.ppath(np.stack([p[0] + R_ * q * np.cos(t), p[1] + R_ * q * np.sin(t)], 1), False), deep if i != 1 else lit, al if i != 1 else .28, .0032 * sc, out))
    return float((eye - o) @ (eye - o)) < float((eye - hc) @ (eye - hc)) - 0.02, it


def hat(F, W, B, eye, S):
    """A hard hat that sits on the head whichever way it turns: the shell, its ridge, the peak."""
    c, sc = F.c, F._sc
    hh, col = c['hh'], c['hat']
    A = np.linspace(0, 2 * PI, 40, endpoint=False)
    ring = lambda y, a, f, b: np.stack([a * np.sin(A), np.full(40, y), (f - b) / 2 + (f + b) / 2 * np.cos(A)], 1) * hh
    y0 = .775
    dome = np.concatenate([ring(y0 + .40 * math.sin(u), .372 * math.cos(u) ** .55 + 1e-3, .445 * math.cos(u) ** .55, .485 * math.cos(u) ** .55) for u in np.linspace(0, PI / 2 * .98, 9)])
    dp = K.ppath(K.hull(F.pr(W(dome))))
    front = np.maximum(0, np.cos(A)) ** 1.5
    br = np.stack([.392 * np.sin(A), np.full(40, y0) - .030 * front, (.47 - .50) / 2 + (.47 + .50) / 2 * np.cos(A) + .150 * front], 1) * hh
    brim = K.ppath(K.hull(F.pr(np.concatenate([W(br), W(br + np.array((0, .030, 0)) * hh)]))))
    it = F.piece(dp, col, .034, .24, .10, .5)
    for g, al in ((0, .55), (-.12, .28), (.12, .28)):                                    # the ridges, front to back
        u = np.linspace(.12, PI - .12, 14)
        pts = W(np.stack([np.full(14, g), y0 + .405 * np.sin(u) ** .9, -.02 + .465 * np.cos(u)], 1) * hh)
        it.append(('line', K.ppath(F.pr(pts), False), dark(col, .62), al * (1 if g == 0 else .8), .0040 * sc, dp))
    it += F.piece(brim, dark(col, .94), .010, .22, .10, .55)
    return it


# ---- clothes --------------------------------------------------------------------------------------------------------------
def band(F, y0, y1, grow=.003):
    """A strip that goes all the way round the body between two heights."""
    q = [F._at(y) for y in (y0, y1)]
    return F._pairs(F.pr(F.rings([a[0] for a in q], [a[1] for a in q], [a[2] + grow for a in q], [a[3] + grow for a in q], [a[4] + grow for a in q])))


def jacket(F, it, S, po, body, vf, sew, stitch):
    """A work jacket: an open shirt under a turned-down collar, a front that buttons, flapped pockets, a yoke at the back."""
    c, ys = F.c, F.rows[:, 0]
    T, hem = ys[-1], ys[0]
    two, ink = c['coat2'], dark(c['coat2'], .58)
    vb = T - .165
    if vf > -.15:
        sew([(-.052, T), (0, vb), (.052, T)], c['shirt'], 1, .2)
        stitch([(.0, vb), (.003, .20), (.004, .06), (.004, hem + .004)], ink, .0050, .85)
        stitch([(-.030, vb - .03), (-.028, .20), (-.027, .06), (-.027, hem + .004)], ink, .0022, .45)
        for g in (-1, 1):
            q = [(g * .036, T + .003), (g * .084, T - .022), (g * .112, T - .078), (g * .070, T - .128), (g * .004, vb - .004), (g * .012, vb + .055)]          # the collar
            sew(q if g < 0 else q[::-1], two, 1, .5)
            q = [(g * .012, T + .001), (g * .052, T + .001), (g * .056, T - .040), (g * .034, T - .044)]                                                       # the shirt's
            sew(q if g < 0 else q[::-1], K.mixc(c['shirt'], (255, 255, 250), .18), 1, .3)
        for y in (vb - .075, vb - .165, vb - .255, vb - .345):
            if y > hem + .02:
                F._button(it, F._on(-.013, y, 1), .0088, ink, vf)
        for g in (-1, 1):
            y = T - .215                                                                 # the chest pocket's flap
            q = [(g * .064, y), (g * .132, y - .004), (g * .131, y - .026), (g * .098, y - .040), (g * .065, y - .024)]
            sew(q[::-1] if g > 0 else q, two, 1, .4)
            if not po.get('sit'):
                q = [(g * .066, .024), (g * .142, .016), (g * .144, -.012), (g * .068, -.004)]
                sew(q[::-1] if g > 0 else q, two, 1, .4)
                stitch([(g * .068, -.004), (g * .070, -.085), (g * .143, -.092), (g * .144, -.012)], ink, .0022, .40)
    if vf < .15:
        q = [(-.060, T + .004), (.060, T + .004), (.092, T - .040), (.052, T - .060), (0, T - .064), (-.052, T - .060), (-.092, T - .040)]
        sew(q, two, -1, .45)
        stitch([(-.165, T - .150), (-.06, T - .165), (.06, T - .165), (.165, T - .150)], ink, .0030, .55, -1)
        stitch([(0, T - .165), (.002, .16), (.003, hem + .01)], ink, .0026, .35, -1)
    if not po.get('sit'):
        it += F.piece(band(F, hem + .004, hem + .030, .002), two, .03, .20, .05, .35)
    if c.get('band'):                                                                    # what a site makes you wear
        for y in (.255, .105):
            it += F.piece(band(F, y - .017, y + .017), (232, 232, 214), .03, .16, .12, .4)


def lines(F, it, F2, fc, skin, sc):
    """What the years leave on a face, never heavy: the brow, the corners of the eyes, under them, beside the mouth."""
    a = F.c['age']
    ln = lambda ph, v, al, w: it.append(('line', K.ppath(F2(np.asarray(ph), np.asarray(v), .003), False), dark(skin, .52), al * a, w * sc, None))
    u = np.linspace(-1, 1, 9)
    up = .012 * fc['bout'] + .010 * fc['bin']
    for i, (v, w) in enumerate(((.705, .40), (.752, .46), (.798, .36))):
        ln(.03 + w * u, v + up + .007 * np.cos(u * 2.2 + i) - .004 * u * u, .34, .0021)
    t = np.linspace(0, 1, 5)
    for g in (-1, 1):
        for dv, l_ in ((.026, .085), (.0, .10), (-.026, .085)):                          # crow's feet
            ln(g * (.60 + l_ * t), .496 + dv * (.35 + t), .36, .0017)
        q = np.linspace(-1, 1, 7)
        ln(g * (.405 + .115 * q), .440 - .016 * (1 - q * q), .40, .0022)
        ln(g * (.255 + .20 * t + .05 * np.sin(PI * t)), .345 - .165 * t, .34, .0026)
        ln(g * (.43 - .03 * t), .165 - .07 * t, .22, .0022)
