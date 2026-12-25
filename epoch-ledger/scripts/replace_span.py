#!/usr/bin/env python3
"""Correct a few seconds of a finished export and leave every other frame of it as it is, bit for bit.

    .venv/bin/python scripts/replace_span.py EXPORT NEWPICTURE A B SOUND.flac OUT --as upload|single|master [--start F] [--sound-from S] [--encoded]

EXPORT       the approved file (H.264, closed groups of pictures)
NEWPICTURE   a file that holds the corrected frames; --start: which frame of EXPORT is its first (0 for a whole film)
A B          the first and the last frame that changed, counted in EXPORT
SOUND        the film's lossless mix; encoded once more over the whole length (master: FLAC, from sample S)
--encoded    NEWPICTURE is exactly the stretch to put in, already encoded with the edition's settings

EXPORT is opened at the last key frame at or before A and at the first key frame after B. Only the frames between are encoded
again, with the settings of the edition (the Episode 006 tools/upload_edition.py and tools/single_edition.py; the single edition's span gets the size it
had). The packets around them are copied. (Joining the parts with ffmpeg's concat demuxer was tried first: in Matroska it
moved the later parts by a frame.) Accepted only if the decoder settings are the same bytes, the number of frames is the same,
every frame is on its time, and every packet outside the span is identical.
December 25, 2026: the narration correction at 12:56 changed 312 of 29,631 frames.
"""
import hashlib
import json
import os
import subprocess
import sys
from fractions import Fraction

import av

FPS = 30
COLOR = ['-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709']
BASE = ['-profile:v', 'high', '-level', '5.1', '-pix_fmt', 'yuv420p', '-color_range', 'tv']
UPLOAD = ['-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-maxrate', '16M', '-bufsize', '32M'] + BASE + ['-g', '60', '-keyint_min', '60', '-sc_threshold', '0'] + COLOR


def run(cmd):
    r = subprocess.run(cmd, capture_output=True)
    if r.returncode:
        raise SystemExit('failed: %s\n%s' % (' '.join(map(str, cmd[:8])), r.stderr[-900:]))
    return r.stdout


def packets(p):
    """(frame, key frame, bytes, hash) of every picture packet, in file order; frame is None where a time is not on the 30 fps grid."""
    out = []
    with av.open(p) as c:
        s = c.streams.video[0]
        for q in c.demux(s):
            if q.size:
                t = float(q.pts * q.time_base) * FPS
                out.append((round(t) if abs(t - round(t)) < 0.05 else None, q.is_keyframe, q.size, hashlib.md5(bytes(q)).hexdigest()))
    return out


def rate(p):
    return run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=r_frame_rate,avg_frame_rate', '-of', 'csv=p=0', p])


def headers(p):
    """The decoder settings (SPS and PPS) as they are stored."""
    x = run(['ffmpeg', '-v', 'error', '-i', p, '-map', '0:v', '-c', 'copy', '-frames:v', '1', '-bsf:v', 'h264_mp4toannexb,filter_units=pass_types=7-8', '-f', 'h264', '-'])
    return hashlib.md5(x).hexdigest()


