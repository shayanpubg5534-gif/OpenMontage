#!/usr/bin/env python3
"""Act 2 (Phase 9) QC of an assembled Act 2 file, modelled on phase8/anim/qc8r2.py (unchanged). The Phase 7 audit
(../../phase7/anim/qc.py) is imported read-only. Times in the outputs are narration seconds unless marked "clip"
(clip 0 = frame 6617 = 220.567 s).

    python3 qc9.py [--lowres] [--strips]
      default   renders/ACT2/ACT2_review.mp4    → projects/.../phase9/qc/ACT2/
      --lowres  lowres/ACT2/ACT2_check_540p.mp4 → projects/.../phase9/qc/ACT2_lowres/

Writes:
  motion.json      the Phase 7 motion audit (dead time while the narrator speaks; pop-ins), with the shots taken from the
                   modules' own cut list (the shot id of every frame, recorded by rec9.mjs in each chunk's .mp4.ids.json: queue9.sh records to <chunk>.mp4.part.mp4 and rec9.mjs strips the .part.mp4).
  checks.json      frame count and duration (video and audio), stream and colour tags of every chunk and its frame
                   count, a full decode for errors, continuity at every chunk join that is not a cut (change across the
                   join against the median change around it), shot lengths, cut timing against the narration words.
  transitions/     per module, every cut: the frame 0.3 s before, the last frame before, the first frame after and the
                   frame 0.3 s after, with the words spoken across it.
  shots/           per module, the first, middle and last frame of every shot, with the title-safe margin and the
                   caption band drawn in.
  mobile/          phone sheets (Phase 7 helper: 1080 px wide portrait band, landscape) at the act's key frames.
  captions.jpg     the caption band at word midpoints with the word expected.
  loudness.txt     EBU R128 integrated loudness and true peak of the muxed audio.
  strips/          (--strips) every shot's contact strip at 0.5 s steps (Phase 7 helper).
"""
import importlib.util, json, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent; P7 = HERE.parent.parent / 'phase7' / 'anim'
def load(n, p):
    s = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
Q = load('qc7', P7 / 'qc.py'); FIN = load('finish9', HERE / 'finish9.py')
P = FIN.P; LOW = FIN.LOW
MP4 = FIN.OUT / FIN.NAME
OUT = P / 'qc' / ('ACT2_lowres' if LOW else 'ACT2'); F = 30; F0, F1 = 6617, 16512; T0 = F0 / F
SEGS = FIN.SEGS
NARR_TIMING = HERE.parent.parent / 'phase8' / 'narration_r52' / 'data' / 'timing.json'


def run(*a, **k): return subprocess.run(a, check=True, capture_output=True, **k).stdout


def gray(mp4, w=320, h=180):
    b = run('ffmpeg', '-v', 'error', '-i', str(mp4), '-vf', f'scale={w}:{h},format=gray', '-f', 'rawvideo', '-')
    return np.frombuffer(b, np.uint8).reshape(-1, h, w).astype(np.int16)


def shot_list():
    """Shots from the per-frame ids rec9.mjs wrote next to each chunk: runs of one (module, id)."""
    ids = []
    for c, a, b in FIN.PLAN:
        j = json.loads(Path(str(c) + '.ids.json').read_text()); assert j['f0'] == a and j['f1'] == b and len(j['ids']) == b - a, c
        ids += [(j['module'], i) for i in j['ids']]
    assert len(ids) == F1 - F0
    shots, s = [], 0
    for k in range(1, len(ids) + 1):
        if k == len(ids) or ids[k] != ids[s]:
            shots.append({'id': f'{ids[s][0]}.{ids[s][1]}', 'module': ids[s][0], 'f0': F0 + s, 'f1': F0 + k,
                          't0': round(s / F, 4), 't1': round(k / F, 4), 'n0': round((F0 + s) / F, 3), 'n1': round((F0 + k) / F, 3)}); s = k
    return shots


def words_act():
    TM = json.loads(NARR_TIMING.read_text())
    return [{'word': x[2], 'start': x[0], 'end': x[1], 'key': k} for k in sorted(TM) for x in TM[k]['w'] if T0 <= x[0] < F1 / F]


def label(im, txt, sz=18):
    D = ImageDraw.Draw(im); D.rectangle([0, 0, im.width, sz + 10], fill=(0, 0, 0)); D.text((6, 4), txt, fill=(255, 230, 120), font=Q.font(sz)); return im


