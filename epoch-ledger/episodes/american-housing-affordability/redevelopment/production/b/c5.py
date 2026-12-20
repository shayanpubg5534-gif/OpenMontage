"""Chapter 5, the causes (648.19 to 859.99 s), on the low table: each cause shown with the weight its evidence carries.

    648.19  four cause cards on the glass; graded by their evidence
    658.10  the bust: rows of paper houses, one per 100,000 single-family starts: 17 (2005), 4.3 (2011), 9.4 (2025), with
            the missing houses as dashed footprints
    683.93  the ratio: a hundred places for the households added in the 2010s, about 84 filled with new homes; a pointer,
            not a shortage count (demolitions and manufactured homes left out; no published estimate cleared our checks)
    718.78  costs: lumber stacks, 2020 against 2025 (+42%); a gauge behind a house: the break-even line rises past what
            buyers can pay, and the project stalls
    738.90  land and zoning: a lot, a rule, forms pending; a folding rule with no numbers: no national measure
    757.69  large investors (GAO): late 2011, none over 1,000 homes; bought in bulk after the crisis; June 2022, the 32
            held nearly 450,000 homes, about 3 in 100 single-family rentals
    790.11  they cluster: Atlanta about a quarter (may be overstated); six metros, 2024: 4 to 22 of 100 rentals, no more
            than about 3 of 100 single-family homes; holdings fell
    823.02  the research, two sides; the 2020s not measured
    842.44  nationally the gap was already wide: 2.7 (1970) beside 4.6 (2008)
    856.71  the next question on a card
"""
import math

import numpy as np
import skia

from stage import (Stage, wt, ramp, ss, eout, ein, clamp, lerp, F_CUT, F_FIG, F_LABB, DOT, INK, GEL, CARD, LEDGER,
                   fill, stroke, lin4, _e, _b4, craft, LT, alb, heading, stack_tab, stack_seq, house_z)

T0, T1 = 648.19, 859.99
# ---- times from the locked narration ----------------------------------------------------------------------------------
NOSINGLE = wt('no', 651.3)
POPULAR = wt('popular', 653.3)
THINNER = wt('thinner', 654.9)
START = wt('Start', 658)
Y05 = wt('2005,', 660)
M17 = wt('1.7', 663)
HOMES05 = wt('homes.', 665.3)
Y11 = wt('2011,', 666.9)
QUARTERS = wt('three-quarters,', 671.2)
K430 = wt('430,000.', 672.9)
Y25 = wt('2025,', 675.5)
K940 = wt('940,000,', 678)
P45 = wt('45%', 680.8)
PEAK = wt('peak.', 682.8)
RATIO = wt('ratio.', 686.3)
DEC10 = wt('2010s,', 688.1)
N84 = wt('84', 691.7)
HUNDRED = wt('hundred', 694.1)
ADDED = wt('added,', 695.1)
LOWEST = wt('lowest', 696.1)
COMPETE = wt('compete', 703.6)
PUSH = wt('push', 705.6)
POINTER = wt('pointer,', 708.5)
DEMOL = wt('demolitions', 711.8)
MANUF = wt('manufactured', 713.2)
NONE_ = wt('none', 715.0)
CHECKS = wt('checks.', 717.6)
BUILDING = wt('Building', 718.7)
P42 = wt('42%', 724.9)
Y2025C = wt('2025.', 728.5)
RAISE = wt('raise', 731.8)
EVEN = wt('even,', 734.2)
CANTPAY = wt("can't", 735.8)
STALL = wt('stall.', 737.6)
RESEARCH = wt('Researchers', 738.8)
ZONING = wt('zoning:', 741.9)
RULES = wt('rules', 743.1)
LOT = wt('lot,', 745.4)
APPROVALS = wt('approvals', 746.3)
YEARS = wt('years,', 747.1)
NEITHER = wt('Neither', 752.0)
MEASURE = wt('measure', 753.1)
SIZE = wt('size', 756.0)
INVESTORS = wt('investors', 758.9)
GAO = wt('Government', 763.8)
NONE2 = wt('none', 766.3)
Y2011 = wt('2011.', 769.2)
FORECL = wt('foreclosure', 772.4)
BULK = wt('bulk.', 775.6)
JUNE = wt('June', 776.7)
N32 = wt('32', 779.2)
K450 = wt('450,000', 783.0)
P3 = wt('3%', 786.1)
NATION = wt('nationally.', 788.5)
CLUSTER = wt('cluster.', 790.4)
ATLANTA = wt('Atlanta,', 791.9)
QUARTER = wt('quarter', 793.5)
OVER = wt('overstated.', 800.3)
SIX = wt('six', 801.9)
Y2024 = wt('2024,', 804.8)
FOUR = wt('four', 812.6)
P22 = wt('22%', 813.2)
NOMORE = wt('no', 816.4)
P3B = wt('3%', 817.5)
FELL = wt('fell', 821.2)
THERES = wt('research', 823.0)
CONTRIB = wt('contributed', 825.7)
CONCEN = wt('concentrated,', 831.1)
STABIL = wt('stabilize', 833.4)
NOTMEAS = wt("doesn't", 836.5)
Y2020S = wt('2020s.', 839.9)
WHERE = wt('Where', 842.3)
NATIONALLY = wt('Nationally,', 846.3)
WIDE = wt('wide', 847.9)
Y2008 = wt('2008,', 850.2)
P46 = wt('4.6', 853.9)
YRS46 = wt('years', 855.0)
CARD6 = 856.71

