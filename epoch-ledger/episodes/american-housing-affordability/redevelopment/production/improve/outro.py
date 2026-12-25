#!/usr/bin/env python3
"""The outro, film 966.5 to 986.0 s (frames 28995 to 29579): the series sign-off, then the series end screen.

It follows the last frame of the locked film and changes nothing before it. The lamp on the table goes out (as it does
in chapter 6), and the film's paper street comes up at first light, with the couple from chapter 1 outside a lit house.

    o  0.00  dark, as chapter 6 leaves it; the street comes up
    o  1.30  "This is The Epoch Ledger."                      Episode 005's own recording (c10_13); the series title
    o  3.94  "Understanding the past. Decoding the present."  Episode 005's own recording (c10_14); the line, on its words
    o  7.90  the end screen of the series kit (kit/motion.py, endscreen_html): one line, two video slots, one subscribe
             slot, over the same live street at 55% brightness; the sources line planned for shot s18m under it
    o 19.50  black

Title type, colour, place and timing are Episode 005's (director_cut_v2/anim/shots_d.js, title()). No logo exists.

    outro.py still O[,O...] OUT.jpg [W H COLS]
    outro.py chunk I N OUT.mp4 [W H]
"""
import math
import os
import sys

import numpy as np
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
PROD = os.path.dirname(HERE)
for _p in (HERE, PROD, os.path.join(PROD, 'ch1'), os.path.join(PROD, 'opening')):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import people as P                                                                                      # noqa: E402
from people import Theater, poly, grad, radial, ss, ramp, lerp, clamp, blink_at                         # noqa: E402
import couple as C                                                                                      # noqa: E402
from dio import Tree, Rng, tree_on                                                                      # noqa: E402

FPS = 30
F0, NF = 28995, 585
VOICE1, VOICE2 = 1.30, 3.94
END0, END1 = 7.90, 19.50
FONTS = os.path.join(os.path.dirname(PROD), 'fonts')
FR800 = os.path.join(HERE, 'fonts', 'Fraunces-800-latin.ttf')
INTER500 = os.path.join(FONTS, 'Inter-Medium.otf')
SOURCES = 'Sources: Census Bureau, FHFA, BLS, GAO, Federal Reserve Board  \u00b7  full list in the description'

ZH, XH = 10.0, 6.5
DUSK = [(0.006, 0.016, 0.050), (0.016, 0.052, 0.120), (0.060, 0.130, 0.200), (0.30, 0.22, 0.18)]
DAWN = [(0.020, 0.060, 0.140), (0.070, 0.150, 0.240), (0.260, 0.240, 0.240), (0.90, 0.52, 0.28)]


