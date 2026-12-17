#!/usr/bin/env python3
"""Phase 8 · QC of the revised Act 1 (Task #98), renders/ACT1_r2/ACT1_r2_review.mp4. qc8.py and the Phase 7 audit are
imported read-only and stay unchanged. Writes projects/.../phase8/qc/ACT1_r2/:

  motion.json     the Phase 7 audit (dead time while the narrator speaks, pop-ins). Shots: the revised passages
                  (0-170.43 s) are split at their segment joins and at the cuts measured in the picture (more than 30 %
                  of the analysed frame changing in one frame); T7 and KD keep the plan's shots, as qc8 uses them.
  checks.json     frame count and duration; stream and colour tags of every chunk; continuity at every chunk join
                  (the change across a join against the median frame-to-frame change around it); identity of the reused
                  passages against the Act 1 master (decoded-frame MD5, frames 1638-1896 and 5113-6616); the new
                  BRO chunk against the master's same frames (PSNR).
  flicker_pairs.jpg  consecutive frames in D and E with their differences amplified, for the shadow-flicker review.
  strips/, mobile/ (Phase 7 helpers), captions.jpg (frames at word midpoints with the word expected), loudness.txt.

    python3 qc8r2.py
"""
import hashlib, importlib.util, json, subprocess
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent; P7 = HERE.parent.parent / 'phase7' / 'anim'
def load(n, p):
    s = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
Q = load('qc7', P7 / 'qc.py'); FIN = load('finish8r2', HERE / 'finish8r2.py')
P = Path('/home/user/OpenMontage/projects/american-housing-affordability/phase8')
MP4 = P / 'renders' / 'ACT1_r2' / 'ACT1_r2_review.mp4'; MASTER = P / 'renders' / 'ACT1' / 'ACT1_review.mp4'
OUT = P / 'qc' / 'ACT1_r2'; F = 30; NEW_END = 5113 / F
SEGS = [('OPN2', 0, 1508), ('BRO', 1508, 1897), ('WIN2', 1897, 3472), ('LAY2', 3472, 5113), ('T7', 5113, 5962), ('KD', 5962, 6617)]


def run(*a, **k): return subprocess.run(a, check=True, capture_output=True, **k).stdout


def gray(mp4, w=320, h=180, ss=None, to=None):
    tr = (['-ss', f'{ss:.4f}'] if ss is not None else []) + (['-to', f'{to:.4f}'] if to is not None else [])
    b = run('ffmpeg', '-v', 'error', *tr, '-i', str(mp4), '-vf', f'scale={w}:{h},format=gray', '-f', 'rawvideo', '-')
    return np.frombuffer(b, np.uint8).reshape(-1, h, w).astype(np.int16)


def framemd5(mp4, f0, f1):
    b = run('ffmpeg', '-v', 'error', '-i', str(mp4), '-an', '-vf', f'select=between(n\\,{f0}\\,{f1 - 1})', '-vsync', '0', '-f', 'framemd5', '-', text=True)
    return [l.split(',')[-1].strip() for l in b.splitlines() if l and not l.startswith('#')]


def flicker_sheet(mp4, ts, out, w=640):
    rows = []
    for t in ts:
        f = [np.asarray(Q.grab(str(mp4), t + k / F, w)).astype(np.int16) for k in range(3)]
        d = [np.clip(np.abs(f[k + 1] - f[k]).mean(axis=2) * 8, 0, 255).astype(np.uint8) for k in range(2)]
        r = Image.new('RGB', (w * 3, f[0].shape[0])); r.paste(Image.fromarray(f[1].astype(np.uint8)), (0, 0))
        for k in range(2): r.paste(Image.fromarray(d[k]).convert('RGB'), (w * (k + 1), 0))
        ImageDraw.Draw(r).text((8, 6), f'{t:.2f} s  frame | diff x8 | next diff x8', fill=(255, 230, 120), font=Q.font(18)); rows.append(r)
    S = Image.new('RGB', (w * 3, sum(r.height for r in rows))); y = 0
    for r in rows: S.paste(r, (0, y)); y += r.height
    S.save(out, quality=85)


