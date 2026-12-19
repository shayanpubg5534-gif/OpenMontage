"""Chapter 5, why prices pulled away (648.19 to 860.0 s).

Question (card at 644.8): Who, or what, pushed prices away from pay?
Explanation: no single cause; the building bust; 84 homes for every 100 new households; dearer materials; land and
zoning (no national measure); the large investors.
Revelation: the popular villain is set aside early as a sealed envelope ("LARGE INVESTORS?"), opened at 757 s:
about 3 in 100 single-family rentals nationally, more where they cluster; and the gap was already wide in 2008.
Transition: the 2008 stack stands before the first investor's deed; the lamp moves back to the street and the clock.
"""
import math

import numpy as np
import skia

import kit as K
import scenes as Z
from base import W

TEAL, GOLDL, AMBER = Z.TEAL, Z.GOLDL, Z.AMBER


def tabs(c, a=1.0, y=900, active=None):
    for i, (name, rgb) in enumerate((('COST TO BUILD', (214, 160, 110)), ('LAND', (130, 170, 110)), ('BUYERS COMPETING', (120, 150, 210)))):
        x = 420 + i * 300
        lift = 30 if active == i else 0
        K.card(c, x, y - lift, 260, 50, K.mixc(K.PAPER, rgb, 0.7), 0, 4 + lift / 3, a=a)
        K.text(c, name, 0, 8, 20, K.INK, a, K.F_INTER_SB, 'center', 1.2)
        c.restore()


def envelope_q(c, x, y, a=1.0, open_=0.0, rot=4):
    K.envelope(c, x, y, 300, 180, rot, a=a, label='LARGE INVESTORS?')
    if open_ > 0:
        c.save()
        c.translate(x, y)
        c.rotate(rot)
        p = skia.Path()
        p.moveTo(-150, -90)
        p.lineTo(0, -90 - 110 * open_)
        p.lineTo(150, -90)
        p.close()
        c.drawPath(p, K.paint((236, 222, 190), a))
        c.restore()


def no_single(b, t, ctx):
    """648.19 to 658.1: the three tabs from chapter 1 come back to the table. Sheets of tracing paper (the popular
    answers) are held over the lamp and the light goes straight through them. One sealed envelope is set aside."""
    t0 = 648.19
    c = b.begin((960, 520, 1.0 + 0.03 * K.ss((t - t0) / 10)))
    K.table(c, 'neutral')
    u = K.eout(K.ramp(t, t0 + 0.2, t0 + 1.2))
    for i in range(3):
        x = 420 + i * 300
        y = K.lerp(1200, 900, u)
    tabs(c, 1.0, K.lerp(1200, 860, u))
    ta = K.ramp(t, W('c5_01.2', 'popular') - 0.3, W('c5_01.2', 'popular') + 0.4)
    for i in range(3):
        if ta <= 0:
            break
        x, y = 560 + i * 330, 460 + (i % 2) * 40
        r = skia.Rect.MakeXYWH(x - 140, y - 160, 280, 320)
        c.save()
        c.rotate(-3 + 3 * i, x, y)
        c.drawRect(r, K.paint((255, 255, 255), 0.16 * ta))
        c.drawRect(r, K.paint((255, 255, 255), 0.4 * ta, stroke=1.5))
        K.text(c, 'a popular answer', x, y, 22, K.INK, 0.35 * ta, K.F_CRIMSON_I, 'center')
        c.restore()
    th = W('c5_01.2', 'thinner')
    if t > th - 0.2:
        K.text(c, 'thinner evidence: the light goes straight through', 960, 230, 28, Z.CREAM, K.ramp(t, th - 0.2, th + 0.3), K.F_CRIMSON_I, 'center')
    ea = K.ramp(t, W('c5_01.2', 'expect') - 0.2, W('c5_01.2', 'expect') + 0.6)
    if ea > 0:
        envelope_q(c, 1560, K.lerp(1200, 620, K.eout(ea)), 1.0)
    K.vignette(c, 0.6)


