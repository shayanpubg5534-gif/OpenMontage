"""Pacing maps for the Phase 7 animated tests (each shot keeps the pace the approved Phase 5 scene plan declares for it), in the kit.pacing plan format, written from the test modules themselves
(the same cue words, cuts, camera moves, developments and overlay reveals as T*.js). Times are relative to the start of
each rendered clip, so `python -m kit.pacing film MAP VIDEO` reads the clip directly.

    python3 pacing_maps.py          → data/pacing/T*_map.json and data/pacing/T*_words.json
"""
import json, re, pathlib

HERE = pathlib.Path(__file__).resolve().parent
TM = json.loads((HERE / 'data' / 'timing.json').read_text())
SP = json.loads((HERE.parent / 'TEST_SPANS.json').read_text())
OUT = HERE / 'data' / 'pacing'; OUT.mkdir(parents=True, exist_ok=True)


def _n(s): return re.sub(r'[^a-z0-9%$.]', '', s.lower()).rstrip('.')


def W(k, w, n=0, end=False):
    hits = [x for x in TM[k]['w'] if _n(x[2]) == _n(w)]
    return hits[n][1 if end else 0]


def S(k): return TM[k]['s']
def E(k): return TM[k]['e']


def build(T, shots, events, text):
    t0, t1 = SP[T]['t0'], SP[T]['t1']
    words = [{'word': x[2], 'start': round(x[0] - t0, 3), 'end': round(x[1] - t0, 3)} for k in sorted(TM) for x in TM[k]['w'] if t0 <= x[0] < t1]
    (OUT / f'{T}_words.json').write_text(json.dumps(words))
    rel = lambda t: round(t - t0, 3)
    m = {'episode': 'american-housing-affordability', 'test': T, 'duration': round(t1 - t0, 3),
         'words': str((OUT / f'{T}_words.json').resolve()),
         'shots': [{'id': i, 't0': rel(a), 't1': rel(b), 'pace': p} for i, a, b, p in shots],
         'events': [{'id': f'{T}e{j}', 't': rel(t), 'medium': md, **({'motivated': mo} if mo else {})} for j, (t, md, mo) in enumerate(events)],
         'text': [{'text': re.sub(r'\s+[·→≈/]\s+', ', ', x), 't0': rel(a), 't1': rel(b), 'role': r} for x, a, b, r in text]}
    (OUT / f'{T}_map.json').write_text(json.dumps(m, indent=1, ensure_ascii=False))
    return m


