#!/usr/bin/env python3
"""check_labels.py [FIRST LAST [STEP]]: every line of lettering on a flat card in Chapter 2, measured against its paper.

Runs the scene at a small size, every STEP frames (15), and lists each label with the frames it is on, its width and the width
of its card. A line that comes closer than 7 units to either edge is marked. A label only shows up if a sampled frame shows it.
"""
import collections
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.dirname(HERE)
sys.path[:0] = [P] + [os.path.join(P, d) for d in ('b', 'opening', 'ch1')] + [os.path.join(os.path.dirname(P), 'frames')]
import craft                                                 # noqa: E402
import stage                                                 # noqa: E402
import c2                                                    # noqa: E402

a = [int(v) for v in sys.argv[1:]] or [6626, 11617]
seen, now = collections.defaultdict(list), [0]
flat, w_drawn = stage.Stage.card_flat, [0.0]


def card_flat(self, c, through, x, y, deg, w, h, lines=(), *r, **k):
    out = flat(self, c, through, x, y, deg, w, h, lines, *r, **k)
    for ln in lines:
        seen[ln[0]].append((now[0], self.tp(ln[0], ln[1], ln[2] if len(ln) > 2 else None)[1], w_drawn[0]))
    return out


paper = craft.paper


def measured(c, kit, path, *r, **k):
    b = path.getBounds()
    w_drawn[0] = b.width()
    return paper(c, kit, path, *r, **k)


craft.paper = stage.craft.paper = measured
stage.Stage.card_flat = card_flat
sc = c2.Scene(320, 180)
for f in range(a[0], a[1] + 1, a[2] if len(a) > 2 else 15):
    now[0] = f
    sc.frame(f)
bad = 0
for s, v in seen.items():
    text, card = max(x[1] for x in v), min(x[2] for x in v)
    tight = card - text < 14
    bad += tight
    print('%-54s text %4d  paper %4d  frames %d to %d%s' % (s, text, card, v[0][0], v[-1][0], '   TOO TIGHT' if tight else ''))
print(len(seen), 'labels,', bad, 'too tight')
sys.exit(bool(bad))
