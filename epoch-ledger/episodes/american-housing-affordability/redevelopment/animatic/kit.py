"""Drawing kit for the Episode 006 full-film animatic (December 2026).

Boards are drawn with Skia in a logical 1920 x 1080 space and scaled to the output size, so the same code serves the
960 x 540 animatic and any later still. The look follows the approved revised opening (production/): a dark room, a
light table lit from below, cut paper with soft shadows, and light that carries the era (2025 teal, 1970 gold,
1981 amber, 2020 white). These are animatic boards: they fix staging, timing, what each object does and where the
eye goes. They are not the final render, and every board says so in its corner marker.
"""
import math
import os

import numpy as np
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
RD = os.path.dirname(HERE)
FONTS = os.path.join(RD, 'fonts')
F_INTER = os.path.join(FONTS, 'Inter-Medium.otf')
F_INTER_SB = os.path.join(FONTS, 'Inter-SemiBold.otf')
F_INTER_B = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
F_SERIF = os.path.join(FONTS, 'Fraunces-600.ttf')
F_CRIMSON = os.path.join(FONTS, 'CrimsonPro-Regular.ttf')
F_CRIMSON_I = os.path.join(FONTS, 'CrimsonPro-Italic.ttf')
F_STENCIL = os.path.join(FONTS, 'BigShouldersStencil-VF.ttf')

# era light, as in the opening (sRGB, 0..255)
ERA = {
    '2025': (96, 206, 204),
    '1970': (232, 196, 110),
    '1981': (238, 150, 70),
    '2020': (236, 238, 236),
    '1987': (190, 178, 220),
    'night': (70, 90, 150),
    'neutral': (236, 222, 196),
}
PAPER = (240, 232, 214)
PAPER_D = (214, 202, 178)
INK = (38, 34, 30)
NAVY = (20, 33, 61)
GOLD = (242, 198, 109)
RED_DOOR = (196, 74, 52)

_TF = {}
_FONT = {}


def tf(path):
    if path not in _TF:
        _TF[path] = skia.Typeface.MakeFromFile(path)
    return _TF[path]


def font(path, px):
    key = (path, round(px, 1))
    if key not in _FONT:
        f = skia.Font(tf(path), px)
        f.setEdging(skia.Font.Edging.kAntiAlias)
        f.setSubpixel(True)
        _FONT[key] = f
    return _FONT[key]


def c4(rgb, a=1.0):
    return skia.Color4f(rgb[0] / 255.0, rgb[1] / 255.0, rgb[2] / 255.0, max(0.0, min(1.0, a)))


def col(rgb, a=1.0):
    return skia.Color(int(rgb[0]), int(rgb[1]), int(rgb[2]), int(255 * max(0.0, min(1.0, a))))


def mixc(a, b, u):
    u = max(0.0, min(1.0, u))
    return tuple(a[i] + (b[i] - a[i]) * u for i in range(3))


def mul(a, b):
    return tuple(a[i] * b[i] / 255.0 for i in range(3))


def paint(rgb=(255, 255, 255), a=1.0, stroke=None, blur=0.0, cap_round=False):
    p = skia.Paint(AntiAlias=True)
    p.setColor4f(c4(rgb, a))
    if stroke:
        p.setStyle(skia.Paint.kStroke_Style)
        p.setStrokeWidth(stroke)
        if cap_round:
            p.setStrokeCap(skia.Paint.kRound_Cap)
            p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur > 0:
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    return p


# ---- easing -----------------------------------------------------------------------------------------------------
def clamp(u):
    return max(0.0, min(1.0, u))


def ramp(t, a, b):
    if b <= a:
        return 1.0 if t >= a else 0.0
    return clamp((t - a) / (b - a))


def ss(u):
    u = clamp(u)
    return u * u * (3 - 2 * u)


def eout(u, p=3.0):
    return 1 - (1 - clamp(u)) ** p


def ein(u, p=3.0):
    return clamp(u) ** p


def lerp(a, b, u):
    return a + (b - a) * u


def spring(u, freq=2.2, damp=5.0):
    u = clamp(u)
    return 1 - math.exp(-damp * u) * math.cos(freq * 2 * math.pi * u)


# ---- textures (built once) ----------------------------------------------------------------------------------------
_TEX = {}


