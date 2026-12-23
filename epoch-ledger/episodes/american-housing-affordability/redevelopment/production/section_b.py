#!/usr/bin/env python3
"""Section B of the final film: chapters 2 to 6 (220.87 to 966.5 s, film frames 6626 to 28994), on the low light table.

Chunk c of section B holds film frames FIRST + c*CHUNK .. (inclusive end at most LAST). Chunks are picture-only, as in
section A; tags (TAGS here) and captions are burned at assembly.

    section_b.py still T[,T] OUT_%.jpg [W H]
    section_b.py chunks [W H] [--only a,b,...] [--jobs J]
"""
import importlib
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
for p in (HERE, os.path.join(HERE, 'b'), os.path.join(HERE, 'opening'), os.path.join(HERE, 'ch1'), os.path.dirname(HERE)):
    if p not in sys.path:
        sys.path.insert(0, p)
import common                      # noqa: E402

FPS = common.FPS
FIRST = 6626
LAST = 28994                        # 966.47 s: the film ends a second after "nine and a half"
N = LAST - FIRST + 1
CHUNK = 120
CRF = 14
OUT = os.environ.get('SECTION_B_OUT') or os.path.join(common.PJ, 'redevelopment', 'section_b')
CHAPTERS = [(6626, 11617, 'c2'), (11618, 16520, 'c3'), (16521, 19445, 'c4'), (19446, 25799, 'c5'), (25800, LAST, 'c6')]

# December 23: the first and the rate-series tags end as the camera brings the numbers up into their corner
TAGS = [
    (221.0, 236.1, 'MEASURED', 'Average rate on purchase mortgages  \u00b7  FHFA'),
    (240.76, 244.3, 'RECORD', 'Food store, May 29, 1980  \u00b7  Library of Congress'),
    (244.32, 251.4, 'MEASURED', 'Consumer price index  \u00b7  BLS'),
    (251.7, 263.3, 'RECORD', 'Paul Volcker at the Senate, 1983  \u00b7  Library of Congress  \u00b7  policy change: Federal Reserve, October 6, 1979'),
    (263.6, 274.6, 'MEASURED', 'Inflation: BLS  \u00b7  mortgage rates: FHFA'),
    (275.0, 294.3, 'ILLUSTRATION', 'Principal and interest, share of median household income  \u00b7  Census, FHFA'),
    (294.6, 323.8, 'ILLUSTRATION', 'Same payment; people are illustrative'),
    (329.0, 340.4, 'MODEL', 'What a model of the median household cannot show'),
    (340.8, 370.3, 'MODEL', 'Down-payment clock and payment illustration  \u00b7  Census, FHFA'),
    (370.6, 382.0, 'MEASURED', 'Two federal rate series, joined at 2019  \u00b7  FHFA'),
    (387.4, 409.2, 'ILLUSTRATION', 'Principal and interest as a share of median household income  \u00b7  Census, FHFA'),
    (409.6, 421.7, 'MEASURED', 'Median new-home price in years of median household income  \u00b7  Census'),
    (422.1, 441.0, 'MEASURED', 'Repeat-sales house price index, the same homes each time they resell  \u00b7  FHFA'),
    (441.4, 456.2, 'ILLUSTRATION', 'The same loan at 2025 prices, 2020 average rate against 2025  \u00b7  FHFA, Census'),
    (456.5, 471.5, 'MODEL', 'Down-payment clock  \u00b7  Census'),
    (471.8, 494.1, 'MEASURED', 'Outstanding mortgages by rate  \u00b7  FHFA National Mortgage Database'),
    (494.5, 512.0, 'ILLUSTRATION', 'Lock-in; the people are illustrative'),
    (512.1, 517.3, 'INFERRED', 'How many homes lock-in keeps off the market'),
    (517.6, 527.4, 'MEASURED', 'Share of outstanding mortgages at 6% or more  \u00b7  FHFA National Mortgage Database'),
    (527.7, 547.3, 'MODEL', 'What it would take to match a median full-time worker\u2019s 2020 payment share; not a forecast'),
    (550.8, 591.1, 'MEASURED', 'Median new-home price in years of income, households with two earners  \u00b7  Census; the people are illustrative'),
    (591.5, 606.2, 'MEASURED', 'Households with one earner  \u00b7  Census; the people are illustrative'),
    (606.5, 620.3, 'MEASURED', 'Homeownership rate, households headed by someone under 35  \u00b7  Census HVS'),
    (620.6, 644.6, 'MEASURED', 'Median new-home price in years of local household income, four Census regions  \u00b7  Census'),
    (648.3, 657.9, 'QUESTION', 'Causes, graded by their evidence'),
    (658.2, 683.7, 'MEASURED', 'Single-family housing starts  \u00b7  Census New Residential Construction'),
    (684.0, 708.0, 'MEASURED', 'Completions per household added, by decade  \u00b7  Census'),
    (708.2, 718.6, 'MEASURED', 'A pointer, not a shortage count; demolitions and manufactured homes not counted'),
    (718.9, 738.7, 'MEASURED', 'Material input prices for residential construction  \u00b7  BLS PPI'),
    (739.0, 757.5, 'NO NATIONAL MEASURE', 'Land and zoning: no national measure we can rely on'),
    (757.8, 790.0, 'RECORD', 'Government Accountability Office reports on institutional investors'),
    (790.2, 822.8, 'MEASURED', 'GAO: Atlanta 2022 (may be overstated); six metro areas, 2024'),
    (823.1, 842.3, 'RECORD', 'Research reviewed by GAO; not measured for the 2020s'),
    (842.5, 856.5, 'MEASURED', 'Median new-home price in years of median household income, 2008  \u00b7  Census'),
    (860.1, 872.3, 'MODEL', 'Down-payment clock  \u00b7  Census'),
    (872.6, 903.2, 'MODEL', 'Estimated monthly cost, 20% down, with 2023 tax and insurance ratios  \u00b7  Census, FHFA, American Housing Survey'),
    (903.5, 925.6, 'MODEL', 'Down-payment clock and payment illustration  \u00b7  Census, FHFA'),
    (925.9, 937.9, 'MEASURED', 'By number of earners and by region  \u00b7  Census'),
    (938.2, 944.1, 'MODEL', 'The clock\u2019s assumption: prices hold still while you save'),
    (944.4, 965.5, 'MEASURED', 'Median household income and median new-home price, 1970 to 2025  \u00b7  Census'),
]
GRADE = {'MEASURED': (236, 226, 204), 'INFERRED': (200, 200, 200), 'NO NATIONAL MEASURE': (200, 200, 200),
         'QUESTION': (242, 198, 109), 'RECORD': (236, 226, 204)}


