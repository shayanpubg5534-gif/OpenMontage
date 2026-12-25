#!/usr/bin/env python3
"""Which frames of the film do two versions of the code draw differently?

    changed.py hash PROD_DIR OUT.json [STEP] [--jobs 4]     md5 of every STEP-th frame of the whole film at 480x270, as PROD_DIR draws it
    changed.py diff OLD.json NEW.json                       the spans that differ

Run it before a re-render: what must change is in the list, and nothing that should have stayed is.
"""
import hashlib, importlib, json, os, sys, time
from concurrent.futures import ProcessPoolExecutor

W, H = 480, 270
NEW = [('s_walls', 'Scene', 11618, 13687), ('s_more', 'Peak', 13688, 14144), ('s_more', 'Night', 14145, 14810), ('s_lock', 'Scene', 14811, 15517), ('s_more', 'Loose', 15518, 15821),
       ('s_more', 'Three', 15822, 16520), ('s_pay', 'Scene', 16521, 18184), ('s_more', 'Young', 18185, 18607), ('s_more', 'Region', 18608, 19445), ('s_site', 'Scene', 19446, 20513),
       ('s_ratio', 'Scene', 20514, 21557), ('s_cost', 'Scene', 21558, 22722), ('s_town', 'Scene', 22723, 25788), ('s_end', 'Scene', 25789, 28788), ('s_finale', 'Scene', 28789, 29630)]


def work(job):
    prod, part, a, b, step = job
    os.chdir(prod)
    sys.path[:0] = [os.path.join(prod, d) for d in ('street', 'opening', 'ch1', 'b', '')]
    m = importlib.import_module(part[0])
    s = getattr(m, part[1])(W, H)
    fr = getattr(s, 'frame')
    out = {}
    for f in range(a, b + 1):
        if f % step == 0:
            out[f] = hashlib.md5(fr(f)[..., :3].tobytes()).hexdigest()
    print(time.strftime('%H:%M:%S'), part[0], part[1], a, b, len(out), flush=True)
    return out


def main():
    if sys.argv[1] == 'diff':
        a, b = ({int(k): v for k, v in json.load(open(p)).items()} for p in sys.argv[2:4])
        ks = sorted(set(a) & set(b))
        step = min(q - p for p, q in zip(ks, ks[1:]))
        bad = [k for k in ks if a[k] != b[k]]
        print(len(ks), 'frames compared,', len(bad), 'differ')
        i = 0
        while i < len(bad):
            j = i
            while j + 1 < len(bad) and bad[j + 1] - bad[j] <= step:
                j += 1
            print('%6d - %6d   %d:%05.2f - %d:%05.2f' % (bad[i], bad[j], bad[i] / 30 // 60, bad[i] / 30 % 60, bad[j] / 30 // 60, bad[j] / 30 % 60))
            i = j + 1
        return
    a = sys.argv[2:]
    n = int(a[a.index('--jobs') + 1]) if '--jobs' in a else 4
    prod, out, step = os.path.abspath(a[0]), os.path.abspath(a[1]), int(a[2]) if len(a) > 2 and a[2].isdigit() else 10
    parts = [('section_a', 'Film', 0, 6625), ('section_b', 'Film', 6626, 11617)] + NEW
    if '--span' in a:                                        # only these frames, for a finer grid where the first pass saw no change
        sp = [tuple(int(v) for v in q.split('-')) for q in a[a.index('--span') + 1].split(',')]
        parts = [(m, c, max(x, p), min(y, q)) for m, c, x, y in parts for p, q in sp if x <= q and y >= p]
    jobs = []
    for m, c, x, y in parts:
        k = max(1, round((y - x + 1) / 900))
        jobs += [(prod, (m, c), x + (y - x + 1) * i // k, x + (y - x + 1) * (i + 1) // k - 1, step) for i in range(k)]
    H_ = {}
    with ProcessPoolExecutor(n, max_tasks_per_child=1) as ex:
        for r in ex.map(work, jobs):
            H_.update(r)
    json.dump(H_, open(out, 'w'))
    print('DONE', len(H_))


if __name__ == '__main__':
    main()
