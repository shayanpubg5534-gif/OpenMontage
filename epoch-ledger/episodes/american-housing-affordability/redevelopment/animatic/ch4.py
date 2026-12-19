"""Chapter 4, two paychecks and where you live (550.69 to 648.19 s).

Question (card at 547.5): Who barely felt it, and who felt it most?
Explanation: the couple from the opening, their house cut open; their price in years of income held at 2.9 from 1987
to 2025; next door, one earner went from 4.8 to 5.8; young households; the four regions.
Revelation: the opening's promise kept: their door barely moved (5.7 to 5.9), while the house next door's clock
reads 11.5; and where you live can more than double the answer.
Transition: the map's stacks leave the obvious question: why did prices pull away from pay?
"""
import math

import skia

import kit as K
import scenes as Z
from base import W

TEAL, GOLDL, AMBER, LILAC = Z.TEAL, Z.GOLDL, Z.AMBER, K.ERA['1987']


def dollhouse(c, cx, base, era, lit, people, w=760, h=380, label=None):
    """A house cut open: two rooms; people at home in them."""
    L = Z.era_rgb(era)
    r = skia.Rect.MakeXYWH(cx - w / 2, base - h, w, h)
    K.shadow(c, r, 12, 0.5)
    c.drawRect(r, K.paint(K.mixc((90, 80, 70), L, 0.15)))
    for i in range(2):
        rr = skia.Rect.MakeXYWH(cx - w / 2 + 20 + i * (w / 2), base - h + 20, w / 2 - 40, h - 40)
        Li = lit[i]
        c.drawRect(rr, K.paint(K.mixc((40, 40, 48), K.mixc((250, 226, 170), L, 0.2), Li)))
        K.texture_rect(c, rr, 140 + i, 0.15)
    rp = skia.Path()
    rp.moveTo(cx - w / 2 - 30, base - h)
    rp.lineTo(cx, base - h - h * 0.45)
    rp.lineTo(cx + w / 2 + 30, base - h)
    rp.close()
    c.drawPath(rp, K.paint((44, 34, 30)))
    for p in people:
        p()
    if label:
        K.text(c, label, cx, base + 40, 24, Z.CREAM, 1, K.F_INTER_SB, 'center', 1.5)


def two_paychecks(b, t, ctx):
    """550.69 to 591.31: the couple's house, cut open. Both are home, each with their pay. The light is lilac for 1987,
    then teal for 2025; the stack of 2.9 bundles on the table between them does not change. Their clock 5.7 to 5.9.
    Then their payment strip grows from about 14 (2021) to 17.5 (2025) and she frowns at it."""
    t0 = 550.69
    t25 = W('c4_01.4', '2025')
    era = K.mixc(TEAL, LILAC, K.ramp(t, W('c4_01.2', '1987') - 0.4, W('c4_01.2', '1987'))) if t < t25 - 0.4 else \
        K.mixc(LILAC, TEAL, K.ramp(t, t25 - 0.4, t25))
    c = b.begin((960, 560, 1.0 + 0.04 * K.ss((t - t0) / 40)))
    K.sky(c, era, 0.3)
    K.hills(c, era, 470, 0.3)
    K.ground(c, era, 520, 0.3)
    br = math.sin(t * 2)
    pay = t > W('c4_02.2', 'payment') - 0.3

    def people():
        nod = K.ramp(t, W('c4_02.1', 'kept') - 0.2, W('c4_02.1', 'pace')) * (1 - K.ramp(t, W('c4_02.1', 'pace') + 0.3, W('c4_02.1', 'pace') + 0.6))
        worried = pay and t > W('c4_02.2', '17') - 0.2
        K.person(c, 760, 860, 300, 'woman', facing=0.6, look=0.6 - 0.8 * pay, arm_r=30, hold='envelope', mood='worried' if worried else 'smile', breath=br, nod=nod)
        K.person(c, 1160, 860, 316, 'man', facing=-0.6, look=-0.6 - 0.2 * pay, arm_r=30, hold='envelope', mood='thinking' if worried else 'smile', breath=math.sin(t * 2 + 1), nod=nod)

    dollhouse(c, 960, 880, era, (1, 1), [people])
    # the table between them with the stack of bundles: 2.9 years of income, unchanged
    sa = K.ramp(t, W('c4_01.3', '2.9') - 0.6, W('c4_01.3', '2.9'))
    if sa > 0 and not pay:
        K.bundle_stack(c, 960, 860, 2.9 * K.ss(sa), era, w=150, hb=40)
        if sa > 0.9:
            K.figure_tag(c, 960, 680, '2.9 YEARS OF INCOME · %s' % ('2025' if t > t25 else '1987'), K.mixc(era, (255, 255, 255), 0.3), 1, 24)
    if t > W('c4_01.2', 'Census') - 0.2 and t < W('c4_01.3', '2.9') - 0.6:
        K.label_card(c, 960, 280, ['COUNTED BY NUMBER OF EARNERS', 'from 1987'], 26, rot=-1)
    if W('c4_01.5', 'clock') - 0.3 < t < W('c4_02.2', 'payment') - 0.3:
        v = '5.9' if t > W('c4_01.5', '5.9') - 0.2 else '5.7'
        K.flipsign(c, 1600, 340, v, light=era, foot='YEARS · %s' % ('2025' if v == '5.9' else '1987'), scale=0.8)
        K.label_card(c, 330, 340, ['THEIR CLOCK BARELY MOVED'], 24, rot=-2, a=K.ramp(t, W('c4_01.5', '5.9'), W('c4_01.5', '5.9') + 0.4))
    if pay:
        g = K.ss(K.ramp(t, W('c4_02.2', '17') - 0.6, W('c4_02.2', '17') + 0.3))
        K.coupons(c, 600, 560, int(14 + 4 * g), 1, int(14 + 4 * g), cell=(40, 34), light=TEAL)
        K.figure_tag(c, 960, 520, ('ABOUT 14% · 2021' if g < 0.5 else '17.5% · 2025'), TEAL, 1, 24)
        K.text(c, 'their payment, as a share of income', 960, 640, 24, Z.CREAM, 1, K.F_CRIMSON_I, 'center')
    K.vignette(c, 0.6)


