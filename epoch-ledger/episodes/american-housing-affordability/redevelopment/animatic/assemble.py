#!/usr/bin/env python3
"""Join the animatic's chunks and lay the sound under them.

    assemble.py picture                 join the chunks into OUT/picture.mp4 (lossless join, no audio) and check them
    assemble.py final [--music F] [--fx F] [--kbps N]
                                        mux the locked narration (required) and, for the opening, the approved
                                        score and effects stems (0 to 88 s, faded out from 84.5 s under chapter 1),
                                        two-pass H.264 High yuv420p + AAC 128 kb/s, +faststart, into
                                        OUT/EP006_animatic_r1.mp4; split at chapter boundaries if over 90 MB.

Sound in the animatic: the locked narration everywhere; the approved opening's score and effects for 0 to 88 s;
after that, narration only (no temp music: the score for chapters 1 to 6 is not composed yet, and a temp track would
misrepresent it).
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import render  # noqa: E402
import base  # noqa: E402

OUT = render.OUT
NARRATION = os.path.join(render.ROOT, 'projects', 'american-housing-affordability', 'phase7', 'hyperframes_r52', 'narration.wav')
NARR_SHA = '4422df67'          # first characters of the locked recording's SHA-256 (HANDOVER.md section 10)
MAX_MB = 90.0
SPLITS = [383.94, 644.81]      # chapter boundaries used if one file would exceed MAX_MB


def run(cmd):
    print(' '.join(cmd), flush=True)
    subprocess.run(cmd, check=True)


def chunks():
    d = os.path.join(OUT, 'chunks')
    fs = sorted(f for f in os.listdir(d) if f.startswith('c_') and f.endswith('.mp4') and '.part' not in f)
    starts = [float(f[2:-4]) for f in fs]
    want = [round(x, 2) for x in [i * render.CHUNK for i in range(int(base.FILM_END // render.CHUNK) + 1)] if x < base.FILM_END]
    missing = [w for w in want if w not in starts]
    if missing:
        raise SystemExit('missing chunks: %s' % missing[:20])
    return [os.path.join(d, f) for f in fs]


def picture():
    lst = os.path.join(OUT, 'chunks.txt')
    with open(lst, 'w') as fh:
        for f in chunks():
            fh.write("file '%s'\n" % f)
    run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', os.path.join(OUT, 'picture.mp4')])
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0',
                                os.path.join(OUT, 'picture.mp4')], capture_output=True, text=True).stdout)
    print('picture.mp4  %.3f s (film %.1f s)' % (dur, base.FILM_END))


def sha(path):
    import hashlib
    h = hashlib.sha256()
    with open(path, 'rb') as fh:
        for blk in iter(lambda: fh.read(1 << 20), b''):
            h.update(blk)
    return h.hexdigest()


def final(music=None, fx=None, kbps=580):
    if not os.path.exists(NARRATION):
        raise SystemExit('the locked narration is not restored: %s (run handover/check_continuation.py --restore)' % NARRATION)
    if not sha(NARRATION).startswith(NARR_SHA):
        raise SystemExit('the narration does not match the locked recording')
    pic = os.path.join(OUT, 'picture.mp4')
    inputs = ['-i', NARRATION]
    filt = '[0:a]aresample=48000,atrim=0:%.3f[n]' % base.FILM_END
    mixes = ['[n]']
    k = 1
    for stem in (music, fx):
        if stem:
            inputs += ['-i', stem]
            filt += ';[%d:a]aresample=48000,atrim=0:88,afade=t=out:st=84.5:d=3.5[s%d]' % (k, k)
            mixes.append('[s%d]' % k)
            k += 1
    if len(mixes) > 1:
        filt += ';%samix=inputs=%d:duration=first:normalize=0[a]' % (''.join(mixes), len(mixes))
    else:
        filt += ';[n]anull[a]'
    out = os.path.join(OUT, 'EP006_animatic_r1.mp4')
    audio = os.path.join(OUT, 'mix.m4a')
    run(['ffmpeg', '-v', 'error', '-y'] + inputs + ['-filter_complex', filt, '-map', '[a]', '-c:a', 'aac', '-b:a', '128k',
         '-ar', '48000', '-ac', '2', audio])
    pre = os.path.join(OUT, 'video_%dk.mp4' % kbps)
    if os.path.exists(pre) and os.path.getmtime(pre) > os.path.getmtime(pic):
        # the two-pass picture is already encoded: only the sound is muxed
        run(['ffmpeg', '-v', 'error', '-y', '-i', pre, '-i', audio, '-map', '0:v', '-map', '1:a', '-c', 'copy',
             '-movflags', '+faststart', '-t', '%.3f' % base.FILM_END, out])
        print('%s  %.1f MB' % (out, os.path.getsize(out) / 1e6))
        return
    log = os.path.join(OUT, 'x264pass')
    common = ['-c:v', 'libx264', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-preset', 'slow', '-b:v', '%dk' % kbps,
              '-maxrate', '%dk' % int(kbps * 2.2), '-bufsize', '%dk' % int(kbps * 4), '-passlogfile', log]
    run(['ffmpeg', '-v', 'error', '-y', '-i', pic] + common + ['-pass', '1', '-an', '-f', 'mp4', '/dev/null'])
    run(['ffmpeg', '-v', 'error', '-y', '-i', pic, '-i', audio, '-map', '0:v', '-map', '1:a'] + common +
        ['-pass', '2', '-c:a', 'copy', '-movflags', '+faststart', '-t', '%.3f' % base.FILM_END, out])
    mb = os.path.getsize(out) / 1e6
    print('%s  %.1f MB' % (out, mb))
    if mb > MAX_MB:
        print('over %.0f MB: splitting at chapter boundaries' % MAX_MB)
        edges = [0.0] + SPLITS + [base.FILM_END]
        for i in range(len(edges) - 1):
            part = os.path.join(OUT, 'EP006_animatic_r1_part%d.mp4' % (i + 1))
            run(['ffmpeg', '-v', 'error', '-y', '-ss', '%.3f' % edges[i], '-to', '%.3f' % edges[i + 1], '-i', pic, '-ss', '%.3f' % edges[i],
                 '-to', '%.3f' % edges[i + 1], '-i', audio, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-profile:v', 'high',
                 '-pix_fmt', 'yuv420p', '-preset', 'slow', '-crf', '24', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', part])


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'picture':
        picture()
    elif a[0] == 'final':
        g = lambda k: a[a.index(k) + 1] if k in a else None
        final(g('--music'), g('--fx'), int(g('--kbps') or 580))
