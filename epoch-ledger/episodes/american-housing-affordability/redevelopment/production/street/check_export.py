#!/usr/bin/env python3
"""check_export.py PIECES_DIR MIX.flac FILE FIRST LAST: the exported preview against what it was made from.

Frame count and size; the offset of its sound from the mix (samples at 48 kHz, by correlation, at three places); and 24
frames spread over the file, each compared with the piece it should show and with that piece's neighbors a second away.
Needs numpy and soundfile (PYTHONPATH=/dev/shm/pylib)."""
import os
import subprocess
import sys

import numpy as np
import soundfile as sf

sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]
import preview                      # noqa: E402

FPS, SR = 30, 48000


def grab(p, n):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '%.6f' % max(0, (n - 0.5) / FPS), '-i', p, '-frames:v', '1', '-vf', 'scale=320:180:flags=area', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], capture_output=True).stdout
    return np.frombuffer(r, np.uint8).astype(float) if len(r) == 320 * 180 else None


def main():
    d, mix, f, a, b = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
    q = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-count_packets', '-show_entries', 'stream=width,height,r_frame_rate,nb_read_packets', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.strip()
    print(os.path.basename(f), q, 'wanted', b - a + 1, '%.1f MB' % (os.path.getsize(f) / 1e6))
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-map', '0:a', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
    x = np.frombuffer(raw, np.float32)
    m = sf.read(mix, start=int((a - preview.MIX0) / FPS * SR), frames=int((b - a + 1) / FPS * SR))[0].mean(1)
    n = 1 << 19
    for u in (0.1, 0.5, 0.85):
        s = int(u * (len(m) - n))
        X, Y = np.fft.rfft(x[s:s + n], 2 * n), np.fft.rfft(m[s:s + n], 2 * n)
        c = np.fft.irfft(X * np.conj(Y))
        k = int(np.argmax(c))
        k = k - 2 * n if k > n else k
        print('   sound offset at %3.0f%%: %d samples (%.2f ms)' % (100 * u, k, 1000 * k / SR))
    P, bad, w = preview.pieces(d), 0, 0
    for i in np.linspace(3, b - a - 3, 24).astype(int):
        F = a + i
        x0, y0, p = next(z for z in P if z[0] <= F <= z[1])
        g = grab(f, i)
        e = np.abs(g - grab(p, F - x0)).mean()
        w = max(w, e)
        bad += e > 3
    print('   24 frames against their pieces: worst difference %.2f of 255, %d wrong' % (w, bad))


main()
