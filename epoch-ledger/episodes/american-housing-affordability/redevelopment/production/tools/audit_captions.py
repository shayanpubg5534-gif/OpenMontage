#!/usr/bin/env python3
"""Caption text and timing, word for word, against the locked narration and an earlier delivery.

    audit_captions.py OLD.srt OLD.vtt NEW.srt NEW.vtt [REPORT.json]

Page breaks are ignored; every word, its order and its spelling are compared. Checks, in order:
  1. the drawn captions (captions.pages(), what is painted on the film) against the locked word list caps.json: same words,
     same start and end in milliseconds
  2. caps.json against timing.json, the word times of the locked narration itself
  3. OLD against NEW, and SRT against VTT, as text; words that differ are listed
  4. each cue of NEW starts with its first word and holds at least to the end of its last one
"""
import difflib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROD = os.path.dirname(HERE)
sys.path.insert(0, PROD)
import captions as C                                          # noqa: E402

SIGN = 'This is The Epoch Ledger. Understanding the past. Decoding the present.'.split()


def cues(p):
    out = []
    for b in re.split(r'\n\s*\n', open(p, encoding='utf-8').read().replace('\r', '')):
        L = [x for x in b.strip().split('\n') if x]
        k = next((i for i, x in enumerate(L) if '-->' in x), None)
        if k is None:
            continue
        t = [sum(float(v.replace(',', '.')) * m for v, m in zip(x.strip().split(' ')[0].split(':'), (3600, 60, 1))) for x in L[k].split('-->')]
        out.append((t[0], t[1], ' '.join(L[k + 1:])))
    return out


def words(cs):
    return [w for c in cs for w in c[2].split()]


def differ(a, b):
    out = []
    for op, i, j, k, l in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op != 'equal':
            out.append((' '.join(a[max(0, i - 2):j + 2]), ' '.join(b[max(0, k - 2):l + 2])))
    return out


def main(o_srt, o_vtt, n_srt, n_vtt, rep=None):
    C.LAST, C._P = 1e9, None
    R = {}
    drawn = [tuple(w) for p in C.pages() for w in p['w']]
    lock = [tuple(w) for p in json.load(open(C.CAPS)) for w in p['w']]
    R['words drawn on the film'], R['words in the locked list'] = len(drawn), len(lock)
    R['drawn times identical to the locked list'] = [w[:2] for w in drawn] == [w[:2] for w in lock]
    R['spelling changed on purpose'] = [(a[2], b[2], round(a[0] / 1000, 2)) for a, b in zip(lock, drawn) if a[2] != b[2]]
    T = json.load(open(os.path.join(os.path.dirname(C.CAPS), 'timing.json')))
    spoken = [w for k in sorted(T, key=lambda k: T[k]['s']) for w in T[k]['w']]
    R['words in the narration timing'] = len(spoken)
    if len(spoken) == len(lock):
        d = [abs(a[0] * 1000 - b[0]) for a, b in zip(spoken, lock)]
        R['largest start difference, narration against captions, ms'] = round(max(d), 1)
        R['text differences, narration against captions'] = [(a[2], b[2], round(b[0] / 1000, 2)) for a, b in zip(spoken, lock) if a[2] != b[2]]
    else:
        R['text differences, narration against captions'] = differ([w[2] for w in spoken], [w[2] for w in lock])
    F = {k: cues(p) for k, p in (('old srt', o_srt), ('old vtt', o_vtt), ('new srt', n_srt), ('new vtt', n_vtt))}
    for k, c in F.items():
        w = words(c)
        R[k] = dict(cues=len(c), words=len(w), narration=len(w) - (len(SIGN) if w[-len(SIGN):] == SIGN else 0), sign_off=w[-len(SIGN):] == SIGN)
    R['old srt against old vtt'] = differ(words(F['old srt']), words(F['old vtt']))
    R['new srt against new vtt'] = differ(words(F['new srt']), words(F['new vtt']))
    R['old against new, words'] = differ(words(F['old srt']), words(F['new srt']))
    R['new file against the words drawn on the film'] = differ([w[2] for w in drawn] + SIGN, words(F['new srt']))
    n, bad = 0, []
    for a, b, tx in F['new srt']:
        k = len(tx.split())
        g = drawn[n:n + k]
        n += k
        if len(g) == k and (abs(a - g[0][0] / 1000) > 0.35 or b < g[-1][1] / 1000 - 0.05):
            bad.append((round(a, 2), tx, round(a - g[0][0] / 1000, 3), round(b - g[-1][1] / 1000, 3)))
    R['cues that start more than 0.35 s from their first word, or end before their last'] = bad
    dur = sorted((round(b - a, 3), tx) for a, b, tx in F['new srt'])
    R['shortest cues, s'] = dur[:4]
    R['overlapping cues'] = sum(q[0] < p[1] - 1e-6 for p, q in zip(F['new srt'], F['new srt'][1:]))
    if rep:
        json.dump(R, open(rep, 'w'), indent=1, ensure_ascii=False)
    for k, v in R.items():
        print('%-75s %s' % (k, v if not isinstance(v, list) or len(str(v)) < 700 else str(v)[:700] + ' ...'))


if __name__ == '__main__':
    main(*sys.argv[1:])
