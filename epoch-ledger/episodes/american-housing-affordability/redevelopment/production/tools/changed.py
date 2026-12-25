#!/usr/bin/env python3
"""Which frames of the film do two versions of the code draw differently?

    changed.py hash PROD_DIR OUT.json [STEP] [--jobs 4]     md5 of every STEP-th frame of the whole film at 480x270, as PROD_DIR draws it
    changed.py diff OLD.json NEW.json                       the spans that differ
    changed.py text PROD_DIR OUT.json                       the source lines and caption pages of the whole film, with their times
    changed.py textdiff OLD.json NEW.json                   the spans where those differ, as an --also list for tools/redraw.py

hash looks at the scenes alone: source lines and captions are laid over them later. On Dec 25 a corrected source line reached the
pieces drawn again for other reasons and not their neighbors, and it changed back in mid-sentence at 12:58. Run both.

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


def text(prod, out):
    os.chdir(prod)
    sys.path[:0] = [os.path.join(prod, d) for d in ('street', 'opening', 'ch1', 'b', '')]
    import captions
    import render as R
    import section_b
    import tags
    captions.LAST, captions._P, captions.READABLE = 1e9, None, True
    T = [list(x[:4]) for x in list(tags.TAGS) + [t for t in section_b.TAGS if t not in tags.TAGS] if x[0] * 30 < NEW[0][2]]
    for _, cmd, _, _ in R.PARTS:
        m = importlib.import_module(cmd[0][:-3])
        T += [list(x[:4]) for x in (m.PARTS[cmd[1]][3] if len(cmd) > 1 and isinstance(getattr(m, 'PARTS', None), dict) and cmd[1] in m.PARTS else m.TAG)]
    pages = [[p['s'], p['s'] + p['d'], ' '.join(w[2] for w in p['w']), p['w'][0][0]] for p in captions.pages()]
    json.dump({'lines': [[round(float(a), 3), round(float(b), 3), k, t] for a, b, k, t in T], 'pages': pages}, open(out, 'w'))
    print(len(T), 'source lines,', len(pages), 'caption pages')


def textdiff(a, b):
    a, b = (json.load(open(p)) for p in (a, b))
    span = []
    for k in ('lines', 'pages'):
        x, y = ({json.dumps(v) for v in d[k]} for d in (a, b))
        for v in sorted(json.loads(q) for q in x ^ y):
            span.append((max(0, int((v[0] - 0.4) * 30)), int((v[1] + 0.4) * 30) + 1))
            print('%6d - %6d  %s  %s' % (*span[-1], 'before' if json.dumps(v) in x else 'after ', ' '.join(str(q) for q in v[2:4])))
    print('--also', ','.join('%d-%d' % s for s in span))


def main():
    if sys.argv[1] == 'text':
        return text(os.path.abspath(sys.argv[2]), os.path.abspath(sys.argv[3]))
    if sys.argv[1] == 'textdiff':
        return textdiff(*sys.argv[2:4])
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