def chapter_of(f):
    for a, b, m in CHAPTERS:
        if a <= f <= b:
            return m
    raise ValueError(f)


class Film:
    def __init__(self, W=1920, H=1080):
        self.W, self.H = W, H
        self._sc = {}

    def frame(self, f):
        m = chapter_of(f)
        if m not in self._sc:
            self._sc[m] = importlib.import_module(m).Scene(self.W, self.H)
        return self._sc[m].frame(f)


def chunk_dir(W, H):
    d = os.path.join(OUT, 'work', '%dx%d' % (W, H))
    os.makedirs(d, exist_ok=True)
    return d


_FILM = None


def _work(job):
    global _FILM
    c, W, H, crf = job
    if _FILM is None:
        _FILM = Film(W, H)
    d = chunk_dir(W, H)
    a = FIRST + c * CHUNK
    b = min(LAST, a + CHUNK - 1)
    out = os.path.join(d, 'chunk_%04d.mp4' % (c * CHUNK))
    if os.path.exists(out):
        return c, 0.0, 'kept'
    enc = common.Encoder(out + '.part.mp4', W, H, FPS, crf=crf, preset='medium')
    t0 = time.time()
    for f in range(a, b + 1):
        enc.write(_FILM.frame(f))
    rc = enc.close()
    if rc == 0:
        os.replace(out + '.part.mp4', out)
    dt = time.time() - t0
    print('chunk %04d (film %d-%d) %s %5.0f s rc %d' % (c * CHUNK, a, b, chapter_of(a), dt, rc), flush=True)
    return c, dt, 'rc %d' % rc


if __name__ == '__main__':
    args = sys.argv[1:]
    only, jobs = None, 1
    for flag in ('--only', '--jobs'):
        if flag in args:
            i = args.index(flag)
            v = args[i + 1]
            del args[i:i + 2]
            if flag == '--jobs':
                jobs = int(v)
            else:
                only = [int(x) for x in v.split(',')]
    if args[0] == 'still':
        from PIL import Image
        W, H = (int(args[3]), int(args[4])) if len(args) > 4 else (1920, 1080)
        fm = Film(W, H)
        for t in [float(v) for v in args[1].split(',')]:
            im = fm.frame(int(round(t * FPS)))
            Image.fromarray(im).save(args[2].replace('%', '%06.2f' % t), quality=90)
            print('ok %.2f' % t, flush=True)
    elif args[0] == 'chunks':
        W, H = (int(args[1]), int(args[2])) if len(args) > 2 else (1920, 1080)
        todo = only if only is not None else list(range((N + CHUNK - 1) // CHUNK))
        for c in todo:
            _work((c, W, H, CRF))