def one_earner(b, t, ctx):
    """591.31 to 606.36: next door, one window lit: one earner. 4.8 bundles in 1987 become 5.8 in 2025, and the yard
    sign reads 11.5. He sits on the step with his single envelope."""
    t0 = 591.31
    c = b.begin((960, 560, 1.0))
    t25 = W('c4_03.1', '2025')
    era = K.mixc(LILAC, TEAL, K.ramp(t, t25 - 0.6, t25))
    K.sky(c, era, 0.3)
    K.hills(c, era, 470, 0.3)
    K.ground(c, era, 520, 0.25)
    K.house(c, 1500, 640, 420, 210, era, lit=(1, 1), door=(56, 96, 150), night=0.2, label='TWO EARNERS')
    K.house(c, 700, 700, 560, 280, era, lit=(1, 0), night=0.2, label='ONE EARNER')
    n = 4.8 if t < t25 - 0.4 else K.lerp(4.8, 5.8, K.ss(K.ramp(t, t25 - 0.4, t25 + 0.4)))
    a = K.ramp(t, W('c4_03.1', '4.8') - 0.5, W('c4_03.1', '4.8'))
    if a > 0:
        K.bundle_stack(c, 1100, 860, n * a, era, w=150, hb=40)
        if a > 0.9:
            K.figure_tag(c, 1100, 860 - n * 42 - 26, '%s YEARS OF INCOME · %s' % ('4.8' if n < 5 else '5.8', '1987' if n < 5 else '2025'), K.mixc(era, (255, 255, 255), 0.3), 1, 22)
    t115 = W('c4_03.1', '11')
    if t > t115 - 0.5:
        K.flipsign(c, 1520, 300, '11.5', light=TEAL, foot='YEARS · 2025', a=K.ramp(t, t115 - 0.5, t115), scale=0.8)
    K.person(c, 560, 830, 210, 'single_m', facing=0.3, look=0.2 - 0.3 * K.ramp(t, t115, t115 + 1), mood='worried' if t > t115 else 'thinking',
             hold='envelope', arm_r=20, breath=math.sin(t * 1.6))
    K.vignette(c, 0.6)


def under35(b, t, ctx):
    """606.36 to 620.45: a paper-doll chain of one hundred young households. In amber 41 hold a brass key (1982); in
    teal four keys are set down, 37 remain (2025)."""
    t0 = 606.36
    c = b.begin((960, 520, 1.0 + 0.04 * K.ss((t - t0) / 14)))
    t25 = W('c4_04.1', '2025')
    era = K.mixc(AMBER, TEAL, K.ramp(t, t25 - 0.5, t25))
    K.table(c, era)
    keys = 41 if t < t25 - 0.2 else 41 - int(4 * K.ss(K.ramp(t, t25 - 0.2, t25 + 0.6)))
    shown = K.ramp(t, W('c4_04.1', '41%') - 1.2, W('c4_04.1', '41%'))
    for i in range(100):
        r, k = divmod(i, 20)
        x, y = 290 + k * 68, 300 + r * 118
        has = i < int(keys * shown) if t < t25 - 0.2 else i < keys
        K.person(c, x, y + 50, 90, 'shadow', a=0.9 if has else 0.35, light=era)
        if has:
            c.drawCircle(x + 18, y + 4, 7, K.paint((214, 176, 84), 1, stroke=3))
    K.label_card(c, 960, 190, ['100 HOUSEHOLDS HEADED BY SOMEONE UNDER 35', 'with a key: they own their home'], 26, rot=-0.5)
    K.figure_tag(c, 1700, 520, ('41% · 1982' if t < t25 - 0.2 else '37% · 2025'), era, shown, 28)
    K.vignette(c, 0.6)