def bust(b, t, ctx):
    """658.1 to 683.93: the bust. A pop-up book open on the lamp: 17 paper houses stand for 1.7 million starts (2005);
    the page is drawn flat and they fold down until about four and a third remain (2011); for 2025 the page lifts
    again and a little over nine stand, the creases of the fallen ones still visible."""
    t0 = 658.1
    c = b.begin((960, 540, 1.0 + 0.04 * K.ss((t - t0) / 25)))
    K.table(c, 'neutral')
    t11 = W('c5_02.3', '2011')
    t25 = W('c5_02.4', '2025')
    if t < t11 - 0.3:
        n = 17.0 * K.ss(K.ramp(t, t0 + 0.5, W('c5_02.2', '1.7') + 0.2))
        lab = '2005 · ABOUT 1.7 MILLION STARTS' if t > W('c5_02.2', '1.7') - 0.2 else ''
    elif t < t25 - 0.3:
        n = K.lerp(17, 4.3, K.ss(K.ramp(t, t11 - 0.3, W('c5_02.3', '430,000') + 0.2)))
        lab = '2011 · ABOUT 430,000' if t > W('c5_02.3', '430,000') - 0.2 else 'DOWN THREE-QUARTERS'
    else:
        n = K.lerp(4.3, 9.4, K.ss(K.ramp(t, t25 - 0.3, W('c5_02.4', '940,000') + 0.2)))
        lab = '2025 · ABOUT 940,000 · STILL 45% BELOW 2005' if t > W('c5_02.4', '45%') - 0.2 else '2025 · ABOUT 940,000'
    page = skia.Rect.MakeXYWH(200, 420, 1520, 380)
    K.shadow(c, page, 10, 0.5)
    c.drawRect(page, K.paint((236, 228, 206)))
    c.drawLine(960, 420, 960, 800, K.paint((150, 130, 100), 0.6, stroke=3))
    K.label_card(c, 960, 240, ['ONE PAPER HOUSE = 100,000 HOMES STARTED', 'single-family starts: construction begun'], 26, rot=-0.5)
    for i in range(17):
        x = 270 + i * 82
        stand = K.clamp(n - i)
        if stand > 0.02:
            h = 150 * stand
            K.house(c, x, 640, 64, h * 0.55, 'neutral', lit=(0.7,), windows=1, door=(150, 70, 54))
        else:
            c.drawLine(x - 32, 640, x + 32, 640, K.paint((150, 130, 100), 0.7, stroke=2))  # the crease
    if lab:
        K.figure_tag(c, 960, 380, lab, (250, 246, 230), 1, 24)
    K.vignette(c, 0.6)