def frame_at(f, w=640):
    """Frame number f (absolute) from the act file, by exact frame selection on a seek just before it."""
    t = (f - F0) / F
    b = run('ffmpeg', '-v', 'error', '-ss', f'{max(0, t - 1):.4f}', '-i', str(MP4), '-vf', f'select=eq(n\\,{round(min(t, 1) * F)}),scale={w}:-2',
            '-frames:v', '1', '-f', 'image2pipe', '-vcodec', 'png', '-')
    from io import BytesIO
    return Image.open(BytesIO(b)).convert('RGB')


def sheet(rows, out, cols):
    w, h = rows[0][0].size; S = Image.new('RGB', (w * cols, h * len(rows)), (16, 16, 18))
    for r, row in enumerate(rows):
        for c, im in enumerate(row): S.paste(im, (c * w, r * h))
    S.save(out, quality=84)


def guides(im):
    D = ImageDraw.Draw(im); s = im.width / 1920
    D.rectangle([96 * s, 54 * s, im.width - 96 * s, im.height - 54 * s], outline=(80, 200, 255)); D.line([0, 850 * s, im.width, 850 * s], fill=(255, 80, 80))
    return im


def main():
    OUT.mkdir(parents=True, exist_ok=True); C = {'file': str(MP4)}
    pr = json.loads(run('ffprobe', '-v', 'error', '-show_entries', 'format=duration:stream=codec_type,codec_name,width,height,r_frame_rate,pix_fmt,color_space,color_transfer,color_primaries,color_range,sample_rate,channels,duration',
                        '-of', 'json', str(MP4)))
    C['probe'] = pr
    C['frames_counted'] = int(run('ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v', '-show_entries', 'stream=nb_read_frames', '-of', 'csv=p=0', str(MP4), text=True).strip())
    C['frames_expected'] = F1 - F0
    dec = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(MP4), '-f', 'null', '-'], capture_output=True, text=True)
    C['full_decode_errors'] = dec.stderr.strip().splitlines()[:20]
    tags = {}
    for c, a, b in FIN.PLAN:
        s = json.loads(run('ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=width,height,r_frame_rate,pix_fmt,color_space,color_transfer,color_primaries,color_range,profile,nb_read_frames',
                           '-count_frames', '-of', 'json', str(c)))['streams'][0]
        n = int(s.pop('nb_read_frames')); tags.setdefault(json.dumps(s, sort_keys=True), []).append(c.name)
        assert n == b - a, (c, n, b - a)
    C['chunk_stream_tags'] = {k: len(v) for k, v in tags.items()}; C['chunks'] = len(FIN.PLAN)
    # shots from the modules' cut list
    shots = shot_list(); words = words_act()
    (OUT / 'shots.json').write_text(json.dumps(shots, indent=1))
    L = [s['t1'] - s['t0'] for s in shots]
    C['shots'] = {'count': len(shots), 'mean_s': round(float(np.mean(L)), 2), 'median_s': round(float(np.median(L)), 2), 'max_s': round(max(L), 2),
                  'longest': sorted(({'id': s['id'], 's': round(s['t1'] - s['t0'], 2)} for s in shots), key=lambda x: -x['s'])[:8],
                  'per_module': {m: sum(1 for s in shots if s['module'] == m) for m, _, _ in SEGS}}
    # motion audit (clip times), words in clip time
    cw = [{'word': w['word'], 'start': w['start'] - T0, 'end': w['end'] - T0} for w in words]
    r = Q.audit(str(MP4), [{'id': s['id'], 't0': s['t0'], 't1': s['t1']} for s in shots], cw)
    for d in r['dead_time']: d['narr_from'] = round(d['from'] + T0, 2); d['narr_to'] = round(d['to'] + T0, 2)
    for d in r['pop_ins']: d['narr_t'] = round(d['t'] + T0, 2)
    r['shots'] = shots; (OUT / 'motion.json').write_text(json.dumps(r, indent=1))
    C['motion'] = {k: r[k] for k in ('frames', 'seconds', 'still_share')} | {'dead_time': len(r['dead_time']), 'dead_seconds': round(sum(d['seconds'] for d in r['dead_time']), 2), 'pop_ins': len(r['pop_ins'])}
    # continuity at chunk joins that are not cuts
    full = gray(MP4); dd = np.abs(np.diff(full, axis=0)).mean(axis=(1, 2)); del full
    cutf = {s['f0'] for s in shots}; J = []
    for c, f0, _ in FIN.PLAN[1:]:
        k = f0 - F0 - 1; around = np.median(np.r_[dd[max(0, k - 15):k], dd[k + 1:k + 16]])
        J.append({'frame': f0, 'at_s': round(f0 / F, 3), 'chunk': c.parent.name + '/' + c.name, 'join_change': round(float(dd[k]), 2),
                  'median_around': round(float(around), 2), 'cut': f0 in cutf})
    C['joins'] = J; C['joins_flagged'] = [j for j in J if not j['cut'] and j['join_change'] > 3 * j['median_around'] + 1.5]
    # cuts against the narration: the nearest word start to each cut, and the change across the cut
    CT = []
    for s in shots[1:]:
        t = s['n0']; near = min(words, key=lambda w: abs(w['start'] - t)); k = s['f0'] - F0 - 1
        CT.append({'cut_s': t, 'into': s['id'], 'nearest_word': near['word'], 'word_start': near['start'], 'offset_s': round(t - near['start'], 3),
                   'inside_word': any(w['start'] + .03 < t < w['end'] - .03 for w in words), 'change': round(float(dd[k]), 1)})
    C['cuts'] = {'count': len(CT), 'inside_a_word': [c for c in CT if c['inside_word']]}
    (OUT / 'cuts.json').write_text(json.dumps(CT, indent=1)); del dd
    (OUT / 'checks.json').write_text(json.dumps(C, indent=1))
    # transitions: per module, every cut
    td = OUT / 'transitions'; td.mkdir(exist_ok=True)
    for m, _, _ in SEGS:
        rows = []
        for s in [x for x in shots[1:] if x['module'] == m]:
            f = s['f0']; sp = ' '.join(w['word'] for w in words if f / F - 1.0 <= w['start'] < f / F + 1.0)
            rows.append([label(frame_at(g, 480), f'{g / F:.2f}' + (f'  → {s["id"]}  "{sp}"' if j == 0 else ''), 15) for j, g in enumerate((f - 9, f - 1, f, f + 9)) if F0 <= g < F1])
        rows = [r for r in rows if len(r) == 4]
        if rows: sheet(rows, td / f'{m}_cuts.jpg', 4)
    # shots: first, middle, last frame with guides
    sd = OUT / 'shots'; sd.mkdir(exist_ok=True)
    for m, _, _ in SEGS:
        rows = [[label(guides(frame_at(g, 480)), f'{s["id"]} {g / F:.2f}', 15) for g in (s['f0'], (s['f0'] + s['f1']) // 2, s['f1'] - 1)] for s in shots if s['module'] == m]
        sheet(rows, sd / f'{m}_shots.jpg', 3)
    # phone sheets at key frames (narration seconds → clip seconds)
    keys = [236.5, 249.5, 258.0, 272.6, 286.2, 300.0, 316.0, 327.4, 333.0, 338.5, 348.0, 361.5, 363.5, 369.8, 378.0, 384.6, 401.5, 406.0,
            418.0, 428.2, 433.0, 440.8, 443.0, 448.0, 455.0, 459.2, 470.5, 481.0, 493.0, 500.0, 512.0, 522.0, 535.0, 546.5]
    Q.mobile(str(MP4), [k - T0 for k in keys], OUT / 'mobile', 'ACT2')
    (OUT / 'mobile' / 'times.json').write_text(json.dumps(keys))
    # caption band at word midpoints
    pick = [w for w in words if w['end'] - w['start'] > .25][::20][:24]
    S = Image.new('RGB', (640 * 4, 400 * 6), (20, 20, 20)); D = ImageDraw.Draw(S)
    for k, w in enumerate(pick):
        t = (w['start'] + w['end']) / 2 - T0; im = Q.grab(str(MP4), t, 1920).crop((360, 880, 1560, 1080)).resize((640, 107))
        x, y = (k % 4) * 640, (k // 4) * 400; S.paste(im, (x, y + 60)); D.text((x + 8, y + 10), f'{t + T0:.2f} s  expected: "{w["word"]}"', fill=(255, 230, 120), font=Q.font(22))
    S.save(OUT / 'captions.jpg', quality=85)
    if '--strips' in sys.argv: Q.strips(str(MP4), [{'id': s['id'], 't0': s['t0'], 't1': s['t1']} for s in shots], OUT / 'strips')
    lo = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(MP4), '-map', '0:a', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    (OUT / 'loudness.txt').write_text(lo[lo.rfind('Summary'):])
    print(json.dumps({k: v for k, v in C.items() if k not in ('probe', 'joins')}, indent=1))


if __name__ == '__main__':
    main()
