"""Chapter 2, the money (220.87 to 383.94 s).

Question (card at 217.6): If the house cost less, why was 1981 so hard?
Explanation: the price of borrowing (interest) on every payment; inflation behind the rates; the Fed's change; the
sheet of one hundred (a year's income, 41 coupons for the 1981 payment, 28 for 2025's).
Revelation: whether your parents had it easier depends on the year they signed, and on who they were; there are
two walls, and between 1981 and 2025 they swapped heights.
Transition: one caution about the rate series, then the next card: what happened when borrowing got cheap?
"""
import math

import skia

import kit as K
import scenes as Z
from base import W

TEAL, GOLDL, AMBER = Z.TEAL, Z.GOLDL, Z.AMBER


def coupon(c, x, y, interest, rgb=AMBER, a=1.0, rot=0.0):
    """One monthly payment as a coupon: the share that repays the loan, with the interest share clipped to it."""
    K.card(c, x, y, 150, 70, K.PAPER, rot, 6, a=a)
    K.text(c, 'PAYMENT', 0, -10, 16, K.INK, 0.8 * a, K.F_INTER_SB, 'center', 1)
    c.restore()
    if interest > 0.01:
        K.card(c, x + 16, y + 34 + 18 * interest, 150, 70 * interest * 1.4, K.mixc(K.PAPER, rgb, 0.55), rot + 4, 6, a=a)
        if interest > 0.4:
            K.text(c, 'INTEREST', 0, 6, 16, K.INK, 0.8 * a, K.F_INTER_SB, 'center', 1)
        c.restore()
        c.drawCircle(x - 50, y + 30, 5, K.paint((180, 180, 186), a))