def _noise_img(n, seed, scale, alpha):
    rng = np.random.default_rng(seed)
    a = rng.random((n // scale + 2, n // scale + 2)).astype(np.float32)
    # bilinear up to n
    xs = np.linspace(0, a.shape[1] - 2, n)
    ys = np.linspace(0, a.shape[0] - 2, n)
    x0, y0 = xs.astype(int), ys.astype(int)
    fx, fy = xs - x0, ys - y0
    v = (a[y0][:, x0] * (1 - fx) * (1 - fy)[:, None] + a[y0][:, x0 + 1] * fx * (1 - fy)[:, None]
         + a[y0 + 1][:, x0] * (1 - fx) * fy[:, None] + a[y0 + 1][:, x0 + 1] * fx * fy[:, None])
    v = v * 0.7 + rng.random((n, n)).astype(np.float32) * 0.3
    img = np.zeros((n, n, 4), np.uint8)
    g = ((0.72 + 0.28 * v) * 255).astype(np.uint8)
    img[..., 0] = g
    img[..., 1] = g
    img[..., 2] = g
    img[..., 3] = int(255 * alpha)
    return skia.Image.fromarray(img, colorType=skia.kRGBA_8888_ColorType)


def fiber_shader(seed=3, alpha=0.10):
    """Paper fibre: a tiled noise image used as a multiply layer over paper fills."""
    key = ('fiber', seed, alpha)
    if key not in _TEX:
        img = _noise_img(256, seed, 6, alpha)
        _TEX[key] = img.makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat)
    return _TEX[key]


def texture_rect(c, rect, seed=3, alpha=0.10, mode=skia.BlendMode.kMultiply, rrect=None):
    p = skia.Paint(AntiAlias=True)
    p.setShader(fiber_shader(seed, alpha))
    p.setBlendMode(mode)
    c.save()
    if rrect is not None:
        c.clipRRect(rrect, doAntiAlias=True)
    c.drawRect(rect, p)
    c.restore()


# ---- text ---------------------------------------------------------------------------------------------------------
def text(c, s, x, y, px, rgb=INK, a=1.0, path=F_INTER_SB, align='left', track=0.0):
    f = font(path, px)
    w = width(s, px, path, track)
    if align == 'center':
        x -= w / 2
    elif align == 'right':
        x -= w
    p = paint(rgb, a)
    if track == 0:
        c.drawString(s, x, y, f, p)
    else:
        for ch in s:
            c.drawString(ch, x, y, f, p)
            x += f.measureText(ch) + track
    return w


def width(s, px, path=F_INTER_SB, track=0.0):
    f = font(path, px)
    if track == 0:
        return f.measureText(s)
    return sum(f.measureText(ch) for ch in s) + track * (len(s) - 1)


# ---- generic paper objects ------------------------------------------------------------------------------------------
def shadow(c, rrect_or_rect, lift=10.0, a=0.45, spread=1.0):
    """A soft contact shadow under a paper object lying on lit glass."""
    p = paint((0, 0, 0), a, blur=lift * 0.9 * spread)
    if isinstance(rrect_or_rect, skia.RRect):
        r = skia.RRect(rrect_or_rect)
        r.offset(lift * 0.35, lift * 0.65)
        c.drawRRect(r, p)
    else:
        r = skia.Rect(rrect_or_rect.left(), rrect_or_rect.top(), rrect_or_rect.right(), rrect_or_rect.bottom())
        r.offset(lift * 0.35, lift * 0.65)
        c.drawRect(r, p)


def card(c, cx, cy, w, h, rgb=PAPER, rot=0.0, lift=8.0, light=None, radius=4.0, seed=3, edge=True, a=1.0):
    """A paper card centred at cx, cy (rotation in degrees). The canvas is left transformed to the card's centre
    inside a save(); call c.restore() after drawing on it. light: era rgb tint from below (glow at the edges)."""
    c.save()
    c.translate(cx, cy)
    c.rotate(rot)
    r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), radius, radius)
    if lift > 0 and a > 0.05:
        shadow(c, r, lift, 0.5 * a)
    fill = rgb if light is None else mixc(rgb, light, 0.18)
    c.drawRRect(r, paint(fill, a))
    # raking light: a faint gradient across the paper, brighter to the upper left
    g = skia.Paint(AntiAlias=True)
    g.setShader(skia.GradientShader.MakeLinear([skia.Point(-w / 2, -h / 2), skia.Point(w / 2, h / 2)],
                                               [col((255, 255, 255), 0.10 * a), col((0, 0, 0), 0.10 * a)]))
    c.drawRRect(r, g)
    texture_rect(c, skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), seed, 0.16 * a, rrect=r)
    if edge:
        c.drawRRect(r, paint((255, 255, 255), 0.22 * a, stroke=1.2))
    return r


def glow(c, cx, cy, r, rgb, a=0.5):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(cx, cy), max(1.0, r),
                                               [col(rgb, a), col(rgb, a * 0.35), col(rgb, 0)], [0.0, 0.45, 1.0]))
    c.drawCircle(cx, cy, r, p)


# ---- the light table ----------------------------------------------------------------------------------------------
def table(c, era='2025', on=1.0, glass=(170, 110, 1580, 860), vignette=0.75, warm_room=0.0):
    """Dark room, a wooden frame, and the glass lit from below by the lamp of the era. glass: x, y, w, h."""
    light = ERA.get(era, era) if isinstance(era, str) else era
    c.clear(col((10, 9, 8)))
    # the room: very dark warm wood
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, 1080)],
                                               [col((26, 20, 16)), col((14, 11, 9))]))
    c.drawRect(skia.Rect.MakeWH(1920, 1080), p)
    texture_rect(c, skia.Rect.MakeWH(1920, 1080), 11, 0.30)
    x, y, w, h = glass
    frame = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 26, y - 26, w + 52, h + 52), 18, 18)
    c.drawRRect(frame, paint((40, 31, 24)))
    c.drawRRect(frame, paint((90, 70, 52), 0.6, stroke=2))
    gr = skia.Rect.MakeXYWH(x, y, w, h)
    base = mixc((18, 18, 18), mixc((222, 214, 198), light, 0.38), on)
    edge = mixc((14, 14, 14), mixc((120, 112, 100), light, 0.45), on * 0.85)
    gp = skia.Paint(AntiAlias=True)
    gp.setShader(skia.GradientShader.MakeRadial(skia.Point(x + w * 0.5, y + h * 0.48), w * 0.62,
                                                [col(base), col(mixc(base, edge, 0.55)), col(edge)], [0.0, 0.6, 1.0]))
    c.drawRect(gr, gp)
    # the lamp's hot core and a diffuser texture
    glow(c, x + w * 0.5, y + h * 0.45, w * 0.36, mixc((255, 250, 240), light, 0.3), 0.22 * on)
    texture_rect(c, gr, 5, 0.06 * on)
    # glass sheen: a soft diagonal reflection of the room
    sp = skia.Paint(AntiAlias=True)
    sp.setShader(skia.GradientShader.MakeLinear([skia.Point(x, y), skia.Point(x + w * 0.6, y + h)],
                                                [col((255, 255, 255), 0.0), col((255, 255, 255), 0.06 * on),
                                                 col((255, 255, 255), 0.0)], [0.25, 0.42, 0.6]))
    c.drawRect(gr, sp)
    c.drawRect(gr, paint((255, 255, 255), 0.10 * on, stroke=2))


def vignette(c, a=0.55):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(960, 520), 1250,
                                               [col((0, 0, 0), 0), col((0, 0, 0), 0), col((0, 0, 0), a)], [0.0, 0.55, 1.0]))
    c.drawRect(skia.Rect.MakeWH(1920, 1080), p)