ROW_X0, ROW_DX = -470.0, 50.0
ROWS = {'2005': (-210.0, 17.0, M17), '2011': (-30.0, 4.3, K430), '2025': (150.0, 9.4, K940)}
GRID = (-120.0, -10.0)
LUMBER = {'2020': (-360.0, -160.0), '2025': (-120.0, -160.0)}
GAUGE = (500.0, -250.0)
LOTC = (-230.0, -30.0)
NAT = (-170.0, 0.0)
STK5 = {'1970': (-120.0, -280.0), '2008': (140.0, -280.0)}


def _cams():
    k = []
    # four cause cards, from above; a push onto the first on "Start"
    k += [(T0, (0.0, 600.0, 960.0), (0.0, -20.0, 0.0), 0.84),
          (START - 0.6, (0.0, 560.0, 900.0), (0.0, -20.0, 0.0), 0.86),
          (START + 0.2, (-380.0, 330.0, 520.0), (-420.0, -30.0, 0.0), 0.92),
          (START + 0.23, (10.0, 800.0, 820.0), (10.0, -70.0, 30.0), 0.80)]
    # the rows of houses: a slow travel down the rows
    k += [(K430 + 0.8, (10.0, 805.0, 800.0), (10.0, -50.0, 30.0), 0.81),
          (PEAK + 0.4, (10.0, 835.0, 775.0), (10.0, -20.0, 30.0), 0.81),
          (RATIO - 2.5, (9.0, 834.0, 774.0), (10.0, -20.0, 30.0), 0.81),
          (RATIO - 2.47, (60.0, 600.0, 820.0), (60.0, -10.0, 0.0), 0.86)]
    # the ratio
    k += [(LOWEST + 0.8, (60.0, 560.0, 780.0), (60.0, -10.0, 0.0), 0.88),
          (POINTER - 0.6, (60.0, 660.0, 800.0), (60.0, 70.0, 0.0), 0.84),
          (CHECKS + 0.8, (60.0, 700.0, 820.0), (60.0, 110.0, 0.0), 0.84),
          (BUILDING + 0.1, (60.0, 700.0, 820.0), (60.0, 110.0, 0.0), 0.84)]
    # cut: lumber and the gauge, low
    k += [(BUILDING + 0.13, (-200.0, 760.0, 330.0), (-200.0, -160.0, 120.0), 0.90),
          (Y2025C + 0.5, (-150.0, 740.0, 340.0), (-160.0, -160.0, 120.0), 0.90),
          (RAISE - 0.6, (340.0, 800.0, 360.0), (390.0, -190.0, 160.0), 0.88),
          (RESEARCH - 0.05, (350.0, 790.0, 355.0), (390.0, -190.0, 160.0), 0.89)]
    # cut: the lot from above
    k += [(RESEARCH - 0.02, (0.0, 560.0, 820.0), (0.0, -20.0, 0.0), 0.86),
          (YEARS + 1.0, (40.0, 520.0, 760.0), (40.0, -20.0, 0.0), 0.88),
          (NEITHER - 0.2, (0.0, 640.0, 790.0), (0.0, 80.0, 0.0), 0.86),
          (INVESTORS - 1.3, (0.0, 630.0, 780.0), (0.0, 80.0, 0.0), 0.86)]
    # cut: the GAO record and the rentals
    k += [(INVESTORS - 1.27, (200.0, 600.0, 760.0), (200.0, 0.0, 30.0), 0.86),
          (BULK + 0.4, (180.0, 620.0, 760.0), (190.0, 20.0, 30.0), 0.86),
          (JUNE + 1.0, (-20.0, 600.0, 820.0), (-20.0, -10.0, 0.0), 0.86),
          (NATION + 0.8, (-20.0, 590.0, 810.0), (-20.0, -10.0, 0.0), 0.86),
          (SIX - 0.5, (-20.0, 580.0, 800.0), (-20.0, -10.0, 0.0), 0.86),
          (SIX + 0.6, (0.0, 640.0, 860.0), (0.0, -10.0, 0.0), 0.84),
          (FELL - 0.6, (0.0, 630.0, 850.0), (0.0, 0.0, 0.0), 0.85),
          (FELL + 0.6, (0.0, 720.0, 820.0), (0.0, 130.0, 0.0), 0.85),
          (THERES - 0.05, (0.0, 719.0, 819.0), (0.0, 130.0, 0.0), 0.85)]
    # cut: the research, two sides
    k += [(THERES - 0.02, (0.0, 520.0, 760.0), (0.0, -20.0, 0.0), 0.88),
          (Y2020S + 1.0, (0.0, 560.0, 780.0), (0.0, 20.0, 0.0), 0.86),
          (WHERE - 0.05, (0.0, 559.0, 779.0), (0.0, 20.0, 0.0), 0.86)]
    # cut: back to the rentals for "local story", then the two stacks
    k += [(WHERE - 0.02, (-40.0, 560.0, 800.0), (-40.0, -10.0, 0.0), 0.88),
          (NATIONALLY - 0.05, (-40.0, 540.0, 780.0), (-40.0, -10.0, 0.0), 0.89),
          (NATIONALLY - 0.02, (0.0, 760.0, 400.0), (10.0, -320.0, 160.0), 0.90),
          (YRS46 + 0.8, (0.0, 720.0, 380.0), (10.0, -320.0, 165.0), 0.92),
          (CARD6 - 0.03, (0.0, 718.0, 379.0), (10.0, -320.0, 165.0), 0.92),
          (CARD6, (0.0, 610.0, 630.0), (0.0, 40.0, 0.0), 0.86),
          (CARD6 + 0.4, (0.0, 600.0, 620.0), (0.0, 40.0, 0.0), 0.86),
          (T1, (0.0, 590.0, 610.0), (0.0, 40.0, 0.0), 0.86)]
    return k


