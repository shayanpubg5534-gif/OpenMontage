"""Chapter 6, getting in and staying in (859.99 to 966.5 s): the clock, the door, the bill, the walls, and the two tapes.

    859.99  the clock: 5.4 (1970), 7.2 (1981), 9.5 (2025), each left as an outline
    872.46  the down payment opens the door; behind it the monthly bill for 2025 (about $2,500: principal, interest,
            property tax, insurance; 2023 ratios from the American Housing Survey), about 35 of 100 coupons; repairs,
            utilities and fees left outside, dashed
    903.35  the barrier moved: the two walls change from 1981 to 2025; for one income the wall to get in reaches 11.5
    930.90  two incomes: 2.9 years in 1987 and in 2025
    938.05  the clock assumes prices wait while you save; they didn't
    944.32  two tapes from 1970: income about tenfold, price almost 18 times; 18 against 10
    962.28  the clock again, 5.4 turning into 9.5; the lamp goes out
"""
import math

import numpy as np
import skia

from stage import (Stage, wt, ramp, ss, eout, ein, clamp, lerp, F_CUT, F_FIG, F_LABB, DOT, INK, GEL, CARD, LEDGER,
                   fill, stroke, lin4, _e, _b4, craft, LT, alb, wall_item, clock_flat, heading, stack_tab, stack_seq)

T0, T1 = 859.99, 966.50
C54 = wt('5.4', 861)
C72 = wt('7.2', 864.8)
C95 = wt('nine', 868.5)
DOOR0 = wt('And', 872.3)
DOOR = wt('door.', 874.9)
ESTIMATE = wt('estimate', 876)
MONTHLY = wt('monthly', 877.7)
DOWN20 = wt('20%', 881)
D2500 = wt('$2,500', 883)
PRINC = wt('principal,', 884.9)
INTER = wt('interest,', 885.8)
PTAX = wt('property', 886.9)
INSUR = wt('insurance,', 887.9)
USING = wt('using', 888.5)
AHS = wt('American', 893.7)
P35 = wt('35%', 896.2)
REPAIRS = wt('repairs,', 899.9)
UTIL = wt('utilities', 900.9)
FEES = wt('fees.', 902.0)
BARRIER = wt('barrier', 903.3)
Y81 = wt('1981,', 905.6)
LESS = wt('less', 909.1)
Y25 = wt('2025,', 910.9)
LONGER = wt('longer,', 913.8)
PULLED = wt('pulled', 916.2)
SINGLE = wt('single', 919.1)
DOUBLE = wt('double', 921.2)
Y21 = wt('2021', 921.9)
HIGHEST = wt('highest', 925.8)
ONEINC = wt('one-income', 926.6)
REGIONS = wt('regions.', 929.5)
TWOINC = wt('two-income', 931.1)
BARELY = wt('barely', 934.4)
YEARS40 = wt('years.', 936.7)
GENEROUS = wt('generous', 938.6)
ASSUMES = wt('assumes', 940.5)
WAIT = wt('wait', 942.7)
DIDNT = wt("didn't.", 944.4)
BETWEEN = wt('Between', 945.7)
Y70 = wt('1970', 946)
Y2025 = wt('2025,', 947.9)
TENFOLD = wt('tenfold.', 953)
PRICE = wt('price', 954.5)
X18 = wt('18', 957.6)
OVER = wt('over.', 958.5)
GAP = wt('gap,', 959.8)
AGAINST = wt('against', 960.6)
TURNED = wt('turned', 962.2)
NINE = wt('nine', 964.3)
HALF = wt('half.', 965.0)

UNIT = 40.0                     # 1970's level on the tapes
TAPE_X0 = -480.0