def era_wash(c, era, a=0.12):
    light = ERA.get(era, era) if isinstance(era, str) else era
    p = paint(light, a)
    p.setBlendMode(skia.BlendMode.kOverlay)
    c.drawRect(skia.Rect.MakeWH(1920, 1080), p)


# ---- the street (front view, cut paper) -------------------------------------------------------------------------------
def sky(c, era='2025', night=0.0):
    light = ERA.get(era, era) if isinstance(era, str) else era
    top = mixc(mixc((40, 60, 70), light, 0.25), (8, 12, 26), night)
    low = mixc(mixc((200, 190, 160), light, 0.6), (40, 50, 90), night)
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, 520)], [col(top), col(low)]))
    c.drawRect(skia.Rect.MakeWH(1920, 560), p)


def hills(c, era='2025', y=470, night=0.0):
    light = ERA.get(era, era) if isinstance(era, str) else era
    for i, (amp, off, shade) in enumerate(((40, 0.3, 0.55), (28, 1.7, 0.42))):
        path = skia.Path()
        path.moveTo(0, 1080)
        for xx in range(0, 1921, 40):
            path.lineTo(xx, y + 20 * i - amp * math.sin(xx / 260.0 + off) - 0.5 * amp * math.sin(xx / 97.0 + off * 2))
        path.lineTo(1920, 1080)
        path.close()
        c.drawPath(path, paint(mixc(mul((60, 90, 60), mixc((255, 255, 255), light, 0.5)), (10, 14, 24), night) if i else
                               mixc(mixc((40, 52, 48), light, 0.15), (12, 16, 28), night), 1.0))


def ground(c, era='2025', y=520, night=0.0):
    light = ERA.get(era, era) if isinstance(era, str) else era
    g0 = mixc(mixc((40, 78, 56), light, 0.18), (10, 16, 22), night)
    g1 = mixc(mixc((20, 44, 34), light, 0.12), (6, 9, 14), night)
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, y), skia.Point(0, 1080)], [col(g0), col(g1)]))
    c.drawRect(skia.Rect.MakeLTRB(0, y, 1920, 1080), p)
    texture_rect(c, skia.Rect.MakeLTRB(0, y, 1920, 1080), 7, 0.22)


def tree(c, x, y, s=1.0, rgb=(14, 22, 18), a=1.0, seed=1):
    rng = np.random.default_rng(seed)
    c.drawRect(skia.Rect.MakeXYWH(x - 9 * s, y - 150 * s, 18 * s, 150 * s), paint(rgb, a))
    for i in range(9):
        ang = rng.random() * math.pi
        rr = (60 + 40 * rng.random()) * s
        cx = x + math.cos(ang) * 70 * s * (rng.random() - 0.5) * 2
        cy = y - 190 * s - math.sin(ang) * 60 * s * rng.random()
        c.drawCircle(cx, cy, rr, paint(rgb, a))


def house(c, cx, base, w=380, h=190, era='2025', lit=(1.0, 1.0), door=RED_DOOR, body=(226, 220, 204), roof=(44, 34, 30),
          night=0.0, door_open=0.0, a=1.0, windows=2, label=None):
    """A cut-paper house, front view. lit: brightness of each window (0..1)."""
    light = ERA.get(era, era) if isinstance(era, str) else era
    bodyc = mixc(mixc(body, light, 0.18), mixc(body, (30, 34, 50), 0.75), night)
    x0 = cx - w / 2
    r = skia.Rect.MakeXYWH(x0, base - h, w, h)
    shadow(c, r, 10, 0.45 * a)
    c.drawRect(r, paint(bodyc, a))
    texture_rect(c, r, 13, 0.18 * a)
    # roof
    rp = skia.Path()
    rp.moveTo(x0 - 26, base - h + 4)
    rp.lineTo(cx - w * 0.18, base - h - h * 0.62)
    rp.lineTo(cx + w * 0.18, base - h - h * 0.62)
    rp.lineTo(x0 + w + 26, base - h + 4)
    rp.close()
    c.drawPath(rp, paint(mixc(roof, (8, 8, 12), night), a))
    # chimney
    c.drawRect(skia.Rect.MakeXYWH(cx + w * 0.22, base - h - h * 0.6, 22, 40), paint(mixc((90, 50, 40), (10, 10, 14), night), a))
    # door
    dw, dh = w * 0.13, h * 0.52
    dr = skia.Rect.MakeXYWH(cx - dw / 2, base - dh, dw, dh)
    c.drawRect(skia.Rect.MakeXYWH(cx - dw / 2 - 6, base - dh - 6, dw + 12, dh + 6), paint((236, 232, 222), a))
    if door_open > 0:
        glow(c, cx, base - dh / 2, dh * 0.9, (255, 220, 160), 0.5 * door_open * a)
        c.drawRect(dr, paint((255, 226, 170), a))
        c.drawRect(skia.Rect.MakeXYWH(cx - dw / 2, base - dh, dw * (1 - door_open * 0.8), dh), paint(door, a))
    else:
        c.drawRect(dr, paint(mixc(door, (20, 20, 30), night * 0.5), a))
    c.drawCircle(cx + dw * 0.3, base - dh * 0.45, 2.5, paint((240, 210, 120), a))
    # windows
    xs = [cx - w * 0.3, cx + w * 0.3] if windows == 2 else [cx]
    for i, wx in enumerate(xs):
        L = lit[i] if i < len(lit) else lit[-1]
        ww, wh = w * 0.17, h * 0.32
        wr = skia.Rect.MakeXYWH(wx - ww / 2, base - h * 0.72, ww, wh)
        if L > 0.02:
            glow(c, wx, base - h * 0.72 + wh / 2, ww * 1.6, (255, 214, 140), 0.45 * L * a)
        c.drawRect(wr, paint(mixc((40, 44, 56), (255, 226, 160), L), a))
        c.drawRect(skia.Rect.MakeXYWH(wx - 1.5, base - h * 0.72, 3, wh), paint((60, 50, 40), 0.8 * a))
        c.drawRect(skia.Rect.MakeXYWH(wx - ww / 2, base - h * 0.72 + wh / 2 - 1.5, ww, 3), paint((60, 50, 40), 0.8 * a))
    if label:
        text(c, label, cx, base + 34, 24, (246, 238, 222), a, F_INTER_SB, 'center', 2.0)


