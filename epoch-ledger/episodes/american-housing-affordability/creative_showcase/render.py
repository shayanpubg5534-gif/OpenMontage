"""Render the shot. Frames are drawn in parallel and piped straight to the encoder; nothing is kept on disk between.

  python3 render.py OUT.mp4 [--w 1920] [--jobs 4] [--start 0] [--end 600] [--crf 16] [--blur] [--audio mix.wav]
"""
import argparse
import os
import subprocess
import sys
import time


def worker(a):
    k, f0, f1, W, crf, blur, path, preset = a
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from lightbox import Stage
    import film
    import puppet
    H = W * 9 // 16
    st = Stage(W, H)
    cast = puppet.Cast()
    enc = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(film.FPS), '-i', '-',
                            '-c:v', 'libx264', '-preset', preset, '-crf', str(crf), '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709',
                            '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-movflags', '+faststart', path], stdin=subprocess.PIPE)
    t0 = time.time()
    for i in range(f0, f1):
        enc.stdin.write(film.render(st, i / film.FPS, cast, final=True, blur=blur).tobytes())
        if (i - f0) % 25 == 24:
            print('  part %d: frame %d of %d-%d, %.1f s/frame' % (k, i, f0, f1 - 1, (time.time() - t0) / (i - f0 + 1)), flush=True)
    enc.stdin.close()
    return enc.wait()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('out')
    ap.add_argument('--w', type=int, default=1920)
    ap.add_argument('--jobs', type=int, default=4)
    ap.add_argument('--start', type=int, default=0)
    ap.add_argument('--end', type=int, default=600)
    ap.add_argument('--crf', type=int, default=16)
    ap.add_argument('--preset', default='slow')
    ap.add_argument('--blur', action='store_true')
    ap.add_argument('--audio')
    ap.add_argument('--weights', default='')
    a = ap.parse_args()
    from multiprocessing import Pool
    n = a.end - a.start
    # split so each part costs about the same: frames with an open shutter count for more
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import film
    cost = [film.shutter_samples(i / film.FPS) if a.blur else 1 for i in range(a.start, a.end)]
    total, parts, acc, f0 = sum(cost), [], 0, a.start
    for i, c in enumerate(cost):
        acc += c
        if acc >= total * (len(parts) + 1) / a.jobs and len(parts) < a.jobs - 1:
            parts.append((f0, a.start + i + 1)); f0 = a.start + i + 1
    parts.append((f0, a.end))
    base = a.out[:-4]
    jobs = [(k, p0, p1, a.w, a.crf, a.blur, '%s.part%d.mp4' % (base, k), a.preset) for k, (p0, p1) in enumerate(parts)]
    t0 = time.time()
    with Pool(a.jobs) as pool:
        rc = pool.map(worker, jobs)
    assert not any(rc), rc
    lst = base + '.parts.txt'
    open(lst, 'w').write(''.join("file '%s'\n" % os.path.abspath(j[6]) for j in jobs))
    cmd = ['ffmpeg', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst]
    if a.audio:
        cmd += ['-i', a.audio, '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000']
    else:
        cmd += ['-c', 'copy']
    subprocess.run(cmd + ['-movflags', '+faststart', a.out], check=True)
    for j in jobs:
        os.remove(j[6])
    os.remove(lst)
    print('rendered %d frames in %.1f min -> %s' % (n, (time.time() - t0) / 60, a.out))


if __name__ == '__main__':
    main()
