"""Reusable staging for the animatic: the street as the film's scoreboard, chapter cards, records under glass,
rows of households, the album, the night town. Each helper draws in logical 1920 x 1080 coordinates."""
import math

import numpy as np
import skia

from kit import *  # noqa: F401,F403
import kit as K

TEAL, GOLDL, AMBER, WHITE = ERA['2025'], ERA['1970'], ERA['1981'], ERA['2020']
CREAM = (246, 238, 222)


def era_rgb(e):
    return ERA.get(e, e) if isinstance(e, str) else e


# ---- the street: path length = the clock, wall height = the payment ---------------------------------------------------
def street(c, era='2025', years=9.5, lit=None, wall=0.0, wall_label=None, ghost=None, sign=None, sign_era=None,
           door_glow=0.0, night=0.0, neighbours=True, step=0.0, door_frames=(), entry=0.0, entry_label=None,
           sign_flip=1.0, show_house=True):
    """Front view of the paper yard. years: stones laid (the clock). wall: 0..1 height of the payment wall in the
    gate (1 = the 1981 height). entry: 0..1 height of the step at the door (the money to get in)."""
    L = era_rgb(era)
    K.sky(c, era, night)
    K.hills(c, era, 470, night)
    K.ground(c, era, 520, night)
    K.tree(c, 260, 520, 1.0, seed=2)
    K.tree(c, 1660, 520, 1.15, seed=5)
    if neighbours:
        K.house(c, 250, 520, 300, 150, era, lit=(0.0, 0.8), night=night, door=(90, 96, 110))
        K.house(c, 1700, 520, 300, 150, era, lit=(0.9, 0.9), night=night, door=(70, 100, 140))
    if show_house:
        K.house(c, 960, 500, 400, 200, era, lit=(1, 1) if lit is None else lit, night=night, door_open=door_glow)
    lit_n = years if lit is None or True else years
    total = max(years, ghost or 0)
    K.stones(c, 960, 780, 960, 505, years, years, L, ghost=ghost)
    for fy, fe, flab in door_frames:
        # a door frame standing on the walk at fy years (fe: era), as in the opening
        u = fy / max(total, 0.01)
        pz = 1 - (1 - min(1.0, u)) ** 1.6
        yy = K.lerp(780, 505, pz)
        sc = K.lerp(1.0, 0.32, pz)
        fc = era_rgb(fe)
        c.drawRect(skia.Rect.MakeXYWH(960 - 70 * sc, yy - 230 * sc, 140 * sc, 230 * sc), K.paint(fc, 0.95, stroke=9 * sc))
        K.glow(c, 960, yy - 110 * sc, 160 * sc, fc, 0.25)
        if flab:
            K.label_card(c, 960 + 150 * sc + 70, yy - 200 * sc, [flab], 24, rgb=(24, 24, 26), ink=fc, rot=0)
    K.fence(c, 700, era, gap=(850, 1070), night=night)
    if wall > 0.01:
        wh = 300 * wall
        wr = skia.Rect.MakeXYWH(845, 760 - wh, 230, wh)
        K.shadow(c, wr, 10, 0.5)
        c.drawRect(wr, K.paint(K.mixc((236, 220, 186), L, 0.3)))
        for j in range(int(wh / 14)):
            c.drawLine(847, 760 - j * 14, 1073, 760 - j * 14, K.paint((150, 130, 100), 0.6, stroke=1.2))
        K.texture_rect(c, wr, 31, 0.2)
        if wall_label:
            K.text(c, wall_label, 960, 760 - wh - 16, 24, CREAM, 1.0, F_INTER_SB, 'center', 1.5)
    if entry > 0.01:
        eh = 120 * entry
        er = skia.Rect.MakeXYWH(900, 505 - eh, 120, eh)
        c.drawRect(er, K.paint(K.mixc((230, 214, 180), L, 0.35)))
        c.drawRect(er, K.paint((120, 100, 80), 0.7, stroke=2))
        if entry_label:
            K.figure_tag(c, 960, 560, entry_label, CREAM, 1.0, 20)
    if sign is not None:
        K.flipsign(c, 1450, 600, sign, light=era_rgb(sign_era or era), foot='YEARS · %s' % (sign_era or era), flip=sign_flip)


