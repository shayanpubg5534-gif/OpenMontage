"""Section A's effects cue list (film 0 to 220.87 s), built live from the picture modules' own EVENTS.

Every picture module publishes EVENTS, a list of (film seconds, 'what happens on screen') with the sound it wants in
words. This file imports those modules (so a re-run picks up any later fix to the picture's timing) and translates each
event into explicit sounds for fx_a.py: (time, 'module: event text', {'sound': name, ...}). The time is where the sound
lands (fx_a places a sound's own pre-roll before it: a heel strike, a snip, the last flap of a flip).

Sources, by shot (section_a.SHOTS, frames at 30 fps):
    lamp        0.000 to   8.833   the approved light-table passage (its times, kept as approved)
    street      8.833 to  35.200   opening/median.py up to the branch wipe (15.717), then opening/street.py
    heritage   35.200 to  38.600   the approved Heritage photograph (kept as approved)
    street     38.600 to  54.600   opening/street.py (the crane, 38.6 to 42.4)
    couple     54.600 to  60.400   opening/couple.py
    title      60.400 to  63.500   opening/table_shots.py (and its chapter question card, Q_IN)
    clock      63.500 to  84.867   opening/clock.py (with its timing constants: DIAL_IN, SLIPS, DOME, ...)
    lowtable   84.867 to 115.900, 142.267 to 170.600, 203.167 to 220.867   ch1/lowtable.py
    blueprint 115.900 to 142.267   ch1/blueprint.py
    single    170.600 to 193.333   ch1/single_pay.py
    dollhouse 193.333 to 203.167   ch1/dollhouse.py
An event outside its shot by less than a frame is moved onto the shot's edge; further out, it is left out (and listed).

Timing rules the user checks: a flip, a sign or a tab lands exactly on its listed time. A split-flap's last flap lands
on the landing frame its event names (the street clock's "at frame N", the gate sign's "landing ... at T", the
blueprint's "landing at T", the low table's "flip:" time); its first movement is the event's own time. A tab standing
up touches the glass on its time; a tab laid face down starts to tip on its time and its face lands 0.32 s later (as
the picture draws it); a tab falling open on its threads is released on its time.

    python3 events_a.py check      every module event, its shot, and the sounds it was given (and any left out)
    python3 events_a.py cues       the score cues taken from the picture (score_a.py reads score_cues())
Importing the picture modules needs LD_LIBRARY_PATH=/home/user/el_lab/showcase_lib/eglshim and
PYTHONPATH=/home/user/el_lab/showcase_lib:/dev/shm/pylib.
"""
import importlib
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROD = os.path.dirname(HERE)
RD = os.path.dirname(PROD)
for _p in (PROD, os.path.join(PROD, 'opening'), os.path.join(PROD, 'ch1'), RD):
    if _p not in sys.path:
        sys.path.insert(0, _p)

FPS = 30.0
DUR = 220.87
try:
    import section_a                                   # noqa: E402
    SHOTS = list(section_a.SHOTS)
except Exception:                                      # noqa: BLE001  (the shot table, as section_a.py has it)
    SHOTS = [(0, 264, 'lamp'), (265, 1055, 'street'), (1056, 1157, 'heritage'), (1158, 1637, 'street'), (1638, 1811, 'couple'),
             (1812, 1904, 'title'), (1905, 2545, 'clock'), (2546, 3476, 'lowtable'), (3477, 4267, 'blueprint'), (4268, 5117, 'lowtable'),
             (5118, 5799, 'single'), (5800, 6094, 'dollhouse'), (6095, 6625, 'lowtable')]


def spans(shot):
    return [(a / FPS, (b + 1) / FPS) for a, b, s in SHOTS if s == shot]


def _load(name):
    cwd = os.getcwd()
    try:
        os.chdir(PROD)
        return importlib.import_module(name)
    finally:
        os.chdir(cwd)


MODS = {k: _load(k) for k in ('median', 'street', 'couple', 'table_shots', 'clock', 'lowtable', 'blueprint', 'single_pay', 'dollhouse')}


def K(mod, name, default):
    """A module's timing constant, or a default if the module no longer has it."""
    v = getattr(MODS[mod], name, None)
    return default if v is None else v


def S(t, sound, action, **opt):
    """One sound: lands at t (film seconds)."""
    opt['sound'] = sound
    opt.setdefault('pair', False)
    return (round(float(t), 4), action, opt)


def num(pat, x, default=None):
    m = re.search(pat, x)
    return float(m.group(1)) if m else default


def nxt(evs, t, pat, within=5.0):
    """The time of the module's next event (at or after t) whose text matches pat."""
    for te, x in evs:
        if t - 1e-6 <= te <= t + within and re.search(pat, x):
            return te
    return None


def card_down(t, x, pan=0.0, dur=0.28, g=0.0):
    """A card coming down on its threads: the threads run (a short zip), it lands and catches (a soft tap)."""
    return [S(t, 'zip', x, dur=dur, pan=pan, gain_db=-3 + g), S(t + dur, 'tap', x + ' (lands on its threads)', weight=0.5, pan=pan, gain_db=-6 + g)]


def slide(t, dur, x, **o):
    o.setdefault('settle', True)
    return S(t, 'slide', x, dur=max(0.12, dur), **o)


def ss_inv(y, f):
    lo, hi = 0.0, 1.0
    for _ in range(40):
        m = (lo + hi) / 2
        if f(m) < y:
            lo = m
        else:
            hi = m
    return (lo + hi) / 2