def _cams():
    k = []
    # the clock from above (as in chapter 2)
    k += [(T0, (-240.0, 480.0, 860.0), (40.0, -20.0, 0.0), 0.78),
          (C95 + 1.2, (-200.0, 470.0, 820.0), (40.0, -20.0, 0.0), 0.80),
          (DOOR0 - 0.05, (-199.0, 469.0, 819.0), (40.0, -20.0, 0.0), 0.80)]
    # cut: the door, low; it opens and the camera goes through to the bill on the glass beyond
    k += [(DOOR0 - 0.02, (0.0, 640.0, 200.0), (0.0, -120.0, 150.0), 0.92),
          (DOOR + 0.2, (0.0, 560.0, 210.0), (0.0, -160.0, 140.0), 0.96),
          (ESTIMATE + 0.2, (0.0, 300.0, 520.0), (0.0, -330.0, 0.0), 0.90),
          (D2500 + 1.0, (-80.0, 260.0, 600.0), (-80.0, -300.0, 0.0), 0.92),
          (AHS + 0.6, (0.0, 320.0, 760.0), (40.0, -300.0, 0.0), 0.85),
          (FEES + 0.8, (60.0, 330.0, 790.0), (60.0, -280.0, 0.0), 0.84),
          (BARRIER - 0.65, (61.0, 329.0, 789.0), (60.0, -280.0, 0.0), 0.84)]
    # cut: the two walls, low and frontal
    k += [(BARRIER - 0.62, (40.0, 820.0, 280.0), (0.0, -60.0, 140.0), 0.86),
          (DOUBLE + 0.6, (0.0, 800.0, 290.0), (-20.0, -60.0, 150.0), 0.87),
          (ONEINC + 0.4, (-40.0, 790.0, 320.0), (-70.0, -60.0, 175.0), 0.87),
          (TWOINC - 0.25, (-41.0, 789.0, 321.0), (-70.0, -60.0, 175.0), 0.87)]
    # cut: the couple's two stacks
    k += [(TWOINC - 0.22, (-120.0, 700.0, 380.0), (-180.0, -290.0, 150.0), 0.92),
          (YEARS40 + 1.0, (-140.0, 680.0, 370.0), (-200.0, -290.0, 150.0), 0.93),
          (GENEROUS - 0.4, (-141.0, 679.0, 369.0), (-200.0, -290.0, 150.0), 0.93)]
    # cut: the clock and the price that waits
    k += [(GENEROUS - 0.37, (-80.0, 620.0, 700.0), (120.0, -40.0, 60.0), 0.84),
          (DIDNT + 0.6, (-60.0, 660.0, 700.0), (80.0, -50.0, 60.0), 0.84),
          (BETWEEN - 0.25, (-59.0, 661.0, 699.0), (80.0, -50.0, 60.0), 0.84)]
    # cut: the tapes, along them as they run out
    k += [(BETWEEN - 0.22, (-300.0, 520.0, 620.0), (-280.0, 0.0, 0.0), 0.92),
          (TENFOLD + 0.4, (-120.0, 560.0, 680.0), (-120.0, 0.0, 0.0), 0.90),
          (OVER + 0.3, (0.0, 640.0, 800.0), (0.0, 10.0, 0.0), 0.84),
          (TURNED - 0.25, (0.0, 630.0, 790.0), (0.0, 10.0, 0.0), 0.84)]
    # cut: the clock, the last sweep; the lamp goes out
    k += [(TURNED - 0.22, (-200.0, 470.0, 820.0), (40.0, -20.0, 0.0), 0.80),
          (T1, (-150.0, 430.0, 760.0), (30.0, -20.0, 0.0), 0.83)]
    return k


WALL_X = {'in': -200.0, 'stay': 200.0}
STK6 = {'1987': (-330.0, -280.0), '2025': (-110.0, -280.0)}