def stones(c, x_gate, y_gate, x_door, y_door, n_total, n_lit, light, a=1.0, numbers=True, w0=150, w1=44, ghost=None):
    """A walk of stepping stones in perspective from the gate (near, wide) to the door (far, narrow). n_total stones
    are laid; n_lit may be fractional (the last stone partly lit). ghost: number of dashed ghost stones beyond."""
    N = int(math.ceil(n_total))
    total = max(n_total, (ghost or 0))
    for i in range(int(math.ceil(total))):
        u0 = i / max(total, 1)
        u1 = min(1.0, (i + 0.82) / max(total, 1))
        # perspective: stones get narrower and closer together toward the door
        y0 = lerp(y_gate, y_door, 1 - (1 - u0) ** 1.6)
        y1 = lerp(y_gate, y_door, 1 - (1 - u1) ** 1.6)
        x0 = lerp(x_gate, x_door, 1 - (1 - u0) ** 1.6)
        x1 = lerp(x_gate, x_door, 1 - (1 - u1) ** 1.6)
        wa = lerp(w0, w1, 1 - (1 - u0) ** 1.6)
        wb = lerp(w0, w1, 1 - (1 - u1) ** 1.6)
        pth = skia.Path()
        pth.moveTo(x0 - wa / 2, y0)
        pth.lineTo(x0 + wa / 2, y0)
        pth.lineTo(x1 + wb / 2, y1)
        pth.lineTo(x1 - wb / 2, y1)
        pth.close()
        if i < N:
            frac = clamp(n_lit - i)
            pf = paint(mixc((150, 146, 136), mixc((246, 240, 226), light, 0.35), frac), a)
            c.drawPath(pth, paint((0, 0, 0), 0.35 * a, blur=4))
            c.drawPath(pth, pf)
            if frac > 0.5 and numbers and wa > 50:
                text(c, str(i + 1), (x0 + x1) / 2, (y0 + y1) / 2 + wa * 0.11, wa * 0.28, mixc(INK, light, 0.6), a, F_SERIF, 'center')
        else:
            c.drawPath(pth, paint(light, 0.55 * a, stroke=2))


def fence(c, y=700, era='2025', a=1.0, gap=(860, 1060), night=0.0):
    light = ERA.get(era, era) if isinstance(era, str) else era
    fc = mixc(mixc((200, 196, 184), light, 0.2), (40, 44, 60), night)
    for x in range(-10, 1930, 26):
        if gap[0] < x < gap[1]:
            continue
        pth = skia.Path()
        pth.moveTo(x, y)
        pth.lineTo(x + 8, y - 14)
        pth.lineTo(x + 16, y)
        pth.lineTo(x + 16, y + 70)
        pth.lineTo(x, y + 70)
        pth.close()
        c.drawPath(pth, paint(fc, 0.92 * a))
    c.drawRect(skia.Rect.MakeLTRB(0, y + 18, gap[0], y + 26), paint(mixc(fc, (0, 0, 0), 0.2), a))
    c.drawRect(skia.Rect.MakeLTRB(gap[1], y + 18, 1920, y + 26), paint(mixc(fc, (0, 0, 0), 0.2), a))


def flipsign(c, cx, cy, value, caption='DOWN-PAYMENT CLOCK', foot='YEARS', light=ERA['2025'], a=1.0, scale=1.0, flip=1.0):
    """The yard sign that shows the clock (approved in the opening): black board, split-flap digits."""
    w, h = 330 * scale, 200 * scale
    r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(cx - w / 2, cy - h / 2, w, h), 8 * scale, 8 * scale)
    shadow(c, r, 12, 0.5 * a)
    c.drawRRect(r, paint((18, 20, 22), a))
    c.drawRRect(r, paint(light, 0.55 * a, stroke=2))
    text(c, caption, cx, cy - h * 0.34, 17 * scale, light, a, F_INTER_SB, 'center', 1.8)
    # digits as flaps
    s = str(value)
    fw = 62 * scale
    tot = len(s) * fw
    x = cx - tot / 2
    for ch in s:
        fr = skia.Rect.MakeXYWH(x + 4, cy - h * 0.22, fw - 8, h * 0.5)
        c.drawRect(fr, paint((34, 36, 38), a))
        c.drawRect(skia.Rect.MakeXYWH(x + 4, cy - h * 0.22 + h * 0.25 - 1, fw - 8, 2), paint((0, 0, 0), a))
        if ch != ' ':
            text(c, ch, x + fw / 2, cy + h * 0.2, 74 * scale * (0.3 + 0.7 * flip), (246, 240, 226), a, F_SERIF, 'center')
        x += fw
    text(c, foot, cx, cy + h * 0.43, 22 * scale, light, a, F_INTER_SB, 'center', 2.4)