class Scene:
    def __init__(self, W=1920, H=1080):
        self.W, self.H = W, H
        self.th = Theater(W, H)
        self.hl, self.hr = C.House(-XH, ZH), C.House(XH, ZH)
        self.trees = [(Tree(-12.6, 8.6, 11, spread=1.05, leaf=0.26, density=2.2), ZH + 1.6), (Tree(13.0, 9.0, 4, spread=1.05, leaf=0.30, density=2.2), ZH + 2.6)]
        self.man, self.woman = P.Puppet('man'), P.Puppet('woman')
        self.f_title = skia.Font(skia.Typeface.MakeFromFile(FR800), 100)
        self.f_line = skia.Font(skia.Typeface.MakeFromFile(INTER500), 100)
        for f in (self.f_title, self.f_line):
            f.setSubpixel(True)
            f.setHinting(skia.FontHinting.kNone)

    # ---- the street -------------------------------------------------------------------------------------------------
    def back(self, th, o):
        W, H, k, hy = th.W, th.H, th.k, th.hy
        d = ss(o / 19.5) * 0.75 + 0.10                                        # first light, slowly
        stops = [tuple(lerp(a, b, d) for a, b in zip(u, v)) for u, v in zip(DUSK, DAWN)]

        def sky(c):
            p = skia.Paint()
            p.setShader(grad([(0, 0), (0, hy + 60 * k)], list(zip((0.0, 0.42, 0.78, 1.0), stops))))
            c.drawRect(skia.Rect.MakeWH(W, hy + 90 * k), p)
        th.glow(sky)

        def dawn(c):
            p = skia.Paint()
            g = 0.55 + 0.75 * d
            p.setShader(radial(W * 0.5, hy + 30 * k, 1250 * k, [(0.0, (0.95 * g, 0.50 * g, 0.22 * g)), (0.35, (0.32 * g, 0.17 * g, 0.10 * g)), (1.0, (0, 0, 0))]))
            c.drawRect(skia.Rect.MakeWH(W, hy + 90 * k), p)
        th.glow(dawn, gain=0.8)
        rng = Rng(7)

        def stars(c):
            p = skia.Paint(AntiAlias=True)
            for _ in range(130):
                x, y, v = rng.u(0, W), rng.u(0, hy * 0.5), rng.u(0.15, 0.8)
                p.setColor4f(skia.Color4f(v, v, v * 0.95, 1))
                c.drawCircle(x, y, rng.u(0.7, 1.7) * k, p)
        th.glow(stars, blur=0.6 * k, gain=0.5 * (1 - d))

        def hills(c):
            pts = [th.proj(x, 1.9 + 1.2 * math.sin(x * 0.21 + 1.0) + 0.5 * math.sin(x * 0.57), 40.0) for x in np.linspace(-40, 40, 60)]
            c.drawPath(poly(pts + [(W + 50, hy + 80 * k), (-50, hy + 80 * k)]), th.paper((38, 56, 70), tile_px=400))
        th.sheet(hills, blur=1.4 * k, light=0.8 + 0.5 * d)

        def trees(c):
            for T, z in self.trees:
                tr, lv = tree_on(th, T, z, o + 900.0, 0.4)
                c.drawPath(tr, th.paper((14, 20, 22)))
                c.drawPath(lv, th.paper((22, 50, 48), tile_px=260))
        th.sheet(trees, blur=1.0 * k, light=0.9)
        th.veil((0.36, 0.25, 0.17), 0.08 + 0.10 * d, hy - 260 * k, hy)

        yy, xx = th.yy, th.xx
        depth = np.clip((yy - hy) / max(1.0, H - hy), 0, 1)
        amb = np.array((0.46, 0.48, 0.52), np.float32) * (0.75 + 0.45 * d)
        warm = np.exp(-(((xx - th.proj(XH, 0, ZH)[0]) / (620 * k)) ** 2))[..., None] * np.array((0.60, 0.42, 0.26), np.float32)

        def lawn(c):
            c.drawRect(skia.Rect.MakeLTRB(0, hy - 2 * k, W, H), th.paper((50, 92, 62), tile_px=380))
        th.sheet(lawn, light=(amb + warm) * (0.62 + 0.55 * (1 - depth) ** 1.4)[..., None])

        def paving(c):
            for x in (-XH, XH):
                c.drawPath(th.quad([(x - 0.8, 0, ZH - 1.0), (x + 0.8, 0, ZH - 1.0), (x + 0.8, 0, 1.2), (x - 0.8, 0, 1.2)]), th.paper((176, 182, 172), tile_px=300))
            c.drawPath(th.quad([(-18, 0, 1.25), (18, 0, 1.25), (18, 0, -4.4), (-18, 0, -4.4)]), th.paper((168, 172, 166), tile_px=300))
            jl = th.flat((0, 0, 0), 0.30, stroke=1.5 * k)
            for xj in np.arange(-16.5, 16.6, 1.5):
                c.drawLine(*th.proj(xj, 0, 1.25), *th.proj(xj, 0, -4.4), jl)
            c.drawLine(*th.proj(-18, 0, 1.25), *th.proj(18, 0, 1.25), th.flat((0, 0, 0), 0.4, stroke=2.0 * k))
        th.sheet(paving, light=(amb + warm * 0.7) * 0.92)

        keep = C.WALL, C.GABLE, C.ROOF, C.DOOR, C.EDGE
        for h, lit, wl, wr, pal in ((self.hl, 0.35, 0.0, 0.0, ((132, 152, 166), (146, 164, 176), (34, 42, 54), (52, 70, 92), (170, 214, 240))),
                                    (self.hr, 1.0, 1.0, ss((o - 0.9) / 0.3), ((206, 178, 132), (216, 190, 146), (62, 40, 32), (146, 50, 36), (255, 214, 150)))):
            C.WALL, C.GABLE, C.ROOF, C.DOOR, C.EDGE = pal
            hx, hyc = th.proj(h.X, 2.2, ZH)
            s = th.scale(ZH)
            pool = np.exp(-(((xx - hx) / (3.0 * s)) ** 2 + ((yy - hyc) / (2.2 * s)) ** 2))[..., None]
            h.back(th, pool * np.array((0.85, 0.68, 0.46), np.float32) * (lit if lit == 1.0 else 0.0) + amb * (0.72 if lit == 1.0 else 0.95))
            h.windows(th, wl, wr, o + 900.0)
            h.lamp(th, 1.0 if lit == 1.0 else 0.0)
        C.WALL, C.GABLE, C.ROOF, C.DOOR, C.EDGE = keep

    def people(self, th, o):
        """Side by side on the sidewalk, the lit house in front of them. She looks at him once; then both look back at it."""
        k = th.k
        turn = ss((o - 5.6) / 0.6) * (1 - ss((o - 7.6) / 0.7))
        for pp, x, seed, sg in ((self.man, -3.25, 2.0, 0.0), (self.woman, -2.72, 4.4, 1.0)):
            po = pp.stand(x, 0.62, weight=0.30 * math.sin(o * 0.7 + seed), breath=0.5 + 0.5 * math.sin(o * 1.9 + seed))
            hd = po['head']
            hd['yaw'] = 0.70 - (1.25 * turn if sg else 0.0)
            hd['pitch'] = 0.10 + 0.05 * math.sin(o * 0.5 + seed) + (0.10 * turn if sg else 0.0)
            hd['gaze'] = (0.35 * (1 - 1.6 * turn * sg), 0.22)
            hd['smile'] = 0.22 + 0.30 * turn
            hd['brow'] = 0.15
            hd['blink'] = blink_at(o, seed, 3.4)
            pp.draw(th, po, 0.0 if sg == 0 else -0.12, light=(0.66, 0.62, 0.60), rim=(2.0 * k, -0.6 * k, (255, 196, 130), 0.85), contact=0.6)

    # ---- the type ---------------------------------------------------------------------------------------------------
    @staticmethod
    def line(c, font, s, size, x, y, rgb, a, track=0.0, align='c'):
        """One line at CSS-pixel size and baseline y (1920 frame); returns its width."""
        font.setSize(size)
        g = font.textToGlyphs(s)
        w = font.getWidths(g)
        tot = sum(w) + track * size * len(g)
        xs, xx = [], x - (tot / 2 if align == 'c' else 0)
        for wi in w:
            xs.append(skia.Point(xx, y))
            xx += wi + track * size
        b = skia.TextBlobBuilder()
        b.allocRunPos(font, g, xs)
        c.drawTextBlob(b.make(), 0, 0, skia.Paint(AntiAlias=True, Color4f=skia.Color4f(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, a)))
        return tot

    def type(self, im, o):
        out = 1 - ss((o - (END0 - 0.35)) / 0.45)
        e = ss((o - END0) / 0.6)
        k = self.W / 1920.0
        if e > 0:                                                             # the kit's background: brightness .55, saturation .9
            f = im.astype(np.float32)
            g = f @ np.array((0.2126, 0.7152, 0.0722), np.float32)
            im = (f * (1 - e) + 0.55 * (g[..., None] * 0.1 + f * 0.9) * e).astype(np.uint8)
        im = np.dstack([im, np.full(im.shape[:2], 255, np.uint8)]).copy()
        sf = skia.Surface.MakeRasterDirect(skia.ImageInfo.MakeN32Premul(self.W, self.H).makeColorType(skia.kRGBA_8888_ColorType), im)
        c = sf.getCanvas()
        c.scale(k, k)
        a = ss((o - (VOICE1 + 0.52)) / 0.9) * out
        if a > 0:
            b, d = ss((o - (VOICE2 - 0.02)) / 0.5) * out, ss((o - (VOICE2 + 1.74)) / 0.5) * out
            sh = skia.Paint(ImageFilter=skia.ImageFilters.DropShadow(0, 4, 15, 15, skia.Color4f(90 / 255, 40 / 255, 20 / 255, 0.6).toColor()))
            c.saveLayer(None, sh)
            c.save()
            z = 1.03 - 0.03 * a
            c.translate(960, 380 + 14 * (1 - a))
            c.scale(z, z)
            self.line(c, self.f_title, 'The Epoch Ledger', 132, 0, 45, (255, 246, 228), a, track=0.02 * (1 - a))
            c.restore()
            s1, s2 = 'Understanding the past.', ' Decoding the present.'
            self.f_line.setSize(44)
            ww = [sum(self.f_line.getWidths(self.f_line.textToGlyphs(s))) + 0.06 * 44 * len(s) for s in (s1, s2)]
            x0 = 960 - sum(ww) / 2
            self.line(c, self.f_line, s1, 44, x0, 516, (255, 246, 228), b, track=0.06, align='l')
            self.line(c, self.f_line, s2, 44, x0 + ww[0], 516, (255, 246, 228), d, track=0.06, align='l')
            c.restore()
        if e > 0:
            self.line(c, self.f_title, 'Next on The Epoch Ledger', 58, 960, 200, (243, 227, 195), ss((o - END0 - 0.2) / 0.6))
            for i, (x, y, w, h, r) in enumerate(((150, 300, 760, 428, 14), (1010, 300, 760, 428, 14), (880, 700, 160, 160, 80))):
                u = ss((o - END0 - 0.3 - 0.12 * i) / 0.5)
                if u <= 0:
                    continue
                c.save()
                c.translate(x + w / 2, y + h / 2)
                c.scale(0.96 + 0.04 * u, 0.96 + 0.04 * u)
                R = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2 + 1.5, -h / 2 + 1.5, w - 3, h - 3), r, r)
                c.drawRRect(R, skia.Paint(AntiAlias=True, Color4f=skia.Color4f(10 / 255, 8 / 255, 6 / 255, 0.35 * u)))
                c.drawRRect(R, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=3, Color4f=skia.Color4f(242 / 255, 198 / 255, 109 / 255, 0.55 * u)))
                c.restore()
            u = ss((o - END0 - 0.9) / 0.6)
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(150, 936, 1770, 1010), 12, 12), skia.Paint(AntiAlias=True, Color4f=skia.Color4f(0.03, 0.05, 0.10, 0.72 * u)))
            self.line(c, self.f_line, SOURCES, 35, 960, 985, (243, 232, 210), u)
        sf.flushAndSubmit()
        return im[..., :3]

    def frame(self, f):
        o = (f - F0) / FPS
        th = self.th
        u = o / 19.5
        th.set_cam((lerp(-0.30, 0.30, u), 0.72, lerp(-12.5, -11.7, ss(u))), 0.900, 0.840, 0.0)
        th.set_shutter(None)
        th.start(None)
        self.back(th, o)
        self.people(th, o)
        im = th.develop(bloom=0.62, thresh=0.86, grain=0.012, exposure=1.52, frame=f)
        im = self.type(im, o)
        g = ss(o / 1.0) * (1 - ss((o - (END1 - 0.6)) / 0.55))
        return im if g >= 1 else (im * g).astype(np.uint8)