class Scene(Stage):
    RANGE = (T0, T1)
    KEYS = _cams()

    def __init__(self, W=1920, H=1080):
        super().__init__(W, H)
        T = self.two
        self.tabs = [
            self.tab([('5.4' + DOT + '1970', 46.0, F_CUT, 800, 0.08)], (360.0, 30.0, 0.0), '1970', C54 - 0.5, C54 + 0.2, lean=40.0, gone=DOOR0 - 0.02),
            self.tab([('7.2' + DOT + '1981', 46.0, F_CUT, 800, 0.08)], (360.0, 150.0, 0.0), '1981', C72 - 0.5, C72 + 0.1, lean=40.0, gone=DOOR0 - 0.02),
            self.tab([('9.5' + DOT + '2025', 46.0, F_CUT, 800, 0.08)], (360.0, 270.0, 0.0), '2025', C95 - 0.4, C95 + 0.4, lean=40.0, gone=DOOR0 - 0.02),
            # the walls
            self.tab(T('7.2 YEARS', 'MONEY TO GET IN' + DOT + '1981', 30.0, 12.0), (WALL_X['in'], 70.0, 0.0), '1981', BARRIER - 0.62, Y81, lean=26.0, gone=Y25 - 0.3, paper=True),
            self.tab(T('41% OF INCOME', 'PAYMENT TO STAY IN' + DOT + '1981', 30.0, 12.0), (WALL_X['stay'], 70.0, 0.0), '1981', BARRIER - 0.62, Y81 + 0.2, lean=26.0, gone=Y25 - 0.3, paper=True),
            self.tab(T('9.5 YEARS', 'MONEY TO GET IN' + DOT + '2025', 30.0, 12.0), (WALL_X['in'], 70.0, 0.0), '2025', LONGER - 0.5, LONGER, lean=26.0, gone=ONEINC - 0.5, paper=True),
            self.tab(T('28% OF INCOME', 'PAYMENT TO STAY IN' + DOT + '2025', 30.0, 12.0), (WALL_X['stay'], 70.0, 0.0), '2025', Y25 - 0.3, LESS + 1.9, lean=26.0, gone=DOUBLE - 0.7, paper=True),
            self.tab(T('ABOUT DOUBLE', 'RATES' + DOT + 'AGAINST THE 2021 LOW', 26.0, 11.0), (WALL_X['stay'], 70.0, 0.0), '2025', DOUBLE - 0.5, DOUBLE + 0.1, lean=26.0, gone=TWOINC - 0.22),
            self.tab(T('11.5 YEARS', 'TO GET IN ON ONE INCOME' + DOT + '2025', 30.0, 12.0), (WALL_X['in'], 70.0, 0.0), '2025', ONEINC - 0.4, ONEINC + 0.4, lean=26.0, gone=TWOINC - 0.22, paper=True),
            # two incomes
            stack_tab(self, 2.9, '1987', *STK6['1987'], TWOINC - 0.22, TWOINC + 0.1, GENEROUS - 0.37, label='ABOUT 2.9 YEARS'),
            stack_tab(self, 2.9, '2025', *STK6['2025'], TWOINC - 0.22, TWOINC + 0.3, GENEROUS - 0.37, label='STILL 2.9'),
            self.tab([('TWO EARNERS', 22.0, F_CUT, 800, 0.08)], (-220.0, -40.0, 0.0), '1987', TWOINC - 0.22, TWOINC + 0.2, lean=30.0, paper=True, gone=GENEROUS - 0.37),
            # the tapes
            self.tab(T('ABOUT 10\u00d7', 'MEDIAN HOUSEHOLD INCOME' + DOT + '1970 TO 2025', 34.0, 11.0), (TAPE_X0 + 10 * UNIT + 110.0, -100.0, 0.0), '1970', TENFOLD - 0.5, TENFOLD + 0.1, lean=34.0, gone=TURNED - 0.22),
            self.tab(T('ALMOST 18\u00d7', 'MEDIAN NEW-HOME PRICE' + DOT + '1970 TO 2025', 34.0, 11.0), (TAPE_X0 + 18 * UNIT - 60.0, 210.0, 0.0), '2025', X18 - 0.4, X18 + 0.2, lean=34.0, gone=TURNED - 0.22),
        ]

    # ---- light ------------------------------------------------------------------------------------------------------
    def look(self, t):
        if t < DOOR0 - 0.02:
            if t < C72 - 0.3:
                return self.look_era('neutral', '1970', ramp(t, C54 - 0.8, C54))
            if t < C95 - 0.3:
                return self.look_era('1970', '1981', ramp(t, C72 - 0.3, C72 + 0.3))
            return self.look_era('1981', '2025', ramp(t, C95 - 0.3, C95 + 0.4))
        if t < BARRIER - 0.62:
            return self.look_era('2025', '2025', 0.0)
        if t < TWOINC - 0.22:
            return self.look_era('1981', '2025', ramp(t, Y25 - 0.4, LONGER))
        if t < GENEROUS - 0.37:
            return self.look_era('1987', '2025', 0.5)
        if t < BETWEEN - 0.22:
            return self.look_era('neutral', 'neutral', 0.0)
        if t < TURNED - 0.22:
            return self.look_era('1970', '2025', ramp(t, PRICE - 0.4, X18))
        dark = 1.0 - 0.96 * ss(ramp(t, HALF + 0.05, T1 - 0.1))
        return self.look_era('2025', '2025', 0.0, dark=dark)

    # ---- on the glass -------------------------------------------------------------------------------------------------
    def clock_years(self, t):
        y = 5.4 * ss(ramp(t, T0, C54 + 0.1))
        y = lerp(y, 7.2, ss(ramp(t, C72 - 0.3, C72 + 0.3)))
        return lerp(y, 9.5, ss(ramp(t, C95 - 0.2, C95 + 0.6)))

    def flat(self, c, t, through):
        if t < DOOR0 - 0.02:
            y = self.clock_years(t)
            era = '1970' if t < C72 - 0.3 else ('1981' if t < C95 - 0.2 else '2025')
            ghosts = []
            if t > C72 - 0.3:
                ghosts.append((5.4, (1.0, 0.80, 0.24)))
            if t > C95 - 0.2:
                ghosts.append((7.2, (1.0, 0.50, 0.12)))
            clock_flat(self, c, t, through, y, era, ghosts)
        elif t < BARRIER - 0.62:
            self.flat_bill(c, t, through)
        elif t < TWOINC - 0.22:
            pass
        elif t < GENEROUS - 0.37:
            for k, era in (('1987', '1987'), ('2025', '2025')):
                x, y = STK6[k]
                self.gel(c, through, era, skia.Rect.MakeLTRB(x - 140, y - 90, x + 140, y + 100), 0.4)
        elif t < BETWEEN - 0.22:
            sv = lerp(0.0, 9.5, ramp(t, GENEROUS - 0.4, BETWEEN - 0.3))
            clock_flat(self, c, t, through, sv, '2025')
        elif t < TURNED - 0.22:
            self.flat_tapes(c, t, through)
        else:
            y = lerp(5.4, 9.5, ss(ramp(t, TURNED + 0.2, HALF)))
            clock_flat(self, c, t, through, y, '2025', [(5.4, (1.0, 0.80, 0.24))])

    def flat_bill(self, c, t, through):
        # the bill, on the glass beyond the door
        a = ramp(t, DOOR - 0.5, DOOR + 0.1)          # it lies behind the door, so the door opens onto it
        if a <= 0:
            return
        x, y = -80.0, -330.0
        lines = [('MONTHLY COST  \u00b7  2025', 20.0, F_CUT, INK['ink']), ('MEDIAN NEW HOME, 20% DOWN', 13.0, F_LABB, (90, 80, 70))]
        items = [(PRINC, 'PRINCIPAL'), (INTER, 'INTEREST'), (PTAX, 'PROPERTY TAX'), (INSUR, 'INSURANCE')]

        def ink(c, through):
            yy = -40.0
            for tw, s in items:
                if t < tw - 0.3:
                    break
                p, _ = self.tp(s, 15.0, F_LABB, 'l', 0.12)
                c.save()
                c.translate(-150, yy)
                c.drawPath(p, self.ink(through, INK['ink'], 0.9))
                c.restore()
                c.drawLine(40, yy + 3, 150, yy + 3, stroke(skia.Color4f(0, 0, 0, 0.3) if through else _b4((90, 80, 70), 0.5), 1.0))
                yy += 30.0
            if t > D2500 - 0.3:
                c.drawLine(-150, 92, 150, 92, stroke(skia.Color4f(0, 0, 0, 0.5) if through else _b4((40, 36, 32), 0.8), 1.6))
                p, _ = self.tp('ABOUT $2,500', 34.0, F_CUT, 'c', 0.04)
                c.save()
                c.translate(0, 134)
                c.drawPath(p, self.ink(through, INK['2025'], 0.95))
                c.restore()
            if t > USING - 0.2:
                for i, s in enumerate(('TAX AND INSURANCE: 2023 RATIOS,', 'AMERICAN HOUSING SURVEY')):
                    p, _ = self.tp(s, 10.5, F_LABB, 'c', 0.10)
                    c.save()
                    c.translate(0, 162 + 15 * i)
                    c.drawPath(p, self.ink(through, (90, 80, 70), 0.85))
                    c.restore()
        self.card_flat(c, through, x + 200 * (1 - a), y, -1.0, 360, 420, lines, seed=811, stock=LEDGER, lift=10 * (1 - a), after=ink, ledger=True)
        # its share of a year's income
        b = ramp(t, P35 - 1.2, P35 + 0.3)
        if t > AHS - 0.5:
            n = 35.0 * ss(b)
            self.coupons(c, through, 330.0, -300.0, 0.0, 10, 10, n, '2025', cell=(36.0, 26.0))
            for j, s_ in enumerate(('ONE YEAR OF MEDIAN HOUSEHOLD', 'INCOME = 100 SQUARES')):   # the legend under the number
                p, _ = self.tp(s_, 13.0, F_LABB, 'c', 0.08)
                c.save()
                c.translate(330.0, -300.0 + 214.0 + 20.0 * j)
                c.drawPath(p, self.ink(through, (60, 54, 46), 0.9))
                c.restore()
            if t > P35 - 0.2:
                p, _ = self.tp('ABOUT 35%', 40.0, F_CUT, 'c', 0.04)
                c.save()
                c.translate(330.0, -300.0 + 180.0)
                c.drawPath(p, self.ink(through, INK['2025'], 0.95 * ramp(t, P35 - 0.2, P35 + 0.2)))
                c.restore()
        for i, (tw, s) in enumerate(((REPAIRS, 'REPAIRS'), (UTIL, 'UTILITIES'), (FEES, 'FEES'))):
            if t < tw - 0.3:
                continue
            u = eout(clamp((t - (tw - 0.3)) / 0.4), 3.0)

            def dash(c, through):
                self.dashed(c, through, skia.Rect.MakeLTRB(-80, -22, 80, 22), (120, 100, 80), 0.9, 2.0, (8.0, 6.0))
            self.card_flat(c, through, -240.0 + 190.0 * i, -40.0 + 60 * (1 - u), (i - 1) * 3.0, 170, 50, [(s, 16.0, F_LABB, (110, 100, 90))],
                           seed=820 + i, stock=(0.93, 0.92, 0.88), lift=6 * (1 - u), after=dash, shadow=0.25)
        a = ramp(t, REPAIRS - 0.8, REPAIRS - 0.3)
        if a > 0:
            p, _ = self.tp('NOT INCLUDED', 14.0, F_LABB, 'c', 0.2)
            c.save()
            c.translate(-50.0, 20.0)
            c.drawPath(p, self.ink(through, INK['red'], 0.85 * a))
            c.restore()

    def flat_tapes(self, c, t, through):
        a = ramp(t, BETWEEN - 0.2, BETWEEN + 0.4)
        self.card_flat(c, through, -120.0, -260.0, 0.0, 600, 60, [('1970 = THE FIRST STEP ON EACH TAPE', 17.0, F_LABB, INK['ink'])],
                       seed=851, stock=LEDGER, lift=8 * (1 - a))
        for i, (y, mult, t0, t1, stock, lab, era) in enumerate(((-160.0, 10.0, TENFOLD - 1.2, TENFOLD + 0.1, (0.90, 0.84, 0.60), 'INCOME', '1970'),
                                                               (150.0, 17.8, X18 - 1.3, OVER, (0.70, 0.86, 0.84), 'PRICE', '2025'))):
            show = ramp(t, Y70 - 0.3 + 0.3 * i, Y70 + 0.3 + 0.3 * i)
            if show <= 0:
                continue
            L = UNIT * lerp(1.0, mult, ss(ramp(t, t0, t1)))
            glow = ramp(t, AGAINST - 0.4, AGAINST + 0.2)

            def ink(c, through, L=L, lab=lab):
                tp = stroke(skia.Color4f(0, 0, 0, 0.5) if through else _b4((40, 36, 32), 0.7), 1.2)
                for k in range(int(L / UNIT) + 1):
                    xx = -L / 2 + k * UNIT
                    c.drawLine(xx, -26, xx, -12, tp)
                p, _ = self.tp(lab, 15.0, F_LABB, 'l', 0.2)
                c.save()
                c.translate(-L / 2 + 8, 18)
                c.drawPath(p, self.ink(through, (40, 36, 32), 0.85))
                c.restore()
            self.card_flat(c, through, TAPE_X0 + L / 2, y, 0.0, L, 64, (), seed=852 + i, stock=stock, after=ink, shadow=0.3, lift=4 * (1 - show))
            if glow > 0:
                self.gel(c, through, era, skia.Rect.MakeLTRB(TAPE_X0, y - 50, TAPE_X0 + L, y + 50), glow * 0.6, blur=30.0, oval=False)
        a = ramp(t, AGAINST - 0.2, AGAINST + 0.3)
        if a > 0:
            p, _ = self.tp('18 AGAINST 10', 44.0, F_CUT, 'l', 0.04)
            c.save()
            c.translate(TAPE_X0 + 10 * UNIT + 60.0, 20.0)
            c.drawPath(p, fill(skia.Color4f(0, 0, 0, 0.7 * a)) if through else craft.ink_paint(_b4(INK['red'], 0.95 * a), 34.0))
            c.restore()

    # ---- standing ------------------------------------------------------------------------------------------------------
    def items(self, cam, t):
        out = [tb.item(cam, t) for tb in self.tabs]
        if t < DOOR0 - 0.02:
            out.append(self.ck.clock_item(cam, 100.0))
        elif t < ESTIMATE + 0.4:
            out.append(self.door(cam, t))
        elif t < BARRIER - 0.62:
            pass
        elif t < TWOINC - 0.22:
            out += self.walls(cam, t)
        elif t < GENEROUS - 0.37:
            out.append(heading(self, cam, -220.0, -500.0, 1.0))
            out += stack_seq(self, cam, *STK6['1987'], [(2.9, TWOINC - 0.1)], t, seed=81)
            out += stack_seq(self, cam, *STK6['2025'], [(2.9, TWOINC + 0.3)], t, seed=82)
            for k, dx in ((0, -40.0), (1, 40.0)):
                out.append(self.buyer(cam, -560.0 + dx, -140.0, 6.0 - 12 * k, 200.0 - 12 * k, 0.0, k))
        elif t < BETWEEN - 0.22:
            out.append(self.ck.clock_item(cam, 100.0))
            out.append(self.price_card(cam, t))
            out.append(self.buyer(cam, -340.0, 200.0, 10.0, 170.0, 0.0, 1))
        elif t >= TURNED - 0.22:
            out.append(self.ck.clock_item(cam, 100.0))
        return out

    def door(self, cam, t):
        """A paper door in its frame; the down payment opens it (it swings on its left edge)."""
        w, h = 200.0, 380.0
        open_ = ss(ramp(t, DOOR - 0.9, DOOR + 0.2))
        lab = self.tp('DOWN PAYMENT', 15.0, F_CUT, 'c', 0.10)[0]

        def ink_fn(c, rgb):
            for r in (skia.Rect.MakeLTRB(24, 30, w - 24, 170), skia.Rect.MakeLTRB(24, 200, w - 24, h - 24)):
                c.drawRect(r, stroke(lin4(*(rgb * 0.55)), 2.0))
            c.drawCircle(w - 30, 190, 7.0, fill(lin4(0.70 * rgb[0], 0.55 * rgb[1], 0.25 * rgb[2])))
            c.save()
            c.translate(w / 2, 110)
            c.drawPath(lab, fill(lin4(*(rgb * 0.18))))
            c.restore()
        alb_ = (0.40, 0.56, 0.54)
        past = ss(ramp(t, DOOR + 0.1, ESTIMATE + 0.4))      # once open, it slides out of the way as the camera passes
        return LT.card_item(cam, self.kit, (-w / 2 - 700.0 * past, -160.0), -100.0 * open_, w, h, craft.rect_path(0, 0, w, h, 2.0), alb_, lean=0.0, ink_fn=ink_fn)

    def walls(self, cam, t):
        out = []
        mv = ss(ramp(t, Y25 - 0.3, LONGER + 0.3))
        era = '2025' if mv > 0.5 else '1981'
        h_in = lerp(7.2, 9.5, mv) * 30.0
        h_stay = lerp(41.0, 28.0, ss(ramp(t, LESS - 0.4, LESS + 1.4))) * 6.8
        up = eout(clamp((t - (BARRIER - 0.75)) / 0.6), 3.0)          # Dec 22: rising as the cut lands (four frames of empty table before)
        one = eout(clamp((t - (ONEINC - 0.3)) / 0.7), 3.0)   # for one income the wall to get in reaches 11.5 years
        out.append(wall_item(self, cam, WALL_X['in'], -60.0, 240.0, (h_in + (11.5 - 9.5) * 30.0 * one) * up, era))
        out.append(wall_item(self, cam, WALL_X['stay'], -60.0, 240.0, h_stay * up, era))
        a = ramp(t, SINGLE - 0.4, SINGLE + 0.4)
        out.append(self.buyer(cam, -440.0, 100.0, 16.0, 170.0, 80.0 * (1 - a), 2))
        return out

    def price_card(self, cam, t):
        """The price, standing still while the clock fills; on "They didn't" it slides away."""
        go = ein(clamp((t - (DIDNT - 0.15)) / 0.9), 2.0)
        w, h = 190.0, 120.0
        lab = self.tp('THE PRICE', 26.0, F_CUT, 'c', 0.08)[0]
        lab2 = self.tp('WAITING?', 15.0, F_LABB, 'c', 0.16)[0]

        def ink_fn(c, rgb):
            c.save()
            c.translate(w / 2, 52)
            c.drawPath(lab, fill(lin4(*(rgb * 0.16))))
            c.restore()
            c.save()
            c.translate(w / 2, 88)
            c.drawPath(lab2, fill(lin4(*(np.asarray((0.55, 0.10, 0.05)) * rgb))))
            c.restore()
        alb_ = tuple(v * 0.96 for v in CARD)
        return LT.card_item(cam, self.kit, (330.0 + 700.0 * go, 60.0 - 200.0 * go), -4.0 + 20 * go, w, h, craft.rect_path(0, 0, w, h, 4.0), alb_, lean=12.0, ink_fn=ink_fn)