def main():
    a = sys.argv[1:]
    o = {k: a.pop(a.index(k) + 1) for k in ('--as', '--start', '--sound-from') if k in a}
    src, new, A, B, snd, out = [x for x in a if not x.startswith('--')]
    A, B, off, q = int(A), int(B), int(o.get('--start', 0)), o['--as']
    P = packets(src)
    keys = sorted(p[0] for p in P if p[1])
    k0 = max(k for k in keys if k <= A)
    k1 = min([k for k in keys if k > B] + [len(P)])
    n = k1 - k0
    size = sum(p[2] for p in P if k0 <= p[0] < k1)
    print('span: frames %d to %d (%d frames, %.2f MB) around the change %d to %d' % (k0, k1 - 1, n, size / 1e6, A, B), flush=True)
    ext = os.path.splitext(out)[1]
    mid, pic, done = out + '.span' + ext, out + '.picture.mp4', out + '.part' + ext     # MP4 in between: its clock holds 1/30 s exactly
    if '--encoded' in a:
        mid = new
    else:
        seek = ['-ss', '%.6f' % ((k0 - off - 0.5) / FPS)] if k0 > off else []
        inp = ['ffmpeg', '-v', 'error', '-y'] + seek + ['-i', new, '-map', '0:v', '-vf', 'setpts=N/%d/TB' % FPS, '-r', str(FPS), '-frames:v', str(n)]
        if q == 'upload':
            run(inp + UPLOAD + [mid])
        else:
            v = ['-c:v', 'libx264', '-preset', 'slow', '-b:v', '%dk' % (size * 8 * FPS / n / 1000), '-maxrate', '14M', '-bufsize', '28M'] + BASE + ['-g', '120', '-aq-mode', '3'] + COLOR
            run(inp + v + ['-pass', '1', '-passlogfile', out + '.pass', '-f', 'null', '-'])
            run(inp + v + ['-pass', '2', '-passlogfile', out + '.pass', mid])
    with av.open(src) as c, av.open(mid) as m, av.open(pic, 'w') as w:
        s, sm = c.streams.video[0], m.streams.video[0]
        t = w.add_stream_from_template(s) if hasattr(w, 'add_stream_from_template') else w.add_stream(template=s)
        tb = t.time_base = Fraction(1, 512 * FPS)
        grid = lambda k: round(k / FPS / tb)

        # one packet a frame, in decoding order: the decoding time is the packet's place, less the reordering delay
        delay, place = max(i - p[0] for i, p in enumerate(P)), [0]

        def put(pk, shift):
            pts = round(float(pk.pts * pk.time_base) * FPS) + shift
            pk.stream, pk.time_base = t, tb
            pk.pts, pk.dts, pk.duration = grid(pts), grid(place[0] - delay), grid(1)
            place[0] += 1
            w.mux(pk)
        went = False
        for pk in c.demux(s):
            if not pk.size:
                continue
            k = round(float(pk.pts * pk.time_base) * FPS)
            if k0 <= k < k1:
                if not went:
                    for x in m.demux(sm):
                        if x.size:
                            put(x, k0)
                    went = True
                continue
            put(pk, 0)
    title = json.loads(run(['ffprobe', '-v', 'error', '-show_entries', 'format_tags=title', '-of', 'json', src]))['format'].get('tags', {}).get('title', '')
    if q == 'master':
        s0 = int(o['--sound-from'])
        sound = ['-af', 'atrim=start_sample=%d:end_sample=%d,asetpts=PTS-STARTPTS' % (s0, s0 + len(P) * 48000 // FPS), '-c:a', 'flac', '-ar', '48000']
    else:
        sound = ['-c:a', 'aac', '-b:a', '320k' if q == 'upload' else '192k', '-ar', '48000', '-shortest', '-movflags', '+faststart']
    run(['ffmpeg', '-v', 'error', '-y', '-i', pic, '-i', snd, '-map', '0:v', '-map', '1:a', '-c:v', 'copy'] + sound + ['-map_metadata', '-1', '-metadata', 'title=' + title, done])
    N = packets(done)
    away = lambda L: {p[0]: p[3] for p in L if not (p[0] is not None and k0 <= p[0] < k1)}
    x, y = away(P), away(N)
    rep = {'span': [k0, k1 - 1], 'changed': [A, B], 'frames_encoded_again': n, 'frames': len(N), 'same_count': len(N) == len(P),
           'every_frame_on_its_time': sorted((p[0] if p[0] is not None else -1) for p in N) == list(range(len(N))),
           'same_frame_rate': rate(src) == rate(done), 'same_decoder_settings': headers(src) == headers(mid) == headers(done), 'packets_outside': len(y), 'packets_outside_identical': x == y,
           'span_mb_before_after': [round(size / 1e6, 2), round(sum(p[2] for p in N if p[0] is not None and k0 <= p[0] < k1) / 1e6, 2)]}
    print(json.dumps(rep), flush=True)
    json.dump(rep, open(out + '.span.json', 'w'), indent=1)
    if not all(rep[k] for k in ('same_count', 'every_frame_on_its_time', 'same_frame_rate', 'same_decoder_settings', 'packets_outside_identical')):
        raise SystemExit('NOT ACCEPTED: ' + done)
    os.replace(done, out)
    for f in [pic] + ([] if '--encoded' in a else [mid]) + [out + '.pass' + e for e in ('-0.log', '-0.log.mbtree')]:
        if os.path.exists(f):
            os.remove(f)                                                        # this script's own working files


if __name__ == '__main__':
    main()
