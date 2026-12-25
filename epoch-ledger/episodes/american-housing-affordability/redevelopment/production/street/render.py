#!/usr/bin/env python3
"""Every new street scene, in pieces, a few at a time.

    render.py W H OUTDIR [--jobs N] [--only NAME,...] [--piece FRAMES] [--span F0-F1 (only the pieces that touch these frames)]

Pieces already finished (checked by frame count when they were written) are kept, so the run can be stopped and resumed.
"""
import os, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))
#        name     command                 first  last
PARTS = [('walls', ['s_walls.py'], 11618, 13687), ('peak', ['s_more.py', 'peak'], 13688, 14144), ('night', ['s_more.py', 'night'], 14145, 14810), ('lock', ['s_lock.py'], 14811, 15517),
         ('loose', ['s_more.py', 'loose'], 15518, 15821), ('three', ['s_more.py', 'three'], 15822, 16520), ('pay', ['s_pay.py'], 16521, 18184),
         ('young', ['s_more.py', 'young'], 18185, 18607), ('region', ['s_more.py', 'region'], 18608, 19445), ('site', ['s_site.py'], 19446, 20513), ('ratio', ['s_ratio.py'], 20514, 21557),
         ('cost', ['s_cost.py'], 21558, 22722), ('town', ['s_town.py'], 22723, 25788), ('end', ['s_end.py'], 25789, 28788),
         ('finale', ['s_finale.py'], 28789, 29630)]


def frames(p):
    r = subprocess.run(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', p], capture_output=True, text=True)
    return int(r.stdout.strip().strip(',') or 0) if r.returncode == 0 else 0


def split(n, i, k):
    return n * i // k, n * (i + 1) // k


def main():
    a = sys.argv[1:]
    opt = {k: a[a.index(k) + 1] for k in ('--jobs', '--only', '--piece', '--span') if k in a}
    W, H, out = a[0], a[1], a[2]
    os.makedirs(out, exist_ok=True)
    jobs, piece = int(opt.get('--jobs', 4)), int(opt.get('--piece', 260))
    todo = []
    for name, cmd, f0, f1 in PARTS:
        if '--only' in opt and name not in opt['--only'].split(','):
            continue
        n = f1 - f0 + 1
        k = max(1, round(n / piece))
        lo, hi = (int(v) for v in opt.get('--span', '0-99999999').split('-'))
        for i in range(k):
            x, y = split(n, i, k)
            if f0 + y <= lo or f0 + x > hi:
                continue
            todo.append((name, cmd, i, k, os.path.join(out, '%s_%02d_%02d.mp4' % (name, i, k))))

    def one(j):
        name, cmd, i, k, dst = j
        if os.path.exists(dst) or os.path.exists(dst + '.vaulted'):       # finished; or backed up and removed (tools/shelve.py)
            return
        t = time.time()
        tmp = dst[:-4] + '.part.mp4'
        r = subprocess.run([sys.executable, os.path.join(HERE, cmd[0])] + cmd[1:] + ['chunk', str(i), str(k), tmp, W, H], capture_output=True, text=True)
        n = frames(tmp) if r.returncode == 0 else 0
        if n:
            os.replace(tmp, dst)
        print(time.strftime('%H:%M:%S'), name, i, k, n, 'frames', '%.0f s' % (time.time() - t), ' '.join(l for l in r.stderr.splitlines() if l.startswith('OUTLINES')) if n else 'FAILED ' + r.stderr[-600:], flush=True)
    with ThreadPoolExecutor(jobs) as ex:
        list(ex.map(one, todo))
    print('DONE', flush=True)


if __name__ == '__main__':
    main()
