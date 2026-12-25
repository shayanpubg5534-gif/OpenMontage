#!/usr/bin/env python3
"""Section A (0 to 220.87 s): from the native 2560 x 1440 chunks to the captioned 1440p master and the 1080p phone copy.

The final target is native 1440p30 (user's correction, Dec 19): every frame is drawn by the scene files at 2560 x 1440,
never upscaled. Captions (52 px at 1920, so 69 px here) and tags scale with the frame width (captions.py, tags.py: k = W/1920).

    assemble_a.py captioned          chunks -> tags and captions -> x264 CRF 14 (slow) with the mix as FLAC, in one pass:
                                     EP006_sectionA_1440p_master.mkv (the master; no intermediate copies, to save memory)
    assemble_a.py clean              chunks joined (stream copy) with the mix as FLAC, no captions or tags:
                                     EP006_sectionA_1440p_clean_master.mkv (optional; the chunks are already this picture)
    assemble_a.py review [KBPS]      the phone copy from the master: Lanczos to 1920 x 1080, two-pass H.264, AAC 192k, under 90 MB:
                                     EP006_sectionA_review_1080p.mp4
    assemble_a.py review-direct [KBPS]  the same phone copy drawn straight from the chunks (tags and captions at 1440p, then
                                     Lanczos to 1920 x 1080, same encoder settings), when the master is not on disk
    assemble_a.py review-audio       replace the review copy's sound with the mix (AAC 192k), video stream copied
    assemble_a.py verify             ffprobe the master and the review copy (size, rate, frames, duration, audio) -> qc/master_verify.txt

Chunks: OUT/work/2560x1440/chunk_NNNN.mp4 (section_a.py chunks 2560 1440, CRF 12). OUT is projects/.../redevelopment/section_a/.

Revisions: SECTION_A_REV=r2 takes the r2 mix (OUT/sound_r2b/mix/mix.wav) and writes EP006_sectionA_r2_1440p_master.mkv,
EP006_sectionA_r2_1440p_clean_master.mkv, EP006_sectionA_r2_review_1080p.mp4 and qc/master_verify_r2.txt, so nothing
of r1 is overwritten. Without it the names are r1's, as they were.
"""
import json
import os
import subprocess
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import captions                    # noqa: E402
import common                      # noqa: E402
import section_a                   # noqa: E402
import tags                        # noqa: E402

W, H = 2560, 1440
OUT = section_a.OUT
N = section_a.N
WK = os.path.join(OUT, 'work')
CH = os.path.join(WK, '%dx%d' % (W, H))
REV = os.environ.get('SECTION_A_REV', '')
assert REV in ('', 'r1', 'r2'), REV
R2 = REV == 'r2'
# r2's mix is sound_r2b (Dec 20, after the final check): the first r2 mix (sound_r2, kept and vaulted) with the map
# slide at 1:59.5 3 dB softer again and the five buyers standing up at 2:29.6 4 dB softer, so that no effect reaches
# the voice's own 1 to 4 kHz in any 100 ms speech window; narration and music stems byte-identical to sound_r2's.
MIX = os.path.join(OUT, 'sound_r2b', 'mix', 'mix.wav') if R2 else os.path.join(OUT, 'sound', 'mix.wav')
DUR = N / common.FPS
TAG = '_r2' if R2 else ''
MASTER = os.path.join(OUT, 'EP006_sectionA%s_1440p_master.mkv' % TAG)
CLEAN = os.path.join(OUT, 'EP006_sectionA%s_1440p_clean_master.mkv' % TAG)
REVIEW = os.path.join(OUT, 'EP006_sectionA%s_review_1080p.mp4' % TAG)
CAP_PX = 52                                    # at 1920 wide; captions.draw scales it by W/1920
TITLE = 'The Epoch Ledger, Episode 006: Section A, the opening and chapter 1 (0:00 to 3:41), review copy' + (', revision 2' if R2 else '')
captions.LAST, captions._P = 220.87, None     # no caption page that starts with chapter 2
COLOR = ['-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709']


