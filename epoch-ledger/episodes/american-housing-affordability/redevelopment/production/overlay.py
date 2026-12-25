#!/usr/bin/env python3
"""The overlay pass: tags at the top left and the 52 px narration captions, drawn over the caption-free master.

    overlay.py MASTER.mp4 OUT.mp4 [crf]       every frame of MASTER, read in film order from frame 0
"""
import os
import subprocess
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import captions                    # noqa: E402
import common                      # noqa: E402
import tags                        # noqa: E402

SIZE = 52


def main(src, out, crf=16):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', src], capture_output=True, text=True, check=True)
    W, H = [int(v) for v in r.stdout.strip().split(',')]
    dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', src, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    enc = common.Encoder(out + '.part.mp4', W, H, common.FPS, crf=crf, preset='slow' if W >= 1920 else 'veryfast')
    n, t0 = 0, time.time()
    while True:
        buf = dec.stdout.read(W * H * 3)
        if len(buf) < W * H * 3:
            break
        a = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
        t = n / common.FPS
        a = tags.draw(a, t)
        a = captions.draw(a, t, int(round(SIZE)))
        enc.write(np.ascontiguousarray(a))
        n += 1
    dec.wait()
    rc = enc.close()
    if rc == 0:
        os.replace(out + '.part.mp4', out)
    print('overlay: %d frames, %.0f s, rc %d' % (n, time.time() - t0, rc))
    return n


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 16)