def smoothstep(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


# ---- the approved passages (their times as approved: events_a_temp.py) ---------------------------------------------------
LAMP = [(0.020, 'switch click'), (0.100, 'lamp blip'), (0.233, 'lamp blip'), (0.400, 'lamp catches'), (0.533, 'lamp dip'),
        (1.750, '9.5 card slide start'), (2.800, '9.5 card slide stop'),
        (4.520, 'price tag slide start'), (5.120, 'price tag slide stop'),
        (5.300, 'scissors open'), (5.860, 'snip: the down payment is cut from the price'),
        (6.000, 'the slice is drawn away: slide start'), (6.620, 'slice slide stop'),
        (7.530, 'stamp: MODEL', {'lift': False}), (7.760, 'stamp lifts'),
        (8.600, 'lamp flicker'), (8.667, 'lamp flicker'), (8.700, 'lamp goes out')]
HERITAGE = [(35.20, 'Heritage photograph laid in', {'gain_db': -2}), (36.79, 'rate slip slide start'), (37.50, 'rate slip slide stop')]


# ---- the translations, module by module ------------------------------------------------------------------------------------
def tr_median(t, x, evs):
    # r2: the 10% and 20% portions (the two measures kept apart)
    if re.search(r'^the bottom (tenth|fifth) of .* lights (gold|teal)', x):
        return [S(t, 'window_on', x, gain_db=-7, pan=0.0)]
    if x.startswith('card 10% OF INCOME'):
        return card_down(t, x, -0.1, 0.26) + [S(t + 0.40, 'tap', x + ' (a small bounce)', weight=0.3, gain_db=-14)]
    if x.startswith('card 20% OF THE PRICE'):
        return card_down(t, x, 0.1)
    if x.startswith('the torn tenth comes free and drops'):
        return [S(t, 'rustle', x, dur=0.18, weight=0.35, gain_db=-8)]
    if x.startswith('the tenth drops into the brass clip'):
        return [S(t, 'clip', x, gain_db=-6)]
    if x.startswith('the 10% card is lowered on its threads'):
        return [S(t, 'zip', x, dur=max(0.4, K('median', 'T_LOW1', 13.80) - t), gain_db=-9)]
    if x.startswith('the 10% card settles'):
        return [S(t, 'tap', x, weight=0.45, pan=-0.2, gain_db=-6)]
    if x.startswith('cut in'):
        return [S(t, 'relay', x, gain_db=2)]
    if 'households slide along the rail' in x:
        d = (nxt(evs, t, r'^they settle;') or t + 0.87) - t
        return [slide(t, d, x, pan=-0.45, gain_db=-3, settle=False, kind='even'), slide(t + 0.06, d - 0.06, x, pan=0.40, gain_db=-5, settle=False, kind='even'),
                slide(t + 0.12, d - 0.12, x, pan=-0.05, gain_db=-6, settle=False, kind='even'), S(t, 'zip', x + ' (the rail)', dur=d, gain_db=-8)]
    if x.startswith('they settle;'):
        return [S(t, 'tap', x, weight=0.5, gain_db=-5)]
    if re.search(r'(LOWEST|LOWER) .*cards? come down', x):
        return card_down(t, x, -0.65) + card_down(t + 0.01, x, 0.65)
    m = re.search(r'two windows click off.*pair (\d) of (\d)', x)
    if m:
        p = 0.8 - 0.17 * (int(m.group(1)) - 1)
        return [S(t, 'window_off', x, pan=-p, gain_db=2), S(t + 0.012, 'window_off', x, pan=p, gain_db=2)]
    if 'middle window brightens' in x:
        return [S(t, 'window_on', x, gain_db=0)]
    if 'THE HOUSEHOLD IN THE MIDDLE comes down' in x:
        return card_down(t, x, 0.0, 0.26) + [S(t + 0.40, 'tap', x + ' (a small bounce)', weight=0.3, gain_db=-14)]
    if 'tears along the perforation' in x:
        d = (nxt(evs, t, r'comes free') or t + 0.19) - t
        return [S(t, 'tear', x, dur=max(0.18, d), perforated=True, pan=0.0)]
    if 'comes free and flutters down' in x:
        return [S(t, 'rustle', x, dur=0.55, weight=0.4, gain_db=-6)]
    if 'cranes down' in x:
        return [S(t, 'whoosh', x, dur=max(0.5, K('median', 'T_CR1', 13.42) - t), gain_db=-6)]
    if 'new homes stand up' in x:
        hs = K('median', 'HSTART', [2, 4, 0, 3, 1])
        out = [S(t + 0.08 * hs[j], 'stand', x + ' (home %d)' % (j + 1), weight=0.75, pan=-0.6 + 0.3 * j, gain_db=-2) for j in range(5)]
        return out + [S(t + 0.15, 'zip', x + ' (the PRICE tags drop in)', dur=0.45, gain_db=-8)]
    if 'new homes slide along the floor' in x:
        d = (nxt(evs, t, r'they settle in order') or t + 0.60) - t
        return [slide(t, d, x, pan=-0.35, gain_db=-3, settle=False), slide(t + 0.04, d - 0.04, x, pan=0.35, gain_db=-5, settle=False)]
    if x.startswith('they settle in order'):
        return [S(t, 'tap', x, weight=0.5, gain_db=-6)]
    if 'the tenth lands' in x:
        return [S(t, 'tap', x, weight=0.45, gain_db=-3)]
    if 'is cut free (snip)' in x:
        return [S(t, 'snip', x, gain_db=-4), S(t + 0.02, 'zip', x + ' (drops on two threads)', dur=0.15, gain_db=-10)]
    if re.search(r'(20% DOWN|MEDIAN NEW HOME) card comes down|card MEDIAN NEW HOME comes down', x):
        return card_down(t, x, 0.0)
    if 'other homes go dark' in x:
        return [S(t, 'window_off', x, gain_db=0), S(t + 0.02, 'window_on', x + ' (the porch lamp)', gain_db=-2)]
    if 'camera pushes in' in x:
        return [S(t, 'whoosh', x, dur=max(0.4, K('median', 'T_CUT', 15.967) - t), gain_db=-8)]
    if 'branch passes the lens' in x:
        return [S(t, 'leaves', x, dur=0.5)]
    return None


def tr_street(t, x, evs):
    m = re.search(r'^slip (\d+) drops onto stone.*landing at ([\d.]+)', x)
    if m:
        k = int(m.group(1))
        return [S(float(m.group(2)), 'tap', x, weight=0.4, pan=-0.2 + 0.04 * k, gain_db=-7)]
    if x.startswith('the front yard') or x.startswith('cut to the view') or x.startswith('end of this shot'):
        return []
    if 'leafy branch' in x:                              # the wipe: median.py's branch event carries its sound
        return []
    if 'windows of the median new home come on' in x:
        return [S(t, 'window_on', x, gain_db=-2)]
    if 'flaps clatter' in x:
        if 'blank' in x and 'off screen' in x:
            return []
        land = int(re.search(r'at frame (\d+)', x).group(1)) / FPS
        span = K('street', 'Street', None).FLIP / FPS if hasattr(K('street', 'Street', None), 'FLIP') else 0.2
        return [S(land, 'flip', x, span=span, turns=2, flaps=4, pan=0.2)]
    if 'fly up out of frame' in x:
        return [S(t, 'zip', x, up=True, dur=0.8), S(t + 0.1, 'zip', x, up=True, dur=0.7, gain_db=-3)]
    m = re.search(r'light sweeps .*until ([\d.]+)', x)
    if m:
        return [S(t, 'whoosh', x, dur=float(m.group(1)) - t, gain_db=-2)]
    if re.search(r'^slip on stone \d+ lifts off', x):
        return [S(t, 'lift', x, pan=0.2)]
    m = re.search(r'door of 1970 slides down the walk.*\(lands ([\d.]+)\)', x)
    if m:
        land = float(m.group(1))
        return [S(t, 'door_slide', x, dur=land - t, stones=4), S(land, 'door_close', x + ' (lands: a recorded door close, r2)', gain_db=-6)]
    m = re.search(r'^placard .*comes down(?: on threads)?(?:; goes up at ([\d.]+))?', x)
    if m:
        out = card_down(t, x, 0.0, 0.6, g=3)
        if m.group(1):
            out.append(S(float(m.group(1)), 'zip', x + ' (goes up)', up=True, dur=0.55))
        return out
    if re.search(r'^placard .*goes up$', x):
        return [S(t, 'zip', x, up=True, dur=0.55, gain_db=-3)]
    m = re.search(r'wall of payment coupons rises.*\((\d+) courses, until ([\d.]+)\)', x)
    if m:
        n, t1 = int(m.group(1)), float(m.group(2))
        out = [S(t + (t1 - t) * (1 - (1 - k / float(n)) ** (1 / 1.6)), 'course', x + ' (course %d)' % k, k=k, gain_db=0.1 * k) for k in range(1, n + 1)]
        return out + [S(t1 + 0.02, 'heavy', x + ' (the wall is complete)')]
    m = re.search(r'tabs (\d{4}) \(([\d.]+)\) and (\d{4}) \(([\d.]+)\) pop on', x)
    if m:
        return [S(t, 'zip', x + ' (the thread)', dur=0.3, gain_db=-8), S(float(m.group(2)), 'stand', x + ' (tab %s)' % m.group(1), pan=0.4, gain_db=-2),
                S(float(m.group(4)), 'stand', x + ' (tab %s)' % m.group(3), pan=0.4, gain_db=-2)]
    if 'AS A SHARE OF HOUSEHOLD INCOME lights' in x:
        return [S(t, 'window_on', x, gain_db=-4)]
    m = re.search(r'camera cranes up .*until ([\d.]+)', x)
    if m:
        return [S(t, 'whoosh', x, dur=float(m.group(1)) - t)]
    if 'ribbon unrolls' in x:
        return [S(t, 'receipt', x, dur=0.85)]
    m = re.search(r'wall sinks from (\d+) to (\d+) courses, until ([\d.]+)', x)
    if m:
        a, b, t1 = int(m.group(1)), int(m.group(2)), float(m.group(3))
        return [S(t + (t1 - t) * ss_inv(j / float(a - b), smoothstep), 'course', x + ' (course %d off)' % (a - j), k=20 - j, gain_db=1) for j in range(1, a - b + 1)]
    m = re.search(r'door of 1981 slides back .* at ([\d.]+)', x)
    if m:
        land = float(m.group(1))
        return [S(t, 'door_slide', x, dur=land - t, stones=2), S(land, 'door_close', x + ' (home: a recorded door close, r2)', gain_db=-8)]
    if re.search(r'price tag .*comes back down', x):
        return card_down(t, x, 0.0, 0.85, g=3)
    return None


def tr_couple(t, x, evs):
    m = re.search(r'^footstep, (his|her)', x)
    if m:
        his = m.group(1) == 'his'
        k = sum(1 for te, xe in evs if te < t and xe.startswith('footstep, ' + m.group(1)))
        return [S(t, 'footstep', x, shoe='leather' if his else 'heel', weight=1.0 if his else 0.8, pan=0.3 if his else -0.3,
                  scuff=0.35 + 0.25 * (k % 2), gain_db=-1 if his else -2)]
    m = re.search(r'the (left|right) window lights', x)
    if m:
        return [S(t, 'window_on', x, pan=-0.35 if m.group(1) == 'left' else 0.35)]
    m = re.search(r'^(her|his) envelope lifts', x)
    if m:
        return [S(t, 'rustle', x, dur=0.3, weight=0.6, pan=-0.3 if m.group(1) == 'her' else 0.3, gain_db=-2)]
    if x.startswith('both turn'):
        return [S(t, 'cloth', x, dur=0.45), S(t + 0.05, 'rustle', x, dur=0.35, weight=0.5, gain_db=-3)]
    if 'door frame slides out' in x:
        return [slide(t, 0.75, x, kind='in_out', weight=1.3, bright=0.7, gain_db=-2)]
    if 'falls open' in x:
        return [S(t, 'tab_flap', x, fall=0.30, pan=0.1)]
    if x.startswith('he nods'):
        return [S(t, 'rustle', x, dur=0.25, weight=0.4, gain_db=-5), S(t, 'cloth', x, dur=0.3, gain_db=-4)]
    return None


def tr_title(t, x, evs):
    if re.search(r'card slide start', x):
        stop = nxt(evs, t, r'card slide stop') or t + 0.9
        return [slide(t, stop - t + 0.05, x, settle=False), S(stop, 'tap', x + ' (the card settles)'), S(stop, 'heavy', x + ' (the card settles)', gain_db=-6)]
    if re.search(r'card slide stop|lamp dims', x):
        return []
    return None


def tr_clock(t, x, evs):
    if x == 'dial lands':
        a = K('clock', 'DIAL_IN', (63.50, 64.13))[0]
        return [slide(a, t - a, x, weight=1.3), S(t, 'tap', x, gain_db=2)]
    if x == 'chalk frame starts':
        a, b = K('clock', 'FRAME_DRAW', (66.30, 67.55))
        return [S(t, 'chalk', x, dur=b - a, dashes=13, pan=-0.45)]
    if x == 'slip lands':
        a = K('clock', 'FRAME_SLIP', (67.70, 68.25))[0]
        return [slide(a, t - a, x, pan=-0.2)]
    if x == 'stamp':
        st = K('clock', 'STAMP', (72.06, 72.40, 72.62, 72.98))
        return [S(t, 'stamp', x, lift=False), S(st[2], 'stamp_lift', x + ' (lifts)')]
    m = re.match(r'pay slip (\d)', x)
    if m:
        k = int(m.group(1)) - 1
        a = K('clock', 'SLIPS', [(74.75, 75.25), (75.55, 76.02), (76.35, 76.82)])[k][0]
        return [slide(a, t - a, x, pan=(0.6, 0.2, 0.5)[k % 3])]
    if x == 'slips join':
        a = K('clock', 'JOIN', (77.45, 77.86))[0]
        return [slide(a, t - a, x, pan=0.3)]
    if x == 'band':
        a = K('clock', 'BAND', (77.95, 78.45))[0]
        return [slide(a, t - a, x, pan=0.3)]
    if x == 'interest offered':
        a = K('clock', 'INTEREST', (79.40, 79.92, 80.24, 80.70))[0]
        return [slide(a, t - a, x, pan=0.55)]
    if x == 'interest taken away':
        b = K('clock', 'INTEREST', (79.40, 79.92, 80.24, 80.70))[3]
        return [slide(t, b - t, x, pan=0.7)]
    if x == 'pin tag':
        return [S(t, 'pin', x, pan=-0.45)]
    if x == 'pin pay':
        return [S(t, 'pin', x, pan=0.45)]
    if 'domed glass' in x:
        a = K('clock', 'DOME', (83.22, 83.80))[0]
        return [S(a, 'whoosh', x + ' (lowered)', dur=max(0.3, t - a), gain_db=-8), S(t, 'glass_set', x)]
    if x == 'tick':
        return [S(t, 'tick', x)]
    return None


TAB_PAN = [(r'MEDIAN NEW HOME, 1970', -0.45), (r'MEDIAN HOUSEHOLD, 1970', 0.35), (r'MEDIAN NEW HOME, 2025', -0.55),
           (r'MEDIAN HOUSEHOLD, 2025', -0.3), (r'(5\.4|9\.5) \u00b7', 0.35), (r'1970', -0.3), (r'2025', 0.3), (r'1981', 0.0)]


def tab_pan(x):
    for p, v in TAB_PAN:
        if re.search(p, x):
            return v
    return 0.0


def tr_lowtable(t, x, evs):
    if x.startswith('lamp dips; comes back'):
        return [S(t, 'dip', x)]
    if x.startswith('five paper houses slide in'):
        return [slide(t + 0.10 * i, 0.45, x + ' (house %d)' % (i + 1), pan=-0.65 + 0.1 * i, gain_db=-3 - (i % 2)) for i in range(5)]
    if x.startswith('five pay strips slide in'):
        return [slide(t + 0.09 * i, 0.42, x + ' (strip %d)' % (i + 1), pan=0.2 + 0.08 * i, gain_db=-4 - (i % 2)) for i in range(5)]
    if x.startswith('flip tab stands up'):
        f = next((xe for te, xe in evs if t < te <= t + 1.5 and xe.startswith('flip:')), '')
        return [S(t, 'stand', x, pan=tab_pan(f))]
    if x.startswith('flip:'):
        return [S(t, 'flip', x, span=6 / FPS, turns=1, flaps=2, pan=tab_pan(x))]
    if x.startswith('tab laid face down'):
        f = next((xe for te, xe in reversed(evs) if te < t and xe.startswith('flip:')), '')
        return [S(t, 'fold', x, pan=tab_pan(f))]
    if x.startswith('both labels laid face down'):
        return [S(t, 'fold', x, pan=-0.55), S(t + 0.03, 'fold', x, pan=-0.3, gain_db=-1)]
    if x.startswith('brass pin'):
        return [S(t, 'pin', x, pan=0.35)]
    if x.startswith('tear:'):
        return [S(t, 'tear', x, dur=0.4, pan=0.35)]
    if 'slips into the savings envelope' in x:
        a = K('lowtable', 'INTO_ENV', (96.05, 96.70))[0]
        return [slide(a, t - a, x, weight=0.6, pan=0.5, gain_db=-6, settle=False), S(t, 'tap', x, weight=0.5, pan=0.55, gain_db=-3)]
    if x.startswith('clock hand steps one year'):
        prev = [te for te, xe in evs if te < t and xe.startswith('clock hand steps')]
        fast = prev and t - prev[-1] < 0.15
        return [S(t, 'tick', x, pan=0.3, gain_db=-6 if fast else -3)]
    if x.startswith('receipt starts unrolling'):
        a, b = K('lowtable', 'RECEIPT', (104.55, 105.45))
        return [S(t, 'receipt', x, dur=b - a, pan=-0.4)]
    if x.startswith('side view:'):
        return [S(t, 'stand', x, pan=-0.55, gain_db=-3)]
    if x.startswith('pay strip unrolls'):
        a, b = K('lowtable', 'GROW25', (109.55, 110.65))
        return [S(t, 'receipt', x, dur=b - a, pan=-0.3, gain_db=-3)]
    if x.startswith('cut from') or x.startswith('cut on'):
        return []
    # r2: the factors track (index tabs, five buyers, binder clips) and the stacks' heading card
    if x.startswith('index tab stands up') or x.startswith('binder clip snaps onto the index tab'):
        key = 'index tab stands up' if x.startswith('index') else 'binder clip snaps'
        k = sum(1 for te, xe in evs if te < t and xe.startswith(key))
        pan = (-0.45, -0.2, 0.1)[min(k, 2)]
        if key == 'binder clip snaps':
            return [S(t, 'clip', x, pan=pan, gain_db=-2)]
        return [S(t, 'stand', x, weight=0.5, pan=pan, gain_db=-3)]
    m = re.search(r'^five paper buyers stand up.*x(\d), ([\d.]+) s apart', x)
    if m:
        n, gap = int(m.group(1)), float(m.group(2))
        return [S(t + gap * k, 'stand', x + ' (buyer %d)' % (k + 1), weight=0.45, pan=0.25 - 0.06 * k, gain_db=-7 - (k % 2))   # 4 dB under
                for k in range(n)]        # the first r2 mix: there they reached the voice's 1 to 4 kHz on the onset of "buyers" (149.6)
    if x.startswith('the queue of buyers leans in'):
        return [S(t, 'rustle', x, dur=0.5, weight=0.4, pan=0.15, gain_db=-6)]
    if x.startswith('heading card stands up'):
        return [S(t, 'stand', x, weight=0.8, pan=0.05, gain_db=-2)]
    if x.startswith('amber begins to come into the empty place of 1981'):
        return [S(t, 'relay', x, gain_db=-2)]
    if x.startswith('lumber set down'):
        return [S(t, 'lumber', x, pan=-0.3)]
    m = re.search(r'land parcel slides in; four survey stakes .*\(x(\d), ([\d.]+) s apart\)', x)
    if m:
        n, gap = int(m.group(1)), float(m.group(2))
        return [slide(t - 0.40, 0.40, x, weight=1.2, bright=0.8, settle=False, pan=-0.35)] + \
               [S(t - 0.10 + gap * k, 'knock', x + ' (stake %d)' % (k + 1), pan=-0.45 + 0.1 * k, gain_db=-2 * (k % 2)) for k in range(n)]
    if x.startswith('three paper buyers stand up'):
        return [S(t + 0.12 * k, 'stand', x + ' (buyer %d)' % (k + 1), weight=0.5, pan=0.2 + 0.12 * k, gain_db=-2) for k in range(3)]
    if x.startswith('price tag lifted a notch'):
        return [S(t, 'notch', x, pan=-0.3)]
    if x.startswith('index tab clipped'):
        return [S(t, 'clip', x, pan=0.5)]
    m = re.search(r'bundle of pay lands on the stack \((\d{4})\)', x)
    if m:
        return [S(t, 'bundle', x, pan={'1970': -0.3, '2025': 0.3}.get(m.group(1), 0.0))]
    if x.startswith('lamp warms to'):
        return [S(t, 'relay', x, gain_db=2)]
    if x.startswith('chapter two card slides onto the glass'):
        return [slide(t, 0.55, x, weight=1.2)]
    return None


def tr_blueprint(t, x, evs):
    if x.startswith('cut in: overhead'):
        b = K('blueprint', 'ROLL', (115.694, 116.40))[1]
        return [S(t, 'receipt', x, dur=max(0.3, b - t), big=True, end=False, gain_db=-2)]
    if x.startswith('the roll runs out'):
        return [S(t, 'tap', x, weight=1.4), S(t, 'heavy', x, gain_db=-14)]
    if x.startswith('brass pin pressed'):
        return [S(t, 'pin', x, pan=0.5, gain_db=0 if 'top' in x else -2)]
    if x.startswith('map card slides in'):
        d = (nxt(evs, t, r'map card stops') or t + 0.46) - t
        return [slide(t, d, x, pan=0.5)]
    if x.startswith('map card stops'):
        return []
    if x.startswith('map pin pulled out'):
        return [S(t, 'pin_pull', x, pan=0.5)]
    if x.startswith('map pin pressed into'):
        return [S(t, 'pin', x, pan=0.5, gain_db=-5)]
    if x.startswith('map card drawn away'):                       # r2: 7 dB softer than r1 (the user's note on 1:59.8): at -4 dB its
        a, b = K('blueprint', 'MAP_OUT', (t, t + 0.5))            # 1 to 4 kHz still matched the voice's for the first 100 ms of "New"
        return [slide(t, b - a, x, pan=0.65, settle=False, kind='ease_in', gain_db=-7)]
    if x.startswith('the size label lands'):
        a, b = K('blueprint', 'CARD_IN', (t - 0.3, t))
        return [slide(t - (b - a), b - a, x, settle=False, gain_db=-6), S(t, 'tap', x, weight=0.8)]
    if x.startswith('one-foot grid sweeps'):
        a, b = K('blueprint', 'GRID', (t, t + 0.95))
        return [S(t, 'shimmer', x, dur=b - a)]
    if x.startswith('walls slide out'):
        d = (nxt(evs, t, r'^walls settle') or t + 0.92) - t
        return [slide(t, d, x, pan=-0.4, weight=1.4, bright=0.7, settle=False, gain_db=-2),
                slide(t + 0.03, d - 0.03, x, pan=0.4, weight=1.4, bright=0.7, settle=False, gain_db=-4)]
    if x.startswith('walls settle'):
        return [S(t, 'tap', x, weight=1.2, gain_db=-2), S(t + 0.01, 'knock', x + ' (the wooden rule)', gain_db=-6)]
    m = re.search(r'split-flap: .*landing at ([\d.]+)', x)
    if m:
        land = float(m.group(1))
        f = K('blueprint', 'FLIP', None)
        if f is not None and abs(f[1] - land) < 0.006:
            land = f[1]
        return [S(land, 'flip', x, span=land - t, turns=1, flaps=2, pan=0.3)]
    if x.startswith('second car rolls'):
        a, b = K('blueprint', 'CAR2', (t, t + 0.93))
        return [S(t, 'toy_car', x, dur=b - a, pan=0.3)]
    if x.startswith('walls pull in a little'):
        a, b = K('blueprint', 'SHRINK', (t, t + 0.6))
        return [slide(t, min(0.7, b - a), x, weight=1.3, bright=0.7, settle=False, gain_db=-4)]
    if x.startswith('the size label is pulled up'):
        a, b = K('blueprint', 'CARD_OUT', (t, t + 0.85))
        return [S(t, 'lift', x), slide(t + 0.05, b - a, x, settle=False, kind='ease_in', gain_db=-5)]
    if x.startswith('camera starts to follow') or x.startswith('cut out'):
        return []
    if 'scored round with a blade' in x:
        a, b = K('blueprint', 'SCORE', (t, t + 0.9))
        return [S(t, 'blade_score', x, dur=b - a)]
    if 'lifts off the plan' in x:
        a, b = K('blueprint', 'LIFT', (t, t + 1.08))
        return [S(t, 'lift', x), S(t + 0.1, 'whoosh', x + ' (towards the lens)', dur=b - a, gain_db=2)]
    if x.startswith('price strip slides out'):
        a, b = K('blueprint', 'STRIP', (t, t + 0.5))
        return [slide(t, b - a, x)]
    if x.startswith('price strip grows'):
        a, b = K('blueprint', 'STRETCH', (t, t + 0.8))
        return [S(t, 'ratchet', x, dur=b - a)]
    if x.startswith('label lands on'):
        return [S(t, 'tap', x, weight=0.9)]
    return None


def tr_single(t, x, evs):
    if x.startswith('turn step, his'):                                   # r2: the two steps of his turn, soft
        return [S(t, 'footstep', x, shoe='leather', weight=0.6, heel=False, pan=-0.15, gain_db=-3)]
    if x.startswith('he sighs'):
        return [S(t, 'cloth', x, dur=0.5, gain_db=-5, pan=-0.2)]
    if x.startswith('footstep, hers (the step back lands)'):
        return [S(t, 'footstep', x, shoe='heel', weight=0.7, scuff=0.2, pan=-0.2, gain_db=-2)]
    m = re.search(r'^footstep, (his|her)', x)
    if m:
        his = m.group(1) == 'his'
        off = his and any(xe.startswith('he turns and walks off') and te < t for te, xe in evs)
        grp = [te for te, xe in evs if xe.startswith('footstep, ' + m.group(1)) and not xe.startswith('footstep, hers (')]
        grp = [te for te in grp if (te > t - 2.5 and te < t + 2.5)]
        u = (t - min(grp)) / max(1e-6, max(grp) - min(grp)) if len(grp) > 1 else 0.0
        pan = (-0.15 - 0.45 * u) if off else (-0.55 + 0.35 * u)
        k = sum(1 for te in grp if te < t)
        g = (-1 - 6 * u if off else -1) if his else -2                   # r2: his steps fade as he leaves the frame
        return [S(t, 'footstep', x, shoe='leather' if his else 'heel', weight=1.0 if his else 0.8, scuff=0.35 + 0.25 * (k % 2), pan=pan,
                  gain_db=g)]
    if re.search(r'^(he|she) lifts (his|her) pay envelope', x):
        return [S(t, 'rustle', x, dur=0.35, weight=0.7, pan=-0.2, gain_db=-2)]
    m = re.search(r'stone numerals light.*1 to (\d+).*every ([\d.]+) s', x)
    if m:
        return [S(t, 'light_ticks', x, count=int(m.group(1)), interval=float(m.group(2)))]
    m = re.search(r'sign flaps turn.*landing .* at ([\d.]+)', x)
    if m:
        land = float(m.group(1))
        return [S(land, 'flip', x, span=land - t, turns=2, flaps=2, pan=0.35)]
    if x.startswith('sign flaps turn to blank'):
        span = K('single_pay', 'FLIP', 8) / FPS
        return [S(t + span, 'flip', x, span=span, turns=2, flaps=2, pan=0.35, gain_db=-4)]
    if re.search(r'^light (turns from|back to)', x):
        return [S(t, 'relay', x, gain_db=2)]
    m = re.search(r'house slides away up the walk .*?([\d.]+) s\)', x)
    if m:
        return [S(t, 'slide_track', x, dur=float(m.group(1)), stones=6)]
    if x.startswith('the house settles at'):
        return [S(t, 'heavy', x, gain_db=-8)]
    if re.search(r'^he lowers the envelope', x):
        return [S(t, 'rustle', x, dur=0.3, weight=0.5, pan=-0.2, gain_db=-3)]
    if x.startswith('he turns and walks off'):
        return [S(t, 'cloth', x, dur=0.4, gain_db=-2, pan=-0.2)]
    m = re.search(r'house slides back down the walk to [\d.]+ \(([\d.]+) s\)', x)
    if m:
        return [S(t, 'slide_track', x, dur=float(m.group(1)), stones=3)]
    m = re.search(r'house slides up the walk and out of the top of the frame \(([\d.]+) s\)', x)
    if m:
        return [S(t, 'slide_track', x, dur=float(m.group(1)), stones=5, land=False, leave=True)]
    if x.startswith('she steps back'):
        return [S(t, 'scuff', x, pan=-0.2)]
    return None


def tr_dollhouse(t, x, evs):
    if 'house front lifts and flies' in x:
        return [S(t, 'lift', x), S(t + 0.05, 'whoosh', x, dur=0.7, gain_db=2)]
    if x.startswith('kitchen revealed') or x.startswith('camera '):
        return []
    if 'roof line glows' in x:
        return [S(t, 'window_on', x, gain_db=-4)]
    if 'look up at each other' in x:
        return [S(t, 'cloth', x, dur=0.35, gain_db=-3)]
    if x.startswith('both reach'):
        return [S(t, 'cloth', x, dur=0.3, gain_db=-4), S(t + 0.05, 'rustle', x, dur=0.3, weight=0.5, gain_db=-4)]
    if re.search(r'two envelopes (set|laid|put)', x):
        gap = num(r'(\d\.\d+) s apart', x, 0.03)
        return [S(t, 'envelope', x, weight=0.8, pan=-0.15), S(t + gap, 'envelope', x, weight=0.8, pan=0.15, gain_db=-1)]
    m = re.search(r'the (left|right) front window lights', x)
    if m:
        return [S(t, 'window_on', x, pan=-0.3 if m.group(1) == 'left' else 0.3)]
    return None


# module -> (translator, the stretches of film it owns, label)
def plan_sources():
    st = spans('street')
    wipe = K('street', 'WIPE0', 15.7167)
    return [('median', tr_median, [(st[0][0], wipe + 1e-6)]),
            ('street', tr_street, [(wipe + 1e-6, st[0][1]), st[1]]),
            ('couple', tr_couple, spans('couple')),
            ('table_shots', tr_title, spans('title')),
            ('clock', tr_clock, spans('clock')),
            ('lowtable', tr_lowtable, spans('lowtable')),
            ('blueprint', tr_blueprint, spans('blueprint')),
            ('single_pay', tr_single, spans('single')),
            ('dollhouse', tr_dollhouse, spans('dollhouse'))]


def inside(t, sp, tol=0.0):
    return any(a - tol <= t < b + tol for a, b in sp)


def clamp_to(t, sp):
    for a, b in sp:
        if a - 1 / FPS <= t < a:
            return a
        if b <= t < b + 1 / FPS:
            return b - 0.001
    return t


def build():
    """-> (EVENTS, log). log rows: (module, time, text, status, [(sound, time), ...])."""
    events = [(t, a) + tuple(o) for (t, a, *o) in LAMP] + [(t, a) + tuple(o) for (t, a, *o) in HERITAGE]
    log = [('lamp', e[0], e[1], 'approved', []) for e in LAMP] + [('heritage', e[0], e[1], 'approved', []) for e in HERITAGE]
    extra = []
    for name, tr, sp in plan_sources():
        raw = []
        for e in getattr(MODS[name], 'EVENTS', []):
            t, x = float(e[0]), str(e[1])
            opt = e[2] if len(e) > 2 else None
            raw.append((t, x, opt))
        raw.sort(key=lambda r: r[0])
        mine = [(t, x) for t, x, o in raw if inside(t, sp, 1 / FPS)]
        for t, x, opt in raw:
            if not inside(t, sp, 1 / FPS):
                if name in ('table_shots',) or (name == 'lowtable' and x.startswith('cut from')) or name == 'median' and inside(t, spans('street')):
                    log.append((name, t, x, 'not this shot', []))
                else:
                    log.append((name, t, x, 'LEFT OUT: outside the shot', []))
                continue
            t2 = clamp_to(t, sp)
            if isinstance(opt, dict) and opt.get('sound'):      # the picture asked for a sound by name: as asked
                out = [S(t2, opt['sound'], '%s: %s' % (name, x), **{k: v for k, v in opt.items() if k != 'sound'})]
            else:
                out = tr(t2, x, mine)
                if out is None:                                 # not in the vocabulary here: fx_a's word rules decide
                    out = [(t2, '%s: %s' % (name, x), dict(opt) if isinstance(opt, dict) else {})]
                else:
                    out = [(a, '%s: %s' % (name, b) if not b.startswith(name + ':') else b, o) for a, b, o in out]
            status = 'silent' if out == [] else ('by fx_a word rules' if not (out and out[0][2].get('sound')) else 'ok')
            kept = []
            for ev in out:
                if inside(ev[0], sp, 0.002):
                    kept.append(ev)
                else:
                    log.append((name, ev[0], ev[1], 'LEFT OUT: its sound lands outside the shot', []))
            events += kept
            log.append((name, t, x, status, [(ev[2].get('sound', '?'), ev[0]) for ev in kept]))
    # the light changes the low table and the blueprint draw without an event of their own (a soft relay, as elsewhere)
    for t, x in ((K('lowtable', 'STACK70', 161.04) - 1.2, 'lowtable: the lamp warms to 1970 gold (era_mix, no EVENT)'),
                 (K('lowtable', 'STACK25', 166.52) - 1.4, 'lowtable: the lamp turns 2025 teal (era_mix, no EVENT)')):
        extra.append(S(t, 'relay', x))
    for nm, era in (('LAMP_81', 'amber'), ('LAMP_14', 'white'), ('LAMP_25', 'teal')):
        v = getattr(MODS['blueprint'], nm, None)
        if v is not None:
            extra.append(S(v[0], 'relay', 'blueprint: the lamp turns %s (%s, no EVENT)' % (era, nm)))
    q = getattr(MODS['table_shots'], 'Q_IN', None)
    if q is not None:
        extra.append(slide(q[0], q[1] - q[0], 'title: the chapter one question card is laid on the title card (table_shots.Q_IN, no EVENT)'))
    for ev in extra:
        log.append((ev[1].split(':')[0], ev[0], ev[1], 'added', [(ev[2]['sound'], ev[0])]))
    events += extra
    events.sort(key=lambda e: e[0])
    return events, log


def build_beds():
    L = lambda n, d: K('lowtable', n, d)                                              # noqa: E731
    B = lambda n, d: K('blueprint', n, d)                                             # noqa: E731
    bp0, bp1 = spans('blueprint')[0]
    lt = spans('lowtable')
    sg = spans('single')[0]
    dh = spans('dollhouse')[0]
    st = spans('street')
    kitchen = nxt([(float(e[0]), str(e[1])) for e in MODS['dollhouse'].EVENTS], dh[0], r'^kitchen revealed', 10.0) or 194.747
    return [
        (0.40, 8.70, 'hum', 'white'),                                               # the light table, as approved
        (st[0][0], st[0][1], 'air'), (st[0][0], st[0][1], 'crickets', 1.0),
        (35.20, 38.60, 'hum', 'white'),                                             # the Heritage photograph, as approved
        (st[1][0], 60.40, 'air'), (st[1][0], 60.40, 'crickets', 0.6),               # the street after the crane, the couple
        (60.40, 63.50, 'hum', 'white'),                                             # the title, as approved
        (63.50, L('DIP70', 84.87), 'hum', 'white'),                                 # the clock
        (L('DIP70', 84.87), L('DIP25', 100.95), 'hum', 'gold'), (L('DIP25', 100.95), lt[0][1], 'hum', 'teal'),
        (bp0, B('LAMP_81', (bp0 + 0.6,))[0], 'hum', 'white'), (B('LAMP_81', (bp0 + 0.6,))[0], B('LAMP_14', (126.9,))[0], 'hum', 'amber'),
        (B('LAMP_14', (126.9,))[0], B('LAMP_25', (133.2,))[0], 'hum', 'white'), (B('LAMP_25', (133.2,))[0], bp1, 'hum', 'teal'),
        (lt[1][0], L('STACK70', 161.04) - 1.2, 'hum', 'white'), (L('STACK70', 161.04) - 1.2, L('STACK25', 166.52) - 1.4, 'hum', 'gold'),
        (L('STACK25', 166.52) - 1.4, lt[1][1], 'hum', 'teal'),
        (sg[0], sg[1], 'air'), (sg[0], sg[1], 'crickets', 0.8),                     # the sidewalk at dusk
        (dh[0], kitchen, 'air'), (kitchen, dh[1], 'room', 1.0), (kitchen, dh[1], 'hum', 'gold', 0.5),   # the kitchen: room tone, pendant lamp
        (lt[2][0], L('LAMP81', 210.37), 'hum', 'teal'), (L('LAMP81', 210.37), DUR, 'hum', 'amber'),
    ]


EVENTS, LOG = build()
BEDS = build_beds()


# ---- the score's cues, from the same picture -------------------------------------------------------------------------------
def _ev(mod, pat, k=0):
    hits = [float(e[0]) for e in MODS[mod].EVENTS if re.search(pat, str(e[1]))]
    return hits[k] if len(hits) > k else None


def _land(mod, pat):
    for e in MODS[mod].EVENTS:
        x = str(e[1])
        if re.search(pat, x):
            m = re.search(r'at frame (\d+)', x)
            if m:
                return int(m.group(1)) / FPS
            m = re.search(r'(?:landing|lands?)\b.*?\bat (\d+\.\d+)', x)
            if m:
                return float(m.group(1))
            return float(e[0])
    return None


def score_cues():
    """Cue name -> film seconds (or a list), for score_a.py's CUES. Only cues found in the picture are given."""
    c = {}

    def put(k, v):
        if v is not None:
            c[k] = round(float(v), 3) if not isinstance(v, (list, tuple)) else [round(float(a), 3) for a in v]
    offs = [float(e[0]) for e in MODS['median'].EVENTS if 'windows click off' in str(e[1])]
    if len(offs) == 4:
        put('median_pairs_dark', offs)
    put('median_card', _ev('median', r'THE HOUSEHOLD IN THE MIDDLE comes down'))
    put('median_card_off', _ev('median', r'new homes stand up'))
    put('homes_median', _ev('median', r'other homes go dark'))
    t0, t1 = K('street', 'T_CR0', 38.60), K('street', 'T_CR1', 42.40)
    smoother = lambda u: u * u * u * (u * (6 * u - 15) + 10)                       # noqa: E731
    put('crane_top', t0 + (t1 - t0) * ss_inv(0.97, smoother))                       # the crane is all but home
    put('couple_win1', _ev('couple', r'left window lights'))
    put('couple_win2', _ev('couple', r'right window lights'))
    put('couple_door', _ev('couple', r'door frame slides out'))
    tabs = [float(e[0]) + 0.30 for e in MODS['couple'].EVENTS if 'falls open' in str(e[1])]
    if tabs:
        put('couple_tabs', tabs)
    put('c1_gold', K('lowtable', 'DIP70', None))
    put('c1_house_70', _ev('lowtable', r'^flip: ABOUT \$23'))
    put('c1_pin_70', _ev('lowtable', r'^flip: UNDER \$9'))
    put('c1_clock_54', _ev('lowtable', r'^flip: 5\.4'))
    put('c1_teal', K('lowtable', 'DIP25', None))
    put('c1_receipt', K('lowtable', 'RECEIPT', None))
    put('c1_clock_95', _ev('lowtable', r'^flip: 9\.5'))
    put('bp_unroll', K('blueprint', 'T0', None))
    f = K('blueprint', 'FLIP', None)
    put('bp_2014', f[1] if f is not None else _land('blueprint', r'split-flap'))
    car = K('blueprint', 'CAR2', None)
    put('bp_bedroom', car[1] if car is not None else None)                          # the second car is home in the new bay
    sh = K('blueprint', 'SHRINK', None)
    put('bp_shrink', sh[0] if sh is not None else None)
    li = K('blueprint', 'LIFT', None)
    put('bp_tile', li[0] if li is not None else None)
    put('bp_38', _ev('blueprint', r'^label lands on'))
    put('ing_build', K('lowtable', 'BUILD', None))
    put('ing_land', K('lowtable', 'LAND', None))
    put('ing_buyers', K('lowtable', 'BUYERS', None))
    put('ing_push', K('lowtable', 'LIFTS', None))
    put('ing_tabs', K('lowtable', 'CLIPS', None))
    put('bundles_27', _ev('lowtable', r'^flip: 2\.7'))
    put('bundles_48', _ev('lowtable', r'^flip: 4\.8'))
    put('walk_man_52', _land('single_pay', r'landing 5\.2'))
    put('walk_man_115', _land('single_pay', r'landing 11\.5'))
    put('man_lowers', _ev('single_pay', r'^he lowers the envelope'))
    put('walk_woman_88', _land('single_pay', r'landing 8\.8'))
    put('walk_woman_14', _land('single_pay', r'landing NEARLY 14'))
    put('woman_steps_back', _ev('single_pay', r'^she steps back'))
    put('c1_amber', K('lowtable', 'LAMP81', None))
    put('stack_81', _ev('lowtable', r'^flip: 3\.6'))
    cd = K('lowtable', 'CARD2', None)
    put('card2', cd[0] if cd is not None else None)
    return c


def check():
    print('%d events, %d beds' % (len(EVENTS), len(BEDS)))
    bad = 0
    for mod, t, x, status, snd in LOG:
        mark = '!!' if status.startswith('LEFT OUT') or status == 'by fx_a word rules' else '  '
        bad += mark == '!!'
        s = ', '.join('%s@%.3f' % (a, b) for a, b in snd)
        print('%s %-11s %8.3f  %-20s %-60s %s' % (mark, mod, t, status, x[:60], s))
    print('needs a look: %d' % bad)
    # every flip / sign / tab: where its sound lands against the time the picture lists
    print('\nflips, signs and tabs (listed time -> where the sound lands):')
    for mod, t, x, status, snd in LOG:
        if re.search(r'flip|sign|\btabs?\b|split-flap|labels? laid|stands up|pop on', x, re.I) and snd:
            print('  %-11s listed %8.3f  %-58s -> %s' % (mod, t, x[:58], ', '.join('%s %.3f' % (a, b) for a, b in snd)))


if __name__ == '__main__':
    if sys.argv[1:2] == ['cues']:
        import json
        txt = json.dumps(score_cues(), indent=1)
        if len(sys.argv) > 2:                                  # score_a.py reads it from a file (the modules may print)
            open(sys.argv[2], 'w').write(txt + '\n')
        print(txt)
    else:
        check()
