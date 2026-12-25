"""sv.py OUT COLS [WxH] scene=t,t ... : contact sheet of street scenes by name (render.PARTS keys), timecode burned; up to 4 at once.
   sv.py OUT COLS crop=x0,y0,x1,y1 WxH scene=t,...  crops each frame (in pixels of WxH)"""
import importlib, os, sys, subprocess, re
sys.path[:0] = ['street', 'opening', 'ch1', '.']
from PIL import Image, ImageDraw
MORE = {'loose': 'Loose', 'three': 'Three', 'region': 'Region', 'night': 'Night', 'young': 'Young', 'peak': 'Peak'}


def scene(k, W, H):
    if k in MORE:
        import s_more as M
        return getattr(M, MORE[k])(W, H)
    return importlib.import_module('s_' + k).Scene(W, H)


def one(k, ts, W, H, crop, d):
    s = scene(k, W, H)
    for t in ts:
        try:
            f = int(round(float(t) * 30))
            m = s.frame(f) if hasattr(s, 'frame') else s.at(f / 30.)
            m = Image.fromarray(m[..., :3].copy())
        except Exception as e:
            import traceback
            print(k, t, traceback.format_exc()[-600:]); m = Image.new('RGB', (W, H), (120, 0, 120))
        if crop:
            m = m.crop(crop)
        ImageDraw.Draw(m).text((8, m.size[1] - 16), '%s %d:%05.2f' % (k, float(t) // 60, float(t) % 60), fill=(255, 255, 0))
        m.save('%s/%09.3f.png' % (d, float(t)))


if __name__ == '__main__':
    if sys.argv[1] == '-w':
        k, ts, W, H, crop, d = sys.argv[2:8]
        one(k, ts.split(','), int(W), int(H), [int(v) for v in crop.split(',')] if crop else None, d)
        sys.exit()
    out, C, rest = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
    W, H, crop, jobs = 800, 450, '', []
    for a in rest:
        if a.startswith('crop='):
            crop = a[5:]
        elif re.fullmatch(r'\d+x\d+', a):
            W, H = map(int, a.split('x'))
        else:
            k, ts = a.split('=')
            jobs += [(k, t) for t in ts.split(',')]
    d = '/dev/shm/w/prev/sv_%d' % os.getpid()
    os.makedirs(d)
    ks = sorted({k for k, _ in jobs})
    lots = []
    for k in ks:
        ts = [t for q, t in jobs if q == k]
        n = max(1, min(len(ts), round(4 * len(ts) / len(jobs)) or 1))
        lots += [(k, ts[i::n]) for i in range(n)]
    P = [subprocess.Popen([sys.executable, __file__, '-w', k, ','.join(ts), str(W), str(H), crop, d], stderr=subprocess.PIPE, text=True) for k, ts in lots]
    for p in P:
        e = [x for x in p.communicate()[1].split('\n') if x and 'ontconfig' not in x]
        if p.returncode:
            print('\n'.join(e[-6:]))
    ims = [Image.open('%s/%09.3f.png' % (d, float(t))) for _, t in jobs]
    w, h = ims[0].size
    o = Image.new('RGB', (w * C, h * -(-len(ims) // C)))
    for i, m in enumerate(ims):
        o.paste(m, (i % C * w, i // C * h))
    o.save(out, quality=84)
    print(o.size)
