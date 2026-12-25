#!/usr/bin/env python3
"""Reads a narration the way a listener gets it: sentence by sentence, without the picture.

    python3 scripts/ear_check.py CAPTIONS.srt | SCRIPT.txt        exit code 1 if a sentence is marked

It marks places where a wrong reading is likely; a person decides. The marks:
  each/total   "each", "every", "apiece" in a sentence with three or more quantities: does the last one belong to one or to all?
               (Episode 006: "the 32 with more than a thousand homes each held nearly 450,000 homes" was heard as 450,000 for each)
  quantities   five or more quantities in one sentence: more than a listener can hold
  screen       words that lean on the picture: shown, here, this chart, on the left, above, below the line
Years are not counted as quantities. Read the whole narration aloud as well: the script knows only these patterns.
"""
import re
import sys

ONES = 'one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS = 'twenty thirty forty fifty sixty seventy eighty ninety'.split()
WORD = '(?:%s)' % '|'.join(sorted(ONES[1:] + TENS + ['hundred', 'thousand', 'million', 'billion'], key=len, reverse=True))
QTY = re.compile(r'\$?\d[\d,]*(?:\.\d+)?%%?|\b(?:%s|a (?:hundred|thousand|million|billion|quarter|third|tenth)|half)(?:[ -](?:and |a )*(?:%s|half))*\b' % (WORD, WORD), re.I)
EACH = re.compile(r'\b(each|every|apiece)\b(?! (year|month|week|day|time|other)\b)', re.I)
SCREEN = re.compile(r'\b(shown|as you can see|this (?:chart|map|line|sign|picture)|on the (?:left|right|screen)|(?:line|figure|number) (?:above|below))\b', re.I)


def sentences(p):
    s = open(p, encoding='utf-8').read()
    if '-->' in s:
        at, cur, out = None, '', []
        for b in s.strip().split('\n\n'):
            l = b.split('\n')
            k = next(i for i, x in enumerate(l) if '-->' in x)
            at = at or l[k][3:8]
            cur = (cur + ' ' + ' '.join(l[k + 1:])).strip()
            if re.search(r'[.?!]"?$', cur):
                out.append((at, cur))
                at, cur = None, ''
        return out + ([(at, cur)] if cur else [])
    return [('', x.strip()) for x in re.split(r'(?<=[.?!])\s+', s) if x.strip()]


def marks(x):
    q = [m.group() for m in QTY.finditer(x) if not re.fullmatch(r'(1[89]|20)\d\d,?', m.group())]
    return [n for n, bad in (('each/total', EACH.search(x) and len(q) >= 3), ('quantities', len(q) >= 5), ('screen', SCREEN.search(x))) if bad], q


if __name__ == '__main__':
    found = 0
    S = sentences(sys.argv[1])
    for at, x in S:
        m, q = marks(x)
        if m:
            found += 1
            print('%-5s %-24s %s\n      quantities: %s' % (at, ', '.join(m), x, ' | '.join(q)))
    print('%d sentences, %d marked' % (len(S), found))
    sys.exit(found > 0)
