#!/usr/bin/env python3
"""Join the 1080p master chunks, lay the sound under them, and burn the tags and captions.

    assemble.py

Writes, in OUT (projects/.../redevelopment/opening_r1/):
    work/master_clean.mp4         the 22 chunks joined by stream copy (no re-encode), checked frame for frame
    EP006_opening_r1_clean.mp4    that picture with the mix: no captions, no tags (the master for corrections)
    EP006_opening_r1.mp4          the delivery: tags top left, 52 px captions, the mix
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import common                      # noqa: E402
import overlay                     # noqa: E402

W = os.path.join(common.OUT, 'work')
CH = os.path.join(W, '1920x1080')
MIX = os.path.join(common.OUT, 'sound', 'mix.wav')


def count(p):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-count_packets', '-show_entries', 'stream=nb_read_packets,width,height,r_frame_rate',
                        '-of', 'json', p], capture_output=True, text=True, check=True)
    s = json.loads(r.stdout)['streams'][0]
    return int(s['nb_read_packets']), s['width'], s['height'], s['r_frame_rate']


def finish(pic, mbit=12.0):
    """The viewing copy: the captioned picture in two passes at a fixed bit rate, with the mix."""
    out = os.path.join(common.OUT, 'EP006_opening_r1.mp4')
    log = os.path.join(W, 'x264_2pass')
    v = ['-c:v', 'libx264', '-preset', 'slow', '-b:v', '%dk' % round(mbit * 1000), '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-g', '60',
         '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-passlogfile', log]
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', pic, *v, '-pass', '1', '-an', '-f', 'null', '/dev/null'], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', pic, '-i', MIX, '-map', '0:v:0', '-map', '1:a:0', *v, '-pass', '2', '-c:a', 'aac', '-b:a', '256k',
                    '-ar', '48000', '-shortest', '-movflags', '+faststart', '-metadata', 'title=The Epoch Ledger, Episode 006: the revised opening (0:00 to 1:28)',
                    out + '.part.mp4'], check=True)
    os.replace(out + '.part.mp4', out)


def main():
    chunks = ['chunk_%04d.mp4' % a for a in range(0, common.NFRAMES, 120)]
    lst = os.path.join(W, 'chunks.txt')
    with open(lst, 'w') as f:
        for c in chunks:
            p = os.path.join(CH, c)
            n, w, h, fps = count(p)
            assert (n, w, h, fps) == (min(120, common.NFRAMES - int(c[6:10])), 1920, 1080, '30/1'), (c, n, w, h, fps)
            f.write("file '%s'\n" % p)
    master = os.path.join(W, 'master_clean.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', master], check=True)
    assert count(master)[0] == common.NFRAMES
    clean = os.path.join(common.OUT, 'EP006_opening_r1_clean.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', master, '-i', MIX, '-map', '0:v:0', '-map', '1:a:0', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k',
                    '-ar', '48000', '-shortest', '-movflags', '+faststart', '-metadata', 'title=EP006 revised opening (caption-free master)', clean], check=True)
    pic = os.path.join(W, 'captioned_picture.mp4')
    assert overlay.main(master, pic, 17) == common.NFRAMES
    finish(pic)
    for p in (clean, os.path.join(common.OUT, 'EP006_opening_r1.mp4')):
        n, w, h, fps = count(p)
        print('%s  %d frames  %dx%d  %s  %.1f MB' % (os.path.basename(p), n, w, h, fps, os.path.getsize(p) / 1e6))
        assert n == common.NFRAMES


if __name__ == '__main__':
    if sys.argv[1:] == ['finish']:
        finish(os.path.join(W, 'captioned_picture.mp4'))
        print(count(os.path.join(common.OUT, 'EP006_opening_r1.mp4')))
    else:
        main()
