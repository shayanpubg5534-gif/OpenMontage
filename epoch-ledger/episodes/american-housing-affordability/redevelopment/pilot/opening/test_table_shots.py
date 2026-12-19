"""Checks for table_shots.py: stills, contact sheets, the phone-width check, a small motion test and timing.

    LD_LIBRARY_PATH=/home/user/el_lab/showcase_lib/eglshim PYTHONPATH=/home/user/el_lab/showcase_lib \
        python3 test_table_shots.py [stills|sheets|phone|motion|time|all] [output folder]

The lens settings are the paper theater's defaults (theater.Theater.develop): bloom 0.70 over 0.78, exposure 1.55,
grain 0.014. Nothing is written inside the repository; the default output folder is the session scratch folder.
"""
import os
import sys
import time

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import table_shots as ts                   # noqa: E402
import lightbox as lb                      # noqa: E402
import common                              # noqa: E402

OUT = '/tmp/claude-0/-home-user-OpenMontage/92250858-2334-5f2c-a5f5-e0f89b5b6510/scratchpad/pl/table'
FPS = common.FPS
BLOOM, THRESH, EXPOSURE, GRAIN = 0.70, 0.78, 1.55, 0.014

SHEETS = {
    'lamp': [0.100, 0.267, 0.467, 1.000, 2.000, 2.200, 2.400, 2.667, 3.200, 3.800, 4.233, 4.333],
    'heritage': [35.200, 35.900, 36.600, 36.867, 36.967, 37.133, 37.500, 38.000, 38.567],
    'title': [60.400, 60.567, 60.700, 60.867, 61.100, 61.300, 62.300, 63.300],
}
STILLS = {'lamp_card': 1.000, 'lamp_reveal': 2.300, 'lamp_wide': 2.633, 'lamp_door': 4.233,
          'heritage_in': 35.200, 'heritage_rate': 38.000, 'heritage_out': 38.567,
          'title_in': 60.400, 'title_hold': 62.300}
PHONE = {'lamp_card': 1.000, 'heritage_rate': 37.700, 'title_hold': 62.300}

_stages = {}


def stage(w, h):
    if (w, h) not in _stages:
        _stages[(w, h)] = lb.Stage(w, h)
    return _stages[(w, h)]


def frame(t, w=1920, h=1080, footer=True):
    """One finished frame at film time t, the way the assembly will finish it."""
    st = stage(w, h)
    t = round(t * FPS) / FPS
    L = ts.light(st, t)
    st.bloom(L, BLOOM, THRESH)
    arr = st.develop(L, frame=int(round(t * FPS)), grain=GRAIN, exposure=EXPOSURE)
    if footer:
        tags, note, alpha = ts.foot(t)
        arr = common.footer(arr, tags, note, alpha)
    return arr


def save(arr, name, out, quality=90):
    p = os.path.join(out, name)
    Image.fromarray(arr).save(p, quality=quality)
    return p


def stills(out):
    for name, t in STILLS.items():
        print(save(frame(t), 'still_%s.jpg' % name, out))