def main():
    OUT.mkdir(parents=True, exist_ok=True); C = {}
    # probe, frames, tags
    pr = json.loads(run('ffprobe', '-v', 'error', '-show_entries', 'format=duration:stream=codec_name,width,height,r_frame_rate,pix_fmt,color_space,color_transfer,color_primaries,color_range,sample_rate,channels',
                        '-of', 'json', str(MP4)))
    C['probe'] = pr
    C['frames_counted'] = int(run('ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v', '-show_entries', 'stream=nb_read_frames', '-of', 'csv=p=0', str(MP4), text=True).strip())
    tags = {}
    for c, a, b in FIN.PLAN:
        s = json.loads(run('ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=width,height,r_frame_rate,pix_fmt,color_space,color_transfer,color_primaries,color_range,profile,nb_read_frames',
                           '-count_frames', '-of', 'json', str(c)))['streams'][0]
        n = int(s.pop('nb_read_frames')); tags.setdefault(json.dumps(s, sort_keys=True), []).append(c.name)
        assert n == b - a, (c, n, b - a)
    C['chunk_stream_tags'] = {k: len(v) for k, v in tags.items()}; C['chunks'] = len(FIN.PLAN)
    # motion audit with measured cuts in the revised passages
    a = Q.frames(str(MP4)); ch = (np.abs(np.diff(a, axis=0)) > Q.PIX).mean(axis=(1, 2))
    cuts = sorted({round((k + 1) / F, 3) for k in np.nonzero(ch > .30)[0] if (k + 1) / F < NEW_END} | {f0 / F for _, f0, _ in SEGS[1:]})
    M = json.loads((HERE.parent / 'plan' / 'pacing_map.json').read_text())
    shots, bounds = [], [0] + [c for c in cuts if c < NEW_END] + [NEW_END]
    seg_of = lambda t: next(m for m, f0, f1 in SEGS if f0 / F - 1e-6 <= t < f1 / F)
    for i in range(len(bounds) - 1):
        shots.append({'id': f'{seg_of(bounds[i])}.{i}', 't0': bounds[i], 't1': bounds[i + 1]})
    for x in M['shots']:
        if x['t1'] > NEW_END and x['t0'] < SEGS[-1][2] / F:
            shots.append({**x, 't0': max(x['t0'], NEW_END), 't1': min(x['t1'], SEGS[-1][2] / F)})
    for m, f0, f1 in SEGS[5:]:
        c = f0 / F
        for i, s in enumerate(shots):
            if s['t0'] < c < s['t1'] - .05: shots[i:i + 1] = [{**s, 't1': c}, {**s, 'id': s['id'] + '+', 't0': c}]; break
    TM = json.loads((P7 / 'data' / 'timing.json').read_text())
    words = [{'word': x[2], 'start': x[0], 'end': x[1]} for k in sorted(TM) for x in TM[k]['w'] if x[0] < SEGS[-1][2] / F]
    r = Q.audit(str(MP4), shots, words); r['shots'] = shots; r['measured_cuts_s'] = cuts
    (OUT / 'motion.json').write_text(json.dumps(r, indent=1))
    del a, ch  # the 320 px greyscale decode is large; free it before the next full decode
    C['motion'] = {k: r[k] for k in ('frames', 'seconds', 'still_share')} | {'dead_time': len(r['dead_time']), 'pop_ins': len(r['pop_ins'])}
    # continuity at chunk joins: change across the join against the median change around it (cuts on a join are named)
    full = gray(MP4); dd = np.abs(np.diff(full, axis=0)).mean(axis=(1, 2)); J = []
    for c, f0, _ in FIN.PLAN[1:]:
        k = f0 - 1; around = np.median(np.r_[dd[max(0, k - 15):k], dd[k + 1:k + 16]])
        J.append({'frame': f0, 'at_s': round(f0 / F, 3), 'chunk': c.parent.name + '/' + c.name, 'join_change': round(float(dd[k]), 2),
                  'median_around': round(float(around), 2), 'scene_cut': bool(f0 / F in cuts or dd[k] > 25)})
    C['joins'] = J
    del full, dd
    C['joins_flagged'] = [j for j in J if not j['scene_cut'] and j['join_change'] > 3 * j['median_around'] + 1.5]
    # identity of reused passages against the master
    for name, f0, f1 in (('BRO 1638-1896', 1638, 1897), ('T7 + KD 5113-6616', 5113, 6617)):
        x, y = framemd5(MP4, f0, f1), framemd5(MASTER, f0, f1)
        C[f'identical_to_master {name}'] = {'frames': len(x), 'identical': x == y}
    # the new BRO chunk against the master's same frames
    # video only (-an: a mapped audio stream keeps both inputs decoding to the end and the queued 1440p frames exhaust
    # memory); both inputs are seeked to 50.0 s (frame 1500, decoded exactly from the keyframe before it), so the comparison
    # covers frames 1508-1637 without decoding two full 1440p streams side by side
    ps = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-threads', '2', '-ss', '50', '-i', str(MP4), '-threads', '2', '-ss', '50', '-i', str(MASTER),
                         '-lavfi', '[0:v]trim=start_frame=8:end_frame=138,setpts=PTS-STARTPTS[a];[1:v]trim=start_frame=8:end_frame=138,setpts=PTS-STARTPTS[b];[a][b]psnr',
                         '-an', '-f', 'null', '-'], capture_output=True, text=True)
    assert ps.returncode == 0, ps.stderr[-800:]
    C['BRO 1508-1637 vs master PSNR'] = [l.split('PSNR')[-1].strip() for l in ps.stderr.splitlines() if 'PSNR' in l][-1]
    # shadow flicker: the old b1 shot toggled its shadow-map updates (KD.js 'shadow: moving'); WIN2 and LAY2 update it every
    # frame with a fixed per-shot frustum. Grain defeats a numeric detector (calibrated on the master: b1 does not stand out),
    # so this writes a sheet for review: three consecutive frames per moment and their differences amplified x8
    flicker_sheet(MP4, [66.0, 75.0, 86.0, 100.0, 110.0, 118.5, 128.0, 138.0, 150.5, 160.0, 168.0], OUT / 'flicker_pairs.jpg')
    C['shadow_flicker'] = 'b1 (master 19.09-24.77 s) is not in this act; WIN2 and LAY2 update shadows every frame (fixed per-shot frustum); see flicker_pairs.jpg'
    (OUT / 'checks.json').write_text(json.dumps(C, indent=1))
    # strips, phone sheets, captions
    Q.strips(str(MP4), shots, OUT / 'strips')
    Q.mobile(str(MP4), [7.6, 14.0, 22.9, 29.3, 36.2, 41.2, 44.5, 48.0, 55.0, 61.6, 70.0, 82.0, 95.0, 106.0, 113.0, 121.0, 131.0, 141.0, 152.0, 165.0, 185.0, 210.0], OUT / 'mobile', 'ACT1_r2')
    pick = [w for w in words if w['end'] - w['start'] > .25][::14][:24]
    S = Image.new('RGB', (640 * 4, 400 * 6), (20, 20, 20)); D = ImageDraw.Draw(S)
    for k, w in enumerate(pick):
        t = (w['start'] + w['end']) / 2; im = Q.grab(str(MP4), t, 1920).crop((360, 880, 1560, 1080)).resize((640, 107))
        x, y = (k % 4) * 640, (k // 4) * 400; S.paste(im, (x, y + 60)); D.text((x + 8, y + 10), f'{t:.2f} s  expected: "{w["word"]}"', fill=(255, 230, 120), font=Q.font(22))
    S.save(OUT / 'captions.jpg', quality=85)
    lo = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(MP4), '-map', '0:a', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    (OUT / 'loudness.txt').write_text(lo[lo.rfind('Summary'):])
    print(json.dumps({k: v for k, v in C.items() if k not in ('probe', 'joins')}, indent=1))


if __name__ == '__main__':
    main()
