"""A TEMPORARY cue list for Section A's effects (0 to 220.87 s), until the picture builders' EVENTS lists arrive.

Where the approved opening is kept, the times are the approved effects' own (opening_fx.py and the opening modules'
constants, copied as numbers so this file needs no picture code). The three restaged opening passages and all of
chapter 1 are cued from SECTION_A_PLAN.md's beat rows and the narration's word times; replace them with the real
EVENTS. Format: (film seconds, 'action'[, options]); BEDS: (start, end, 'hum', colour) or (start, end, 'air'|'crickets').
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import common                     # noqa: E402

TM = common.timing()


def w(line, text):
    for x in TM[line]['w']:
        if x[2].lower().startswith(text.lower()):
            return x[0]
    raise KeyError((line, text))


EVENTS = [
    # ---- the light table (0 to 8.83), approved --------------------------------------------------------------------
    (0.020, 'switch click'), (0.100, 'lamp blip'), (0.233, 'lamp blip'), (0.400, 'lamp catches'), (0.533, 'lamp dip'),
    (1.750, '9.5 card slide start'), (2.800, '9.5 card slide stop'),
    (4.520, 'price tag slide start'), (5.120, 'price tag slide stop'),
    (5.300, 'scissors open'), (5.860, 'snip: the down payment is cut from the price'),
    (6.000, 'the slice is drawn away: slide start'), (6.620, 'slice slide stop'),
    (7.530, 'stamp: MODEL', {'lift': False}), (7.760, 'stamp lifts'),
    (8.600, 'lamp flicker'), (8.667, 'lamp flicker'), (8.700, 'lamp goes out'),
    # ---- the median, RESTAGED (8.83 to 17.0): temporary, from the plan and the animatic ------------------------------
    (8.95, 'paper house slides into order', {'dur': 0.55, 'pan': -0.5, 'gain_db': -4}),
    (9.10, 'paper house slides into order', {'dur': 0.55, 'pan': 0.45, 'gain_db': -5}),
    (9.25, 'paper house slides into order', {'dur': 0.55, 'pan': -0.2, 'gain_db': -5}),
    (9.40, 'paper house slides into order', {'dur': 0.50, 'pan': 0.2, 'gain_db': -6}),
    (9.98, 'two windows go dark, both ends', {'pan': 0.0}), (10.18, 'two windows go dark'), (10.38, 'two windows go dark'),
    (10.58, 'two windows go dark'),
    (10.85, 'card THE HOUSEHOLD IN THE MIDDLE comes down on its thread', {'dur': 0.6}), (11.45, 'card lands', {'gain_db': -4}),
    (12.45, 'the strip tears off a tenth', {'dur': 0.42}),
    (13.30, 'new homes slide in, in order of price start', {'pan': 0.3}), (14.05, 'new homes slide stop'),
    (13.70, 'price tags swing down on their threads', {'dur': 0.5, 'gain_db': -3}),
    (15.15, 'the median new home slides forward', {'dur': 0.35}),
    (15.55, '20% DOWN tag comes down on its thread', {'dur': 0.5}),
    (15.95, 'camera into the front yard', {'dur': 0.8, 'gain_db': -4}),
    (w('c0_02.1', '2025'), 'clock flips to 9.5 on "2025"'),
    # ---- 1970 and 1981 (17.0 to 38.6), approved ---------------------------------------------------------------------
    (17.95, 'tag goes up on its thread', {'sound': 'zip', 'up': True, 'dur': 0.8}), (18.10, 'tag goes up', {'sound': 'zip', 'up': True}),
    (18.85, 'the light of 1970 arrives', {'dur': 1.9}),
    (20.40, 'slip lifts', {'pan': 0.2}), (20.53, 'slip lifts'), (20.66, 'slip lifts'), (20.79, 'slip lifts'),
    (20.60, 'the door of 1970 slides out', {'dur': 1.78}), (22.38, 'and lands at 5.4', {'sound': 'heavy', 'gain_db': -4}),
    (22.35, 'tag comes down on its thread', {'dur': 0.6}), (22.45, 'sign flips to 5.4 · 1970'), (22.95, 'tag lands'),
    (24.20, 'tag goes up', {'sound': 'zip', 'up': True, 'dur': 0.55}), (24.95, 'the light of 1981 arrives', {'dur': 1.8}),
    (25.00, 'tag goes up', {'sound': 'zip', 'up': True, 'dur': 0.9}),
] + [(26.90 + 2.70 * (1 - (1 - k / 41.0) ** (1 / 1.6)), 'payment wall course', {'k': k, 'gain_db': 0.1 * k}) for k in range(1, 42)] + [
    (29.62, 'wall complete'), (29.65, 'tag goes up', {'sound': 'zip', 'up': True, 'dur': 0.65}),
    (30.02, 'sign flips blank · 1981', {'leaves': 3, 'gain_db': -6}),
    (35.20, 'Heritage photograph laid in', {'gain_db': -2}),
    (36.79, 'rate slip slide start'), (37.50, 'rate slip slide stop'),
    # ---- the crane, RESTAGED (38.6 to 41.9) ---------------------------------------------------------------------------
    (38.60, 'crane up over the wall', {'dur': 3.3}),
    # ---- the shorter path and the wall coming down (41.9 to 54.6), approved -----------------------------------------
    (44.05, 'tag comes down on its thread', {'dur': 0.6}), (44.17, 'sign flips to 7.2 · 1981'), (44.65, 'tag lands'),
    (45.45, 'ribbon unrolls: more than 2 years sooner', {'dur': 0.85}), (45.55, 'tag comes down', {'dur': 0.55}), (46.12, 'tag lands'),
    (47.75, 'the light of 2025 arrives', {'dur': 2.1}),
] + [(50.30 + 1.10 * u, 'payment wall course comes down', {'k': 20 - k, 'gain_db': 1}) for k, u in enumerate([0.12 + 0.8 * i / 12 for i in range(13)])] + [
    (51.30, 'the door slides back to 9.5', {'dur': 1.52}), (51.85, 'slip lands'), (52.35, 'slip lands'), (52.75, 'sign flips to 9.5 · 2025'),
    (52.80, 'slip lands'), (52.82, 'the door is home at 9.5'), (53.05, 'tag comes down', {'dur': 0.85}), (53.90, 'tag lands'),
    # ---- the couple's own shot, RESTAGED (54.6 to 60.4): temporary ---------------------------------------------------
    (54.62, 'camera to the house next door', {'dur': 1.6, 'gain_db': -6}),
    (54.95, 'she walks to her door', {'steps': 2, 'cadence': 0.42, 'weight': 0.8, 'pan': -0.3}),
    (55.75, 'she lights a window', {'pan': -0.25}),
    (56.05, 'he walks up behind her', {'steps': 2, 'cadence': 0.45, 'weight': 1.0, 'pan': 0.3}),
    (56.95, 'he lights the second window', {'pan': 0.25}),
    (58.55, 'tab DOOR IN 1987 comes down on its thread', {'dur': 0.5, 'pan': 0.1}),
    (59.00, 'tab DOOR IN 2025 comes down on its thread', {'dur': 0.5, 'pan': 0.1}),
    # ---- the title and the chapter card (60.4 to 63.5), approved --------------------------------------------------------
    (60.40, 'title card slide start'), (61.30, 'title card slide stop'), (61.30, 'title card lands', {'sound': 'heavy', 'gain_db': -6}),
    (61.55, 'question card slide start'), (62.10, 'question card slide stop'),
    # ---- the clock's rules (63.5 to 84.87), approved -------------------------------------------------------------------
    (63.50, 'the dial slide start', {'weight': 1.3}), (64.13, 'the dial slide stop'), (64.13, 'the dial is set down', {'gain_db': 2}),
    (66.30, 'chalk: the frame nobody measured', {'dur': 1.25, 'dashes': 13, 'pan': -0.45}),
    (67.70, 'frame slip slide start', {'pan': -0.2}), (68.25, 'frame slip slide stop'),
    (72.40, 'stamp: MODEL on the clock', {'lift': False}), (72.62, 'stamp lifts'),
    (74.75, 'pay slip 1 slide start', {'pan': 0.6}), (75.25, 'pay slip 1 slide stop'),
    (75.55, 'pay slip 2 slide start', {'pan': 0.2}), (76.02, 'pay slip 2 slide stop'),
    (76.35, 'pay slip 3 slide start', {'pan': 0.5}), (76.82, 'pay slip 3 slide stop'),
    (77.45, 'they slide together: combined start', {'pan': 0.3}), (77.86, 'combined slide stop'),
    (77.95, 'band slide start', {'pan': 0.3}), (78.45, 'band slide stop'),
    (79.40, 'interest token slide start', {'pan': 0.55}), (79.92, 'interest slide stop'),
    (80.24, 'interest taken away: slide start', {'pan': 0.7}), (80.70, 'interest slide stop'),
    (81.66, 'pin: prices hold still', {'pan': -0.45}), (82.40, 'pin: pay holds still', {'pan': 0.45}),
    (84.60, "the clock's first tick"),
    # ---- chapter 1: 1970 on the glass (84.87 to 100.95) ----------------------------------------------------------------
    (w('c1_03.1', '1970'), 'lamp warms to 1970 gold'),
    (86.20, 'small paper house slides into order', {'dur': 0.5, 'pan': -0.45, 'gain_db': -5}),
    (86.50, 'small paper house slides into order', {'dur': 0.5, 'pan': 0.35, 'gain_db': -6}),
    (86.80, 'small paper house slides into order', {'dur': 0.45, 'pan': -0.15, 'gain_db': -6}),
    (w('c1_03.1', '$23'), 'the middle house slides forward', {'dur': 0.35}),
    (89.55, 'its price tag swings on the thread', {'dur': 0.45, 'gain_db': -4}),
    (91.10, 'pay strips slide into order', {'dur': 0.5, 'pan': 0.4, 'gain_db': -5}),
    (91.40, 'pay strips slide into order', {'dur': 0.5, 'pan': 0.2, 'gain_db': -6}),
    (w('c1_03.1', '9,000'), 'pin: the middle strip is pinned', {'pan': 0.3}),
    (95.90, 'a tenth tears off the pinned strip', {'dur': 0.4, 'pan': 0.3}),
    (96.55, 'the tenth drops into the savings envelope', {'sound': 'tap', 'gain_db': -3, 'pan': 0.1}),
    (97.60, "the clock's gold sector slide start", {'kind': 'even', 'pan': -0.1}), (98.55, 'sector slide stop'),
    (w('c1_03.2', '5.4'), 'tab flips to 5.4 · 1970'),
    # ---- 2025 (100.95 to 115.91) ---------------------------------------------------------------------------------------
    (w('c1_04.1', '2025'), 'lamp turns modern teal'),
    (104.40, 'the price tag unrolls like a receipt toward the lens', {'dur': 1.85}),
    (110.65, 'the pay strip slides a little longer', {'dur': 0.45, 'pan': 0.35}),
    (112.70, 'teal sector slide start', {'kind': 'even'}), (113.45, 'sector slide stop'),
    (w('c1_04.2', 'nine'), 'tab flips to 9.5 · 2025'),
    # ---- the blueprint (115.91 to 142.26) ------------------------------------------------------------------------------
    (115.95, 'a blueprint unrolls over the glass', {'dur': 1.3}),
    (117.35, 'pin: the blueprint is pinned', {'pan': -0.5}), (117.60, 'pin: the blueprint is pinned', {'pan': 0.5}),
    (118.10, 'a map card slides in', {'dur': 0.5, 'pan': 0.55}), (118.70, "the map's marker slides to a new place", {'dur': 0.3, 'pan': 0.55, 'gain_db': -5}),
    (121.40, 'room card laid in', {'gain_db': -6, 'pan': -0.2}), (122.00, 'room card laid in', {'gain_db': -6}), (122.60, 'room card laid in', {'gain_db': -6, 'pan': 0.2}),
    (w('c1_05.2', '2,500'), 'the walls slide out to the 2014 plan', {'dur': 1.0, 'weight': 1.4, 'bright': 0.7}),
    (128.30, 'a fourth bedroom card is laid in', {'gain_db': -3, 'pan': 0.3}),
    (w('c1_05.3', 'shrinking'), 'the walls slide in a little', {'dur': 0.5, 'weight': 1.3, 'bright': 0.7, 'gain_db': -3}),
    (w('c1_05.3', 'price'), 'a square-foot tile lifts off the plan'),
    (138.20, 'the tile rises toward the lens', {'sound': 'whoosh', 'dur': 0.9, 'gain_db': 2}),
    (139.95, 'its price tag unfolds longer', {'dur': 0.45}), (w('c1_05.3', '38'), 'NEARLY +38% label lands'),
    # ---- the ingredients (142.26 to 157.58) ----------------------------------------------------------------------------
    (142.60, 'a paper house is set on the glass', {'sound': 'tap', 'weight': 1.3}), (143.00, 'its price tag hangs on a thread', {'dur': 0.5}),
    (w('c1_06b.1', 'build'), 'a bundle of paper lumber is set down', {'pan': -0.4}),
    (w('c1_06b.1', 'land'), 'a cut parcel with survey stakes slides under it'),
    (w('c1_06b.1', 'buyers'), 'small paper buyers gather at the gate', {'pan': 0.35}),
] + [(w('c1_06b.2', 'push') + 0.4 * i, 'each lifts the tag a notch', {'sound': 'zip', 'up': True, 'dur': 0.22, 'gain_db': 3}) for i in range(3)] + [
    (w('c1_06b.2', 'comes') + 0.4 * i, 'clipped as an index tab', {'pan': 0.55 - 0.1 * i}) for i in range(3)] + [
    # ---- years of pay (157.58 to 170.61) -------------------------------------------------------------------------------
    (157.90, 'lamp warms to 1970 gold'),
    (158.60, 'a year of pay tied with string', {'pan': -0.3}),
    (159.80, 'bundle set down', {'pan': -0.3}), (160.30, 'bundle set down', {'pan': -0.3}), (160.72, 'part of a bundle set down', {'pan': -0.3, 'weight': 0.7}),
    (w('c1_07.1', '2.7'), 'tab flips to 2.7 · 1970', {'pan': -0.3}),
    (164.90, 'lamp turns teal'),
    (165.20, 'bundle set down', {'pan': 0.3}), (165.55, 'bundle set down', {'pan': 0.3}), (165.90, 'bundle set down', {'pan': 0.3}),
    (166.22, 'bundle set down', {'pan': 0.3}),
    (w('c1_07.1', '4.8'), 'tab flips to 4.8 · 2025', {'pan': 0.3}),
    # ---- single paychecks (170.61 to 193.34) ---------------------------------------------------------------------------
    (174.20, 'the man walks to the gate', {'steps': 3, 'cadence': 0.5, 'weight': 1.1, 'pan': -0.2}),
    (w('c1_08.2', '5.2'), 'gate sign flips to 5.2 · 1970', {'pan': 0.4}),
    (179.30, 'the light of 2025 arrives', {'dur': 1.4}),
    (179.40, 'the door slides away up the path', {'dur': 1.6}),
    (w('c1_08.2', '11'), 'gate sign flips to 11.5 · 2025', {'pan': 0.4}),
    (181.60, 'he lowers the envelope', {'sound': 'lift', 'gain_db': 2}),
    (182.30, 'the woman walks to the gate', {'steps': 3, 'cadence': 0.48, 'weight': 0.85, 'pan': 0.2}),
    (184.40, 'the door slides up the path to 8.8', {'dur': 0.9}),
    (w('c1_08.3', '8.8'), 'gate sign flips to 8.8 · 1970', {'pan': 0.4}),
    (188.20, 'the light of 2025 arrives', {'dur': 1.4}),
    (188.30, 'the door slides out of the top of the frame', {'dur': 1.9}),
    (w('c1_08.3', '14'), 'gate sign flips to NEARLY 14 · 2025', {'pan': 0.4}),
    (191.30, 'she steps back'),
    # ---- the couple, inside (193.34 to 203.18) -------------------------------------------------------------------------
    (193.70, "the house's front opens like a dollhouse", {'sound': 'door_open', 'gain_db': -4}),
    (w('c1_09.2', 'It'), 'she lays her envelope on the table', {'pan': -0.2}),
    (w('c1_09.2', 'two'), 'he lays his envelope beside it', {'pan': 0.2}),
    (202.05, 'a window glows', {'pan': -0.3}), (202.20, 'the second window glows', {'pan': 0.3}),
    # ---- 1981 (203.18 to 217.61) ---------------------------------------------------------------------------------------
    (w('c1_10.2', '1981'), 'lamp turns amber'),
    (212.60, 'a year of pay tied with string'),
    (213.35, 'bundle set down'), (213.80, 'bundle set down'), (214.25, 'bundle set down'), (214.55, 'part of a bundle set down', {'weight': 0.7}),
    (w('c1_10.2', '3.6'), 'tab flips to 3.6 · 1981'),
    # ---- the chapter card (217.61 to 220.87) ---------------------------------------------------------------------------
    (218.10, 'CHAPTER TWO card slide start', {'weight': 1.2}), (218.85, 'chapter card slide stop'),
]

BEDS = [
    (0.40, 8.70, 'hum', 'white'), (35.20, 38.60, 'hum', 'white'), (60.40, 63.50, 'hum', 'white'), (63.50, w('c1_03.1', '1970'), 'hum', 'white'),
    (w('c1_03.1', '1970'), w('c1_04.1', '2025'), 'hum', 'gold'), (w('c1_04.1', '2025'), 142.26, 'hum', 'teal'), (142.26, 157.90, 'hum', 'white'),
    (157.90, 164.90, 'hum', 'gold'), (164.90, 170.61, 'hum', 'teal'), (203.18, w('c1_10.2', '1981'), 'hum', 'teal'),
    (w('c1_10.2', '1981'), 220.87, 'hum', 'amber'),
    (8.83, 35.20, 'air'), (38.60, 60.40, 'air'), (170.61, 193.34, 'air'), (193.34, 203.18, 'air'),
    (8.83, 35.20, 'crickets', 1.0), (38.60, 60.40, 'crickets', 0.6), (170.61, 193.34, 'crickets', 0.8),
]
