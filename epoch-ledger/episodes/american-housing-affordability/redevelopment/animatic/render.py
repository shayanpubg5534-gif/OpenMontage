#!/usr/bin/env python3
"""The Episode 006 animatic: picture, tags, captions, marker; chunked, resumable, parallel.

    render.py still T[,T...] OUTDIR           frames with captions and tags (for review)
    render.py chunks A B [--jobs 4]           render film seconds A..B as 4-second chunks (skips finished ones)
    render.py sheet OUTDIR [STEP]             contact sheets of the whole film, one frame every STEP seconds

Pictures are drawn on twos (15 a second, each held for two frames); captions and tags are drawn on every frame so
the spoken-word highlight stays exact. Output 960 x 540, 30 fps. Chunks go to OUT/chunks/ as lossless-ish H.264
(CRF 16) and are joined and muxed with the narration by assemble.py.
"""
import os
import subprocess
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'production'))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'production', 'opening'))

import base  # noqa: E402
import kit as K  # noqa: E402

W_OUT, H_OUT, FPS = 960, 540, 30
ROOT = os.path.abspath(os.path.join(base.EP, '..', '..', '..'))
OUT = os.path.join(ROOT, 'projects', 'american-housing-affordability', 'redevelopment', 'animatic_r1')
CHUNK = 4.0


class Ctx:
    def __init__(self):
        self._film = None

    def film(self):
        if self._film is None:
            import film
            self._film = film.Film(W_OUT, H_OUT)
        return self._film


def shots():
    import ch0, ch1, ch2, ch3, ch4, ch5, ch6
    out, tags = [], []
    for m in (ch0, ch1, ch2, ch3, ch4, ch5, ch6):
        out += m.SHOTS
        tags += m.TAGS
    return out, tags


_SH = None


def find(t):
    global _SH
    if _SH is None:
        _SH = shots()
    for a, b, fn, mk in _SH[0]:
        if a <= t < b:
            return fn, mk
    return None, None


def chapter_of(t):
    for n, name, a, b in base.CHAPTERS:
        if a <= t < b:
            return n, name
    return 6, 'The door'


def overlay(arr, t):
    import captions
    import tags
    if not getattr(captions, '_animatic', False):
        captions.LAST, captions._P, captions._animatic = 1e9, None, True
    if tags.TAGS is not _SH[1]:
        tags.TAGS = _SH[1]
        tags.GRADE.update({'MEASURED': (236, 226, 204), 'INFERRED': (200, 200, 200), 'NO NATIONAL MEASURE': (200, 200, 200),
                           'QUESTION': (242, 198, 109), 'RECORD': (236, 226, 204)})
    arr = tags.draw(arr, t)
    arr = captions.draw(arr, t, 52)
    return marker(arr, t)


def marker(arr, t):
    from PIL import Image, ImageDraw, ImageFont
    fn, mk = find(t)
    n, name = chapter_of(t)
    im = Image.fromarray(arr)
    d = ImageDraw.Draw(im, 'RGBA')
    k = im.size[0] / 1920.0
    f = ImageFont.truetype(K.F_INTER_SB, int(17 * k) + 1)
    s = 'ANIMATIC · CH %d · %s' % (n, mk or '')
    w = d.textlength(s, font=f)
    x, y = im.size[0] - w - 30 * k, 1080 * k - 40 * k
    d.rounded_rectangle((x - 10 * k, y - 6 * k, x + w + 10 * k, y + 26 * k), radius=int(6 * k), fill=(0, 0, 0, 120))
    d.text((x, y), s, font=f, fill=(246, 238, 222, 170))
    return np.asarray(im)


def picture(t, board, ctx):
    fn, mk = find(t)
    if fn is None:
        return np.zeros((H_OUT, W_OUT, 3), np.uint8)
    r = fn(board, t, ctx)
    if r is None:
        r = board.array()
    return r


def render_chunk(a):
    b = min(base.FILM_END, a + CHUNK)
    d = os.path.join(OUT, 'chunks')
    os.makedirs(d, exist_ok=True)
    out = os.path.join(d, 'c_%07.2f.mp4' % a)
    if os.path.exists(out):
        return out
    board = K.Board(W_OUT, H_OUT)
    ctx = Ctx()
    f0, f1 = int(round(a * FPS)), int(round(b * FPS))
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W_OUT, H_OUT),
                          '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p',
                          out + '.part.mp4'], stdin=subprocess.PIPE)
    pic = None
    for f in range(f0, f1):
        t = f / FPS
        if pic is None or f % 2 == 0:
            pic = picture(t, board, ctx)
        p.stdin.write(np.ascontiguousarray(overlay(pic, t)).tobytes())
    p.stdin.close()
    if p.wait() == 0:
        os.replace(out + '.part.mp4', out)
    return out


def _chunk_job(a):
    t0 = time.time()
    try:
        render_chunk(a)
        return a, time.time() - t0, None
    except Exception as e:  # report and go on; the chunk is retried on the next run
        import traceback
        return a, time.time() - t0, traceback.format_exc()


if __name__ == '__main__':
    cmd = sys.argv[1]
    shots()
    if cmd == 'still':
        from PIL import Image
        od = sys.argv[3]
        os.makedirs(od, exist_ok=True)
        board, ctx = K.Board(W_OUT, H_OUT), Ctx()
        _SH = shots()
        for t in [float(v) for v in sys.argv[2].split(',')]:
            Image.fromarray(overlay(picture(t, board, ctx), t)).save(os.path.join(od, 's_%07.2f.jpg' % t), quality=88)
            print('ok', t, flush=True)
    elif cmd == 'chunks':
        a, b = float(sys.argv[2]), float(sys.argv[3])
        jobs = int(sys.argv[sys.argv.index('--jobs') + 1]) if '--jobs' in sys.argv else 4
        starts = list(np.arange(a, b, CHUNK))
        from multiprocessing import Pool
        with Pool(jobs) as pool:
            for s, dt, err in pool.imap_unordered(_chunk_job, starts):
                print('chunk %.2f  %.0f s  %s' % (s, dt, 'ok' if err is None else 'FAILED\n' + err), flush=True)
    elif cmd == 'sheet':
        from PIL import Image
        od = sys.argv[2]
        step = float(sys.argv[3]) if len(sys.argv) > 3 else 6.0
        os.makedirs(od, exist_ok=True)
        board, ctx = K.Board(W_OUT, H_OUT), Ctx()
        _SH = shots()
        ts = list(np.arange(1.0, base.FILM_END, step))
        per = 24
        for s in range(0, len(ts), per):
            sheet = Image.new('RGB', (4 * 480, 6 * 270), (0, 0, 0))
            for i, t in enumerate(ts[s:s + per]):
                im = Image.fromarray(overlay(picture(t, board, ctx), t)).resize((480, 270), Image.LANCZOS)
                sheet.paste(im, ((i % 4) * 480, (i // 4) * 270))
            sheet.save(os.path.join(od, 'sheet_%02d.jpg' % (s // per)), quality=85)
            print('sheet', s // per, flush=True)