def probe(p):
    r = subprocess.run(['ffprobe', '-v', 'error', '-count_packets', '-show_entries',
                        'stream=codec_type,codec_name,width,height,r_frame_rate,nb_read_packets,sample_rate,channels:format=duration,size',
                        '-of', 'json', p], capture_output=True, text=True, check=True)
    return json.loads(r.stdout)


def vcount(p):
    s = [x for x in probe(p)['streams'] if x['codec_type'] == 'video'][0]
    return int(s['nb_read_packets']), s['width'], s['height'], s['r_frame_rate']


def chunk_list():
    lst = os.path.join(WK, 'chunks_%dx%d.txt' % (W, H))
    with open(lst, 'w') as f:
        for a in range(0, N, section_a.CHUNK):
            p = os.path.join(CH, 'chunk_%04d.mp4' % a)
            got = vcount(p)
            assert got == (min(section_a.CHUNK, N - a), W, H, '30/1'), (p, got)
            f.write("file '%s'\n" % p)
    return lst


GiB = 1 << 30


def headroom():
    """Memory the shell's cgroup can still use: limit minus (RSS + shmem). Files in /dev/shm count as shmem, so the
    growing master counts against it too. None where there is no cgroup v1 memory controller."""
    try:
        rel = [l.split(':')[2].strip() for l in open('/proc/self/cgroup') if ':memory:' in l][0]
        cg = '/sys/fs/cgroup/memory' + rel
        lim = int(open(cg + '/memory.limit_in_bytes').read())
        st = dict(l.split() for l in open(cg + '/memory.stat'))
        return lim - int(st['total_rss']) - int(st['total_shmem'])
    except (OSError, IndexError, KeyError, ValueError):
        return None


def captioned():
    lst = chunk_list()
    # preflight: the master (about 0.8 x the chunks at CRF 14 slow; 0.85 assumed), the encoder (1.14 GB peak measured
    # at 1440p slow), decoder and drawing (about 0.9 GB together), and a 1.5 GiB safety margin must fit in the headroom
    chunks = sum(os.path.getsize(os.path.join(CH, 'chunk_%04d.mp4' % a)) for a in range(0, N, section_a.CHUNK))
    need = 0.85 * chunks + 2.0 * GiB + 1.5 * GiB
    room = headroom()
    print('preflight: chunks %.2f GiB, projected master %.2f GiB, need %.2f GiB with margin, headroom %s' %
          (chunks / GiB, 0.85 * chunks / GiB, need / GiB, 'unknown' if room is None else '%.2f GiB' % (room / GiB)), flush=True)
    if room is not None and room < need:
        raise SystemExit('not enough memory headroom for the captioned master: stopped before starting')
    dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                           stdout=subprocess.PIPE)
    part = MASTER + '.part.mkv'
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(common.FPS), '-i', '-',
                            '-i', MIX, '-map', '0:v:0', '-map', '1:a:0', '-c:v', 'libx264', '-preset', 'slow', '-crf', '14', '-pix_fmt', 'yuv420p',
                            *COLOR, '-c:a', 'flac', '-ar', '48000', '-t', '%.4f' % DUR,
                            '-metadata', 'title=EP006 Section A%s, captioned master, native 2560x1440 30 fps' % (' r2' if R2 else ''), part], stdin=subprocess.PIPE)
    n, t0, fb = 0, time.time(), W * H * 3
    while True:
        buf = dec.stdout.read(fb)
        if len(buf) < fb:
            break
        t = n / common.FPS
        a = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
        a = captions.draw(tags.draw(a, t), t, CAP_PX)
        enc.stdin.write(np.ascontiguousarray(a).tobytes())
        n += 1
        if n % 60 == 0:
            room = headroom()
            if room is not None and room < 0.6 * GiB:     # stop cleanly rather than be killed by the OOM killer
                dec.kill()
                enc.kill()
                raise SystemExit('memory headroom fell to %.2f GiB at frame %d: captioned pass stopped' % (room / GiB, n))
        if n % 600 == 0:
            room = headroom()
            print('  %d / %d frames, %.0f s, headroom %s' % (n, N, time.time() - t0, 'unknown' if room is None else '%.2f GiB' % (room / GiB)), flush=True)
    dec.wait()
    enc.stdin.close()
    rc = enc.wait()
    assert rc == 0 and n == N, (rc, n)
    os.replace(part, MASTER)
    print('captioned master', vcount(MASTER), '%.1f MB' % (os.path.getsize(MASTER) / 1e6), '%.0f s' % (time.time() - t0))