def wall_pair(c, cx, base, pay, entry, era, a=1.0, labels=True, scale=1.0):
    """The two walls side by side as cut-paper flats: STAY IN (the monthly payment) and GET IN (the money to enter).
    pay, entry: heights 0..1."""
    L = era_rgb(era)
    for i, (h, lab) in enumerate(((pay, 'PAYMENT TO STAY IN'), (entry, 'MONEY TO GET IN'))):
        x = cx - 260 * scale + i * 300 * scale
        hh = 380 * h * scale
        r = skia.Rect.MakeXYWH(x, base - hh, 220 * scale, hh)
        K.shadow(c, r, 10, 0.5 * a)
        c.drawRect(r, K.paint(K.mixc((236, 220, 186), L, 0.35), a))
        K.texture_rect(c, r, 33 + i, 0.2 * a)
        for j in range(int(hh / (16 * scale))):
            c.drawLine(x + 2, base - j * 16 * scale, x + 218 * scale, base - j * 16 * scale, K.paint((150, 130, 100), 0.5 * a, stroke=1.2))
        if labels:
            K.text(c, lab, x + 110 * scale, base + 34 * scale, 22 * scale, CREAM, a, F_INTER_SB, 'center', 1.2)


# ---- the table and its records -----------------------------------------------------------------------------------------
def chapter_card(b, t, t0, t1, num, question, era='neutral', prev_era=None):
    """The chapter's question, set on the glass by the keeper's hand in the pause between chapters."""
    c = b.begin((960, 540, 1.0 + 0.04 * K.ss((t - t0) / (t1 - t0))))
    on = 0.35 + 0.65 * K.ss((t - t0) / 0.8)
    K.table(c, era, on=on)
    u = K.eout(K.ramp(t, t0 + 0.2, t0 + 1.2))
    cx, cy = K.lerp(1500, 960, u), K.lerp(-260, 470, u)
    rot = K.lerp(-14, -1.5, u)
    K.card(c, cx, cy, 1060, 420, K.PAPER, rot, 8 + 30 * (1 - u), None, 6, 41)
    K.text(c, 'CHAPTER %d' % num, 0, -120, 30, (150, 70, 54), 1.0, F_INTER_SB, 'center', 6)
    lines = question.split('\n')
    for i, ln in enumerate(lines):
        K.text(c, ln, 0, -10 + i * 74 - (len(lines) - 1) * 30, 62, K.INK, 1.0, F_SERIF, 'center')
    c.restore()
    if u < 1:
        K.hand(c, cx + 300, cy + 180, rot=-20, a=1.0, pinch=0.6)
    elif t - t0 < 1.8:
        hu = K.ein(K.ramp(t, t0 + 1.2, t0 + 1.8))
        K.hand(c, 1260 + 500 * hu, 650 + 300 * hu, rot=-20, a=1.0, pinch=0.2)
    K.vignette(c, 0.6)


def photo_record(c, cx, cy, w, h, title, slip, rot=0.0, a=1.0, light=None, img=None, mood=(70, 70, 70)):
    """An archival photograph lying on the glass as film, with its archive slip. In the animatic the authentic
    picture is not restored, so a neutral print stands in, labelled with what goes there."""
    K.card(c, cx, cy, w + 36, h + 36, (246, 244, 238), rot, 10, light, 2, 51, a=a)
    pr = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, -h / 2), skia.Point(0, h / 2)],
                                               [K.col(K.mixc(mood, (255, 255, 255), 0.25), a), K.col(K.mixc(mood, (0, 0, 0), 0.4), a)]))
    c.drawRect(pr, p)
    K.texture_rect(c, pr, 61, 0.35 * a)
    K.text(c, 'ARCHIVAL PHOTOGRAPH', 0, -14, 26, (230, 226, 216), 0.85 * a, F_INTER_SB, 'center', 3)
    for i, ln in enumerate(title.split('\n')):
        K.text(c, ln, 0, 26 + i * 30, 22, (230, 226, 216), 0.7 * a, F_INTER, 'center')
    c.restore()
    K.card(c, cx + 20, cy + h / 2 + 64, min(w, 520), 50, (232, 224, 200), rot * 0.5 - 1.5, 5, light, 2, 52, a=a)
    K.text(c, slip, 0, 7, 18, K.INK, a, F_INTER, 'center')
    c.restore()


def quote_slip(c, cx, cy, lines, source, rot=-1.0, a=1.0):
    """A typeset quotation on a paper slip (the 1979 release is quoted, never pictured)."""
    w = 760
    h = 90 + 44 * len(lines)
    K.card(c, cx, cy, w, h, (244, 238, 222), rot, 8, None, 3, 71, a=a)
    K.text(c, '\u201c', -w / 2 + 34, -h / 2 + 76, 80, (150, 70, 54), a, F_SERIF)
    for i, ln in enumerate(lines):
        K.text(c, ln, -w / 2 + 80, -h / 2 + 64 + i * 44, 32, K.INK, a, F_CRIMSON_I)
    K.text(c, source, w / 2 - 30, h / 2 - 24, 18, (110, 96, 80), a, F_INTER, 'right')
    c.restore()


