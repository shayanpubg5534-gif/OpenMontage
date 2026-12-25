#!/usr/bin/env python3
"""Motion and delivery QC of a rendered Phase 7 test clip (the same measures as the AI-bubble episode's
QUALITY_CHECKLIST motion audit, applied to this episode's maps and word timings).

    python3 qc.py T1 MP4 [--strips DIR] [--mobile DIR]

  * dead time: stretches of at least 1.0 s where nothing on screen changes (caption band excluded) while the
    narrator is speaking, with the words spoken over them;
  * pop-ins: a change that appears complete in one frame with stillness either side, away from cuts;
  * strips: per shot, a contact strip every 0.5 s (intermediate animation states) for review with the narration;
  * mobile: the clip's key frames composited at true phone size, portrait (letterboxed 16:9 at 1080×2400 screen,
    412 dp wide) and landscape (2400×1080 screen), to judge qualifier legibility on Android.
Times are relative to the clip (0 = first frame). Original implementation.
"""
from __future__ import annotations
import argparse, json, subprocess
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
W, H, CAP, PIX = 320, 180, .78, 6


def frames(mp4):
    out = subprocess.run(["ffmpeg", "-v", "error", "-i", mp4, "-vf", f"scale={W}:{H},format=gray", "-f", "rawvideo", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(out, np.uint8).reshape(-1, H, W)[:, :int(H * CAP), :].astype(np.int16)


def audit(mp4, shots, words, still=1.0, moving_px=90, fps=30):
    # this film has per-frame grain, live sand and a breathing camera, so 'moving' means more than ~0.2 % of the
    # analysed frame changed: ambient motion alone (a falling sand thread, breathing) counts as still
    a = frames(mp4)
    changed = (np.abs(np.diff(a, axis=0)) > PIX).sum(axis=(1, 2))
    moving = changed >= moving_px
    t_of = lambda i: (i + 1) / fps
    shot_of = lambda t: next((s['id'] for s in shots if s['t0'] - 1e-6 <= t < s['t1'] + 1e-6), '?')
    cuts = [s['t0'] for s in shots]
    dead, i, n = [], 0, len(moving)
    while i < n:
        if moving[i]: i += 1; continue
        j = i
        while j < n and not moving[j]: j += 1
        ta, tb = t_of(i), t_of(j)
        if tb - ta >= still:
            sp = [w['word'] for w in words if ta <= w['start'] < tb - .15]
            if sp: dead.append({'shot': shot_of(ta), 'from': round(ta, 2), 'to': round(tb, 2), 'seconds': round(tb - ta, 2), 'spoken': ' '.join(sp)})
        i = j
    area = changed / (a.shape[1] * a.shape[2]); pops = []
    for k in range(1, n - 1):
        t = t_of(k)
        if min(abs(t - c) for c in cuts) < .1: continue
        if area[k] > .0015 and not moving[k - 1] and not moving[k + 1]:
            pops.append({'shot': shot_of(t), 't': round(t, 2), 'area_pct': round(area[k] * 100, 2)})
    still_share = float(1 - moving.mean())
    return {'frames': int(a.shape[0]), 'seconds': round(a.shape[0] / fps, 3), 'still_share': round(still_share, 3), 'dead_time': dead, 'pop_ins': pops}


def grab(mp4, t, w=None):
    vf = [] if w is None else ['-vf', f'scale={w}:-2']
    out = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-i', mp4, '-frames:v', '1', *vf, '-f', 'image2pipe', '-vcodec', 'png', '-'],
                         capture_output=True, check=True).stdout
    from io import BytesIO
    return Image.open(BytesIO(out)).convert('RGB')


def font(sz):
    try: return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', sz)
    except Exception: return ImageFont.load_default()


def strips(mp4, shots, out, step=.5):
    out.mkdir(parents=True, exist_ok=True)
    for s in shots:
        ts = list(np.arange(s['t0'] + .1, s['t1'], step))
        if not ts: continue
        cols = 6; rows = (len(ts) + cols - 1) // cols; S = Image.new('RGB', (480 * cols, 270 * rows)); D = ImageDraw.Draw(S)
        for k, t in enumerate(ts):
            im = grab(mp4, t, 480); x, y = (k % cols) * 480, (k // cols) * 270; S.paste(im, (x, y))
            D.rectangle([x + 4, y + 4, x + 74, y + 30], fill=(0, 0, 0)); D.text((x + 8, y + 6), f'{t:.1f}', fill=(255, 255, 255), font=font(20))
        S.save(out / f"strip_{s['id']}.jpg", quality=82)


def mobile(mp4, times, out, test):
    """Portrait: a 1080×2400 phone (412 dp × 915 dp at 2.625) shows 16:9 video 1080 px wide. Landscape: 2400×1080
    with the video pillarboxed to 1920×1080. Frames are scaled to those true pixel sizes, then the sheet is reduced
    for viewing; what is unreadable here is unreadable on the phone."""
    out.mkdir(parents=True, exist_ok=True)
    P = [];
    for t in times:
        ph = Image.new('RGB', (1080, 2400), (12, 12, 14)); v = grab(mp4, t).resize((1080, 608), Image.LANCZOS); ph.paste(v, (0, 896))
        D = ImageDraw.Draw(ph); D.text((40, 820), f'{test} · {t:.1f} s · portrait (video 1080 px wide)', fill=(200, 200, 200), font=font(34)); P.append(ph)
    cols = min(4, len(P)); rows = (len(P) + cols - 1) // cols; S = Image.new('RGB', (1080 * cols, 2400 * rows), (40, 40, 40))
    for k, p in enumerate(P): S.paste(p, ((k % cols) * 1080, (k // cols) * 2400))
    S.resize((S.width // 2, S.height // 2), Image.LANCZOS).save(out / f'{test}_mobile_portrait.jpg', quality=85)
    # portrait crops at 1:1 phone pixels of the video band only (the honest legibility view)
    B = Image.new('RGB', (1080, 608 * len(times)))
    for k, t in enumerate(times): B.paste(grab(mp4, t).resize((1080, 608), Image.LANCZOS), (0, 608 * k))
    B.save(out / f'{test}_mobile_portrait_band_1to1.jpg', quality=88)
    L = []
    for t in times:
        ph = Image.new('RGB', (2400, 1080), (12, 12, 14)); ph.paste(grab(mp4, t).resize((1920, 1080), Image.LANCZOS), (240, 0)); L.append(ph)
    S = Image.new('RGB', (2400, 1080 * len(L)))
    for k, p in enumerate(L): S.paste(p, (0, 1080 * k))
    S.resize((1200, 540 * len(L)), Image.LANCZOS).save(out / f'{test}_mobile_landscape.jpg', quality=85)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('test'); ap.add_argument('mp4')
    ap.add_argument('--strips', type=Path); ap.add_argument('--mobile', type=Path); ap.add_argument('--times', default='')
    A = ap.parse_args()
    M = json.loads((HERE / 'data' / 'pacing' / f'{A.test}_map.json').read_text()); words = json.loads(Path(M['words']).read_text())
    r = audit(A.mp4, M['shots'], words); r['test'] = A.test
    print(json.dumps(r, indent=1))
    if A.strips: strips(A.mp4, M['shots'], A.strips)
    if A.mobile:
        ts = [float(x) for x in A.times.split(',')] if A.times else [x['t0'] + min(1.2, (x['t1'] - x['t0']) / 2) for x in M['text'] if x['role'] == 'key']
        mobile(A.mp4, ts, A.mobile, A.test)


if __name__ == '__main__':
    main()