def clean():
    lst = chunk_list()
    part = CLEAN + '.part.mkv'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', MIX, '-map', '0:v:0', '-map', '1:a:0', '-c:v', 'copy',
                    '-c:a', 'flac', '-ar', '48000', '-t', '%.4f' % DUR,
                    '-metadata', 'title=EP006 Section A%s, caption-free master, native 2560x1440 30 fps' % (' r2' if R2 else ''), part], check=True)
    os.replace(part, CLEAN)
    print('clean master', vcount(CLEAN), '%.1f MB' % (os.path.getsize(CLEAN) / 1e6))


def review(kbps=2850):
    log = os.path.join(WK, 'x264_review_1080p' + TAG)
    v = ['-vf', 'scale=1920:1080:flags=lanczos', '-c:v', 'libx264', '-preset', 'veryslow', '-tune', 'film', '-b:v', '%dk' % kbps,
         '-maxrate', '%dk' % int(kbps * 2.2), '-bufsize', '%dk' % int(kbps * 4), '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-level', '4.1',
         '-g', '60', *COLOR, '-passlogfile', log]
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', MASTER, '-map', '0:v:0', *v, '-pass', '1', '-an', '-f', 'null', '/dev/null'], check=True)
    part = REVIEW + '.part.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', MASTER, '-map', '0:v:0', '-map', '0:a:0', *v, '-pass', '2', '-c:a', 'aac', '-b:a', '192k',
                    '-ar', '48000', '-t', '%.4f' % DUR, '-movflags', '+faststart', '-metadata', 'title=' + TITLE, part], check=True)
    os.replace(part, REVIEW)
    n = vcount(REVIEW)
    mb = os.path.getsize(REVIEW) / 1e6
    print('review', n, '%.2f MB' % mb)
    assert n[0] == N and n[1:3] == (1920, 1080) and mb < 90.0


def review_direct(kbps=2850):
    """The review copy straight from the verified chunks, without the 1440p master: each frame decoded at 2560 x 1440,
    tags and captions drawn on it exactly as for the master, then the same Lanczos scale to 1920 x 1080 and the same
    two-pass x264 settings as review(); sound from the mix (AAC 192k), as review() takes it from the master's FLAC copy
    of that mix. One generation of compression fewer than review(). Used for r2 when the master could not be rebuilt
    yet (Dec 20: memory could not hold the superseded first r2 master and its replacement at once)."""
    lst = chunk_list()
    log = os.path.join(WK, 'x264_review_1080p_direct' + TAG)
    v = ['-vf', 'scale=1920:1080:flags=lanczos', '-c:v', 'libx264', '-preset', 'veryslow', '-tune', 'film', '-b:v', '%dk' % kbps,
         '-maxrate', '%dk' % int(kbps * 2.2), '-bufsize', '%dk' % int(kbps * 4), '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-level', '4.1',
         '-g', '60', *COLOR, '-passlogfile', log]
    raw = ['-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(common.FPS), '-i', '-']
    part = REVIEW + '.part.mp4'
    passes = [['ffmpeg', '-v', 'error', '-y', *raw, '-map', '0:v:0', *v, '-pass', '1', '-an', '-f', 'null', '/dev/null'],
              ['ffmpeg', '-v', 'error', '-y', *raw, '-i', MIX, '-map', '0:v:0', '-map', '1:a:0', *v, '-pass', '2', '-c:a', 'aac',
               '-b:a', '192k', '-ar', '48000', '-t', '%.4f' % DUR, '-movflags', '+faststart', '-metadata', 'title=' + TITLE, part]]
    for k, cmd in enumerate(passes, 1):
        dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                               stdout=subprocess.PIPE)
        enc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        n, t0, fb = 0, time.time(), W * H * 3
        while True:
            buf = dec.stdout.read(fb)
            if len(buf) < fb:
                break
            t = n / common.FPS
            a = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
            a = captions.draw(tags.draw(a, t), t, CAP_PX)
            enc.stdin.write(np.ascontiguousarray(a).tobytes())
            n += 1
            if n % 1200 == 0:
                print('  pass %d: %d / %d frames, %.0f s' % (k, n, N, time.time() - t0), flush=True)
        dec.wait()
        enc.stdin.close()
        rc = enc.wait()
        assert rc == 0 and n == N, (k, rc, n)
        print('pass %d done, %.0f s' % (k, time.time() - t0), flush=True)
    os.replace(part, REVIEW)
    n = vcount(REVIEW)
    mb = os.path.getsize(REVIEW) / 1e6
    print('review (direct from the chunks)', n, '%.2f MB' % mb)
    assert n[0] == N and n[1:3] == (1920, 1080) and mb < 90.0