def ratebar(c, cx, cy, value, era='1981', a=1.0, caption='AVERAGE MORTGAGE RATE', scale=1.0):
    """The lender's rate board (split-flap)."""
    K.flipsign(c, cx, cy, value, caption=caption, foot='PERCENT', light=era_rgb(era), a=a, scale=scale)


# ---- households in a row (median) -------------------------------------------------------------------------------------------
def household_row(c, t, t_sort, t_count, t_pick, n=9, y=560, era='2025', strip_scale=1.0, seed=7, label=True,
                  t_tear=None, dim_others=1.0, kind='income'):
    """n households, each a small lit window with its year's pay hung beneath as a strip whose length is the
    income. Before t_sort they stand in no order; from t_sort they slide into order, lowest to highest. From
    t_count a pair at a time is counted off from both ends (their lights dim) until only the middle remains,
    picked at t_pick. Returns the middle one's (x, y)."""
    L = era_rgb(era)
    rng = np.random.default_rng(seed)
    inc = np.sort(rng.uniform(0.25, 1.0, n))
    inc[n // 2] = 0.58
    inc = np.sort(inc)
    order0 = rng.permutation(n)
    xs_sorted = [960 + (i - (n - 1) / 2) * 180 for i in range(n)]
    u = K.ss(K.ramp(t, t_sort, t_sort + 1.4))
    mid = None
    for i in range(n):
        x0 = xs_sorted[int(np.where(order0 == i)[0][0])]
        x1 = xs_sorted[i]
        x = K.lerp(x0, x1, u) + 0 * i
        hop = math.sin(math.pi * u) * 40 * (1 if (i % 2) else -1) * (abs(x1 - x0) > 1)
        # counting off: pairs from the outside
        k = min(i, n - 1 - i)
        t_off = t_count + k * 0.42
        off = K.ramp(t, t_off, t_off + 0.25) if i != n // 2 else 0.0
        lightv = 1.0 - 0.75 * off * dim_others
        pick = K.ramp(t, t_pick, t_pick + 0.4) if i == n // 2 else 0.0
        yy = y + hop - 30 * pick
        # the household as a little paper house with one window
        K.house(c, x, yy, 140, 90, era, lit=(lightv,), windows=1, door=(110, 90, 80))
        if pick > 0:
            K.glow(c, x, yy - 60, 160, K.GOLD, 0.35 * pick)
        # its income strip
        sl = 300 * inc[i] * strip_scale
        sr = skia.Rect.MakeXYWH(x - 22, yy + 26, 44, sl)
        c.drawRect(skia.Rect.MakeXYWH(x - 18, yy + 32, 44, sl), K.paint((0, 0, 0), 0.3, blur=4))
        c.drawRect(sr, K.paint(K.mixc((240, 232, 210), K.GOLD if pick > 0.5 else L, 0.25), 0.4 + 0.6 * lightv))
        for j in range(1, 10):
            c.drawLine(x - 22, yy + 26 + sl * j / 10, x + 22, yy + 26 + sl * j / 10, K.paint((140, 120, 90), 0.35 * lightv, stroke=1))
        if t_tear is not None and i == n // 2:
            tu = K.eout(K.ramp(t, t_tear, t_tear + 0.8))
            if tu > 0:
                tr = skia.Rect.MakeXYWH(x - 22 + 120 * tu, yy + 26 + sl * 0.9 + 60 * tu, 44, sl / 10)
                c.drawRect(tr, K.paint(K.GOLD, 1.0))
                if tu > 0.6:
                    K.text(c, 'A TENTH OF A YEAR\'S INCOME', x + 150 * tu, yy + 26 + sl * 0.9 + 60 * tu + sl / 10 + 40, 28, CREAM, (tu - 0.6) / 0.4, F_INTER_SB, 'center', 1.5)
        if i == n // 2:
            mid = (x, yy)
    if label:
        la = u * (1 - K.ramp(t, t_pick - 0.2, t_pick + 0.3))
        if la > 0:
            K.text(c, 'LOWEST INCOME', xs_sorted[0] - 40, y + 330, 24, CREAM, la, F_INTER_SB, 'left', 1.5)
            K.text(c, 'HIGHEST INCOME', xs_sorted[-1] + 40, y + 330, 24, CREAM, la, F_INTER_SB, 'right', 1.5)
            c.drawLine(xs_sorted[0] + 200, y + 322, xs_sorted[-1] - 230, y + 322, K.paint(CREAM, 0.5 * la, stroke=2))
    return mid


def homes_row(c, t, t_pick, n=7, y=640, era='2025', seed=3, t_in=None):
    """New homes for sale in order of price (each tag's height is its price); the middle one rises at t_pick."""
    L = era_rgb(era)
    rng = np.random.default_rng(seed)
    pr = np.sort(rng.uniform(0.3, 1.0, n))
    pr[n // 2] = 0.6
    pr = np.sort(pr)
    a_in = 1.0 if t_in is None else K.ss(K.ramp(t, t_in, t_in + 0.5))
    for i in range(n):
        x = 960 + (i - (n - 1) / 2) * 230
        pick = K.ramp(t, t_pick, t_pick + 0.5) if i == n // 2 else 0.0
        dim = 0.45 * K.ramp(t, t_pick, t_pick + 0.5) if i != n // 2 else 0.0
        yy = y - 60 * pick + (1 - a_in) * 80
        K.house(c, x, yy, 170, 100, era, lit=(1 - dim, 1 - dim), door=K.RED_DOOR if i == n // 2 else (100, 90, 84), a=a_in)
        th = 60 + 220 * pr[i]
        c.drawLine(x, yy + 40, x, yy + 40 + th, K.paint((90, 70, 50), a_in, stroke=4))
        tr = skia.Rect.MakeXYWH(x - 30, yy + 40 + th - 0, 60, 30)
        bar = skia.Rect.MakeXYWH(x - 26, yy + 40, 52, th)
        c.drawRect(skia.Rect.MakeXYWH(x - 22, yy + 46, 52, th), K.paint((0, 0, 0), 0.3 * a_in, blur=5))
        c.drawRect(bar, K.paint(K.mixc((240, 230, 200), K.GOLD if pick > 0.5 else L, 0.25), a_in * (1 - dim)))
        K.text(c, 'PRICE', x, yy + 40 + th + 30, 18, CREAM, a_in * (1 - dim) * 0.8, F_INTER_SB, 'center', 1.2)
        if pick > 0:
            K.glow(c, x, yy - 60, 200, K.GOLD, 0.3 * pick)
    return 960, y - 60


# ---- the night town (lock-in) ----------------------------------------------------------------------------------------------
def night_town(c, frac_white, frac_teal=0.0, n=100, a=1.0, seed=11, cam_y=0):
    """One hundred small houses on a hill at night; frac_white of their windows burn white (loans under 4%),
    frac_teal teal (6% or more). Illustrative shares only; no figure is printed here."""
    K.sky(c, 'night', 1.0)
    rng = np.random.default_rng(seed)
    hp = skia.Path()
    hp.moveTo(0, 1080)
    for x in range(0, 1921, 40):
        hp.lineTo(x, 300 + 140 * (1 - math.exp(-((x - 960) / 700.0) ** 2)) + cam_y)
    hp.lineTo(1920, 1080)
    hp.close()
    c.drawPath(hp, K.paint((14, 18, 30), a))
    order = rng.permutation(n)
    for i in range(n):
        r, k = divmod(i, 14)
        x = 140 + k * 118 + (r % 2) * 50 + rng.uniform(-12, 12)
        y = 420 + r * 78 + abs(x - 960) * 0.10 + cam_y
        w = 70 + rng.uniform(-6, 6)
        rank = order[i] / n
        if rank < frac_white:
            wc, glowa = (250, 246, 230), 0.4
        elif rank > 1 - frac_teal:
            wc, glowa = (96, 206, 204), 0.4
        else:
            wc, glowa = (34, 40, 58), 0.0
        c.drawRect(skia.Rect.MakeXYWH(x - w / 2, y - 34, w, 34), K.paint((40, 46, 66), a))
        rp = skia.Path()
        rp.moveTo(x - w / 2 - 6, y - 34)
        rp.lineTo(x, y - 58)
        rp.lineTo(x + w / 2 + 6, y - 34)
        rp.close()
        c.drawPath(rp, K.paint((22, 24, 34), a))
        if glowa:
            K.glow(c, x, y - 18, 40, wc, glowa * a)
        c.drawRect(skia.Rect.MakeXYWH(x - 9, y - 26, 18, 14), K.paint(wc, a))


# ---- tags (the grades of evidence) ------------------------------------------------------------------------------------------
def unfilled(c, x, y, w, h, words, a=1.0, rgb=CREAM):
    """The film's mark for what is inferred or unmeasured: a dashed outline, left empty, with its word."""
    K.dashed_rect(c, x, y, w, h, rgb, a, 3)
    K.text(c, words, x + w / 2, y + h / 2 + 10, 26, rgb, a * 0.9, F_INTER_SB, 'center', 2)