def the_money(b, t, ctx):
    """220.87 to 239.2: the house on one side, the money on the other: every payment carries its interest, the price
    of borrowing. The lender's board flips to 14.1 for 1981 and 14.5 for 1982; two slips (fixed, adjustable) are
    clipped together because the averages mix both."""
    t0 = 220.87
    c = b.begin((960, 520, 1.0 + 0.04 * K.ss((t - t0) / 18)))
    K.table(c, '1981')
    K.house(c, 420, 620, 300, 160, '1981', lit=(1, 1))
    K.label_card(c, 420, 720, ['THE HOUSE'], 24, rot=-1)
    grow = K.ss(K.ramp(t, W('c2_01.1', 'money') - 0.2, W('c2_01.1', 'money') + 1.5))
    for i in range(6):
        coupon(c, 820 + (i % 3) * 190, 330 + (i // 3) * 170, 0.2 + 0.9 * grow, AMBER, rot=(i * 7) % 5 - 2)
    if grow > 0.5:
        K.label_card(c, 1010, 750, ['INTEREST: THE PRICE OF BORROWING', 'paid on top of every payment'], 26, a=K.ramp(t, t0 + 1.2, t0 + 1.8) * (1 - K.ramp(t, 229, 229.6)), rot=1)
    t141 = W('c2_02.1', '14.1%')
    if t > t141 - 1.0:
        a = K.ramp(t, t141 - 1.0, t141 - 0.5)
        val = '14.5' if t > W('c2_02.1', 'fourteen') else '14.1'
        yr = '1982' if t > W('c2_02.1', 'fourteen') else '1981'
        K.flipsign(c, 1520, 720, val, caption='AVERAGE MORTGAGE RATE', foot='PERCENT · %s' % yr, light=AMBER, a=a, scale=0.95)
    tm = W('c2_02.1', 'mix')
    if t > tm - 0.3:
        a = K.ramp(t, tm - 0.3, tm + 0.2)
        K.label_card(c, 1380, 300, ['FIXED'], 24, a=a, rot=-5)
        K.label_card(c, 1520, 310, ['ADJUSTABLE'], 24, a=a, rot=4)
        K.text(c, 'averaged together', 1450, 380, 26, Z.CREAM, a, K.F_CRIMSON_I, 'center')
    K.vignette(c, 0.6)


def inflation(b, t, ctx):
    """239.21 to 251.5: behind the rates, inflation. A record (the 1980 check-out photograph) and, beside it, one
    grocery price tag over-stuck with a new, higher price each year, 1979, 1980, 1981."""
    t0 = 239.21
    c = b.begin((900 + 120 * K.ss((t - t0) / 12), 500, 1.02 + 0.05 * K.ss((t - t0) / 12)))
    K.table(c, (250, 220, 180))
    Z.photo_record(c, 640, 470, 720, 470, 'Check-out lines at a food store, May 29, 1980', 'Archival photograph · Library of Congress',
                   rot=-1.5, mood=(120, 100, 80))
    # over-stuck price labels
    for i, yr in enumerate(('1979', '1980', '1981')):
        ty = W('c2_03.2', '1979') + i * 1.6 - 0.8
        u = K.eout(K.ramp(t, ty, ty + 0.35))
        if u > 0:
            x = 1350 + i * 18
            y = 440 - i * 16 - 60 * (1 - u)
            K.card(c, x, y, 260, 120, K.mixc((250, 236, 200), (240, 120, 90), 0.15 * i), -3 + i * 3, 4 + 20 * (1 - u))
            K.text(c, 'PRICE', 0, -18, 22, K.INK, 1, K.F_INTER_SB, 'center', 2)
            K.text(c, yr, 0, 30, 36, (160, 50, 40), 1, K.F_SERIF, 'center')
            c.restore()
    if t > W('c2_03.2', '10%') - 0.2:
        K.figure_tag(c, 1380, 640, 'MORE THAN 10% A YEAR', (255, 220, 170), K.ramp(t, W('c2_03.2', '10%') - 0.2, W('c2_03.2', '10%') + 0.2), 30)
    K.vignette(c, 0.6)


def volcker(b, t, ctx):
    """251.55 to 263.44: October 1979. The record of Paul Volcker at the Senate; the Federal Reserve's own words,
    typeset as a quotation (the scan's terms do not allow showing the page)."""
    t0 = 251.55
    c = b.begin((960, 520, 1.0 + 0.06 * K.ss((t - t0) / 12)))
    K.table(c, (240, 214, 180))
    Z.photo_record(c, 600, 430, 560, 420, 'Paul Volcker at the Senate Banking Committee', 'Archival photograph · source per asset register',
                   rot=1.5, mood=(90, 90, 96))
    qa = K.ramp(t, W('c2_03.3', 'changed') - 0.3, W('c2_03.3', 'changed') + 0.3)
    if qa > 0:
        Z.quote_slip(c, 1300, 420, ['[The Federal Reserve\u2019s words, typeset', 'from the verified research file]'],
                     'Federal Reserve press release, October 6, 1979', rot=-1.5, a=qa)
    ia = K.ramp(t, W('c2_03.3', 'inflation') - 0.2, W('c2_03.3', 'inflation') + 0.3)
    if ia > 0:
        K.label_card(c, 1300, 640, ['THE AIM: BRING INFLATION DOWN'], 28, a=ia, rot=1)
    K.vignette(c, 0.6)


def rates_follow(b, t, ctx):
    """263.44 to 274.8: inflation fell fast; rates followed, slowly. Two tags hang from threads over the table:
    a light one (inflation) drops to about 3 by 1983; a heavy brass weight (mortgage rates) follows late and slow, to
    under 10 by 1986."""
    t0 = 263.44
    c = b.begin((960, 500, 1.0))
    K.table(c, K.mixc(AMBER, GOLDL, K.ramp(t, t0, t0 + 10)))
    tf = W('c2_04.1', 'fell')
    tr = W('c2_04.1', 'followed')
    ui = K.eout(K.ramp(t, tf, tf + 1.6), 4)
    ur = K.ss(K.ramp(t, tr + 0.4, W('c2_04.1', '1986') + 0.3))
    for x, u, lab, val, rgb in ((700, ui, 'INFLATION', 'ABOUT 3% BY 1983', (255, 230, 200)), (1220, ur, 'MORTGAGE RATES', 'UNDER 10% BY 1986', AMBER)):
        y = 300 + 380 * u
        c.drawLine(x, 120, x, y - 60, K.paint((236, 230, 214), 0.6, stroke=1.5))
        if lab == 'INFLATION':
            K.label_card(c, x, y, [lab], 30, rot=3 * math.sin(t * 3) * (1 - u))
        else:
            r = skia.Rect.MakeXYWH(x - 110, y - 60, 220, 120)
            K.shadow(c, r, 14, 0.5)
            bp = skia.Paint(AntiAlias=True)
            bp.setShader(skia.GradientShader.MakeLinear([skia.Point(x - 110, y - 60), skia.Point(x + 110, y + 60)],
                                                        [K.col((236, 200, 120)), K.col((150, 104, 50))]))
            c.drawRoundRect(r, 10, 10, bp)
            K.text(c, lab, x, y + 10, 24, (40, 26, 10), 1, K.F_INTER_B, 'center', 1)
        if u > 0.95:
            K.figure_tag(c, x, y + 120, val, rgb, K.ramp(u, 0.95, 1.0), 28)
    K.text(c, 'fast', 700, 230, 30, Z.CREAM, K.ramp(t, tf, tf + 0.5), K.F_CRIMSON_I, 'center')
    K.text(c, 'slowly', 1220, 230, 30, Z.CREAM, K.ramp(t, tr, tr + 0.5), K.F_CRIMSON_I, 'center')
    K.vignette(c, 0.6)


def sheet(b, t, ctx):
    """274.82 to 294.46: the sheet of one hundred, restaged low and close. A year of median household income is a
    perforated sheet of 100 coupons, seen from a low angle across the glass; in amber 41 tear away, in teal 28."""
    t0 = 274.82
    t41 = W('c2_05.2', '41%')
    t28 = W('c2_05.3', '28')
    c = b.begin((960, 540, 1.0))
    K.table(c, K.mixc(AMBER, TEAL, K.ramp(t, W('c2_05.3', 'same') - 0.5, W('c2_05.3', 'same'))))
    # low camera: the sheet foreshortened with a perspective map
    c.save()
    src = [skia.Point(0, 0), skia.Point(1000, 0), skia.Point(1000, 600), skia.Point(0, 600)]
    dst = [skia.Point(560, 250), skia.Point(1360, 250), skia.Point(1640, 760), skia.Point(280, 760)]
    m = skia.Matrix()
    m.setPolyToPoly(src, dst)
    c.concat(m)
    n41 = int(41 * K.ss(K.ramp(t, W('c2_05.2', 'principal'), t41 + 0.2)))
    n28 = int(28 * K.ss(K.ramp(t, t28 - 1.2, t28 + 0.2)))
    second = t > W('c2_05.3', 'same') - 0.3
    n = n28 if second else n41
    rgb = TEAL if second else AMBER
    K.coupons(c, 0, 0, 10, 10, n, cell=(100, 60), light=rgb)
    c.restore()
    K.label_card(c, 960, 200, ['ONE YEAR OF MEDIAN HOUSEHOLD INCOME', '100 coupons; each is one percent'], 28, a=K.ramp(t, t0, t0 + 0.6), rot=-0.5)
    if not second and t > t41 - 0.2:
        K.figure_tag(c, 1580, 380, '41 FOR THE PAYMENT · 1981', AMBER, K.ramp(t, t41 - 0.2, t41 + 0.2), 30)
    if second:
        K.figure_tag(c, 1580, 380, '41 · 1981', AMBER, 0.6, 26)
        K.figure_tag(c, 1580, 450, '28 · 2025', TEAL, K.ramp(t, t28 - 0.2, t28 + 0.2), 30)
    # a hand tears along the perforation while the count grows
    if 0.02 < (n41 / 41.0 if not second else n28 / 28.0) < 0.98:
        K.hand(c, 1100, 560, rot=-25, pinch=0.8, scale=0.9)
    K.vignette(c, 0.6)


def parents(b, t, ctx):
    """294.46 to 323.98: your parents. A family album open on the glass: young couples in 1981 and in 1970, as the
    viewer's parents at the viewer's age; under each photo, its torn coupon strip. 1970 then gathers its three
    advantages one at a time, each shown only while it is spoken."""
    t0 = 294.46
    in70 = t > W('c2_06.2', 'If') - 0.3
    c = b.begin((K.lerp(1180, 760, K.ss(K.ramp(t, W('c2_06.2', 'If') - 0.5, W('c2_06.2', 'If') + 0.6))), 520, 1.08))
    K.table(c, K.mixc(AMBER, GOLDL, 1.0 if in70 else 0.0))
    page = skia.Rect.MakeXYWH(300, 150, 1320, 760)
    K.shadow(c, page, 10, 0.5)
    c.drawRect(page, K.paint((40, 34, 30)))
    K.texture_rect(c, page, 101, 0.3)
    c.drawLine(960, 150, 960, 910, K.paint((20, 16, 14), 0.8, stroke=6))
    for x, era, yr, kinds, strip in ((660, GOLDL, '1970', ('parent_m', 'parent_w'), 19), (1260, AMBER, '1981', ('parent_m', 'parent_w'), 41)):
        r = skia.Rect.MakeXYWH(x - 220, 230, 440, 320)
        c.drawRect(r, K.paint((240, 236, 226)))
        p = skia.Paint(AntiAlias=True)
        p.setShader(skia.GradientShader.MakeLinear([skia.Point(x, 250), skia.Point(x, 530)], [K.col(K.mixc((200, 190, 170), era, 0.5)), K.col((60, 70, 50))]))
        c.drawRect(skia.Rect.MakeXYWH(x - 200, 250, 400, 280), p)
        K.house(c, x + 90, 470, 170, 100, era, lit=(1, 1))
        K.person(c, x - 120, 525, 180, kinds[0], facing=0.4, look=0.3, mood='smile', arm_r=30, hold='key', breath=math.sin(t * 2))
        K.person(c, x - 40, 525, 170, kinds[1], facing=-0.3, look=-0.5, mood='smile', breath=math.sin(t * 2 + 1))
        K.text(c, yr, x, 600, 34, (246, 238, 222), 1, K.F_SERIF, 'center')
        # its coupon strip: the payment's share of a year's income
        show = (yr == '1981' and t > W('c2_06.1', 'payment') - 0.3) or (yr == '1970' and t > W('c2_06.2', '19%') - 0.3)
        if show:
            K.coupons(c, x - 210, 650, 10, 1, round(strip / 10), cell=(42, 32), light=era)
            K.figure_tag(c, x, 750, '%d OF 100' % strip, era, 1.0, 26)
    # 1970's three advantages, one at a time
    for word, txt in (('under', 'PRICE: UNDER 3 YEARS OF INCOME'), ('8%', 'RATE: A LITTLE OVER 8%')):
        tw = W('c2_06.2', word)
        a = K.ramp(t, tw - 0.2, tw + 0.2) * (1 - K.ramp(t, tw + 3.0, tw + 3.4))
        if a > 0:
            K.label_card(c, 660, 200, [txt], 26, a=a, rot=-1)
    if t > W('c2_06.2', 'lowest') - 0.2:
        K.label_card(c, 660, 200, ['AMONG THE LOWEST IN THIS DATA'], 26, a=K.ramp(t, W('c2_06.2', 'lowest') - 0.2, W('c2_06.2', 'lowest')), rot=-1)
    K.vignette(c, 0.6)


def signed(b, t, ctx):
    """323.98 to 328.85: a date stamp rolls through three years above a signature line."""
    t0 = 323.98
    c = b.begin((960, 520, 1.15))
    K.table(c, 'neutral')
    K.card(c, 960, 520, 1000, 420, K.PAPER, -1, 8)
    c.drawLine(-380, 110, 380, 110, K.paint(K.INK, 0.7, stroke=2))
    K.text(c, 'SIGNED', -380, 140, 20, K.INK, 0.7, K.F_INTER_SB)
    # a signature written on "signed"
    su = K.ramp(t, W('c2_07.1', 'signed') - 0.6, W('c2_07.1', 'signed') + 0.2)
    if su > 0:
        p = K.paint((30, 40, 90), 1, stroke=3, cap_round=True)
        sp = skia.Path()
        sp.moveTo(-300, 100)
        for i in range(1, int(40 * su)):
            sp.lineTo(-300 + i * 14, 100 - 20 * math.sin(i * 1.3) - 6 * math.sin(i * 0.4))
        c.drawPath(sp, p)
    c.restore()
    yrs = ('1970', '1981', '2025')
    k = min(2, int(K.ramp(t, t0 + 0.3, W('c2_07.1', 'year') + 0.2) * 3))
    K.stamp_mark(c, 960, 430, yrs[k], -3, 1.0, ink=(40, 60, 120), px=70)
    K.vignette(c, 0.6)


def who(b, t, ctx):
    """328.85 to 340.6: who they were. The album page the model cannot fill: an empty dashed mount, and shadows of
    people with no figures to cast them. No music. Restraint: no stereotypes, no invented history."""
    t0 = 328.85
    c = b.begin((960, 520, 1.0 + 0.05 * K.ss((t - t0) / 11)))
    K.table(c, 'neutral', on=0.75)
    page = skia.Rect.MakeXYWH(420, 150, 1080, 720)
    K.shadow(c, page, 10, 0.5)
    c.drawRect(page, K.paint((40, 34, 30)))
    K.texture_rect(c, page, 101, 0.3)
    Z.unfilled(c, 620, 260, 680, 400, 'NOT IN THIS MODEL', a=K.ramp(t, W('c2_07.2', 'model') - 0.4, W('c2_07.2', 'model')))
    for i, x in enumerate((700, 880, 1060, 1240)):
        a = K.ramp(t, W('c2_07.2', 'access') + i * 0.6, W('c2_07.2', 'access') + i * 0.6 + 0.8)
        c.save()
        c.translate(x, 620)
        c.skew(-0.5, 0)
        c.scale(1, 0.6)
        K.person(c, 0, 0, 520, 'shadow', a=0.55 * a)
        c.restore()
    K.vignette(c, 0.65)


def two_walls(b, t, ctx):
    """340.6 to 370.48: the clock fills in the rest (7.2 in 1981, 9.5 in 2025), then two walls every buyer must get
    past: the money to get in, the payment to stay in. A buyer's shadow stands before them for scale. 1981: the
    payment wall is the high one; 2025: reversed."""
    t0 = 340.6
    t25 = W('c2_08.1', 'nine')
    if t < W('c2_09.1', 'Think') - 0.3:
        era = K.mixc(AMBER, TEAL, K.ramp(t, t25 - 0.5, t25))
        yrs = 7.2 if t < t25 - 0.2 else K.lerp(7.2, 9.5, K.ss(K.ramp(t, t25 - 0.2, t25 + 0.6)))
        c = b.begin((960, 600, 1.0))
        Z.street(c, era, years=yrs, lit=(1, 1), neighbours=True, ghost=9.5 if t < t25 else None)
        K.flipsign(c, 1500, 600, '%.1f' % yrs, light=era, foot='YEARS · %s' % ('2025' if t > t25 else '1981'))
        K.vignette(c, 0.6)
        return
    rev = K.ss(K.ramp(t, W('c2_09.3', '2025') - 0.2, W('c2_09.3', 'reversed') + 0.4))
    era = K.mixc(AMBER, TEAL, rev)
    c = b.begin((960, 560, 1.0))
    K.sky(c, era, 0.2)
    K.hills(c, era, 470, 0.2)
    K.ground(c, era, 520, 0.2)
    show = K.ramp(t, W('c2_09.1', 'walls') - 0.3, W('c2_09.1', 'walls'))
    if show > 0:
        pay = K.lerp(0.95, 0.65, rev)
        ent = K.lerp(0.55, 0.92, rev)
        Z.wall_pair(c, 960, 820, pay, ent, era, a=show)
        la = K.ramp(t, W('c2_09.2', '1981') - 0.3, W('c2_09.2', '1981'))
        K.figure_tag(c, 960, 290, '2025' if rev > 0.5 else '1981', era, la, 40)
    K.person(c, 520, 840, 230, 'shadow', facing=0.6, look=0.5, a=0.7)
    K.vignette(c, 0.6)


def caution(b, t, ctx):
    """370.48 to 383.94: two federal series spliced at 2019: two paper tapes joined with drafting tape, a hair out of
    line. The camera pulls back until the hair sits beside the gap between 14 and 6."""
    t0 = 370.48
    pull = K.ss(K.ramp(t, W('c2_10.2', 'Next') - 0.4, W('c2_10.2', 'small') + 0.4))
    c = b.begin((960 + 300 * (1 - pull), 520, K.lerp(2.4, 1.0, pull)))
    K.table(c, 'neutral')
    for i, (x0, x1, dy, lab) in enumerate(((180, 1100, 0, 'OLDER SERIES'), (1100, 1760, 4, 'NEWER SERIES'))):
        r = skia.Rect.MakeXYWH(x0, 520 + dy, x1 - x0, 60)
        K.shadow(c, r, 5, 0.4)
        c.drawRect(r, K.paint((236, 210, 120) if i == 0 else (230, 220, 160)))
        for k in range(int((x1 - x0) / 20)):
            c.drawLine(x0 + k * 20, 520 + dy, x0 + k * 20, 520 + dy + (18 if k % 5 else 30), K.paint(K.INK, 0.7, stroke=1.2))
        K.text(c, lab, (x0 + x1) / 2, 520 + dy + 52, 18, K.INK, 0.8, K.F_INTER_SB, 'center', 1.5)
    c.drawRect(skia.Rect.MakeXYWH(1080, 505, 44, 92), K.paint((240, 236, 220), 0.75))
    K.text(c, '2019', 1102, 490, 22, Z.CREAM, 1, K.F_INTER_SB, 'center')
    K.text(c, 'a few tenths of a point higher', 1450, 650, 26, Z.CREAM, K.ramp(t, W('c2_10.1', 'tenths') - 0.3, W('c2_10.1', 'tenths')), K.F_CRIMSON_I, 'center')
    if pull > 0.3:
        a = K.ramp(pull, 0.3, 0.8)
        for x, v, rgb in ((420, '14%', AMBER), (1560, '6%', TEAL)):
            hh = 22 * float(v[:-1])
            c.drawRect(skia.Rect.MakeXYWH(x - 60, 470 - hh, 120, hh), K.paint(rgb, 0.8 * a))
            K.figure_tag(c, x, 470 - hh - 20, v, rgb, a, 30)
    K.vignette(c, 0.6)


def card3(b, t, ctx):
    Z.chapter_card(b, t, 383.94, 387.24, 3, 'What happened when\nborrowing got cheap?', era='2020')


SHOTS = [
    (220.87, 239.21, the_money, 'BOARD'),
    (239.21, 251.55, inflation, 'BOARD · record to be placed'),
    (251.55, 263.44, volcker, 'BOARD · record to be placed'),
    (263.44, 274.82, rates_follow, 'BOARD'),
    (274.82, 294.46, sheet, 'BOARD · sheet restaged low'),
    (294.46, 323.98, parents, 'BOARD'),
    (323.98, 328.85, signed, 'BOARD'),
    (328.85, 340.6, who, 'BOARD'),
    (340.6, 370.48, two_walls, 'BOARD'),
    (370.48, 383.94, caution, 'BOARD'),
    (383.94, 387.24, card3, 'BOARD · chapter card'),
]

TAGS = [
    (221.0, 239.0, 'MEASURED', 'Average rate on conventional purchase mortgages, fixed and adjustable  ·  FHFA'),
    (239.4, 251.4, 'RECORD', 'Check-out lines at a food store, May 29, 1980  ·  Library of Congress  ·  CPI: BLS'),
    (251.7, 263.3, 'RECORD', 'Paul Volcker at the Senate  ·  quotation: Federal Reserve press release, October 6, 1979'),
    (263.6, 274.6, 'MEASURED', 'Inflation: BLS  ·  mortgage rates: FHFA'),
    (275.0, 294.3, 'ILLUSTRATION', 'Principal and interest, 20% down, 30-year loan, share of median household income  ·  Census, FHFA'),
    (294.6, 323.8, 'ILLUSTRATION', 'The same payment illustration; the people are illustrative'),
    (329.0, 340.4, 'MODEL', 'What a model of the median household cannot show'),
    (340.8, 370.3, 'MODEL', 'Down-payment clock and payment illustration  ·  Census, FHFA'),
    (370.6, 383.8, 'MEASURED', 'Two federal rate series, joined at 2019  ·  FHFA'),
]