# ── T1 · cold open ──
tNot, tDown, tModel, tTenth, tToward, tE02 = S('c0_01.2'), W('c0_01.3', 'down'), W('c0_02.1', 'model'), W('c0_02.1', 'tenth'), W('c0_02.1', 'toward'), E('c0_02.1')
t1970, t54, tYet, tFor, t1981 = W('c0_03.1', '1970'), W('c0_03.1', '5.4'), S('c0_04.1'), W('c0_04.1', 'for'), W('c0_04.1', '1981')
CUT = (tFor + t1981) / 2
tHeavy, t2025, tE04, tRates, t14, tE042 = W('c0_04.1', 'heavier'), W('c0_04.1', '2025'), E('c0_04.1'), W('c0_04.2', 'rates'), W('c0_04.2', '14%'), E('c0_04.2')
tHouse, tLess, tInModel, tMore, tEnd = W('c0_05.1', 'house'), W('c0_05.1', 'less'), W('c0_05.1', 'model'), W('c0_05.1', 'more'), E('c0_05.1')
build('T1',
      [('k01_glass', 0, tNot - .1, 'hook'), ('k02_jar', tNot - .1, tModel - .35, 'hook'), ('tag_macro', tModel - .35, tE02 - .9, 'hook'),
       ('room_1970', tE02 - .9, CUT, 'hook'), ('desk_1981', CUT, tE042 + .25, 'hook'), ('house_model', tE042 + .25, 47.6, 'hook')],
      [(0, 'cut', ''), (tNot - .1, 'camera', 'from the glass to the jar it is filling'), (tDown + .2, 'prop', ''), (tModel - .35, 'camera', 'into the model tag as the rules are read'),
       (tModel + .05, 'graphic', ''), (tTenth, 'graphic', ''), (tToward, 'graphic', ''), (tE02 - .9, 'camera', 'out to the room for the year change'),
       (t1970 - .1, '3d', ''), (t54, 'data', ''), (tYet - .1, 'camera', 'down to the counter edge that carries the cut'), (CUT, 'cut', ''),
       (tHeavy, 'prop', ''), (tHeavy + .25, 'data', ''), (t2025, 'data', ''), (W('c0_04.1', 'share'), 'character-action', ''), (W('c0_04.1', 'share') + .4, 'graphic', 'income underline'), (tE04 + .1, 'camera', 'up to the rate board'), (t14, 'data', ''),
       (tE042 + .25, 'camera', 'to the house: price against income'), (tLess, 'data', ''), (tInModel + .1, 'data', ''), (tMore - .2, 'reveal', '')],
      [('9.5 years · modeled time to save a 20% down payment', 0, tNot + .75, 'key'), ('9.5 years · modeled · to save a 20% down payment', tNot + .9, tModel - .5, 'key'),
       ('5.4 years · same model · 1970 prices and pay', tE02 - .2, CUT - .6, 'key'), ('Census Bureau: CPS ASEC H-5; New Residential Sales', 0, CUT, 'support'),
       ('Monthly payment, share of median household income · Illustration, not observed payments', tHeavy + .05, tE04 + .2, 'key'),
       ('14%+ · 1981 average', t14, tE042 + .75, 'key'), ('price in years of income · 1981 3.6 · 2025 4.8', tLess - .1, tMore - .05, 'key'),
       ('more than 2 years sooner', tMore - .15, 47.6, 'key')])

# ── T7 · one paycheck, then two ──
tSingle, tClock, tE2 = W('c1_08.1', 'single'), W('c1_08.1', 'clock'), E('c1_08.2')
tMed, t52, t11, tHalf = W('c1_08.2', 'median'), W('c1_08.2', '5.2'), W('c1_08.2', '11'), W('c1_08.2', 'half')
tWoman, tOwn, tFT, t88, t14b, t2025b, tE3 = W('c1_08.3', 'woman'), W('c1_08.3', 'own'), W('c1_08.3', 'full-time'), W('c1_08.3', '8.8'), W('c1_08.3', '14'), W('c1_08.3', '2025'), E('c1_08.3')
tRoof, tAnswer, tHH, tTwo = W('c1_09.1', 'roof'), W('c1_09.1', 'answer'), W('c1_09.1', 'household'), W('c1_09.2', 'two')
INS, CUTK = tAnswer + .55, tHH - .02
build('T7',
      [('man_window', 170.0, tE2 + .15, 'illustration'), ('woman_window', tE2 + .15, tE3 + .4, 'illustration'), ('both_windows', tE3 + .4, INS, 'illustration'),
       ('insert', INS, CUTK, 'transition'), ('kitchen', CUTK, 203.067, 'character')],
      [(170.0, 'cut', ''), (tSingle - .05, 'prop', ''), (tClock + 1.3, 'camera', 'to his clocks as they are named'), (tMed, 'data', ''), (t52, 'data', ''),
       (t11 - .55, '3d', ''), (t11, 'data', ''), (tE2 + .15, 'camera', 'slide to the next window: her pay'), (tOwn - .1, 'prop', ''), (t88, 'data', ''), (t14b - .55, '3d', ''),
       (t14b, 'data', ''), (tE3 + .4, 'camera', 'pull back: two single-paycheck clocks'), (INS, 'insert', ''), (CUTK, 'cut', ''), (tTwo - 1.05, 'prop', '')],
      [('Men · median full-time, year-round pay', tMed, tE2 + .1, 'key'), ('5.2 → 11.5 years · 1970 / 2025', t52, tE2 + .1, 'key'),
       ('Women · median full-time, year-round pay', tFT, tE3 + .1, 'key'), ('8.8 → 13.7 years · 1970 / 2025', t88, tE3 + .1, 'key'),
       ('one earner · not household income', t11 + .3, tE3 + .1, 'support'), ('Census Bureau: CPS ASEC Table P-38 · model as in the opening', 170.3, CUTK, 'support'),
       ('one paycheck · 11.5 yrs', tE3 + .6, INS, 'key'), ('one paycheck · 13.7 yrs', tE3 + .8, INS, 'key')])

