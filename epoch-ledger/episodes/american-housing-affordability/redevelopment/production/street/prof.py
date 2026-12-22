"""Where a frame's time goes: prof.py MODULE T W H"""
import sys, time, collections, importlib
import world, fast
m = importlib.import_module(sys.argv[1])
T, N = collections.Counter(), collections.Counter()
def wrap(o, n):
    f = getattr(o, n)
    def g(*a, **k):
        q = time.perf_counter(); r = f(*a, **k); T[n] += time.perf_counter() - q; N[n] += 1; return r
    setattr(o, n, g)
for n in ('sheet', 'glow', 'lamp', '_raster', 'develop', 'field', 'veil'): wrap(fast.Fast, n)
for n in ('sky', 'hills', 'ground', 'house', 'tree', 'lay', 'fence', 'board', 'print', 'card'): wrap(world.World, n)
wrap(world.P.Puppet, 'draw')
s = m.Scene(int(sys.argv[3]), int(sys.argv[4])); f = int(float(sys.argv[2]) * 30); s.frame(f - 1); fin = world.overlays(m.TAG); fin(s.frame(f - 1), f - 1)
T.clear(); N.clear(); q = time.perf_counter(); a = s.frame(f); q1 = time.perf_counter(); fin(a, f); print('frame %.3f  overlays %.3f' % (q1 - q, time.perf_counter() - q1))
print('  '.join('%s %.3f/%d' % (k, v, N[k]) for k, v in T.most_common()))
