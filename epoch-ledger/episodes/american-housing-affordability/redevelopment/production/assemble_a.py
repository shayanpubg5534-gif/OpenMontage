#!/usr/bin/env python3
"""Section A (0 to 220.87 s): join the 1080p master chunks, lay the mix under them, burn the tags and captions, and make the
phone review copy (review images: tools/strips_a.py).

    assemble_a.py master            join the chunks (stream copy, checked frame for frame) and mux the mix (FLAC, lossless)
    assemble_a.py captioned         tags and 52 px captions over the clean picture (CRF 14), with the mix
    assemble_a.py review [KBPS]     the phone copy: two-pass H.264 + AAC 192k from the captioned picture, under 90 MB

Files, in OUT (projects/.../redevelopment/section_a/):
    work/master_clean.mp4                 the chunks joined, no audio, no captions (the picture master)
    EP006_sectionA_master.mkv             that picture with the mix as FLAC: no captions, no tags (the master for corrections)
    work/captioned_picture.mp4            tags and captions burned in, CRF 14, no audio
    EP006_sectionA_captioned_master.mkv   the captioned picture with the mix as FLAC
    EP006_sectionA_review.mp4             the review copy for the phone
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import captions                    # noqa: E402
import common                      # noqa: E402
import section_a                   # noqa: E402

OUT = section_a.OUT
N = section_a.N
WK = os.path.join(OUT, 'work')
CH = os.path.join(WK, '1920x1080')
MIX = os.path.join(OUT, 'sound', 'mix.wav')
DUR = N / common.FPS
TITLE = 'The Epoch Ledger, Episode 006: Section A, the opening and chapter 1 (0:00 to 3:41), review copy'
captions.LAST, captions._P = 220.87, None     # no caption page that starts with chapter 2


def count(p):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-count_packets', '-show_entries', 'stream=nb_read_packets,width,height,r_frame_rate',
                        '-of', 'json', p], capture_output=True, text=True, check=True)
    s = json.loads(r.stdout)['streams'][0]
    return int(s['nb_read_packets']), s['width'], s['height'], s['r_frame_rate']


def master():
    lst = os.path.join(WK, 'chunks.txt')
    with open(lst, 'w') as f:
        for a in range(0, N, section_a.CHUNK):
            p = os.path.join(CH, 'chunk_%04d.mp4' % a)
            n, w, h, fps = count(p)
            assert (n, w, h, fps) == (min(section_a.CHUNK, N - a), 1920, 1080, '30/1'), (p, n, w, h, fps)
            f.write("file '%s'\n" % p)
    pic = os.path.join(WK, 'master_clean.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', '-movflags', '+faststart', pic], check=True)
    assert count(pic)[0] == N
    out = os.path.join(OUT, 'EP006_sectionA_master.mkv')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', pic, '-i', MIX, '-map', '0:v:0', '-map', '1:a:0', '-c:v', 'copy', '-c:a', 'flac', '-ar', '48000',
                    '-t', '%.4f' % DUR, '-metadata', 'title=EP006 Section A (caption-free master)', out], check=True)
    print('master', count(out), '%.1f MB' % (os.path.getsize(out) / 1e6))


def captioned():
    import overlay
    pic = os.path.join(WK, 'captioned_picture.mp4')
    assert overlay.main(os.path.join(WK, 'master_clean.mp4'), pic, 14) == N
    out = os.path.join(OUT, 'EP006_sectionA_captioned_master.mkv')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', pic, '-i', MIX, '-map', '0:v:0', '-map', '1:a:0', '-c:v', 'copy', '-c:a', 'flac', '-ar', '48000',
                    '-t', '%.4f' % DUR, '-metadata', 'title=EP006 Section A (captioned master)', out], check=True)
    print('captioned', count(out), '%.1f MB' % (os.path.getsize(out) / 1e6))


def review(kbps=2850):
    pic = os.path.join(WK, 'captioned_picture.mp4')
    out = os.path.join(OUT, 'EP006_sectionA_review.mp4')
    log = os.path.join(WK, 'x264_review')
    v = ['-c:v', 'libx264', '-preset', 'veryslow', '-tune', 'film', '-b:v', '%dk' % kbps, '-maxrate', '%dk' % int(kbps * 2.2), '-bufsize', '%dk' % int(kbps * 4),
         '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-level', '4.1', '-g', '60', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709',
         '-passlogfile', log]
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', pic, *v, '-pass', '1', '-an', '-f', 'null', '/dev/null'], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', pic, '-i', MIX, '-map', '0:v:0', '-map', '1:a:0', *v, '-pass', '2', '-c:a', 'aac', '-b:a', '192k',
                    '-ar', '48000', '-t', '%.4f' % DUR, '-movflags', '+faststart', '-metadata', 'title=' + TITLE, out + '.part.mp4'], check=True)
    os.replace(out + '.part.mp4', out)
    n = count(out)
    mb = os.path.getsize(out) / 1e6
    print('review', n, '%.2f MB' % mb)
    assert n[0] == N and mb < 90.0


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'master':
        master()
    elif cmd == 'captioned':
        captioned()
    elif cmd == 'review':
        review(int(sys.argv[2]) if len(sys.argv) > 2 else 2850)
    else:
        raise SystemExit(__doc__)