# ── T2 · the two walls ──
tGet, tStay, tE1 = W('c2_09.1', 'money'), W('c2_09.1', 'payment'), E('c2_09.1')
tComp, t1981b, tHigher, tLower = S('c2_09.2'), W('c2_09.2', '1981'), W('c2_09.2', 'higher'), W('c2_09.2', 'lower')
tBy, tRev = S('c2_09.3'), W('c2_09.3', 'reversed')
TL0, TL1 = tBy + .12, tRev - .35
build('T2',
      [('walls_crane', 349.833, t1981b + 1.6, 'diagram'), ('walls_lock', t1981b + 1.6, 370.367, 'diagram')],
      [(349.833, 'cut', ''), (tGet - .1, 'camera', 'crane over the gate wall: getting in'), (tGet - .15, 'graphic', ''), (tStay - .15, 'graphic', ''),
       (tE1 + .1, 'camera', 'reveal the porch wall behind it'), (t1981b + 1.6, 'camera', 'boom up to the locked comparison frame'), (tHigher + .05, 'graphic', ''),
       (tLower + .05, 'graphic', ''), (TL0, 'prop', ''), (TL0 + (TL1 - TL0) / 3, 'prop', ''), (TL0 + 2 * (TL1 - TL0) / 3, 'prop', ''), (TL1 + .12, 'graphic', '')],
      [('getting in · the down payment', tGet - .15, tComp + .4, 'key'), ('staying in · the monthly payment', tStay - .15, tComp + .4, 'key'),
       ('each wall compared only with itself · heights not comparable between walls', tComp - .1, 370.367, 'support'),
       ('1981 → 2025', t1981b - .1, 370.367, 'key'), ('1981', tHigher + .25, 370.367, 'support'), ('1981', tLower + .25, 370.367, 'support'),
       ('2025', TL1 + .22, 370.367, 'support'), ('2025', TL1 + .47, 370.367, 'support')])

