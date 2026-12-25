"""Theater, faster: the same sheets, lamps, lens and film curve (opening/theater.py), composited in C (fast.c).

Built once per machine into the temp folder. Drawing goes straight into numpy memory, so nothing is copied."""
import ctypes as ct
import hashlib
import os
import subprocess
import sys

import numpy as np
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
PROD = os.path.dirname(HERE)
for _p in (PROD, os.path.join(PROD, 'ch1'), os.path.join(PROD, 'opening')):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import theater as TH                       # noqa: E402

_DEC = np.ascontiguousarray(TH._DEC, np.float32)


def _lib():
    src = os.path.join(HERE, 'fast.c')
    out = os.path.join(os.environ.get('TMPDIR', '/tmp'), 'fast_%s.so' % hashlib.sha1(open(src, 'rb').read()).hexdigest()[:12])
    if not os.path.exists(out):
        tmp = out + '.%d' % os.getpid()
        subprocess.run(['gcc', '-O3', '-march=native', '-ffast-math', '-shared', '-fPIC', '-o', tmp, src, '-lm'], check=True)
        os.replace(tmp, out)
    return ct.CDLL(out)


C_ = _lib()
_f = ct.c_float


def ptr(a):
    return a.ctypes.data_as(ct.c_void_p)


class Fast(TH.Theater):
    def __init__(self, W=1920, H=1080):
        super().__init__(W, H)
        self.vig = np.ascontiguousarray(self.st.vig[..., 0])
        info = skia.ImageInfo.Make(W, H, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType)
        self.bufs = [np.zeros((H, W, 4), np.uint8) for _ in range(2)]
        self.surf = [skia.Surface.MakeRasterDirect(info, b) for b in self.bufs]
        self._pics = {}

    def _raster(self, draw, blur=0.0, clear=0x00000000, box=None):
        ox, oy, w, h = (0, 0, self.W, self.H) if box is None else (box[0], box[1], box[2] - box[0], box[3] - box[1])
        r = skia.Rect.MakeWH(w, h)
        c = self.surf[0].getCanvas()
        c.save()
        c.clipRect(r)
        c.clear(clear)
        c.translate(-ox, -oy)
        bx, by = (blur if isinstance(blur, tuple) else (blur, blur))
        if max(bx, by) < 0.35:
            draw(c)
            c.restore()
            self.surf[0].flushAndSubmit()
            return self.bufs[0][:h, :w]
        draw(c)
        c.restore()
        self.surf[0].flushAndSubmit()
        img = self.surf[0].makeImageSnapshot(skia.IRect.MakeWH(w, h))
        c2 = self.surf[1].getCanvas()
        c2.save()
        c2.clipRect(r)
        c2.clear(clear)
        p = skia.Paint(BlendMode=skia.BlendMode.kSrc)
        p.setImageFilter(skia.ImageFilters.Blur(max(bx, 0.01), max(by, 0.01), skia.TileMode.kDecal))
        c2.drawImage(img, 0, 0, skia.SamplingOptions(), p)
        c2.restore()
        self.surf[1].flushAndSubmit()
        return self.bufs[1][:h, :w]

    def _reduced(self, draw, blur, clear, box):
        """Soft things (a shadow, a glow) drawn 2 or 4 times smaller. Returns the picture and the factor; 1 = drawn full size."""
        bx, by = blur if isinstance(blur, tuple) else (blur, blur)
        m, w, h = min(bx, by), box[2] - box[0], box[3] - box[1]
        q = 4 if m >= 9 else 2 if m >= 4 else 1
        if q == 1 or w < 4 * q or h < 4 * q:
            return self._raster(draw, blur, clear=clear, box=box), 1
        sw, sh = -(-w // q), -(-h // q)

        def d(c):
            c.translate(box[0], box[1])                                    # (undoes _raster's own shift)
            c.scale(1 / q, 1 / q)
            c.translate(-box[0], -box[1])
            draw(c)
        return self._raster(d, (bx / q, by / q), clear=clear, box=(box[0], box[1], box[0] + sw, box[1] + sh)), q

    def _shade(self, a, q, b, s, tc, ts):
        w, h = b[2] - b[0], b[3] - b[1]
        if q == 1:
            C_.shade(self._L(b), ct.c_long(self.W * 3), ptr(a), ct.c_long(self.W * 4), w, h, _f(s), tc, ct.c_long(ts))
        else:
            C_.shade_up(self._L(b), ct.c_long(self.W * 3), ptr(a), ct.c_long(self.W * 4), a.shape[1], a.shape[0], q, w, h, _f(s), tc, ct.c_long(ts))

    def _add(self, a, q, b, g, mono):
        w, h = b[2] - b[0], b[3] - b[1]
        if q == 1:
            C_.addl(self._L(b), ct.c_long(self.W * 3), ptr(a), ct.c_long(self.W * 4), w, h, ptr(_DEC), _f(g[0]), _f(g[1]), _f(g[2]), mono)
        else:
            C_.addl_up(self._L(b), ct.c_long(self.W * 3), ptr(a), ct.c_long(self.W * 4), a.shape[1], a.shape[0], q, w, h, ptr(_DEC), _f(g[0]), _f(g[1]), _f(g[2]), mono)

    def _tc(self, b):
        if self.Tc is None:
            return None, 0
        return ct.c_void_p(self.Tc.ctypes.data + 4 * (b[1] * self.W + b[0])), self.W

    def _L(self, b):
        return ct.c_void_p(self.L.ctypes.data + 12 * (b[1] * self.W + b[0]))

    def sheet(self, draw, blur=0.0, shadow=None, light=1.0, box=None, gain=1.0, pre=None):
        b = (0, 0, self.W, self.H) if box is None else self.box(box, self._spread(blur, shadow))
        if b is None:
            return
        w, h = b[2] - b[0], b[3] - b[1]
        tc, ts = self._tc(b)
        if pre is not None:                                                    # a shadow that was blurred beforehand
            sh = self._raster(pre[0], 0.0, box=b)
            C_.shade(self._L(b), ct.c_long(self.W * 3), ptr(sh), ct.c_long(self.W * 4), w, h, _f(pre[1]), tc, ct.c_long(ts))
        if shadow:
            dx, dy, spread, strength = shadow
            sb = blur if isinstance(blur, tuple) else (blur, blur)
            sh, q = self._reduced(lambda c: (c.translate(dx, dy), draw(c)), (max(sb[0], spread), max(sb[1], spread)), 0x00000000, b)
            self._shade(sh, q, b, strength, tc, ts)
        a = self._raster(draw, blur, box=b)
        if np.isscalar(light):
            lt, ls, lc = np.full(3, light, np.float32), 0, 0
        else:
            lt = np.asarray(light, np.float32)
            if lt.ndim == 1:
                ls, lc = 0, 0
            else:
                if lt.ndim == 2:
                    lt = lt[..., None]
                lt = np.ascontiguousarray(lt)
                lc = lt.shape[2]
                ls = lt.shape[1] * lc
        lp = ct.c_void_p(lt.ctypes.data + (4 * (b[1] * ls + b[0] * lc) if lc else 0))
        C_.over(self._L(b), ct.c_long(self.W * 3), ptr(a), ct.c_long(self.W * 4), w, h, ptr(_DEC), lp, ct.c_long(ls), lc, tc, ct.c_long(ts), _f(gain))

    def glow(self, draw, blur=0.0, gain=1.0, box=None):
        b = (0, 0, self.W, self.H) if box is None else self.box(box, self._spread(blur))
        if b is None:
            return
        a, q = self._reduced(draw, blur, 0xFF000000, b)
        self._add(a, q, b, (gain,) * 3 if np.isscalar(gain) else tuple(gain), 0)

    def lamp(self, draw, box, color, gain=1.0, sharp=0.45, soft=8.0, softgain=0.32, key=None):
        k = self.k
        b = self.box(box, 3.0 * soft * k + 4)
        if b is None:
            return
        for bl, g in ((sharp * k, gain), (soft * k, gain * softgain)):
            if g <= 0:
                continue
            a, q = self._reduced(draw, bl, 0xFF000000, b)
            self._add(a, q, b, tuple(v * g for v in color), 1)

    def field(self, amb, pools=()):
        """A light field over the frame: ambient plus elliptical pools (cx, cy, rx, ry, (r, g, b)) in pixels."""
        F = np.empty((self.H, self.W, 3), np.float32)
        F[:] = np.asarray(amb, np.float32)
        for cx, cy, rx, ry, c in pools:
            C_.pool(ptr(F), self.W, self.H, _f(cx), _f(cy), _f(rx), _f(ry), _f(c[0]), _f(c[1]), _f(c[2]))
        return F

    def lay(self, T, C):
        C_.muladd(ptr(self.L), ptr(T), ptr(C), ct.c_long(self.W * self.H))

    def group(self, name, eras, fn, keep=True):
        if len(eras) == 1 and keep:
            key = (name, eras[0][0])
            if key not in self.cache:
                save, self.L, self.Tc = self.L, np.zeros((self.H, self.W, 3), np.float32), np.ones((self.H, self.W, 1), np.float32)
                fn(self, eras[0][0])
                T, C, self.L, self.Tc = self.Tc, self.L, save, None
                self.cache[key] = (T, C)
            return self.lay(*self.cache[key])
        return super().group(name, eras, fn, keep)

    def develop(self, bloom=0.70, thresh=0.78, grain=0.014, exposure=1.55, frame=0):
        C_.bloom(ptr(self.L), self.W, self.H, _f(bloom), _f(thresh), _f(self.st.px))
        out = np.empty((self.H, self.W, 3), np.uint8)
        g = self.st.grain[frame % 4]
        C_.develop(ptr(self.L), ptr(out), self.W, self.H, ptr(self.vig), _f(exposure), ptr(g), (frame * 131) % self.H, (frame * 197) % self.W, _f(grain))
        return out