def sheets(out):
    for shot, times in SHEETS.items():
        cols = 4 if len(times) > 9 else 3
        rows = (len(times) + cols - 1) // cols
        cw, ch = 640, 360
        sheet = Image.new('RGB', (cols * cw, rows * ch), (0, 0, 0))
        for i, t in enumerate(times):
            im = Image.fromarray(frame(t)).resize((cw, ch), Image.LANCZOS)
            sheet.paste(im, ((i % cols) * cw, (i // cols) * ch))
        p = os.path.join(out, 'sheet_%s.jpg' % shot)
        sheet.save(p, quality=88)
        print(p, ' '.join('%.3f' % t for t in times))


def phone(out):
    """The frame at 412 px wide, and the three side by side at twice that size so the small type can be judged."""
    ims = []
    for name, t in PHONE.items():
        im = Image.fromarray(frame(t)).resize((412, 232), Image.LANCZOS)
        im.save(os.path.join(out, 'phone_%s.png' % name))
        ims.append(im)
    strip = Image.new('RGB', (412 * 3 + 16, 232), (40, 40, 40))
    for i, im in enumerate(ims):
        strip.paste(im, (i * (412 + 8), 0))
    p = os.path.join(out, 'phone_strip.png')
    strip.save(p)
    print(p)


def motion(out, w=480, h=270):
    """All three shots end to end at 480 x 270, with half a second of black between them."""
    p = os.path.join(out, 'motion_test.mp4')
    enc = common.Encoder(p, w, h, FPS, crf=18, preset='veryfast')
    black = np.zeros((h, w, 3), np.uint8)
    t0 = time.time()
    n = 0
    for shot, (a, b) in ts.SHOTS.items():
        f0, f1 = int(round(a * FPS)), int(b * FPS - 1e-6)
        for f in range(f0, f1 + 1):
            enc.write(np.ascontiguousarray(frame(f / FPS, w, h)))
            n += 1
        for _ in range(15):
            enc.write(black)
    enc.close()
    print(p, '%d frames in %.1f s' % (n, time.time() - t0))


def timing():
    """Seconds a frame at 1920 x 1080 for light() alone, and for light + bloom + develop + footer."""
    st = stage(1920, 1080)
    probes = {'lamp, card lying still': [0.8, 0.9, 1.0, 1.1], 'lamp, card sliding': [1.9, 2.1, 2.3, 2.5], 'lamp, push': [3.0, 3.4, 3.8, 4.1],
              'heritage, push': [35.3, 35.8, 36.2, 36.6], 'heritage, slip sliding': [36.8, 36.9, 37.0, 37.2], 'heritage, after': [37.7, 38.0, 38.3, 38.5],
              'title, card sliding': [60.5, 60.7, 60.9, 61.1], 'title, hold': [61.6, 62.0, 62.5, 63.0]}
    ts.light(st, 1.0), ts.light(st, 35.3), ts.light(st, 60.5)             # first use loads the photographs
    for name, times in probes.items():
        a = time.time()
        for t in times:
            ts.light(st, round(t * FPS) / FPS)
        la = (time.time() - a) / len(times)
        a = time.time()
        for t in times:
            frame(t)
        print('%-26s light %.2f s   finished frame %.2f s' % (name, la, (time.time() - a) / len(times)))
    print('tightest framing, screen pixels per pixel of the photograph:', ts.tightest())


def edges():
    """Behaviour at the ends of the spans."""
    st = stage(480, 270)
    for f in (0, 2, 3, 130, 131, 132, 1056, 1157, 1812, 1895, 1896, 1899):
        L = ts.light(st, f / FPS)
        print('frame %4d  t %.4f  mean light %.5f  max %.4f  foot %r' % (f, f / FPS, float(L.mean()), float(L.max()), ts.foot(f / FPS)[::2]))
    for f in (133, 1055, 1158, 1811, 1900):
        try:
            ts.light(st, f / FPS)
            print('frame %4d  inside a span' % f)
        except ValueError as e:
            print('frame %4d  refused: %s   foot %r' % (f, e, ts.foot(f / FPS)))


if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'all'
    out = sys.argv[2] if len(sys.argv) > 2 else OUT
    os.makedirs(out, exist_ok=True)
    if what in ('stills', 'all'):
        stills(out)
    if what in ('sheets', 'all'):
        sheets(out)
    if what in ('phone', 'all'):
        phone(out)
    if what in ('motion', 'all'):
        motion(out)
    if what in ('time', 'all'):
        timing()
    if what in ('edges', 'all'):
        edges()
    if what.startswith('t='):                                              # one still at a given time, for looking at
        t = float(what[2:])
        print(save(frame(t), 'probe_%07.3f.jpg' % t, out))