REGIONS = {  # rough paper cut-outs of the four Census regions (schematic, not a survey map)
    'WEST': [(260, 260), (760, 230), (800, 420), (760, 760), (520, 800), (300, 640)],
    'MIDWEST': [(760, 230), (1220, 250), (1240, 470), (1160, 560), (800, 560), (800, 420)],
    'SOUTH': [(800, 560), (1160, 560), (1240, 470), (1500, 500), (1560, 640), (1420, 760), (1300, 860), (1180, 760), (760, 760)],
    'NORTHEAST': [(1220, 250), (1520, 200), (1620, 300), (1500, 500), (1240, 470)],
}
CENTRE = {'WEST': (530, 520), 'MIDWEST': (1000, 400), 'SOUTH': (1150, 680), 'NORTHEAST': (1430, 360)}


def regions(b, t, ctx):
    """620.45 to 644.81: a folded paper map of the four Census regions. 1975: a stack of bundles on each, all in one
    narrow band. 2025: the stacks grow, each figure shown only while it is spoken; the Northeast's top bundle has a
    torn edge, the film's mark for a figure that is less precise."""
    t0 = 620.45
    t25 = W('c4_05.3', '2025')
    era = K.mixc(GOLDL, TEAL, K.ramp(t, t25 - 0.6, t25))
    c = b.begin((960, 520, 1.0))
    K.table(c, era)
    for i, (name, pts) in enumerate(REGIONS.items()):
        p = skia.Path()
        p.moveTo(*pts[0])
        for q in pts[1:]:
            p.lineTo(*q)
        p.close()
        c.drawPath(p, K.paint((0, 0, 0), 0.4, blur=8))
        c.drawPath(p, K.paint(K.mixc((232, 222, 196), [(200, 170, 130), (170, 190, 140), (210, 180, 150), (160, 170, 200)][i], 0.35)))
        c.drawPath(p, K.paint((120, 100, 80), 0.8, stroke=2))
        cx, cy = CENTRE[name]
        K.text(c, name, cx, cy + 90, 22, K.INK, 0.9, K.F_INTER_SB, 'center', 2)
    target = {'MIDWEST': 4.5, 'SOUTH': 4.5, 'WEST': 5.5, 'NORTHEAST': 7.9}
    word = {'MIDWEST': ('c4_05.3', 'Midwest'), 'SOUTH': ('c4_05.3', 'South'), 'WEST': ('c4_05.3', 'West'), 'NORTHEAST': ('c4_05.3', 'Northeast')}
    appear = K.ramp(t, W('c4_05.2', '1975') - 0.3, W('c4_05.2', 'every') + 0.6)
    for name, (cx, cy) in CENTRE.items():
        base = 3.2
        tw = W(*word[name])
        g = K.ss(K.ramp(t, tw - 0.6, tw + 0.2)) if t > t25 - 0.6 else 0.0
        n = K.lerp(base, target[name], g) * appear
        if n > 0.05:
            K.bundle_stack(c, cx, cy + 50, n, era, w=90, hb=26, torn_top=(name == 'NORTHEAST' and g > 0.5))
        fa = K.ramp(t, tw - 0.1, tw + 0.3) * (1 - K.ramp(t, tw + 2.6, tw + 3.0)) if t > t25 - 0.6 else 0.0
        figs = {'MIDWEST': 'ABOUT 4.5', 'SOUTH': 'ABOUT 4.5', 'WEST': '5.5', 'NORTHEAST': 'NEARLY 8 · LESS PRECISE'}
        if fa > 0:
            K.figure_tag(c, cx, cy + 50 - n * 28 - 24, figs[name], TEAL, fa, 22)
    if t < t25 - 0.6 and appear > 0.5:
        K.figure_tag(c, 960, 150, '1975: ALL BETWEEN ABOUT 3 AND 3.5 YEARS OF LOCAL INCOME', GOLDL, appear, 22)
    if t > W('c4_05.3', 'few') - 0.2:
        K.text(c, 'few new homes sell there', 1460, 160, 24, Z.CREAM, K.ramp(t, W('c4_05.3', 'few') - 0.2, W('c4_05.3', 'few') + 0.2), K.F_CRIMSON_I, 'center')
    K.vignette(c, 0.6)


def card5(b, t, ctx):
    Z.chapter_card(b, t, 644.81, 648.19, 5, 'Who, or what, pushed\nprices away from pay?', era='neutral')


SHOTS = [
    (550.69, 591.31, two_paychecks, 'BOARD · the couple return'),
    (591.31, 606.36, one_earner, 'BOARD'),
    (606.36, 620.45, under35, 'BOARD'),
    (620.45, 644.81, regions, 'BOARD'),
    (644.81, 648.19, card5, 'BOARD · chapter card'),
]

TAGS = [
    (550.8, 591.1, 'MEASURED', 'Median new-home price in years of income, households with two earners  ·  Census; the people are illustrative'),
    (591.5, 606.2, 'MEASURED', 'Households with one earner  ·  Census; the people are illustrative'),
    (606.5, 620.3, 'MEASURED', 'Homeownership rate, households headed by someone under 35  ·  Census HVS'),
    (620.6, 644.6, 'MEASURED', 'Median new-home price in years of local household income, four Census regions  ·  Census'),
]