def ratio(b, t, ctx):
    """683.93 to 718.78: one hundred new households walk up a street of 84 new homes; each takes a door; sixteen are
    left standing in the road. Then the caveats: dashed shadows of houses that are not counted (demolitions,
    manufactured homes) and the tracing-paper shortage estimates slid off the table."""
    t0 = 683.93
    c = b.begin((960, 540, 1.0))
    K.table(c, 'neutral', on=0.9)
    t84 = W('c5_03.2', '84')
    walk = K.ss(K.ramp(t, t84 - 0.5, W('c5_03.2', 'added') + 0.5))
    for i in range(84):
        r, k = divmod(i, 21)
        x, y = 260 + k * 68, 330 + r * 110
        K.house(c, x, y, 54, 34, 'neutral', lit=(0.9 if walk * 84 > i else 0.15,), windows=1, door=(150, 70, 54))
    for j in range(16):
        x = 640 + (j % 8) * 80
        y = 840 + (j // 8) * 34
        K.person(c, x, y, 60, 'shadow', a=0.85 * walk)
    if walk > 0.9:
        K.figure_tag(c, 960, 250, '2010s: ABOUT 84 NEW HOMES FOR EVERY 100 HOUSEHOLDS ADDED', (250, 246, 230), 1, 22)
    if t > W('c5_03.3', 'compete') - 0.3 and t < W('c5_04.1', 'pointer') - 0.3:
        K.text(c, 'more buyers and renters for each home', 960, 800, 26, Z.CREAM, 1, K.F_CRIMSON_I, 'center')
    tp = W('c5_04.1', 'pointer')
    if t > tp - 0.3:
        K.stamp_mark(c, 1640, 470, 'A POINTER', 6, K.ramp(t, tp - 0.3, tp - 0.1), px=36)
    td = W('c5_04.2', 'demolitions')
    if t > td - 0.3:
        a = K.ramp(t, td - 0.3, td)
        Z.unfilled(c, 1580, 560, 200, 90, 'DEMOLITIONS', a)
        Z.unfilled(c, 1580, 680, 200, 90, 'MANUFACTURED', a * K.ramp(t, W('c5_04.2', 'manufactured') - 0.3, W('c5_04.2', 'manufactured')))
    te = W('c5_04.2', 'estimates')
    if t > te - 0.5:
        u = K.ein(K.ramp(t, te - 0.5, te + 1.5))
        c.drawRect(skia.Rect.MakeXYWH(140 - 600 * u, 480, 300, 260), K.paint((255, 255, 255), 0.2))
        K.text(c, 'shortage estimates', 290 - 600 * u, 620, 22, K.INK, 0.5, K.F_CRIMSON_I, 'center')
    K.vignette(c, 0.6)


def costs(b, t, ctx):
    """718.78 to 738.9: building got more expensive. The cost-to-build tab opens onto a supplier's invoice (+42%,
    2020 to 2025). A pop-up house rises toward a break-even line and stops halfway: the project stalls."""
    t0 = 718.78
    c = b.begin((960, 520, 1.0))
    K.table(c, 'neutral')
    tabs(c, 1.0, 900, active=0)
    K.card(c, 600, 440, 520, 520, K.PAPER, -2, 10)
    K.text(c, 'INVOICE', -200, -200, 30, K.INK, 1, K.F_INTER_B, 'left', 4)
    K.text(c, 'residential construction materials', -200, -160, 22, K.INK, 0.8, K.F_INTER)
    for k in range(6):
        c.drawLine(-200, -100 + k * 44, 200, -100 + k * 44, K.paint((150, 140, 120), 0.5, stroke=1.2))
    t42 = W('c5_05.1', '42%')
    if t > t42 - 0.3:
        K.stamp_mark(c, 40, 170, '+42% · 2020-2025', -5, K.ramp(t, t42 - 0.3, t42 - 0.1), px=30)
    c.restore()
    tb = W('c5_05.2', 'break')
    rise = K.ss(K.ramp(t, tb - 1.0, tb + 1.0)) * 0.5
    if t > tb - 1.2:
        c.drawLine(1080, 340, 1700, 340, K.paint((250, 246, 230), 0.8, stroke=2))
        K.text(c, 'THE PRICE A BUILDER NEEDS', 1390, 325, 20, Z.CREAM, 1, K.F_INTER_SB, 'center', 1.5)
        K.house(c, 1390, 780, 360, 400 * rise + 20, 'neutral', lit=(0.2, 0.2))
        c.drawLine(1080, 560, 1700, 560, K.paint(TEAL, 0.9, stroke=2))
        K.text(c, 'WHAT BUYERS CAN PAY', 1390, 600, 20, TEAL, 1, K.F_INTER_SB, 'center', 1.5)
        if t > W('c5_05.2', 'stall') - 0.3:
            K.stamp_mark(c, 1390, 470, 'STALLED', 4, K.ramp(t, W('c5_05.2', 'stall') - 0.3, W('c5_05.2', 'stall')), px=34)
    K.vignette(c, 0.6)


def land(b, t, ctx):
    """738.9 to 757.69: land and zoning. The land tab opens onto a plat of lots; a rule card limits each lot to one
    home; a permit waits under a stack of calendar pages. Then a ruler is laid across it, and the ruler has no
    markings: no national measure, so no size is put on them."""
    t0 = 738.9
    c = b.begin((960, 520, 1.0 + 0.04 * K.ss((t - t0) / 18)))
    K.table(c, 'neutral')
    tabs(c, 1.0, 900, active=1)
    plat = skia.Rect.MakeXYWH(300, 180, 900, 560)
    K.shadow(c, plat, 10, 0.5)
    c.drawRect(plat, K.paint((226, 232, 214)))
    for i in range(6):
        for j in range(3):
            r = skia.Rect.MakeXYWH(330 + i * 145, 210 + j * 175, 130, 160)
            c.drawRect(r, K.paint((90, 110, 80), 0.6, stroke=2))
            n = 1 if t > W('c5_05.3', 'limit') - 0.3 else 3
            for k in range(n):
                K.house(c, 365 + i * 145 + k * 32 + (30 if n == 1 else 0), 330 + j * 175, 30 if n > 1 else 60, 22 if n > 1 else 40, 'neutral', lit=(0.5,), windows=1)
    if t > W('c5_05.3', 'limit') - 0.3:
        K.label_card(c, 1460, 300, ['RULE: HOW MANY HOMES', 'can go on a lot'], 26, rot=3)
    if t > W('c5_05.3', 'approvals') - 0.3:
        for k in range(5):
            K.card(c, 1460 + k * 6, 520 - k * 6, 200, 150, K.PAPER, -2 + k, 6)
            K.text(c, 'PERMIT' if k == 0 else 'MONTH', 0, 10, 22, K.INK, 0.8, K.F_INTER_SB, 'center', 2)
            c.restore()
    tn = W('c5_05.4', 'measure')
    if t > tn - 0.6:
        a = K.ramp(t, tn - 0.6, tn)
        r = skia.Rect.MakeXYWH(260, 760, 1400, 60)
        c.drawRect(r, K.paint((236, 214, 140), a))
        c.drawRect(r, K.paint((150, 120, 60), a, stroke=2))
        K.text(c, 'NO NATIONAL MEASURE', 960, 800, 26, K.INK, a, K.F_INTER_B, 'center', 3)
    K.vignette(c, 0.6)


def investors(b, t, ctx):
    """757.69 to 790.11: the envelope set aside at 657 s is opened. The GAO report lies on the glass as a record.
    Late 2011: an empty ledger column (none held a thousand). Out of the foreclosure crisis, a stamp comes down on a
    stack of deeds again and again. June 2022: one hundred single-family rental tags; three carry the stamp."""
    t0 = 757.69
    c = b.begin((960, 520, 1.0))
    K.table(c, 'neutral')
    if t < W('c5_06.2', 'According') - 0.2:
        u = K.ramp(t, t0, W('c5_06.1', 'thousands'))
        envelope_q(c, 960, 520, 1.0, u, rot=0)
        K.vignette(c, 0.6)
        return
    if t < W('c5_06.4', 'By') - 0.3:
        K.card(c, 620, 480, 560, 700, (240, 238, 232), -2, 10)
        K.text(c, 'GAO', 0, -260, 60, (20, 40, 80), 1, K.F_INTER_B, 'center', 6)
        K.text(c, 'Government Accountability Office', 0, -210, 22, K.INK, 1, K.F_INTER, 'center')
        K.text(c, 'report on institutional investors', 0, -180, 22, K.INK, 0.8, K.F_CRIMSON_I, 'center')
        for k in range(10):
            c.drawLine(-220, -100 + k * 34, 220, -100 + k * 34, K.paint((150, 150, 150), 0.5, stroke=2))
        c.restore()
        if t < W('c5_06.3', 'They') - 0.3:
            K.label_card(c, 1340, 330, ['LATE 2011', 'investors with over 1,000 homes'], 26, rot=1)
            Z.unfilled(c, 1180, 420, 320, 300, 'NONE', 1.0)
        else:
            for k in range(8):
                K.card(c, 1340 + (k % 2) * 4, 640 - k * 10, 360, 220, K.PAPER, -2 + (k % 3), 6)
                K.text(c, 'DEED', 0, -60, 26, K.INK, 0.8, K.F_INTER_SB, 'center', 3)
                c.restore()
            ph = (t * 2.4) % 1.0
            K.stamp_mark(c, 1340, 600, 'BOUGHT IN BULK', -4, 1, px=30)
            K.stamp_tool(c, 1360, 560, lift=60 * abs(math.sin(math.pi * ph)))
            K.text(c, 'distressed homes, after the foreclosure crisis', 1340, 300, 26, Z.CREAM, 1, K.F_CRIMSON_I, 'center')
        K.vignette(c, 0.6)
        return
    # June 2022: one hundred rental tags, three stamped
    t3 = W('c5_06.4', '3%')
    st = K.ramp(t, t3 - 0.6, t3)
    for i in range(100):
        r, k = divmod(i, 20)
        x, y = 300 + k * 66, 300 + r * 110
        K.card(c, x, y, 52, 80, K.PAPER, (i * 37 % 7) - 3, 4)
        c.drawCircle(0, -28, 5, K.paint((120, 110, 90)))
        c.restore()
        if i in (17, 58, 83) and st > 0:
            K.stamp_mark(c, x, y + 6, 'INV', -8, st, px=18)
    K.label_card(c, 960, 190, ['100 SINGLE-FAMILY RENTALS, NATIONALLY'], 26, rot=-0.5)
    if t > W('c5_06.4', '450,000') - 0.3 and t < t3 - 0.6:
        K.figure_tag(c, 960, 900 - 30, '32 INVESTORS · NEARLY 450,000 HOMES · JUNE 2022', (250, 246, 230), 1, 22)
    if st > 0:
        K.figure_tag(c, 960, 860, 'ABOUT 3 IN 100', (250, 246, 230), st, 30)
    K.vignette(c, 0.6)


def cluster(b, t, ctx):
    """790.11 to 823.02: but they cluster. Atlanta: a quarter of the tags stamped, their edges torn (GAO cautions the
    figure may be overstated). Six metro areas, 2024: the same stamps on 4 to 22 of 100 rentals; then the hundred
    rental tags shrink into the much larger field of all single-family homes, where the stamps are no more than about
    3 in 100. A few stamps lift: their holdings fell that year."""
    t0 = 790.11
    c = b.begin((960, 520, 1.0))
    K.table(c, 'neutral')
    six = t > W('c5_07.3', 'In') - 0.3
    base_shift = K.ss(K.ramp(t, W('c5_07.3', 'all') - 0.6, W('c5_07.3', 'homes', 1) + 0.4)) if six else 0.0
    if not six:
        K.label_card(c, 960, 190, ['ATLANTA, 2022 · 100 SINGLE-FAMILY RENTALS'], 26, rot=-0.5)
        st = K.ramp(t, W('c5_07.2', 'quarter') - 0.6, W('c5_07.2', 'quarter') + 0.2)
        for i in range(100):
            r, k = divmod(i, 20)
            x, y = 300 + k * 66, 300 + r * 110
            K.card(c, x, y, 52, 80, K.PAPER, (i * 37 % 7) - 3, 4)
            c.restore()
            if (i * 7) % 4 == 0 and st > 0:
                K.stamp_mark(c, x, y + 6, 'INV', -8, st, px=18)
        if st > 0:
            K.figure_tag(c, 960, 860, 'ABOUT A QUARTER · MAY BE OVERSTATED', (250, 246, 230), st, 26)
    else:
        sc = K.lerp(1.0, 0.35, base_shift)
        n = 100 if base_shift < 0.05 else 100
        for i in range(n):
            r, k = divmod(i, 20)
            x, y = 960 + (300 + k * 66 - 960) * sc, 540 + (300 + r * 110 - 540) * sc
            K.card(c, x, y, 52 * sc, 80 * sc, K.PAPER, 0, 3)
            c.restore()
            if i % 10 < 2 and base_shift < 0.5:
                K.stamp_mark(c, x, y, 'INV', -8, 1 - 2 * base_shift, px=18 * sc)
        if base_shift > 0.3:
            a = K.ramp(base_shift, 0.3, 0.8)
            # the far larger field of all single-family homes, drawn around the shrunken rentals
            for i in range(0, 600, 1):
                r, k = divmod(i, 40)
                x, y = 210 + k * 38, 260 + r * 38
                if abs(x - 960) < 240 and abs(y - 540) < 160:
                    continue
                c.drawRect(skia.Rect.MakeXYWH(x - 12, y - 12, 24, 24), K.paint((236, 228, 206), 0.85 * a))
                if i % 34 == 0:
                    c.drawRect(skia.Rect.MakeXYWH(x - 12, y - 12, 24, 24), K.paint((178, 48, 40), 0.85 * a))
            K.figure_tag(c, 960, 860, 'OF ALL SINGLE-FAMILY HOMES: NO MORE THAN ABOUT 3%', (250, 246, 230), a, 24)
        else:
            K.figure_tag(c, 960, 860, '4 TO 22% OF SINGLE-FAMILY RENTALS · SIX METROS, 2024', (250, 246, 230),
                         K.ramp(t, W('c5_07.3', 'four') - 0.3, W('c5_07.3', 'four')), 24)
        if t > W('c5_07.3', 'fell') - 0.3:
            K.text(c, 'and their holdings fell that year', 960, 230, 28, Z.CREAM, K.ramp(t, W('c5_07.3', 'fell') - 0.3, W('c5_07.3', 'fell')), K.F_CRIMSON_I, 'center')
    K.vignette(c, 0.6)


def two_sides(b, t, ctx):
    """823.02 to 842.44: what research found is a single sheet with two sides: one side (may have contributed to higher
    prices and rents, mostly where they concentrated), turned over (helped stabilize some struggling neighbourhoods).
    The 2020s: a blank sheet, dashed: not measured."""
    t0 = 823.02
    c = b.begin((960, 520, 1.0))
    K.table(c, 'neutral')
    tf = W('c5_08.1', 'while')
    flip = K.ss(K.ramp(t, tf - 0.4, tf + 0.3))
    sx = abs(math.cos(math.pi * flip))
    c.save()
    c.translate(760, 500)
    c.scale(max(0.02, sx), 1)
    K.card(c, 0, 0, 640, 440, K.PAPER if flip < 0.5 else (232, 238, 226), 0, 10)
    if flip < 0.5:
        K.text(c, 'MAY HAVE CONTRIBUTED', 0, -40, 34, K.INK, 1, K.F_INTER_B, 'center', 2)
        K.text(c, 'to higher prices and rents after the crisis,', 0, 20, 26, K.INK, 1, K.F_CRIMSON, 'center')
        K.text(c, 'mostly where they concentrated', 0, 56, 26, K.INK, 1, K.F_CRIMSON, 'center')
    else:
        K.text(c, 'ALSO HELPED STABILIZE', 0, -40, 34, K.INK, 1, K.F_INTER_B, 'center', 2)
        K.text(c, 'some struggling neighbourhoods', 0, 20, 26, K.INK, 1, K.F_CRIMSON, 'center')
    c.restore()
    c.restore()
    K.label_card(c, 760, 200, ['THE RESEARCH GAO REVIEWED'], 26, rot=-1)
    t20 = W('c5_08.2', '2020s')
    if t > t20 - 0.5:
        a = K.ramp(t, t20 - 0.5, t20)
        Z.unfilled(c, 1240, 320, 420, 360, 'THE 2020s: NOT MEASURED', a)
    K.vignette(c, 0.6)


def already_wide(b, t, ctx):
    """842.44 to 856.71: where they concentrate they are part of the local story; nationally the gap was already wide:
    the 2008 stack stands 4.6 bundles high, and the first stamped deed is laid down after it, to its right."""
    t0 = 842.44
    c = b.begin((960, 540, 1.0 + 0.04 * K.ss((t - t0) / 14)))
    K.table(c, 'neutral')
    c.drawLine(260, 820, 1660, 820, K.paint((250, 246, 230), 0.6, stroke=2))
    for x, yr in ((420, '2005'), (760, '2008'), (1100, '2011'), (1440, '2022')):
        K.text(c, yr, x, 860, 26, Z.CREAM, 0.9, K.F_INTER_SB, 'center', 2)
    t46 = W('c5_09.2', '4.6')
    n = 4.6 * K.ss(K.ramp(t, W('c5_09.2', '2008') - 0.3, t46 + 0.2))
    if n > 0:
        K.bundle_stack(c, 760, 810, n, (220, 210, 190))
        if n > 4.5:
            K.figure_tag(c, 760, 810 - 4.6 * 58 - 30, '4.6 YEARS OF INCOME · 2008', (250, 246, 230), 1, 24)
    da = K.ramp(t, t46 + 0.8, t46 + 1.6)
    if da > 0:
        K.card(c, 1180, 700, 200, 130, K.PAPER, 3, 8, a=da)
        K.text(c, 'DEED', 0, -20, 24, K.INK, da, K.F_INTER_SB, 'center', 3)
        c.restore()
        K.stamp_mark(c, 1180, 720, 'INV', -6, da, px=24)
        K.text(c, 'the investors came after', 1180, 560, 26, Z.CREAM, da, K.F_CRIMSON_I, 'center')
    if t < W('c5_09.2', 'Nationally') - 0.2:
        K.house(c, 1440, 700, 260, 140, 'neutral', lit=(1, 1))
        K.text(c, 'part of the local story', 1440, 540, 26, Z.CREAM, 1, K.F_CRIMSON_I, 'center')
    K.vignette(c, 0.6)


def card6(b, t, ctx):
    Z.chapter_card(b, t, 856.71, 859.99, 6, 'So what does it take\nto get in, and to stay?', era='2025')


SHOTS = [
    (648.19, 658.1, no_single, 'BOARD'),
    (658.1, 683.93, bust, 'BOARD'),
    (683.93, 718.78, ratio, 'BOARD'),
    (718.78, 738.9, costs, 'BOARD'),
    (738.9, 757.69, land, 'BOARD'),
    (757.69, 790.11, investors, 'BOARD · record to be placed'),
    (790.11, 823.02, cluster, 'BOARD'),
    (823.02, 842.44, two_sides, 'BOARD'),
    (842.44, 856.71, already_wide, 'BOARD'),
    (856.71, 859.99, card6, 'BOARD · chapter card'),
]

TAGS = [
    (648.3, 657.9, 'QUESTION', 'Causes, graded by their evidence'),
    (658.2, 683.7, 'MEASURED', 'Single-family housing starts  ·  Census New Residential Construction'),
    (684.0, 708.0, 'MEASURED', 'Completions per household added, by decade  ·  Census'),
    (708.2, 718.6, 'MEASURED', 'A pointer, not a shortage count; demolitions and manufactured homes not counted'),
    (718.9, 738.7, 'MEASURED', 'Material input prices for residential construction  ·  BLS PPI'),
    (739.0, 757.5, 'NO NATIONAL MEASURE', 'Land and zoning: no national measure we can rely on'),
    (757.8, 790.0, 'RECORD', 'Government Accountability Office reports on institutional investors'),
    (790.2, 822.8, 'MEASURED', 'GAO: Atlanta 2022 (may be overstated); six metro areas, 2024'),
    (823.1, 842.3, 'RECORD', 'Research reviewed by GAO; not measured for the 2020s'),
    (842.5, 856.5, 'MEASURED', 'Median new-home price in years of median household income, 2008  ·  Census'),
]