if __name__ == '__main__':
    if sys.argv[1] == 'still':
        from PIL import Image
        import time
        ts = [float(v) for v in sys.argv[2].split(',')]
        W, H = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (960, 540)
        cols = int(sys.argv[6]) if len(sys.argv) > 6 else 2
        sc = Scene(W, H)
        S = Image.new('RGB', (W * cols, H * -(-len(ts) // cols)))
        for i, o in enumerate(ts):
            q = time.time()
            S.paste(Image.fromarray(sc.frame(F0 + int(round(o * FPS)))), ((i % cols) * W, (i // cols) * H))
            print('%.2f %.1f s' % (o, time.time() - q), flush=True)
        S.save(sys.argv[3], quality=90)
    elif sys.argv[1] == 'chunk':
        import common
        i, n = int(sys.argv[2]), int(sys.argv[3])
        W, H = (int(sys.argv[5]), int(sys.argv[6])) if len(sys.argv) > 6 else (2560, 1440)
        a, b = F0 + NF * i // n, F0 + NF * (i + 1) // n
        sc = Scene(W, H)
        enc = common.Encoder(sys.argv[4], W, H, FPS, crf=12, preset='medium')
        for f in range(a, b):
            enc.write(np.ascontiguousarray(sc.frame(f)))
        print('chunk', i, a, b - 1, 'rc', enc.close())