# ---- people: cut-paper figures with faces and intentions ------------------------------------------------------------
def person(c, x, base, h=220, kind='man', facing=0.0, look=0.0, arm_l=-10, arm_r=10, step=0.0, mood='calm',
           hold=None, light=(255, 240, 220), a=1.0, breath=0.0, blink=False, nod=0.0):
    """A paper puppet standing on base, facing three-quarters (facing -1 left, 0 front, 1 right). Arms in degrees
    from hanging (positive raises forward). hold: 'envelope', 'key', 'box', 'pen' in the right hand.
    mood: 'calm', 'smile', 'worried', 'surprised', 'thinking' (drawn on the face, large enough for a phone)."""
    s = h / 220.0
    hy = base - h + 30 * s + breath * 2 * s
    body = {'man': (54, 58, 66), 'woman': (176, 58, 52), 'single_m': (60, 82, 104), 'single_w': (104, 70, 120),
            'parent_m': (110, 86, 60), 'parent_w': (70, 110, 96), 'owner': (88, 96, 80), 'shadow': (10, 10, 12)}.get(kind, (80, 80, 80))
    skin = (226, 186, 150) if kind not in ('woman', 'single_w') else (206, 160, 124)
    if kind == 'shadow':
        skin = body
    body = mixc(body, light, 0.12)
    c.save()
    c.translate(x, 0)
    # shadow on the ground
    c.drawOval(skia.Rect.MakeXYWH(-46 * s, base - 8 * s, 92 * s, 16 * s), paint((0, 0, 0), 0.35 * a, blur=5 * s))
    # legs
    lg = 12 * s
    for side, ph in ((-1, 0), (1, math.pi)):
        sw = step * math.sin(ph) * 14 * s
        c.drawRoundRect(skia.Rect.MakeXYWH(side * 13 * s - lg / 2 + sw, base - 92 * s, lg, 92 * s), 5 * s, 5 * s,
                        paint(mixc(body, (20, 20, 24), 0.55), a))
        c.drawRoundRect(skia.Rect.MakeXYWH(side * 13 * s - lg / 2 - 3 * s + sw + facing * 4 * s, base - 8 * s, lg + 8 * s, 8 * s), 4 * s, 4 * s,
                        paint((24, 20, 18), a))
    # torso
    tw = 64 * s
    tp = skia.Path()
    top = hy + 34 * s
    if kind in ('woman', 'single_w', 'parent_w'):
        tp.moveTo(-tw * 0.42, top)
        tp.lineTo(tw * 0.42, top)
        tp.lineTo(tw * 0.62, base - 84 * s)
        tp.lineTo(-tw * 0.62, base - 84 * s)
    else:
        tp.moveTo(-tw / 2, top)
        tp.lineTo(tw / 2, top)
        tp.lineTo(tw * 0.44, base - 88 * s)
        tp.lineTo(-tw * 0.44, base - 88 * s)
    tp.close()
    c.drawPath(tp, paint((0, 0, 0), 0.25 * a, blur=4 * s))
    c.drawPath(tp, paint(body, a))
    # arms
    for side, ang in ((-1, arm_l), (1, arm_r)):
        c.save()
        c.translate(side * tw * 0.46, top + 6 * s)
        c.rotate(-side * (8 + ang))
        c.drawRoundRect(skia.Rect.MakeXYWH(-6 * s, 0, 12 * s, 78 * s), 6 * s, 6 * s, paint(mixc(body, (0, 0, 0), 0.12), a))
        c.drawCircle(0, 80 * s, 7 * s, paint(skin, a))
        if hold and side == 1:
            if hold == 'envelope':
                er = skia.Rect.MakeXYWH(-14 * s, 78 * s, 34 * s, 22 * s)
                c.drawRect(er, paint((246, 238, 214), a))
                c.drawRect(er, paint((120, 100, 70), 0.6 * a, stroke=1.2))
                pth = skia.Path()
                pth.moveTo(-14 * s, 78 * s)
                pth.lineTo(3 * s, 90 * s)
                pth.lineTo(20 * s, 78 * s)
                c.drawPath(pth, paint((120, 100, 70), 0.6 * a, stroke=1.2))
            elif hold == 'key':
                c.drawCircle(6 * s, 88 * s, 7 * s, paint((214, 176, 84), a, stroke=3 * s))
                c.drawRect(skia.Rect.MakeXYWH(10 * s, 86 * s, 22 * s, 4 * s), paint((214, 176, 84), a))
            elif hold == 'box':
                c.drawRect(skia.Rect.MakeXYWH(-30 * s, 60 * s, 56 * s, 42 * s), paint((170, 130, 84), a))
                c.drawRect(skia.Rect.MakeXYWH(-30 * s, 60 * s, 56 * s, 6 * s), paint((140, 100, 60), a))
        c.restore()
    # neck and head
    c.drawRect(skia.Rect.MakeXYWH(-6 * s, hy + 22 * s, 12 * s, 14 * s), paint(skin, a))
    c.save()
    c.translate(0, hy)
    c.rotate(look * 10 + nod * 6)
    hr = 24 * s
    c.drawCircle(0, 0, hr, paint((0, 0, 0), 0.25 * a, blur=3 * s))
    c.drawCircle(0, 0, hr, paint(skin, a))
    # hair
    hair = {'man': (40, 30, 24), 'woman': (70, 40, 26), 'single_m': (30, 26, 22), 'single_w': (36, 26, 30),
            'parent_m': (60, 40, 26), 'parent_w': (120, 80, 40), 'owner': (150, 150, 150)}.get(kind, (40, 30, 24))
    hp = skia.Path()
    hp.addArc(skia.Rect.MakeXYWH(-hr, -hr, 2 * hr, 2 * hr), 180, 180)
    hp.close()
    if kind != 'shadow':
        c.drawPath(hp, paint(hair, a))
        if kind in ('woman', 'single_w', 'parent_w'):
            c.drawRoundRect(skia.Rect.MakeXYWH(-hr * 1.05, -hr * 0.3, hr * 0.5, hr * 1.4), 6 * s, 6 * s, paint(hair, a))
            c.drawRoundRect(skia.Rect.MakeXYWH(hr * 0.55, -hr * 0.3, hr * 0.5, hr * 1.4), 6 * s, 6 * s, paint(hair, a))
        # face, shifted by where the figure looks
        fx = (facing * 0.35 + look * 0.25) * hr
        ey = -hr * 0.05
        eye_h = 1.0 * s if blink else 3.4 * s
        for ex in (-0.33, 0.33):
            c.drawOval(skia.Rect.MakeXYWH(fx + ex * hr - 2.6 * s, ey - eye_h, 5.2 * s, 2 * eye_h), paint((30, 24, 22), a))
        # brows carry most of the expression
        bp = paint((40, 30, 24), a, stroke=2.2 * s, cap_round=True)
        if mood == 'worried':
            c.drawLine(fx - 0.48 * hr, ey - 0.30 * hr, fx - 0.18 * hr, ey - 0.40 * hr, bp)
            c.drawLine(fx + 0.48 * hr, ey - 0.30 * hr, fx + 0.18 * hr, ey - 0.40 * hr, bp)
        elif mood == 'surprised':
            c.drawLine(fx - 0.48 * hr, ey - 0.46 * hr, fx - 0.18 * hr, ey - 0.48 * hr, bp)
            c.drawLine(fx + 0.48 * hr, ey - 0.46 * hr, fx + 0.18 * hr, ey - 0.48 * hr, bp)
        elif mood == 'thinking':
            c.drawLine(fx - 0.48 * hr, ey - 0.34 * hr, fx - 0.18 * hr, ey - 0.30 * hr, bp)
            c.drawLine(fx + 0.48 * hr, ey - 0.42 * hr, fx + 0.18 * hr, ey - 0.36 * hr, bp)
        mp = skia.Path()
        my = hr * 0.42
        if mood == 'smile':
            mp.moveTo(fx - 0.3 * hr, my - 2 * s)
            mp.quadTo(fx, my + 7 * s, fx + 0.3 * hr, my - 2 * s)
        elif mood == 'worried':
            mp.moveTo(fx - 0.25 * hr, my + 3 * s)
            mp.quadTo(fx, my - 4 * s, fx + 0.25 * hr, my + 3 * s)
        elif mood == 'surprised':
            c.drawOval(skia.Rect.MakeXYWH(fx - 4 * s, my - 4 * s, 8 * s, 10 * s), paint((60, 30, 30), a))
        else:
            mp.moveTo(fx - 0.22 * hr, my)
            mp.lineTo(fx + 0.22 * hr, my)
        if mood != 'surprised':
            c.drawPath(mp, paint((80, 40, 36), a, stroke=2.4 * s, cap_round=True))
    c.restore()
    c.restore()