# ── T3 · lock-in street ──
tE61 = E('c3_06.1'); CUT1 = tE61 + .35
t23 = W('c3_06.2', 'two-thirds'); tHalf3 = W('c3_06.3', 'half') if any(_n(x[2]) == 'half' for x in TM['c3_06.3']['w']) else S('c3_06.3') + 1
tNew = W('c3_06.3', 'new')
tTrade, tLock, tWhen = S('c3_07.1'), W('c3_07.2', 'lock-in'), S('c3_07.3')
CUT2, CUT3, CUT4 = tTrade - .25, S('c3_07.2') - .1, tWhen - .15
tFewer = W('c3_07.3', 'fewer'); tGap = S('c3_07.4') if 'c3_07.4' in TM else tFewer + 5
tShare = S('c3_08.1'); tE82 = E('c3_08.2')
build('T3',
      [('porch', 471.1, CUT1, 'character'), ('street', CUT1, CUT2, 'mechanism'), ('porch_payment', CUT2, CUT3, 'character'), ('deadbolt', CUT3, CUT4, 'transition'),
       ('street_2', CUT4, 527.433, 'mechanism')],
      [(471.1, 'cut', ''), (CUT1, 'cut', ''), (CUT1 + 1.2, 'data', ''), (CUT1 + 1.6, 'camera', 'crane up to see the whole street'), (t23, 'data', ''), (t23 + .2, 'camera', 'slow push across the count'), (tHalf3, 'data', ''),
       (tHalf3 + .4, 'graphic', ''), (W('c3_06.3', 'end') - .1, 'data', ''), (CUT2, 'cut', ''), (W('c3_07.1', '3%'), 'data', ''), (W('c3_07.1', '6%'), 'data', ''), (W('c3_07.1', 'month,'), 'data', ''),
       (CUT3, 'cut', ''), (tLock, 'prop', ''), (CUT4, 'cut', ''), (CUT4 + .1, 'camera', 'push in to the stem as owners stay put'), (tFewer, 'graphic', ''), (W('c3_07.3', 'sale') - .3, 'prop', ''), (W('c3_07.3', 'buyers') - .2, 'character-action', ''), (tGap - .6, 'camera', 'pull back for the rate gap'), (tGap, 'data', ''), (tShare, 'data', ''), (tShare + 1.5, 'camera', 'a slow orbit as the coral flags spread')],
      [('END OF 2021 · 64% · of outstanding mortgages under 4%', t23 - .1, tHalf3 - .6, 'key'), ('19 of 30 houses ≈ 63% · each house ≈ 1/30 · rounded', W('c3_06.2', 'carried') - .1, tHalf3 - .6, 'support'),
       ('under 4% · 4% to under 6% · 6% or higher', E('c3_06.2') - .2, CUT2, 'support'),
       ('MID-2026 · about half · of outstanding mortgages under 4% (49%)', tHalf3 - .3, CUT2, 'key'), ('15 of 30 houses ≈ 50% · each house ≈ 1/30 · rounded', tHalf3 + .8, CUT2, 'support'),
       ('6.1% new purchase loans Q4 2025 · 4.4% average outstanding mid-2026', W('c3_06.3', 'end') - .1, CUT2, 'key'),
       ('Same balance · monthly payment · 30-year fixed, principal and interest', CUT2 + .3, CUT3, 'key'), ('3% · 6% · about 42% more each month', W('c3_07.1', '3%'), CUT3, 'key'),
       ('lock-in', tLock + .12, CUT4, 'key'), ('MEASURED · THE RATE GAP · 6.1% · 4.4%', tGap, tShare - .3, 'key'),
       ('INFERRED · FEWER LISTINGS · ghost signs: homes kept off the market · how many is not measured', W('c3_07.4', 'how') - .1, W('c3_08.1', 'loosening') + .8, 'support'),
       ('LOANS AT 6% OR MORE · 7.8% → 22.5% · end of 2021 · mid-2026', tShare, 527.433, 'key'), ('2 → 7 of 30 houses · more than 1 in 5', tShare + 2.5, 527.433, 'support'),
       ('FHFA, National Mortgage Database (outstanding loans)', CUT1, 527.433, 'support')])

# ── T4 · construction ──
t05, tB, t17, tBy4, tAft, t430, tIn4, t940, t45, tPk = W('c5_02.2', '2005'), W('c5_02.2', 'builders'), W('c5_02.2', '1.7'), S('c5_02.3'), W('c5_02.3', 'after'), W('c5_02.3', '430,000'), S('c5_02.4'), W('c5_02.4', '940,000'), W('c5_02.4', '45%'), W('c5_02.4', 'peak')
TL1a, TL1b, TL2a, TL2b = tBy4 + .05, tAft + 1.15, tIn4 + .05, t940 - .15
build('T4',
      [('lot_locked', 657.5, 683.8, 'mechanism')],   # one locked camera: 2005 → time-lapse → 2011 → time-lapse → 2025 are developments of one composition,
      [(657.5, 'cut', ''), (657.5, 'camera', 'settles into the tripod'), (t05, 'data', ''), (tB - .15, 'character-action', ''),
       (tB + 1.6, 'camera', 'in to the board'), (TL1a - 1.0, 'camera', 'back to the tripod'), (W('c5_02.3', 'three-quarters') - .35, 'camera', 'in to the board'), (TL2a - 1.0, 'camera', 'back to the tripod'),
       (t940 + .9, 'camera', 'in to the board'), (W('c5_02.4', 'below') - .7, 'camera', 'back to the tripod'), (t17, 'data', ''), (W('c5_02.2', 'single-family') + .2, 'data', ''),
       (TL1a, 'prop', ''), (TL1a + 1.0, 'prop', ''), (TL1a + 2.0, 'prop', ''), (TL1b - .25, 'data', ''), (W('c5_02.3', 'three-quarters'), 'data', ''), (t430, 'data', ''),
       (TL2a, 'prop', ''), (TL2a + .9, 'prop', ''), (TL2a + 1.8, 'prop', ''), (TL2b - .1, 'data', ''), (t940, 'data', ''), (t45, 'data', ''), (tPk - .45, 'graphic', '')],
      [('U.S. single-family housing starts · per year · 2005 is the comparison point', 658.4, 683.8, 'support'), ('Census Bureau, New Residential Construction', 659.3, 683.8, 'support'),
       ('2005 · 1.72 million · the comparison year', t05, TL1a + .7, 'key'), ('2005 → 2011', TL1a - .25, TL1b + .2, 'support'),
       ('2011 · 431,000 · −75% vs 2005', TL1b - .25, TL2a + .7, 'key'), ('2011 → 2025', TL2a - .25, TL2b + .2, 'support'),
       ('2025 · 940,000 · −45% vs 2005 · not a target', TL2b - .1, 683.8, 'key')])

