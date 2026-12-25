#!/usr/bin/env python3
"""The revised opening as one film: which shot holds each frame, and a chunked, resumable renderer.

Shots (film frames at 30 fps):
    table  lamp       0 to  264    the 9.5 card, the photograph, the price tag cut and stamped (table_shots.py)
    street          265 to 1055    the paper street, 2025 and 1970, the 1981 wall rises (street.py)
    table  heritage 1056 to 1157   Heritage Savings and Loan, 1982
    street         1158 to 1811    over the wall, the barrier shifts, the couple next door
    table  title   1812 to 1904    the title, then the first chapter's question
    clock          1905 to 2639    the down-payment clock is built (clock.py)

Pictures here are caption-free and tag-free. Each chunk of CHUNK frames is encoded on its own into
OUT/work/<size>/chunk_NNNN.mp4 and skipped if it is already there, so an interruption costs at most one chunk.

    film.py chunks [W H] [--step N] [--only a,b,...]    render the missing chunks (step N: draw every Nth frame, hold it)
    film.py still T[,T] OUT_%.jpg [W H]
"""
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
import common                      # noqa: E402

FPS = common.FPS
N = common.NFRAMES
CHUNK = 120
SHOTS = [(0, 264, 'lamp'), (265, 1055, 'street'), (1056, 1157, 'heritage'), (1158, 1811, 'street'), (1812, 1904, 'title'), (1905, 2639, 'clock')]
BLOOM, THRESH, EXPOSURE, GRAIN = 0.70, 0.78, 1.55, 0.014


def shot_of(f):
    for a, b, name in SHOTS:
        if a <= f <= b:
            return name
    raise ValueError(f)


class Film:
    def __init__(self, W=1920, H=1080):
        self.W, self.H = W, H
        self._st = self._street = self._clock = None

    def frame(self, f):
        name = shot_of(f)
        if name == 'street':
            if self._street is None:
                import street
                self._street = street.Street(self.W, self.H)
            import street
            return street.frame(self._street, f)
        if name == 'clock':
            if self._clock is None:
                import clock
                self._clock = clock.Clock(self.W, self.H)
            return self._clock.frame(f)
        import table_shots as ts
        import lightbox as lb
        if self._st is None:
            self._st = lb.Stage(self.W, self.H)
        L = ts.light(self._st, f / FPS)
        self._st.bloom(L, BLOOM, THRESH)
        return self._st.develop(L, frame=f, grain=GRAIN, exposure=EXPOSURE)


def chunk_dir(W, H, step):
    d = os.path.join(common.OUT, 'work', '%dx%d%s' % (W, H, '' if step == 1 else '_s%d' % step))
    os.makedirs(d, exist_ok=True)
    return d


def render_chunk(film, c, d, step, crf):
    a, b = c * CHUNK, min(N, (c + 1) * CHUNK) - 1
    out = os.path.join(d, 'chunk_%04d.mp4' % a)
    if os.path.exists(out):
        return False
    enc = common.Encoder(out + '.part.mp4', film.W, film.H, FPS, crf=crf, preset='medium' if crf <= 14 else 'veryfast')
    t0 = time.time()
    last = None
    for f in range(a, b + 1):
        if step == 1 or (f - a) % step == 0 or last is None:
            last = film.frame(f)
        enc.write(last)
    rc = enc.close()
    if rc == 0:
        os.replace(out + '.part.mp4', out)
    print('chunk %04d-%04d  %.0f s  rc %d' % (a, b, time.time() - t0, rc), flush=True)
    return True


if __name__ == '__main__':
    args = sys.argv[1:]
    step, only = 1, None
    if '--step' in args:
        i = args.index('--step')
        step = int(args[i + 1])
        del args[i:i + 2]
    if '--only' in args:
        i = args.index('--only')
        only = [int(v) for v in args[i + 1].split(',')]
        del args[i:i + 2]
    if args[0] == 'still':
        from PIL import Image
        W, H = (int(args[3]), int(args[4])) if len(args) > 4 else (1920, 1080)
        fm = Film(W, H)
        for t in [float(v) for v in args[1].split(',')]:
            Image.fromarray(fm.frame(int(round(t * FPS)))).save(args[2].replace('%', '%05.2f' % t), quality=90)
            print('ok', t, flush=True)
    elif args[0] == 'chunks':
        W, H = (int(args[1]), int(args[2])) if len(args) > 2 else (1920, 1080)
        d = chunk_dir(W, H, step)
        fm = Film(W, H)
        crf = 12 if W >= 1920 else 20
        todo = only if only is not None else range((N + CHUNK - 1) // CHUNK)
        for c in todo:
            render_chunk(fm, c, d, step, crf)