# ---- props: stamp, pin, clock, coupons, bundles, envelope ---------------------------------------------------------------
def stamp_tool(c, x, y, lift=0.0, a=1.0, word='MODEL', ink=(178, 48, 40)):
    """A rubber stamp seen from three-quarters above: turned walnut handle, brass ferrule, a block with the rubber die.
    lift: height above the paper in px (shadow grows and softens with it)."""
    s = 1.0
    c.drawOval(skia.Rect.MakeXYWH(x - 70 + lift * 0.4, y + 12 + lift * 0.7, 150, 40), paint((0, 0, 0), 0.45 * a / (1 + lift / 80), blur=6 + lift * 0.25))
    yy = y - lift
    # block
    blk = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 72, yy - 22, 144, 40), 6, 6)
    bp = skia.Paint(AntiAlias=True)
    bp.setShader(skia.GradientShader.MakeLinear([skia.Point(x - 72, yy - 22), skia.Point(x - 72, yy + 18)],
                                                [col((150, 104, 64), a), col((96, 62, 36), a)]))
    c.drawRRect(blk, bp)
    texture_rect(c, skia.Rect.MakeXYWH(x - 72, yy - 22, 144, 40), 21, 0.35 * a, rrect=blk)
    c.drawRect(skia.Rect.MakeXYWH(x - 70, yy + 16, 140, 8), paint(ink, 0.9 * a))  # rubber die edge, inked
    # ferrule
    c.drawRect(skia.Rect.MakeXYWH(x - 22, yy - 38, 44, 18), paint((196, 160, 84), a))
    c.drawRect(skia.Rect.MakeXYWH(x - 22, yy - 38, 44, 5), paint((240, 214, 150), 0.8 * a))
    # handle: a turned knob with highlight
    hp = skia.Paint(AntiAlias=True)
    hp.setShader(skia.GradientShader.MakeRadial(skia.Point(x - 14, yy - 92), 56, [col((170, 120, 74), a), col((70, 40, 22), a)]))
    c.drawRoundRect(skia.Rect.MakeXYWH(x - 15, yy - 80, 30, 44), 10, 10, hp)
    c.drawCircle(x, yy - 96, 32, hp)
    c.drawCircle(x - 11, yy - 106, 8, paint((255, 236, 200), 0.35 * a, blur=4))


def stamp_mark(c, x, y, word='MODEL', rot=-6.0, a=1.0, ink=(178, 48, 40), px=46):
    """An inked impression: double border, slightly broken ink (so it reads as rubber, not type)."""
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    w = width(word, px, F_INTER_B, 4) + 44
    h = px + 30
    for i, inset in enumerate((0, 7)):
        c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2 + inset, -h / 2 + inset, w - 2 * inset, h - 2 * inset), 6, 6,
                        paint(ink, (0.85 if i == 0 else 0.6) * a, stroke=4 if i == 0 else 2))
    text(c, word, 0, px * 0.36, px, ink, 0.88 * a, F_INTER_B, 'center', 4)
    # broken ink: speckles of paper showing through
    rng = np.random.default_rng(hash(word) % 1000)
    for _ in range(40):
        c.drawCircle(-w / 2 + rng.random() * w, -h / 2 + rng.random() * h, 1 + rng.random() * 2.2, paint(PAPER, 0.55 * a))
    c.restore()


def pin(c, x, y, a=1.0, flag=None, lift=0.0, head=(206, 168, 80), flag_rgb=(246, 238, 220)):
    """A brass map pin pressed into paper: domed head with a specular highlight, a shaft, a cast shadow to the lower
    right, and an optional paper flag on the shaft."""
    c.drawLine(x + 2, y, x + 26 + lift * 0.4, y + 20 + lift * 0.5, paint((0, 0, 0), 0.4 * a, stroke=4, blur=2.5, cap_round=True))
    c.drawCircle(x + 18 + lift * 0.4, y - 10 + lift * 0.6, 15, paint((0, 0, 0), 0.35 * a, blur=6))
    hy = y - 36 - lift
    c.drawLine(x, y, x, hy, paint((190, 192, 196), a, stroke=3))
    if flag:
        fw = width(flag, 20, F_INTER_SB) + 22
        fr = skia.Rect.MakeXYWH(x + 2, hy + 4, fw, 30)
        c.drawRect(skia.Rect.MakeXYWH(x + 6, hy + 10, fw, 30), paint((0, 0, 0), 0.3 * a, blur=4))
        c.drawRect(fr, paint(flag_rgb, a))
        texture_rect(c, fr, 4, 0.18 * a)
        text(c, flag, x + 12, hy + 26, 20, INK, a, F_INTER_SB)
    hp = skia.Paint(AntiAlias=True)
    hp.setShader(skia.GradientShader.MakeRadial(skia.Point(x - 5, hy - 6), 18,
                                                [col((255, 244, 200), a), col(head, a), col(mixc(head, (40, 26, 10), 0.6), a)], [0.0, 0.4, 1.0]))
    c.drawCircle(x, hy, 13, hp)
    c.drawCircle(x - 5, hy - 5, 3.5, paint((255, 255, 255), 0.85 * a))


