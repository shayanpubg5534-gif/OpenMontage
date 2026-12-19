"""Shared by the animatic's shot lists: the locked narration's word times, chapter frames, the corner marker."""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RD = os.path.dirname(HERE)
EP = os.path.dirname(RD)
sys.path.insert(0, HERE)
TIMING = os.path.join(EP, 'phase8', 'narration_r52', 'data', 'timing.json')
_T = json.load(open(TIMING))
FILM_END = 966.5


def _norm(s):
    return re.sub(r"[^a-z0-9%$.]", '', s.lower()).rstrip('.')


def W(line, word=0, nth=0, end=False):
    """Film time of a word of a locked line: by index, or by its text (first match, or the nth)."""
    ws = _T[line]['w']
    if isinstance(word, int):
        w = ws[word]
    else:
        k = _norm(word)
        hits = [w for w in ws if _norm(w[2]).startswith(k)]
        if not hits:
            raise KeyError('%s: %s' % (line, word))
        w = hits[nth]
    return w[1] if end else w[0]


def S(line):
    return _T[line]['s']


def E(line):
    return _T[line]['e']


CHAPTERS = [  # (number, title, first second, last second)
    (0, 'Cold open', 0.0, 60.2),
    (1, 'The clock', 60.2, 217.6),
    (2, 'The money', 217.6, 383.94),
    (3, 'The 2020 window', 383.94, 547.5),
    (4, 'Paychecks and place', 547.5, 644.81),
    (5, 'Why prices pulled away', 644.81, 856.71),
    (6, 'The door', 856.71, FILM_END),
]
