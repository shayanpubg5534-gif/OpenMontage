"""b/still.py MODULE T[,T...] OUT_%.jpg [W H] [--cap]: stills of a chapter scene (picture only unless --cap)."""
import importlib, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
from PIL import Image
args = sys.argv[1:]
cap = '--cap' in args
if cap:
    args.remove('--cap')
mod = importlib.import_module(args[0])
W, H = (int(args[3]), int(args[4])) if len(args) > 4 else (960, 540)
sc = mod.Scene(W, H)
if cap:
    import captions, tags
    import section_b
    tags.TAGS = section_b.TAGS
    captions.LAST, captions._P = 1e9, None
for t in [float(v) for v in args[1].split(',')]:
    t0 = time.time()
    im = sc.frame(int(round(t * 30)))
    if cap:
        im = captions.draw(tags.draw(im, t), t, 52)
    Image.fromarray(im).save(args[2].replace('%', '%06.2f' % t), quality=88)
    print('ok %.2f %.1fs' % (t, time.time() - t0), flush=True)