def clock(c, cx, cy, r, years, light=ERA['2025'], a=1.0, label=True, maxy=14, ticks=True, hand=None, glassy=True):
    """The down-payment clock: a paper dial in a brass bezel under a domed glass, marked in years; the hand points at
    `years` (one turn = maxy years)."""
    c.drawCircle(cx + 10, cy + 18, r * 1.06, paint((0, 0, 0), 0.5 * a, blur=16))
    bz = skia.Paint(AntiAlias=True)
    bz.setShader(skia.GradientShader.MakeSweep(cx, cy, [col((120, 86, 40), a), col((236, 204, 130), a), col((140, 100, 48), a),
                                                       col((250, 226, 160), a), col((120, 86, 40), a)]))
    c.drawCircle(cx, cy, r * 1.07, bz)
    c.drawCircle(cx, cy, r, paint(mixc(PAPER, light, 0.12), a))
    texture_rect(c, skia.Rect.MakeXYWH(cx - r, cy - r, 2 * r, 2 * r), 9, 0.18 * a,
                 rrect=skia.RRect.MakeOval(skia.Rect.MakeXYWH(cx - r, cy - r, 2 * r, 2 * r)))
    # filled sector: the years on the clock
    v = years if hand is None else hand
    if v > 0:
        sp = skia.Path()
        sp.moveTo(cx, cy)
        sp.arcTo(skia.Rect.MakeXYWH(cx - r * 0.86, cy - r * 0.86, r * 1.72, r * 1.72), -90, 360 * min(v, maxy) / maxy, False)
        sp.close()
        c.drawPath(sp, paint(light, 0.32 * a))
    if ticks:
        for i in range(maxy):
            ang = -math.pi / 2 + 2 * math.pi * i / maxy
            c.drawLine(cx + math.cos(ang) * r * 0.80, cy + math.sin(ang) * r * 0.80, cx + math.cos(ang) * r * 0.92,
                       cy + math.sin(ang) * r * 0.92, paint(INK, 0.8 * a, stroke=3))
            if label and r > 120:
                text(c, str(i), cx + math.cos(ang) * r * 0.68, cy + math.sin(ang) * r * 0.68 + r * 0.04, r * 0.09, INK, 0.75 * a, F_SERIF, 'center')
    ang = -math.pi / 2 + 2 * math.pi * min(v, maxy) / maxy
    c.drawLine(cx + 4, cy + 6, cx + 4 + math.cos(ang) * r * 0.78, cy + 6 + math.sin(ang) * r * 0.78, paint((0, 0, 0), 0.35 * a, stroke=7, blur=3))
    c.drawLine(cx, cy, cx + math.cos(ang) * r * 0.80, cy + math.sin(ang) * r * 0.80, paint((30, 26, 24), a, stroke=6, cap_round=True))
    c.drawCircle(cx, cy, r * 0.05, paint((200, 160, 80), a))
    if glassy:
        gp = skia.Paint(AntiAlias=True)
        gp.setShader(skia.GradientShader.MakeLinear([skia.Point(cx - r, cy - r), skia.Point(cx + r, cy + r)],
                                                    [col((255, 255, 255), 0.0), col((255, 255, 255), 0.22 * a), col((255, 255, 255), 0.0)],
                                                    [0.2, 0.32, 0.45]))
        c.drawCircle(cx, cy, r, gp)


def coupons(c, x, y, cols, rows, n_dark, cell=(46, 30), light=ERA['1981'], torn=0, a=1.0, label=None):
    """A sheet of perforated coupons; the first n_dark (row-major) are tinted by the era (the payment's share)."""
    cw, ch = cell
    w, h = cols * cw, rows * ch
    r = skia.Rect.MakeXYWH(x, y, w, h)
    shadow(c, r, 8, 0.45 * a)
    c.drawRect(r, paint(PAPER, a))
    texture_rect(c, r, 17, 0.16 * a)
    for i in range(cols * rows):
        cx, cy = x + (i % cols) * cw, y + (i // cols) * ch
        if i < n_dark:
            c.drawRect(skia.Rect.MakeXYWH(cx + 2, cy + 2, cw - 4, ch - 4), paint(light, 0.62 * a))
    perf = paint((120, 110, 96), 0.55 * a, stroke=1.2)
    perf.setPathEffect(skia.DashPathEffect.Make([3, 3], 0))
    for i in range(1, cols):
        c.drawLine(x + i * cw, y, x + i * cw, y + h, perf)
    for j in range(1, rows):
        c.drawLine(x, y + j * ch, x + w, y + j * ch, perf)
    if label:
        text(c, label, x + w / 2, y - 14, 24, (246, 238, 222), a, F_INTER_SB, 'center', 1.5)


def bundle_stack(c, x, base, n, light=ERA['2025'], a=1.0, w=230, hb=56, label=None, torn_top=False):
    """Bundles of pay slips, one bundle = one year of household income. n may be fractional (a thinner top bundle)."""
    full = int(n)
    part = n - full
    y = base
    for i in range(full + (1 if part > 0.02 else 0)):
        hh = hb if i < full else hb * part
        r = skia.Rect.MakeXYWH(x - w / 2 + (i % 2) * 3, y - hh, w, hh)
        shadow(c, r, 5, 0.35 * a)
        c.drawRect(r, paint(mixc((236, 226, 200), light, 0.25), a))
        for k in range(1, max(2, int(hh / 6))):
            c.drawLine(r.left() + 2, r.top() + k * 6, r.right() - 2, r.top() + k * 6, paint((150, 140, 120), 0.35 * a, stroke=1))
        if hh > 14:
            c.drawRect(skia.Rect.MakeXYWH(x - 10 + (i % 2) * 3, y - hh, 20, hh), paint((150, 70, 54), 0.85 * a))
        if torn_top and i == full:
            dp = skia.Path()
            dp.moveTo(r.left(), r.top())
            for k in range(13):
                dp.lineTo(r.left() + k * w / 12, r.top() - (4 if k % 2 else 0))
            c.drawPath(dp, paint((246, 238, 222), a, stroke=2))
        y -= hh + 2
    if label:
        text(c, label, x, base + 40, 30, (246, 238, 222), a, F_INTER_SB, 'center')
    return y


def figure_tag(c, x, y, s, rgb, a=1.0, px=34):
    """A figure on a small dark plate, readable on any lamp colour."""
    w = width(s, px, F_INTER_B) + 28
    r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, y - px - 6, w, px + 22), 6, 6)
    c.drawRRect(r, paint((22, 22, 24), 0.9 * a))
    text(c, s, x, y + 4, px, rgb, a, F_INTER_B, 'center')


