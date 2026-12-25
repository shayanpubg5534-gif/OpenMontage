#!/usr/bin/env python3
"""Section A number-sync audit: every picture event that shows a number, against the narration word that says it.

The user's rule (Dec 19 notes, item 3): a year and its value change together, on the spoken word. This lists every
event in the picture modules' EVENTS whose text holds a number, finds the nearest narration word carrying the same
number (or the spoken year), and prints the gap. Anything more than 0.25 s early or 0.6 s late is flagged.

    python3 tools/flip_sync_a.py [OUT.txt]
"""
import importlib
import os
import re
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
import common                                      # noqa: E402

MODULES = ['opening.median', 'opening.street', 'opening.couple', 'opening.table_shots', 'opening.clock',
           'ch1.lowtable', 'ch1.blueprint', 'ch1.single_pay', 'ch1.dollhouse']
WORDS = {'nine': '9', 'two': '2', 'five': '5', 'fourteen': '14', 'eleven': '11', 'forty': '40'}
EARLY, LATE = 0.25, 0.6


def events():
    out = []
    for name in MODULES:
        m = importlib.import_module(name)
        for e in getattr(m, 'EVENTS', []):
            if isinstance(e, dict):
                t, text = e.get('t'), e.get('what') or e.get('action') or str(e)
            else:
                t, text = e[0], e[1]
            out.append((float(t), str(text), name))
    return sorted(out)


def nums(s):
    return [x.replace(',', '') for x in re.findall(r'\d[\d,]*(?:\.\d+)?', s)]


def words():
    tm = common.timing()
    out = []
    for line, d in tm.items():
        for w in d['w']:
            txt = w[2].lower()
            k = nums(txt) or ([WORDS[re.sub(r'\W', '', txt)]] if re.sub(r'\W', '', txt) in WORDS else [])
            out.append((w[0], w[2], line, k))
    return out


def main():
    W = words()
    rows, bad = [], 0
    for t, text, mod in events():
        if t > 220.87 or not re.search(r'flip|flap|clatter|label lands|placard|\btabs?\b', text, re.I):
            continue
        m = re.search(r'at frame (\d+)', text)          # where an event names its own landing, audit the landing
        if m:
            t = int(m.group(1)) / 30.0
        else:
            m = re.findall(r'(?:\bat|\blands) (\d{2,3}\.\d+)', text)
            if m:
                t = float(m[-1])
        body = re.sub(r'at frame \d+|(?:\bat|\blands|until) \d{2,3}\.\d+|\(\d{2,3}\.\d+\)', '', text)
        ns = nums(body)
        if not ns:
            continue
        best = None
        for n in ns:
            base = n.split('.')[0]
            for wt, wtext, line, k in W:
                if abs(t - wt) > 4.0:
                    continue
                if any(x == n or x == base or x.startswith(n) for x in k):
                    d = t - wt
                    if best is None or abs(d) < abs(best[0]):
                        best = (d, wt, wtext, line)
        if best is None:
            on = re.search(r', on (\S+)', text)       # the street's clock names the word it lands on
            if on:
                for wt, wtext, line, k in W:
                    if abs(t - wt) <= 1.0 and wtext.lower().strip(',.:"') == on.group(1).lower().strip(',.:"'):
                        best = (t - wt, wt, wtext, line)
        if best is None:
            rows.append(f'{t:8.2f}  {text[:58]:58s}  (no spoken match)   {mod}')
            continue
        d, wt, wtext, line = best
        flag = '  <-- CHECK' if (d < -EARLY or d > LATE) else ''
        bad += bool(flag)
        rows.append(f'{t:8.2f}  {text[:58]:58s}  word "{wtext}" {wt:7.2f} ({line})  gap {d:+.2f}{flag}   {mod}')
    rows.append(f'\n{bad} flagged of {len(rows)} numeric events (early > {EARLY}s or late > {LATE}s).')
    out = '\n'.join(rows)
    if len(sys.argv) > 1:
        open(sys.argv[1], 'w').write(out + '\n')
    else:
        print(out)


if __name__ == '__main__':
    main()