# ── T5 · ending ──
tAs, tPr, tThey = W('c6_05.1', 'assumes'), W('c6_05.1', 'prices'), S('c6_06.1')
CUT5 = tThey - .1; R0, R1 = tThey + .2, tThey + 1.75
t70, t25, tMed5, tRose, tTen = W('c6_06.2', '1970'), W('c6_06.2', '2025'), W('c6_06.2', 'median'), W('c6_06.2', 'rose'), W('c6_06.2', 'tenfold')
tRose2, t18, tOver = W('c6_06.3', 'rose'), W('c6_06.3', '18'), W('c6_06.3', 'over')
tGap5, t54e, tNine, tEnd5 = W('c6_06.4', 'gap'), W('c6_06.4', '5.4'), W('c6_06.4', 'nine'), E('c6_06.4')
build('T5',
      [('counter', 939.2, CUT5, 'emotional'), ('hall', CUT5, 970.267, 'emotional')],
      [(939.2, 'cut', ''), (tAs, 'camera', 'settle on the 2025 glass as the assumption is stated'), (tAs + .1, 'graphic', ''), (tPr, 'graphic', ''),
       (tPr + .2, 'camera', 'push to the still price tag and into the glass'), (CUT5, 'cut', ''), (R0, '3d', ''), (R1 + .3, 'camera', 'pull back down the hall'),
       (t70 - .1, 'graphic', ''), (W('c6_06.2', 'household') - .05, 'prop', ''), (tTen, 'data', ''), (tRose2 - .05, 'prop', ''), (t18, 'data', ''), (tGap5 - .1, 'graphic', ''), (t54e, 'data', ''), (tNine, 'data', '')],
      [('modeled years to save a 20% down payment', 939.25, tAs - .15, 'key'),
       ('Model: 20% down ÷ 10% of median household income a year · same model each year · not observed savings', 940.5, CUT5, 'support'), ('the model assumes · prices wait while you save', tAs + .1, CUT5, 'key'),
       ('1970 → 2025 · medians · nominal dollars', t70 - .1, 970.267, 'support'), ('Census Bureau: CPS ASEC H-5; New Residential Sales', tMed5 - .2, 970.267, 'support'),
       ('household income ×10 · median · 1970–2025', tTen - .05, 970.267, 'key'), ('ribbons: ratio of the two changes only · not to scale', tTen + .3, 970.267, 'support'),
       ('new home price ×18 · median · 1970–2025', t18 - .05, 970.267, 'key'), ('the gap · 18 against 10', tGap5 - .05, 970.267, 'key'),
       ('5.4 → 9.5 years · modeled · 1970 → 2025', t54e - .05, 970.267, 'key')])
print('maps written to', OUT)