def envelope(c, cx, cy, w=220, h=130, rot=0.0, a=1.0, label=None, light=None):
    card(c, cx, cy, w, h, (238, 226, 196), rot, 8, light, 3, 23, a=a)
    pth = skia.Path()
    pth.moveTo(-w / 2, -h / 2)
    pth.lineTo(0, h * 0.08)
    pth.lineTo(w / 2, -h / 2)
    c.drawPath(pth, paint((150, 126, 90), 0.6 * a, stroke=1.6))
    if label:
        text(c, label, 0, h * 0.36, 22, INK, a, F_INTER_SB, 'center', 1.0)
    c.restore()


def dashed_rect(c, x, y, w, h, rgb=(246, 238, 222), a=1.0, sw=3.0, dash=(14, 9), radius=6):
    p = paint(rgb, a, stroke=sw)
    p.setPathEffect(skia.DashPathEffect.Make(list(dash), 0))
    c.drawRoundRect(skia.Rect.MakeXYWH(x, y, w, h), radius, radius, p)


def hand(c, x, y, rot=0.0, a=1.0, pinch=0.0, scale=1.0, sleeve=(40, 46, 60)):
    """The keeper's hand, cut paper, seen from above: a sleeve, palm, and fingers. Its shadow falls on the glass."""
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(scale, scale)
    skin = (214, 172, 136)
    def shape(cc, pnt):
        cc.drawRoundRect(skia.Rect.MakeXYWH(-40, 40, 80, 260), 20, 20, pnt if pnt else paint(sleeve, a))
        cc.drawRoundRect(skia.Rect.MakeXYWH(-46, -40, 92, 100), 34, 34, pnt if pnt else paint(skin, a))
        for i, (dx, ln) in enumerate(((-34, 70), (-14, 92), (6, 96), (26, 84))):
            cc.drawRoundRect(skia.Rect.MakeXYWH(dx, -40 - ln + 20 + pinch * 18 * (i > 0), 17, ln), 8, 8, pnt if pnt else paint(skin, a))
        cc.save()
        cc.rotate(-40 + pinch * 28)
        cc.drawRoundRect(skia.Rect.MakeXYWH(-64, -18, 18, 66), 9, 9, pnt if pnt else paint(skin, a))
        cc.restore()
    c.save()
    c.translate(26, 40)
    shape(c, paint((0, 0, 0), 0.35 * a, blur=18))
    c.restore()
    shape(c, None)
    c.drawRoundRect(skia.Rect.MakeXYWH(-46, -40, 92, 100), 34, 34, paint((255, 255, 255), 0.10 * a, stroke=2))
    c.restore()


def label_card(c, cx, cy, lines, px=30, rgb=PAPER, rot=0.0, a=1.0, ink=INK, pad=22, path=F_INTER_SB, light=None):
    ws = [width(s, px * (1.0 if i == 0 else 0.7), path) for i, s in enumerate(lines)]
    w = max(ws) + pad * 2
    h = px * 1.25 + sum(px * 0.9 for _ in lines[1:]) + pad * 1.2
    card(c, cx, cy, w, h, rgb, rot, 8, light, 4, a=a)
    y = -h / 2 + pad * 0.6 + px
    for i, s in enumerate(lines):
        p2 = px if i == 0 else px * 0.7
        text(c, s, 0, y, p2, ink, a, path if i == 0 else F_INTER, 'center')
        y += p2 * 1.25
    c.restore()
    return w, h


def thread(c, x0, y0, x1, y1, a=0.6):
    c.drawLine(x0, y0, x1, y1, paint((236, 230, 214), a, stroke=1.4))


# ---- surface -------------------------------------------------------------------------------------------------------
class Board:
    """A Skia surface at the output size whose canvas is pre-scaled to logical 1920 x 1080."""

    def __init__(self, W=960, H=540):
        self.W, self.H = W, H
        self.surface = skia.Surface(W, H)
        self.k = W / 1920.0

    def begin(self, cam=None):
        c = self.surface.getCanvas()
        c.resetMatrix()
        c.clear(skia.ColorBLACK)
        c.scale(self.k, self.k)
        if cam:
            # cam = (cx, cy, zoom): the logical point at frame centre and the magnification
            cx, cy, z = cam
            c.translate(960, 540)
            c.scale(z, z)
            c.translate(-cx, -cy)
        return c

    def screen(self, c):
        """Reset the camera: draw in plain frame coordinates (for overlays and cards that sit on the lens)."""
        c.resetMatrix()
        c.scale(self.k, self.k)
        return c

    def array(self):
        return self.surface.toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3].copy()
