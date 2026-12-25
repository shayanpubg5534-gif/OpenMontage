#!/usr/bin/env python3
"""Section A of the final film (the opening and chapter 1, 0 to 220.87 s, 6,626 frames): which shot holds each frame,
and a chunked, resumable, parallel renderer.

Shots (film frames at 30 fps; a cut lands on the first frame at or after the narration time it belongs to):
    lamp        0 to  264    the 9.5 card, the photograph, the price tag cut and stamped     opening/table_shots.py
    street    265 to 1055    the median demonstration, the street, 2025 and 1970, the wall   opening/street.py (+ median)
    heritage 1056 to 1157    Heritage Savings and Loan, 1982                                 opening/table_shots.py
    street   1158 to 1637    the crane over the wall, the barrier shifts                     opening/street.py
    couple   1638 to 1811    the couple's own house, two windows, the door tabs               opening/couple.py
    title    1812 to 1904    the title, then chapter one's question                          opening/table_shots.py
    clock    1905 to 2545    the down-payment clock is built                                 opening/clock.py
    lowtable 2546 to 3476    1970 and 2025 on the clock                                      ch1/lowtable.py
    blueprint 3477 to 4267   the house grew, then shrank; price per square foot              ch1/blueprint.py
    lowtable 4268 to 5117    what the price reflects; years of pay                           ch1/lowtable.py
    single   5118 to 5799    one paycheck: the man's walk, the woman's walk                  ch1/single_pay.py
    dollhouse 5800 to 6094   one roof, two paychecks                                         ch1/dollhouse.py
    lowtable 6095 to 6625    3.6 in 1981; chapter two's card                                 ch1/lowtable.py

Pictures here are caption-free and tag-free. Each chunk of CHUNK frames is encoded on its own into
OUT/work/<size>/chunk_NNNN.mp4 and skipped if it is already there, so an interruption costs at most one chunk.

    section_a.py still T[,T] OUT_%.jpg [W H]
    section_a.py chunks [W H] [--step N] [--only a,b,...] [--jobs J]
"""
import importlib
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
for p in (HERE, os.path.join(HERE, 'opening'), os.path.join(HERE, 'ch1'), os.path.dirname(HERE)):
    if p not in sys.path:
        sys.path.insert(0, p)
import common                      # noqa: E402

FPS = common.FPS
N = 6626
CHUNK = 120
OUT = os.environ.get('SECTION_A_OUT') or os.path.join(common.PJ, 'redevelopment', 'section_a')
SHOTS = [(0, 264, 'lamp'), (265, 1055, 'street'), (1056, 1157, 'heritage'), (1158, 1637, 'street'), (1638, 1811, 'couple'),
         (1812, 1904, 'title'), (1905, 2545, 'clock'), (2546, 3476, 'lowtable'), (3477, 4267, 'blueprint'), (4268, 5117, 'lowtable'),
         (5118, 5799, 'single'), (5800, 6094, 'dollhouse'), (6095, 6625, 'lowtable')]
OPENING = {'lamp', 'street', 'heritage', 'title', 'clock'}      # drawn by opening/film.py's Film, as approved
SCENES = {'couple': 'couple', 'lowtable': 'lowtable', 'blueprint': 'blueprint', 'single': 'single_pay', 'dollhouse': 'dollhouse'}


def shot_of(f):
    for a, b, name in SHOTS:
        if a <= f <= b:
            return name
    raise ValueError(f)


class Film:
    def __init__(self, W=1920, H=1080):
        self.W, self.H = W, H
        self._op = None
        self._sc = {}

    def frame(self, f):
        name = shot_of(f)
        if name in OPENING:
            if self._op is None:
                import film as opening_film
                self._op = opening_film.Film(self.W, self.H)
            return self._op.frame(f)
        if name not in self._sc:
            self._sc[name] = importlib.import_module(SCENES[name]).Scene(self.W, self.H)
        return self._sc[name].frame(f)


def chunk_dir(W, H, step):
    d = os.path.join(OUT, 'work', '%dx%d%s' % (W, H, '' if step == 1 else '_s%d' % step))
    os.makedirs(d, exist_ok=True)
    return d


_FILM = None


def _work(job):
    """One chunk, in a worker process that keeps its own Film (and so its own scene caches) between chunks."""
    global _FILM
    c, W, H, step, crf = job
    if _FILM is None:
        _FILM = Film(W, H)
    d = chunk_dir(W, H, step)
    a, b = c * CHUNK, min(N, (c + 1) * CHUNK) - 1
    out = os.path.join(d, 'chunk_%04d.mp4' % a)
    if os.path.exists(out):
        return c, 0.0, 'kept'
    enc = common.Encoder(out + '.part.mp4', W, H, FPS, crf=crf, preset='medium' if crf <= 14 else 'veryfast')
    t0, last = time.time(), None
    for f in range(a, b + 1):
        if step == 1 or (f - a) % step == 0 or last is None:
            last = _FILM.frame(f)
        enc.write(last)
    rc = enc.close()
    if rc == 0:
        os.replace(out + '.part.mp4', out)
    dt = time.time() - t0
    print('chunk %04d-%04d  %-9s %5.0f s  rc %d' % (a, b, shot_of(a), dt, rc), flush=True)
    return c, dt, 'rc %d' % rc


if __name__ == '__main__':
    args = sys.argv[1:]
    step, only, jobs = 1, None, 1
    for flag in ('--step', '--only', '--jobs'):
        if flag in args:
            i = args.index(flag)
            v = args[i + 1]
            del args[i:i + 2]
            if flag == '--step':
                step = int(v)
            elif flag == '--jobs':
                jobs = int(v)
            else:
                only = [int(x) for x in v.split(',')]
    if args[0] == 'still':
        from PIL import Image
        cap = '--cap' in args                     # burn the tag and the caption as assembly does (review stills)
        if cap:
            args.remove('--cap')
            import captions
            import tags
            captions.LAST, captions._P = 220.87, None
        W, H = (int(args[3]), int(args[4])) if len(args) > 4 else (1920, 1080)
        fm = Film(W, H)
        for t in [float(v) for v in args[1].split(',')]:
            t0 = time.time()
            im = fm.frame(int(round(t * FPS)))
            if cap:
                im = captions.draw(tags.draw(im, t), t, 52)
            Image.fromarray(im).save(args[2].replace('%', '%06.2f' % t), quality=90)
            print('ok %.2f  %.1f s' % (t, time.time() - t0), flush=True)
    elif args[0] == 'chunks':
        W, H = (int(args[1]), int(args[2])) if len(args) > 2 else (1920, 1080)
        crf = 12 if W >= 1920 else 20
        todo = only if only is not None else list(range((N + CHUNK - 1) // CHUNK))
        work = [(c, W, H, step, crf) for c in todo]
        t0 = time.time()
        if jobs <= 1:
            for j in work:
                _work(j)
        else:
            import multiprocessing as mp
            with mp.get_context('fork').Pool(jobs, maxtasksperchild=None) as pool:
                for _ in pool.imap_unordered(_work, work):
                    pass
        print('all chunks: %.0f s' % (time.time() - t0), flush=True)
