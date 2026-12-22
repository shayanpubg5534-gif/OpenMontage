#!/usr/bin/env python3
"""The preview, from the rendered pieces and the mix: one phone file per part.

    preview.py PIECES_DIR MIX.flac OUT.mp4 FIRST LAST KBPS [W H]        film frames, inclusive

Frames are read piece by piece in film order and counted: a gap, an overlap or a short piece stops it.
"""
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE]
import render                       # noqa: E402

FPS, MIX0 = 30, 11618


def pieces(d):
    out = []
    P = {p[0]: p for p in render.PARTS}
    for n in sorted(os.listdir(d)):
        m = re.fullmatch(r'([a-z]+)_(\d+)_(\d+)\.mp4', n)
        if m:
            _, _, f0, f1 = P[m.group(1)]
            i, k, N = int(m.group(2)), int(m.group(3)), f1 - f0 + 1
            out.append((f0 + N * i // k, f0 + N * (i + 1) // k - 1, os.path.join(d, n)))
    return sorted(out)


def main():
    d, mix, dst, a, b, kbps = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
    W, H = (int(sys.argv[7]), int(sys.argv[8])) if len(sys.argv) > 8 else (1920, 1080)
    todo, at = [], a
    for x, y, p in pieces(d):
        if y < a or x > b:
            continue
        if x > at:
            raise SystemExit('gap: %d to %d' % (at, x - 1))
        if x < at and x >= a:
            raise SystemExit('overlap at %d in %s' % (x, p))
        todo.append((max(x, a) - x, min(y, b) - x, p))
        at = min(y, b) + 1
    if at != b + 1:
        raise SystemExit('gap at the end: %d to %d' % (at, b))
    n = b - a + 1
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
                            '-ss', '%.6f' % ((a - MIX0) / FPS), '-t', '%.6f' % (n / FPS), '-i', mix, '-map', '0:v', '-map', '1:a',
                            '-c:v', 'libx264', '-preset', 'medium', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-b:v', '%dk' % kbps, '-maxrate', '%dk' % (kbps * 2), '-bufsize', '%dk' % (kbps * 4),
                            '-g', '60', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', dst], stdin=subprocess.PIPE)
    size, done = W * H * 3 // 2, 0
    for i, j, p in todo:
        r = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', p, '-vf', "select='between(n,%d,%d)',scale=%d:%d:flags=lanczos,format=yuv420p" % (i, j, W, H), '-fps_mode', 'passthrough', '-f', 'rawvideo', '-'], stdout=subprocess.PIPE, bufsize=size)
        k = 0
        while True:
            buf = r.stdout.read(size)
            if len(buf) < size:
                break
            enc.stdin.write(buf)
            k += 1
        r.wait()
        if k != j - i + 1:
            raise SystemExit('%s gave %d frames, wanted %d' % (p, k, j - i + 1))
        done += k
    enc.stdin.close()
    print(os.path.basename(dst), done, 'of', n, 'frames, rc', enc.wait(), '%.1f MB' % (os.path.getsize(dst) / 1e6))


if __name__ == '__main__':
    main()
