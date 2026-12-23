#!/usr/bin/env python3
"""Chapters 3 to 6, the last pass over the effects (December 23): what the director heard as sharp, and everything like it.

    final.py EVENTS_R2.json OUT.json [--trim AUDIT.json ...]

Flagged by ear: the house sliding away after "They didn't" (944.4 s), the payment wall landing (391 s), the payment sheets
(447.5 to 451 s). sound/audit_fx.py found the same two causes elsewhere: paper sounds used for heavy things, and bright
edges over 2.5 kHz. Heavy things now glide and settle, sheets are drawn without their crackle, small bright sounds are
lower and duller, and the mix holds the whole effects bus (soft.soften). The six approved steps before the door stay six;
they fall on the new walk's own landings.
--trim takes audits of mixes made with this list and turns down what still stands out.
"""
import json
import sys

STEPS = [(940.066, 'man', -12.0), (940.686, 'woman', -17.2), (941.624, 'man', -12.4), (942.244, 'woman', -13.0), (943.182, 'man', -12.2), (943.702, 'man', -11.6)]
DUST = {'leaves': (-7, 2800), 'clip': (-6, 2600), 'pin_pull': (-6, 2600), 'chalk': (-5, 3000), 'cloth': (-4, 3200), 'receipt': (-8, 2600), 'rustle': (-4, 3000), 'light_ticks': (-4, 3400)}


def edit(ev):
    out = []
    for t, act, o, part in ev:
        o = dict(o)
        s, w = o['sound'], o.get('weight', 1.0)
        if s == 'footstep' and part and 939 < t < 945:
            continue
        if act == 'the payment wall sinks' and t < 400:
            o.update(sound='glide', dur=1.25, gain_db=-7.0, soft=0)
        elif s == 'slide' and w >= 1.3:                                          # walls that sink and stand up again
            o.update(sound='glide', dur=o.get('dur', 0.5) + 0.15, gain_db=-9.0, weight=0.9, soft=0)
        elif s == 'heavy':
            o.update(sound='settle', gain_db=min(o.get('gain_db', 0.0), -6.0) + 1.0, soft=0)
        elif 'payment sheet' in act:
            o.update(sound='sheet', dur=0.55, gain_db=-12.0, soft=0)
        elif act == 'it grows by 41 percent':
            o.update(sound='sheet', dur=1.6, gain_db=-14.0, soft=0)
        elif s == 'door_slide' and act.startswith('the house slides away'):
            o.update(sound='glide', dur=2.3, away=True, weight=1.1, up=0.30, gain_db=-1.0, soft=0)
        elif s == 'whoosh' and act.startswith('the house slides away'):
            continue                                                            # one sound, not two
        elif s == 'slide_track' and t < 960:                                     # a house that moves along the street
            o.update(sound='glide', dur=o.get('dur', 1.0) + 0.3, weight=1.2, gain_db=-7.0, soft=0)
        elif s == 'whoosh':
            o.update(sound='glide', gain_db=-9.0, soft=0)
        elif s == 'slide':                                                       # cards on threads: no landing, less hiss
            o.update(settle=False, soft=min(o.get('soft', 4200), 3000), gain_db=o.get('gain_db', 0.0) - 2.0)
        elif s in DUST:
            g, c = DUST[s]
            o.update(gain_db=o.get('gain_db', 0.0) + g, soft=c)
        out.append([t, act, o, part])
    for i, (t, who, g) in enumerate(STEPS):
        out.append([t, who + ' walks', dict(sound='footstep', gain_db=g, soft=1500 + 97 * i, weight=0.85, pan=-0.2 if who == 'man' else -0.35, pair=False), 'log'])
    return sorted(out, key=lambda q: q[0])


def trim(ev, audits):
    """What still stands out in a mix made with this list goes down by as much as it is over, and loses some of its top."""
    n = 0
    for p in audits:
        over = {(round(q['t'], 3), q['what']): q for q in json.load(open(p))}
        for e in ev:
            q = over.get((round(e[0], 3), e[1]))
            if q and q['score'] > 0.5 and e[2]['sound'] != 'footstep':
                e[2]['gain_db'] = round(e[2].get('gain_db', 0.0) - min(6.0, q['score']), 2)
                if q['jump'] - 16 >= q['score'] - 0.2 or q['edge'] + 40 >= q['score'] - 0.2:
                    e[2]['soft'] = max(900, int((e[2].get('soft') or 4000) * 0.75))
                n += 1
    print(n, 'turned down after measuring')
    return ev


if __name__ == '__main__':
    a = sys.argv[1:]
    ev = edit(json.load(open(a[0])))
    if '--trim' in a:
        ev = trim(ev, a[a.index('--trim') + 1:])
    json.dump(ev, open(a[1], 'w'), indent=0)
    print(len(ev), 'effects;', sum(e[2]['sound'] == 'footstep' for e in ev), 'footsteps')