def review_audio():
    """Puts MIX on the review copy as AAC 192k (the same settings as review() and review_direct()), copying its video
    stream bit for bit. Used once for r2: the direct review copy's second pass had already started with the first r2
    mix when the mix was revised (sound_r2b)."""
    part = REVIEW + '.part.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', REVIEW, '-i', MIX, '-map', '0:v:0', '-map', '1:a:0', '-c:v', 'copy', '-c:a', 'aac',
                    '-b:a', '192k', '-ar', '48000', '-t', '%.4f' % DUR, '-movflags', '+faststart', '-metadata', 'title=' + TITLE, part], check=True)
    os.replace(part, REVIEW)
    n = vcount(REVIEW)
    mb = os.path.getsize(REVIEW) / 1e6
    print('review copy with the sound from', MIX, n, '%.2f MB' % mb)
    assert n[0] == N and n[1:3] == (1920, 1080) and mb < 90.0


def verify():
    lines = []
    for p in (MASTER, CLEAN, REVIEW):
        if not os.path.exists(p):
            lines.append('%s: not made' % os.path.basename(p))
            continue
        j = probe(p)
        lines.append('%s  %.1f MB  duration %.3f s' % (os.path.basename(p), int(j['format']['size']) / 1e6, float(j['format']['duration'])))
        for s in j['streams']:
            if s['codec_type'] == 'video':
                lines.append('  video %s %sx%s %s fps, %s frames' % (s['codec_name'], s['width'], s['height'], s['r_frame_rate'], s['nb_read_packets']))
            elif s['codec_type'] == 'audio':
                lines.append('  audio %s %s Hz, %s channels' % (s['codec_name'], s['sample_rate'], s['channels']))
    m = [s for s in probe(MASTER)['streams'] if s['codec_type'] == 'video'][0]
    ok = (m['width'], m['height'], m['r_frame_rate'], int(m['nb_read_packets'])) == (W, H, '30/1', N)
    lines.append('MASTER IS NATIVE %dx%d 30 fps, %d frames: %s' % (W, H, N, 'YES' if ok else 'NO'))
    txt = '\n'.join(lines) + '\n'
    q = os.path.join(HERE, 'qc')
    os.makedirs(q, exist_ok=True)
    open(os.path.join(q, 'master_verify%s.txt' % TAG), 'w').write(txt)
    print(txt)
    assert ok


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'captioned':
        captioned()
    elif cmd == 'clean':
        clean()
    elif cmd == 'review':
        review(int(sys.argv[2]) if len(sys.argv) > 2 else 2850)
    elif cmd == 'review-audio':
        review_audio()
    elif cmd == 'review-direct':
        review_direct(int(sys.argv[2]) if len(sys.argv) > 2 else 2850)
    elif cmd == 'verify':
        verify()
    else:
        raise SystemExit(__doc__)