class Scene(Stage):
    RANGE = (T0, T1)
    KEYS = _cams()

    def __init__(self, W=1920, H=1080):
        super().__init__(W, H)
        T = self.two
        R_END = 490.0
        self.tabs = [
            # the bust
            self.tab(T('1.7 MILLION', 'STARTED' + DOT + '2005', 28.0, 11.0), (R_END, ROWS['2005'][0] + 40.0, -4.0), 'neutral' if False else '2020', M17 - 0.5, HOMES05, lean=36.0, gone=RATIO - 2.47),
            self.tab(T('ABOUT 430,000', 'DOWN THREE-QUARTERS' + DOT + '2011', 26.0, 11.0), (R_END, ROWS['2011'][0] + 40.0, -4.0), '1981', QUARTERS - 0.3, K430, lean=36.0, gone=RATIO - 2.47),
            self.tab(T('ABOUT 940,000', '45% BELOW THE PEAK' + DOT + '2025', 26.0, 11.0), (R_END, ROWS['2025'][0] + 40.0, -4.0), '2025', K940 - 0.5, P45 + 0.4, lean=36.0, gone=RATIO - 2.47),
            # the ratio
            self.tab(T('ABOUT 84', 'NEW HOMES PER 100 HOUSEHOLDS ADDED' + DOT + '2010s', 40.0, 12.0), (330.0, -60.0, -6.0), '2020', N84 - 0.5, N84 + 0.1, lean=34.0, gone=POINTER - 0.6),
            # costs
            self.tab(T('ABOUT +42%', 'MATERIALS PRICES' + DOT + '2020 TO 2025', 36.0, 12.0), (-240.0, 20.0, 0.0), '2025', P42 - 0.5, P42 + 0.2, lean=30.0, gone=RAISE - 1.0),
            self.tab([('THE PROJECT STALLS', 20.0, F_CUT, 800, 0.08)], (270.0, 0.0, 0.0), '1981', STALL - 0.6, STALL, lean=30.0, paper=True, gone=RESEARCH - 0.02),
            # investors
            self.tab(T('NEARLY 450,000 HOMES', '32 INVESTORS' + DOT + 'JUNE 2022', 28.0, 12.0), (290.0, -160.0, -4.0), '2025', K450 - 0.5, K450 + 0.4, lean=34.0, gone=SIX + 0.6),
            self.tab(T('ABOUT 3%', 'OF SINGLE-FAMILY RENTALS' + DOT + 'NATIONALLY', 34.0, 12.0), (280.0, 40.0, -4.0), '2025', P3 - 0.4, P3 + 0.2, lean=34.0, gone=CLUSTER + 0.2),
            self.tab(T('ABOUT A QUARTER', 'ATLANTA' + DOT + '2022', 30.0, 12.0), (280.0, 40.0, -4.0), '2025', QUARTER - 0.5, QUARTER + 0.2, lean=34.0, gone=SIX + 0.6),
            # six metros
            self.tab(T('4 TO 22%', 'OF SINGLE-FAMILY RENTALS', 34.0, 12.0), (-270.0, 300.0, 0.0), '2025', FOUR - 0.4, P22 + 0.1, lean=34.0, gone=THERES - 0.02),
            self.tab(T('NO MORE THAN ABOUT 3%', 'OF ALL SINGLE-FAMILY HOMES', 26.0, 12.0), (270.0, 300.0, 0.0), '2025', NOMORE - 0.2, P3B + 0.1, lean=34.0, gone=THERES - 0.02),
            # 2008
            stack_tab(self, 2.7, '1970', *STK5['1970'], NATIONALLY - 0.02, NATIONALLY, CARD6 - 0.02),
            stack_tab(self, 4.6, '2025', *STK5['2008'], P46 - 0.5, YRS46, CARD6 - 0.02, label='ABOUT 4.6 YEARS'),
        ]
        self.tabs[-1].rows = self.tab([('ABOUT 4.6 YEARS', 21.0, F_CUT, 800, 0.06), ('OF PAY' + DOT + '2008', 11.5, F_LABB, None, 0.10)],
                                      (0, 0, 0), '2025', 0, 0).rows
        self.cause = [('THE BUST', 'BUILDING SLOWED'), ('COSTS', 'MATERIALS ROSE'), ('LAND AND ZONING', 'RULES AND APPROVALS'),
                      ('LARGE INVESTORS', 'RENTAL HOUSES')]

    # ---- light ------------------------------------------------------------------------------------------------------
    def look(self, t):
        if t < START + 0.23:
            return self.look_era('neutral', 'neutral', 0.0)
        if t < RATIO - 2.47:
            return self.look_era('2020', '2025', 0.6 * ramp(t, Y25 - 0.2, K940))
        if t < BUILDING + 0.13:
            return self.look_era('2020', '2020', 0.0)
        if t < RESEARCH - 0.02:
            return self.look_era('2020', '2025', ramp(t, P42 - 1.0, P42))
        if t < INVESTORS - 1.27:
            return self.look_era('neutral', 'neutral', 0.0)
        if t < NATIONALLY - 0.02:
            return self.look_era('neutral', '2025', 0.4)
        return self.look_era('1970', '2025', 0.5)

    # ---- on the glass -------------------------------------------------------------------------------------------------
    def flat(self, c, t, through):
        if t < START + 0.23:
            self.flat_causes(c, t, through)
        elif t < RATIO - 2.47:
            self.flat_bust(c, t, through)
        elif t < BUILDING + 0.13:
            self.flat_ratio(c, t, through)
        elif t < RESEARCH - 0.02:
            for era, (x, y) in LUMBER.items():
                self.gel(c, through, era, skia.Rect.MakeLTRB(x - 150, y - 80, x + 150, y + 90), 0.4)
                a = ramp(t, BUILDING, BUILDING + 0.5)
                self.card_flat(c, through, x, y + 120.0, 0.0, 120, 44, [(era, 22.0, F_CUT, INK['ink'])], seed=501 + int(era), stock=LEDGER, lift=6 * (1 - a))
        elif t < INVESTORS - 1.27:
            self.flat_lot(c, t, through)
        elif t < THERES - 0.02:
            self.flat_investors(c, t, through)
        elif t < WHERE - 0.02:
            self.flat_research(c, t, through)
        elif t < NATIONALLY - 0.02:
            self.rentals(c, through, *NAT, 25.0, cluster=1.0, title='ATLANTA, 2022  \u00b7  100 SINGLE-FAMILY RENTALS')
        elif t < CARD6:
            for era, (x, y) in STK5.items():
                self.gel(c, through, '1970' if era == '1970' else '2025', skia.Rect.MakeLTRB(x - 140, y - 90, x + 140, y + 100), 0.4)
        if t >= CARD6:
            self.chapter_card(c, through, t, CARD6, 'So what does it take', 'to get in, and to stay?', 'CHAPTER SIX', at=(0.0, 60.0, -2.0))

    def flat_causes(self, c, t, through):
        for i, (a1, a2) in enumerate(self.cause):
            ti = T0 + 0.25 + 0.35 * i
            if t < ti:
                continue
            u = eout(clamp((t - ti) / 0.45), 3.0)
            pick = ss(ramp(t, START - 0.4, START + 0.1)) if i == 0 else 0.0
            x = -420.0 + 280.0 * i
            self.card_flat(c, through, x, 20.0 - 200 * (1 - u) - 40 * pick, (i - 1.5) * 1.6, 250, 150,
                           [(a1, 24.0, F_CUT, INK['ink']), (a2, 14.0, F_LABB, (90, 80, 70))], seed=511 + i, stock=CARD,
                           lift=10 * (1 - u) + 14 * pick, y0=-14.0)
        a = ramp(t, POPULAR - 0.2, POPULAR + 0.4)
        if a > 0:
            self.card_flat(c, through, 0.0, -230.0, 0.0, 560, 70, [('CAUSES, GRADED BY THEIR EVIDENCE', 22.0, F_LABB, INK['red'])],
                           seed=519, stock=LEDGER, lift=8 * (1 - a), ledger=False)
        a = ramp(t, THINNER - 0.2, THINNER + 0.3)
        if a > 0:                                  # the grading slots under each card: not yet filled
            for i in range(4):
                x = -420.0 + 280.0 * i
                self.dashed(c, through, skia.Rect.MakeLTRB(x - 100, 120, x + 100, 170), (120, 100, 80), a, 2.0, (8.0, 6.0))

    def flat_bust(self, c, t, through):
        a = ramp(t, START + 0.2, START + 0.8)
        self.card_flat(c, through, 0.0, -340.0, 0.0, 700, 64, [('ONE PAPER HOUSE = 100,000 SINGLE-FAMILY HOMES STARTED', 19.0, F_LABB, INK['ink'])],
                       seed=521, stock=LEDGER, lift=8 * (1 - a))
        for yr, (y, n, tw) in ROWS.items():
            show = {'2005': Y05 - 0.3, '2011': Y11 - 0.3, '2025': Y25 - 0.3}[yr]
            if t < show:
                continue
            u = ramp(t, show, show + 0.4)
            self.card_flat(c, through, ROW_X0 - 100.0, y, 0.0, 100, 46, [(yr, 22.0, F_CUT, INK['2025'] if yr == '2025' else INK['ink'])],
                           seed=530 + int(yr), stock=LEDGER, lift=6 * (1 - u))
            # dashed footprints where the houses of 2005 are missing
            gap = {'2011': QUARTERS - 0.2, '2025': P45 - 0.3}.get(yr)
            if gap is not None and t > gap:
                aa = ramp(t, gap, gap + 0.6)
                for k in range(int(math.floor(n)), 17):
                    x = ROW_X0 + ROW_DX * k
                    self.dashed(c, through, skia.Rect.MakeLTRB(x - 22, y - 18, x + 22, y + 18), (110, 100, 90), aa, 1.8, (6.0, 4.0))
            # the part of a house (0.3, 0.4): a sliver of floor
            fr = n - math.floor(n)
            if fr > 0.01 and t > tw + 0.2:
                x = ROW_X0 + ROW_DX * math.floor(n)
                self.card_flat(c, through, x - 22 + 22 * fr, y, 0.0, 44 * fr, 36, (), seed=540 + int(yr), stock=(0.86, 0.82, 0.72), shadow=0.3)

    def flat_ratio(self, c, t, through):
        a = ramp(t, RATIO - 2.4, RATIO - 1.8)
        self.card_flat(c, through, GRID[0], -330.0, 0.0, 620, 84, [('A HUNDRED HOUSEHOLDS ADDED IN THE 2010s', 19.0, F_LABB, INK['ink']),
                                                                  ('A PAPER HOUSE: A NEW HOME COMPLETED FOR ONE', 15.0, F_LABB, (90, 80, 70))],
                       seed=551, stock=LEDGER, lift=8 * (1 - a), y0=-8.0)
        n = 84.0 * ss(ramp(t, DEC10, N84 + 0.3))
        ghost = ramp(t, HUNDRED - 0.3, ADDED)
        cw = 50.0
        x0, y0 = GRID[0] - 5 * cw, GRID[1] - 5 * cw
        r = craft.rect_path(x0 - 14, y0 - 14, x0 + 10 * cw + 14, y0 + 10 * cw + 14)
        craft.paper(c, self.kit, r, through, (_e(0.30), _e(0.28), _e(0.24)) if through else (0.90, 0.87, 0.80), tile=280, grain=0.5, seed=552, shadow=0.35)
        hs = skia.Path()
        gs = skia.Path()
        for k in range(100):
            i, j = k % 10, k // 10
            cx, cy = x0 + (i + 0.5) * cw, y0 + (j + 0.5) * cw
            p = skia.Path()
            p.moveTo(cx - 15, cy + 15)
            p.lineTo(cx + 15, cy + 15)
            p.lineTo(cx + 15, cy - 3)
            p.lineTo(cx, cy - 16)
            p.lineTo(cx - 15, cy - 3)
            p.close()
            if k < n - 1e-6:
                hs.addPath(p)
            elif k >= 84:
                gs.addPath(p)
        if through:
            c.drawPath(hs, fill(skia.Color4f(0.02, 0.02, 0.02, 0.85)))
        else:
            c.drawPath(hs, fill(skia.Color4f(0.80, 0.74, 0.62, 1.0)))
        if ghost > 0:
            gp = stroke(skia.Color4f(0, 0, 0, 0.7 * ghost) if through else _b4(INK['red'], 0.8 * ghost), 1.8)
            gp.setPathEffect(skia.DashPathEffect.Make([5.0, 4.0], 0))
            c.drawPath(gs, gp)
        a = ramp(t, LOWEST - 0.3, LOWEST + 0.2)
        if a > 0:
            self.card_flat(c, through, 360.0, 120.0, 1.5, 330, 56, [('THE LOWEST OF FIVE DECADES', 17.0, F_LABB, INK['red'])],
                           seed=553, stock=LEDGER, lift=8 * (1 - a))
        # the caution
        for i, (tw, lines, rgb) in enumerate(((POINTER, [('A POINTER, NOT A SHORTAGE COUNT', 20.0, F_CUT, INK['ink'])], None),
                                              (DEMOL, [('LEAVES OUT: DEMOLITIONS', 15.0, F_LABB, INK['ink'])], None),
                                              (MANUF, [('LEAVES OUT: MANUFACTURED HOMES', 15.0, F_LABB, INK['ink'])], None),
                                              (NONE_, [('PUBLISHED SHORTAGE ESTIMATES:', 14.0, F_LABB, INK['ink']),
                                                       ('NONE CLEARED OUR CHECKS', 16.0, F_CUT, INK['red'])], None))):
            if t < tw - 0.4:
                continue
            u = eout(clamp((t - (tw - 0.4)) / 0.4), 3.0)
            x, y, w, h = [(GRID[0], 300.0, 520, 62), (-170.0, 375.0, 340, 50), (230.0, 375.0, 400, 50), (400.0, 240.0, 330, 80)][i]
            self.card_flat(c, through, x + 200 * (1 - u), y, (-1.0, 1.5, -1.0, 2.0)[i], w, h, lines, seed=560 + i, stock=LEDGER, lift=8 * (1 - u),
                           y0=(-4.0 if i == 3 else None))

    def flat_lot(self, c, t, through):
        x, y = LOTC
        a = ramp(t, RESEARCH, RESEARCH + 0.5)

        def ink(c, through):
            sp = stroke(skia.Color4f(0, 0, 0, 0.55) if through else _b4((70, 90, 60), 0.8), 2.0)
            sp.setPathEffect(skia.DashPathEffect.Make([12.0, 6.0, 2.0, 6.0], 0))
            c.drawRect(skia.Rect.MakeLTRB(-190, -130, 190, 130), sp)
            p, _ = self.tp('ONE LOT', 14.0, F_LABB, 'l', 0.2)
            c.save()
            c.translate(-180, 120)
            c.drawPath(p, self.ink(through, (70, 90, 60), 0.85))
            c.restore()
        self.card_flat(c, through, x, y, -1.0, 420, 300, (), seed=571, stock=(0.80, 0.84, 0.70), lift=8 * (1 - a), after=ink)
        a = ramp(t, RULES - 0.3, RULES + 0.3)
        if a > 0:
            self.card_flat(c, through, x, y - 210.0, 0.0, 420, 70, [('RULE: HOW MANY HOMES', 17.0, F_LABB, INK['ink']), ('CAN GO ON A LOT', 17.0, F_LABB, INK['ink'])],
                           seed=572, stock=LEDGER, lift=8 * (1 - a), y0=-6.0)
        for i in range(3):                         # forms, pending
            ti = APPROVALS - 0.3 + 0.35 * i
            if t < ti:
                continue
            u = eout(clamp((t - ti) / 0.4), 3.0)

            def stamp(c, through, i=i):
                p, _ = self.tp('PENDING', 22.0, F_CUT, 'c', 0.1)
                c.save()
                c.rotate(-8.0)
                c.translate(0, 30)
                c.drawPath(p, fill(skia.Color4f(0, 0, 0, 0.6)) if through else craft.ink_paint(_b4(INK['red'], 0.85), 30.0))
                c.restore()
            self.card_flat(c, through, 300.0 + 14 * i + 200 * (1 - u), -80.0 + 18 * i, -6.0 + 5 * i, 230, 160,
                           [('APPLICATION', 14.0, F_LABB, (60, 56, 52))], seed=575 + i, stock=(0.94, 0.94, 0.90), lift=8 * (1 - u), after=stamp)
        # the folding rule, with no numbers
        a = ramp(t, NEITHER - 0.3, MEASURE)
        if a > 0:
            def ticks(c, through):
                tp = stroke(skia.Color4f(0, 0, 0, 0.6) if through else _b4((60, 50, 30), 0.8), 1.4)
                for k in range(1, 60):
                    xx = -330 + k * 11.0
                    c.drawLine(xx, -22, xx, -22 + (14 if k % 5 == 0 else 7), tp)
                for k in range(1, 6):
                    c.drawCircle(-330 + k * 110.0, 6, 3.0, fill(skia.Color4f(0, 0, 0, 0.5) if through else _b4((120, 100, 60), 0.9)))
            self.card_flat(c, through, 0.0 + 300 * (1 - a), 210.0, 0.0, 660, 52, (), seed=578, stock=(0.92, 0.84, 0.56), lift=6 * (1 - a), after=ticks)
            b = ramp(t, MEASURE - 0.2, MEASURE + 0.3)
            if b > 0:
                self.card_flat(c, through, 0.0, 285.0, -1.0, 520, 54, [('NO NATIONAL MEASURE WE CAN RELY ON', 19.0, F_LABB, INK['red'])],
                               seed=579, stock=LEDGER, lift=8 * (1 - b))

    def rentals(self, c, through, x, y, marked, cluster=0.0, title=None, hatch=0.0, ghost_rect=0.0, cw=44.0, seed=0):
        """A sheet of a hundred small rental houses; `marked` of them (teal roofs) are owned by large investors.
        cluster 0: spread through the sheet; 1: gathered in its corner. hatch: houses beyond `marked` hatched (a range)."""
        x0, y0 = x - 5 * cw, y - 5 * cw
        r = craft.rect_path(x0 - 14, y0 - 14, x0 + 10 * cw + 14, y0 + 10 * cw + 14)
        craft.paper(c, self.kit, r, through, (_e(0.30), _e(0.28), _e(0.24)) if through else (0.90, 0.87, 0.80), tile=280, grain=0.5, seed=581 + seed, shadow=0.35)
        order = np.random.default_rng(11).permutation(100)
        n = int(math.floor(marked + 1e-6))
        nh = int(math.floor(hatch + 1e-6))
        plain, mark, hat = skia.Path(), skia.Path(), skia.Path()
        for k in range(100):
            i, j = k % 10, k // 10
            cx, cy = x0 + (i + 0.5) * cw, y0 + (j + 0.5) * cw
            p = skia.Path()
            p.moveTo(cx - 13, cy + 13)
            p.lineTo(cx + 13, cy + 13)
            p.lineTo(cx + 13, cy - 2)
            p.lineTo(cx, cy - 14)
            p.lineTo(cx - 13, cy - 2)
            p.close()
            spread_rank = int(np.where(order == k)[0][0])
            corner_rank = k
            rank = spread_rank if cluster < 0.5 else corner_rank
            if rank < n:
                mark.addPath(p)
            elif rank < n + nh:
                hat.addPath(p)
            else:
                plain.addPath(p)
        if through:
            c.drawPath(plain, fill(skia.Color4f(0.02, 0.02, 0.02, 0.8)))
            c.drawPath(hat, fill(skia.Color4f(0.02, 0.02, 0.02, 0.8)))
            c.drawPath(mark, fill(skia.Color4f(*[0.9 * v for v in GEL['2025']], 1.0)))
        else:
            c.drawPath(plain, fill(skia.Color4f(0.78, 0.74, 0.66, 1.0)))
            c.drawPath(hat, fill(skia.Color4f(0.50, 0.70, 0.68, 1.0)))
            c.drawPath(mark, fill(skia.Color4f(0.10, 0.52, 0.52, 1.0)))
        if title:
            p, _ = self.tp(title, 15.0, F_LABB, 'c', 0.12)
            c.save()
            c.translate(x, y0 - 30)
            c.drawPath(p, self.ink(through, (50, 46, 42), 0.9))
            c.restore()
        if ghost_rect > 0:
            self.dashed(c, through, skia.Rect.MakeLTRB(x0 - 24, y0 - 50, x0 + 10 * cw + 24, y0 + 10 * cw + 24), INK['red'], ghost_rect, 2.6, (12.0, 8.0))

    def flat_investors(self, c, t, through):
        if t < JUNE - 0.3:
            # the GAO record, typed
            a = ramp(t, INVESTORS - 1.2, INVESTORS - 0.6)
            lines = [('GOVERNMENT ACCOUNTABILITY OFFICE', 17.0, F_LABB, INK['ink'])]
            if t > NONE2 - 0.3:
                lines += [('LATE 2011', 30.0, F_CUT, INK['ink']), ('NO INVESTOR OWNED MORE', 17.0, F_LABB, INK['ink']), ('THAN 1,000 HOMES', 17.0, F_LABB, INK['ink'])]
            self.card_flat(c, through, 230.0, -130.0, 1.0, 480, 250, lines, seed=591, stock=LEDGER, lift=8 * (1 - a), ledger=True)
            a = ramp(t, BULK - 0.1, BULK + 0.3)
            if a > 0:                              # the band round the bundle of houses
                c.drawRect(skia.Rect.MakeLTRB(28, 186, 302, 200), fill(skia.Color4f(0, 0, 0, 0.6 * a) if through else _b4((170, 120, 60), 0.9 * a)))
                p, _ = self.tp('BOUGHT IN BULK', 16.0, F_LABB, 'c', 0.16)
                c.save()
                c.translate(175.0, 80.0)
                c.drawPath(p, self.ink(through, (60, 54, 46), 0.9 * a))
                c.restore()
            return
        if t < CLUSTER - 0.2:
            self.rentals(c, through, *NAT, 3.0 * ss(ramp(t, P3 - 1.0, P3 + 0.2)), cluster=0.0, title='100 SINGLE-FAMILY RENTALS, NATIONALLY')
            return
        if t < ATLANTA - 0.2:
            self.rentals(c, through, *NAT, 3.0, cluster=1.0, title='100 SINGLE-FAMILY RENTALS, NATIONALLY')
            return
        if t < SIX - 0.5:
            self.rentals(c, through, *NAT, lerp(3.0, 25.0, ss(ramp(t, QUARTER - 1.0, QUARTER + 0.3))), cluster=1.0,
                         title='ATLANTA, 2022  \u00b7  100 SINGLE-FAMILY RENTALS', ghost_rect=ramp(t, OVER - 1.0, OVER - 0.4))
            a = ramp(t, OVER - 0.8, OVER - 0.2)
            if a > 0:
                self.card_flat(c, through, 290.0, 190.0, 1.5, 420, 56, [('GAO CAUTIONS: MAY BE OVERSTATED', 18.0, F_LABB, INK['red'])],
                               seed=621, stock=LEDGER, lift=8 * (1 - a))
            return
        # six metro areas, 2024: rentals against all single-family homes
        a = ramp(t, SIX - 0.4, SIX + 0.3)
        self.card_flat(c, through, 0.0, -330.0, 0.0, 600, 64, [('SIX METRO AREAS GAO EXAMINED, 2024', 19.0, F_LABB, INK['ink'])],
                       seed=631, stock=LEDGER, lift=8 * (1 - a))
        h = ramp(t, FOUR - 0.3, P22 + 0.3)
        self.rentals(c, through, -270.0, 0.0, 4.0 * ramp(t, FOUR - 0.6, FOUR), cluster=1.0, hatch=18.0 * h, title='SINGLE-FAMILY RENTALS', cw=40.0, seed=1)
        self.rentals(c, through, 270.0, 0.0, 3.0 * ramp(t, NOMORE - 0.2, P3B + 0.1), cluster=1.0, title='ALL SINGLE-FAMILY HOMES', cw=40.0, seed=2)
        a = ramp(t, FELL - 0.3, FELL + 0.3)
        if a > 0:
            self.card_flat(c, through, 0.0, 420.0, -1.0, 460, 54, [('THEIR HOLDINGS FELL THAT YEAR', 19.0, F_LABB, INK['2025'])],
                           seed=632, stock=LEDGER, lift=8 * (1 - a))

    def flat_research(self, c, t, through):
        a = ramp(t, THERES - 0.2, THERES + 0.4)
        self.card_flat(c, through, 0.0, -300.0, 0.0, 520, 64, [('THE RESEARCH GAO REVIEWED', 20.0, F_LABB, INK['ink'])], seed=641, stock=LEDGER,
                       lift=8 * (1 - a))
        for i, (tw, lines, x, d) in enumerate(((CONTRIB - 0.3, [('MAY HAVE CONTRIBUTED TO', 17.0, F_LABB, INK['ink']), ('HIGHER PRICES AND RENTS', 17.0, F_LABB, INK['ink']),
                                                               ('AFTER THE CRISIS', 17.0, F_LABB, INK['ink'])], -240.0, -2.0),
                                              (STABIL - 0.5, [('ALSO HELPED STABILIZE', 17.0, F_LABB, INK['ink']), ('SOME STRUGGLING', 17.0, F_LABB, INK['ink']),
                                                              ('NEIGHBORHOODS', 17.0, F_LABB, INK['ink'])], 240.0, 2.0))):
            if t < tw:
                continue
            u = eout(clamp((t - tw) / 0.45), 3.0)
            ex = []
            if i == 0 and t > CONCEN - 0.4:
                ex = [('MOSTLY WHERE THEY CONCENTRATED', 14.0, F_LABB, INK['red'])]
            self.card_flat(c, through, x + 300 * (1 - u) * (1 if i else -1), -60.0, d, 400, 240, lines + ex, seed=642 + i, stock=CARD, lift=10 * (1 - u))
        a = ramp(t, NOTMEAS - 0.2, NOTMEAS + 0.4)
        if a > 0:
            def dash(c, through, a=a):
                self.dashed(c, through, skia.Rect.MakeLTRB(-280, -40, 280, 40), INK['red'], a, 2.4, (10.0, 7.0))
            self.card_flat(c, through, 0.0, 200.0, 0.0, 580, 96, [('THEIR EFFECT ON AFFORDABILITY', 17.0, F_LABB, INK['ink']),
                                                                ('IN THE 2020s: NOT MEASURED', 20.0, F_CUT, INK['red'])],
                           seed=645, stock=LEDGER, lift=8 * (1 - a), after=dash, y0=-8.0)

    # ---- standing ------------------------------------------------------------------------------------------------------
    def items(self, cam, t):
        out = [tb.item(cam, t) for tb in self.tabs]
        if START + 0.23 <= t < RATIO - 2.47:
            for yr, (y, n, tw) in ROWS.items():
                k_full = int(math.floor(n))
                dur = 1.4 if yr == '2005' else 0.9
                for k in range(k_full):
                    tk = tw - dur + dur * k / max(1, k_full - 1)
                    if t < tk - 0.25:
                        break
                    z = 120.0 * (1 - eout(clamp((t - (tk - 0.25)) / 0.25), 2.0))
                    alb_ = (0.30, 0.50, 0.50) if yr == '2025' else ((0.80, 0.56, 0.34) if yr == '2011' else (0.86, 0.80, 0.68))
                    out.append(house_z(cam, ROW_X0 + ROW_DX * k, y, 44.0, self.kit, z0=z, albedo=alb_))
        elif BUILDING + 0.13 <= t < RESEARCH - 0.02:
            out += self.lumber(cam, t)
            out.append(self.house(cam, 250.0, -170.0, 200.0, albedo=(0.86, 0.80, 0.68) if t < STALL - 0.4 else (0.62, 0.60, 0.58)))
            out.append(self.gauge(cam, t))
            out.append(self.buyer(cam, 120.0, -60.0, 8.0, 170.0, 0.0, 1))
        elif INVESTORS - 1.27 <= t < JUNE - 0.3:
            g = ss(ramp(t, FORECL - 0.2, BULK))     # distressed homes bought in bulk: twelve houses swept together
            for k in range(12):
                tk = FORECL - 0.8 + 0.06 * k
                if t < tk:
                    continue
                rng = np.random.default_rng(600 + k)
                sx, sy = rng.uniform(-540, 180), rng.uniform(140, 330)
                tx, ty = 60 + (k % 6) * 46, 160 + (k // 6) * 60
                drop = 120.0 * (1 - eout(clamp((t - tk) / 0.3), 2.0))
                out.append(house_z(cam, lerp(sx, tx, g), lerp(sy, ty, g), 36.0, self.kit, z0=drop, albedo=(0.62, 0.60, 0.56)))
        elif INVESTORS - 1.27 > t >= RESEARCH - 0.02:
            x, y = LOTC
            for k in range(4):                     # four homes tried on the lot; the rule leaves one
                ti = RULES - 0.4 + 0.2 * k
                if t < ti:
                    continue
                gone = ss(ramp(t, LOT - 0.4 + 0.15 * k, LOT + 0.3 + 0.15 * k)) if k else 0.0
                if gone > 0.98:
                    continue
                hx, hy = x - 110 + (k % 2) * 220, y - 60 + (k // 2) * 120
                if k == 0:
                    hx, hy = x, y
                drop = 120.0 * (1 - eout(clamp((t - ti) / 0.3), 2.0))
                out.append(house_z(cam, hx, hy, 90.0, self.kit, z0=drop + 260.0 * gone))
        elif NATIONALLY - 0.02 <= t < CARD6:
            out.append(heading(self, cam, 10.0, -500.0, 1.0))
            out += stack_seq(self, cam, *STK5['1970'], [(2.7, 0.0)], t, seed=61)
            out += stack_seq(self, cam, *STK5['2008'], [(4.6, YRS46)], t, seed=62)
        return out

    def lumber(self, cam, t):
        out = []
        size = (230.0, 96.0, 30.0)
        for era, boards, tw in (('2020', 5.0, BUILDING + 0.6), ('2025', 7.1, P42 + 0.2)):
            x, y = LUMBER[era]
            n = int(math.ceil(boards - 1e-6))
            z = 0.0
            for k in range(n):
                frac = min(1.0, boards - k)
                tk = tw - 0.22 * (n - 1 - k)
                if t < tk - 0.25:
                    break
                fall = 140.0 * (1 - ein(clamp((t - (tk - 0.25)) / 0.25), 2.2))
                rng = np.random.default_rng(700 + k + (50 if era == '2025' else 0))
                out.append(self.bundle(cam, x + rng.uniform(-5, 5), y + rng.uniform(-3, 3), z + fall, frac, rng.uniform(-3, 3), k, size=size, wood=True))
                z += size[2] * frac
        return out

    def gauge(self, cam, t):
        """A standing card behind the house: what buyers can pay (fixed) and the builder's break-even (rising)."""
        x, y = GAUGE
        w, h = 270.0, 380.0
        be = lerp(150.0, 270.0, ss(ramp(t, RAISE - 0.3, EVEN + 0.2)))
        bp = 210.0
        a_be = ramp(t, RAISE - 1.2, RAISE - 0.6)
        a_bp = ramp(t, CANTPAY - 0.8, CANTPAY - 0.2)
        lab_be = self.tp('BREAK-EVEN', 26.0, F_CUT, 'c', 0.08)[0]
        lab_bp = self.tp('WHAT BUYERS CAN PAY', 14.5, F_LABB, 'c', 0.04)[0]

        def ink_fn(c, rgb):
            if a_bp > 0:
                yy = h - bp
                c.drawLine(14, yy, w - 14, yy, stroke(lin4(*(np.asarray((0.05, 0.30, 0.30)) * rgb), a_bp), 4.0))
                c.save()
                c.translate(w / 2, yy + 28)
                c.drawPath(lab_bp, fill(lin4(*(np.asarray((0.05, 0.30, 0.30)) * rgb * 1.2), a_bp)))
                c.restore()
            if a_be > 0:
                yy = h - be
                c.drawLine(14, yy, w - 14, yy, stroke(lin4(*(np.asarray((0.55, 0.10, 0.05)) * rgb), a_be), 4.0))
                c.save()
                c.translate(w / 2, yy - 10)
                c.drawPath(lab_be, fill(lin4(*(np.asarray((0.55, 0.10, 0.05)) * rgb * 1.2), a_be)))
                c.restore()
        alb_ = tuple(v * 0.96 for v in CARD)
        return LT.card_item(cam, self.kit, (x, y), 0.0, w, h, craft.rect_path(0, 0, w, h, 4.0), alb_, lean=8.0, ink_fn=ink_fn)
