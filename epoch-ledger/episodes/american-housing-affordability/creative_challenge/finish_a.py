#!/usr/bin/env python3
"""Finishing pass for direction A ("The front walk, 1981"): grade, grain and
titles, for the styleframe and for the motion demonstration.

    python3 finish_a.py still RAW.png META.json OUT.png
    python3 finish_a.py video FRAMES_DIR NARRATION.wav OUT.mp4 [--preview]

Figures on screen (verified, locked): entry wall 7.2 years of saving in 1981
and 9.5 in 2025; payment wall 41% of household income in 1981 and 28% in 2025.
The frame always carries the Illustration and Model tags and the qualifier.
"""
import sys, os, json, math, argparse, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, 'fonts')
CREAM = (244, 236, 218)
ORANGE = (255, 122, 58)
T0, FPS, CUT1, CUT2 = 350.40, 30, 200, 478
QUAL = 'Each wall drawn to its own scale  ·  Model: 20% down, 30-year loan, median household income  ·  Census, FHFA'

_fc = {}


def font(name, px):
    k = (name, int(round(px)))
    if k not in _fc:
        _fc[k] = ImageFont.truetype(os.path.join(FONTS, name), k[1])
    return _fc[k]


def c01(x):
    return 0.0 if x < 0 else 1.0 if x > 1 else x


def seg(t, a, b):
    return c01((t - a) / (b - a))


def smooth(x):
    return x * x * (3 - 2 * x)


def eout(x, p=3.0):
    return 1 - (1 - x) ** p


# ------------------------------------------------------------------ grade
_vig = {}


def grade(a, seed=0, grain=0.011):
    """a: float32 HxWx3 in 0..1 (display space). Returns the graded frame."""
    h, w, _ = a.shape
    l = a @ np.array([0.2126, 0.7152, 0.0722], dtype=np.float32)
    # gentle S-curve on luminance, applied as a gain so hue holds
    l2 = l + 0.20 * (l * l * (3 - 2 * l) - l)
    a = a * (l2 / np.maximum(l, 1e-4))[..., None]
    # split tone: cool shadows, warm highlights
    sh = ((1 - l2) ** 2)[..., None]
    hi = (l2 ** 2)[..., None]
    a = a + sh * np.array([-0.010, 0.002, 0.016], dtype=np.float32) + hi * np.array([0.022, 0.008, -0.022], dtype=np.float32)
    # a touch more saturation
    g = (a @ np.array([0.2126, 0.7152, 0.0722], dtype=np.float32))[..., None]
    a = g + (a - g) * 1.06
    if (h, w) not in _vig:
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        r = np.hypot((xx - w / 2) / (w / 2), (yy - h / 2) / (h / 2)) / math.sqrt(2)
        _vig[(h, w)] = (1 - 0.26 * r ** 2.4)[..., None]
    a = a * _vig[(h, w)]
    if grain > 0:
        rng = np.random.default_rng(seed)
        n = rng.standard_normal((h, w)).astype(np.float32)
        n = (n + np.roll(n, 1, 0) * 0.35 + np.roll(n, 1, 1) * 0.35) / 1.25
        a = a + (n * grain * (0.35 + 0.65 * (1 - np.abs(2 * l2 - 1))))[..., None]
    return np.clip(a, 0, 1)


# ------------------------------------------------------------------ titles
class Layer:
    """RGBA text layer with a soft shadow for legibility over a live picture."""

    def __init__(self, size):
        self.size = size
        self.im = Image.new('RGBA', size, (0, 0, 0, 0))
        self.sh = Image.new('L', size, 0)
        self.d = ImageDraw.Draw(self.im)
        self.ds = ImageDraw.Draw(self.sh)

    def text(self, xy, s, fnt, fill, alpha=1.0, anchor='ls', track=0.0):
        x, y = xy
        if alpha <= 0:
            return 0
        col = tuple(fill) + (int(255 * alpha),)
        if track == 0:
            w = self.d.textlength(s, font=fnt)
            if anchor[0] == 'r':
                x -= w
            elif anchor[0] == 'm':
                x -= w / 2
            self.d.text((x, y), s, font=fnt, fill=col, anchor='l' + anchor[1])
            self.ds.text((x, y), s, font=fnt, fill=int(255 * alpha), anchor='l' + anchor[1])
            return w
        ws = [self.d.textlength(ch, font=fnt) for ch in s]
        w = sum(ws) + track * (len(s) - 1)
        if anchor[0] == 'r':
            x -= w
        elif anchor[0] == 'm':
            x -= w / 2
        for ch, cw in zip(s, ws):
            self.d.text((x, y), ch, font=fnt, fill=col, anchor='l' + anchor[1])
            self.ds.text((x, y), ch, font=fnt, fill=int(255 * alpha), anchor='l' + anchor[1])
            x += cw + track
        return w

    def rect(self, box, fill, alpha=1.0):
        if alpha <= 0:
            return
        self.d.rectangle(box, fill=tuple(fill) + (int(255 * alpha),))
        self.ds.rectangle(box, fill=int(255 * alpha))

    def outline(self, box, fill, alpha=1.0, width=2):
        if alpha <= 0:
            return
        self.d.rectangle(box, outline=tuple(fill) + (int(255 * alpha),), width=width)

    def onto(self, base, k):
        """Composite over a PIL RGB image."""
        sh = self.sh.filter(ImageFilter.GaussianBlur(7 * k))
        dark = Image.new('RGB', self.size, (8, 7, 6))
        base = Image.composite(dark, base, sh.point(lambda v: int(min(255, v * 0.62))))
        base.paste(self.im, (0, 0), self.im)
        return base


def scrim(size, strength=0.5):
    """Darken the foot of the frame where the ledger and the qualifier sit."""
    w, h = size
    y = np.linspace(0, 1, h, dtype=np.float32)
    a = np.clip((y - 0.70) / 0.30, 0, 1) ** 1.6 * strength
    return (1 - a)[:, None, None]


_burn = {}


def burn(size, strength):
    """Soft darkening under the ledger so cream figures hold over pale concrete."""
    w, h = size
    if size not in _burn:
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        cx, cy = w * 0.745, h * 0.855
        r = np.hypot((xx - cx) / (w * 0.33), (yy - cy) / (h * 0.17))
        _burn[size] = np.clip(1 - r, 0, 1) ** 1.5
    return (1 - strength * _burn[size])[..., None]


_burn_tl = {}


def burn_tl(size, strength):
    """Soft darkening behind the year so it holds over sunlit foliage."""
    w, h = size
    if size not in _burn_tl:
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        r = np.hypot((xx - w * 0.105) / (w * 0.27), (yy - h * 0.135) / (h * 0.25))
        _burn_tl[size] = np.clip(1 - r, 0, 1) ** 1.25
    return (1 - strength * _burn_tl[size])[..., None]


def year_digits(L, x, y, year, fnt, col, alpha):
    """Year with fixed digit pitch so it does not jitter while it counts."""
    s = '%04d' % int(round(year))
    pitch = max(L.d.textlength(ch, font=fnt) for ch in '0123456789') * 0.97
    for i, ch in enumerate(s):
        L.text((x + pitch * (i + 0.5), y), ch, fnt, col, alpha, anchor='ms')
    return pitch * 4


def ledger_row(L, xr, y, k, title, unit, v81, v25, a_row, w81, w25):
    """One ledger line, right aligned at xr, baseline y. w81 and w25 set the
    emphasis of the 1981 and 2025 values (0.45 to 1)."""
    if a_row <= 0:
        return
    f_lab = font('Inter-SemiBold.otf', 21 * k)
    f_yr = font('Inter-Medium.otf', 23 * k)
    f_num = font('Fraunces-600.ttf', 60 * k)
    col_w = 292 * k
    x25 = xr - col_w + 40 * k
    x81 = x25 - col_w
    for x0, yr, val, col, wgt in ((x81, '1981', v81, CREAM, w81), (x25, '2025', v25, ORANGE, w25)):
        L.rect((x0, y - 43 * k, x0 + 11 * k, y + 1 * k), col, a_row * wgt)
        wy = L.text((x0 + 26 * k, y - 1 * k), yr, f_yr, col, a_row * wgt * 0.92, anchor='ls', track=1.2 * k)
        L.text((x0 + 26 * k + wy + 16 * k, y + 1 * k), val, f_num, col, a_row * wgt, anchor='ls')
    L.text((x81 - 36 * k, y - 25 * k), title, f_lab, CREAM, a_row * 0.96, anchor='rs', track=2.6 * k)
    L.text((x81 - 36 * k, y + 1 * k), unit, font('Inter-Regular.otf', 21 * k), CREAM, a_row * 0.82, anchor='rs')


def titles(size, t, shot, year, still=False):
    """Build the title layer for narration time t."""
    w, h = size
    k = h / 1080.0
    L = Layer(size)
    mx = 76 * k
    # era super, top left
    a_era = 1.0 if still else eout(seg(t, 350.75, 351.35))
    if shot == 2 and not still:
        a_era = 0.0          # the close shot reads its years off the pole plates
    rise = 0 if still else (1 - eout(seg(t, 350.75, 351.35))) * 14 * k
    is25 = year >= 2024.5
    ycol = ORANGE if is25 else CREAM
    f_year = font('Fraunces-600.ttf', 96 * k)
    year_digits(L, mx - 4 * k, 150 * k + rise, year, f_year, ycol, a_era)
    L.rect((mx, 178 * k + rise, mx + 64 * k, 181 * k + rise), ycol, a_era * 0.95)
    L.text((mx, 214 * k + rise), 'ILLUSTRATIVE HOUSE AND YARD', font('Inter-SemiBold.otf', 20 * k), CREAM, a_era * 0.92, track=3.0 * k)
    # foot: tags and the qualifier
    a_ft = 1.0 if still else eout(seg(t, 351.0, 351.6))
    fy = h - 54 * k
    f_tag = font('Inter-SemiBold.otf', 17 * k)
    x = mx
    for tag in ('ILLUSTRATION', 'MODEL'):
        tw = sum(L.d.textlength(ch, font=f_tag) for ch in tag) + 2.4 * k * (len(tag) - 1)
        L.outline((x, fy - 23 * k, x + tw + 22 * k, fy + 9 * k), CREAM, a_ft * 0.85, width=max(1, int(round(1.6 * k))))
        L.text((x + 11 * k, fy), tag, f_tag, CREAM, a_ft * 0.95, track=2.4 * k)
        x += tw + 22 * k + 12 * k
    L.text((x + 8 * k, fy), QUAL, font('Inter-Medium.otf', 22.5 * k), CREAM, a_ft * 0.92)
    # the ledger, lower right: one line per wall
    xr = w - mx
    y_e, y_p = h - 204 * k, h - 118 * k
    if still:
        a_e = a_p = 1.0
        w81e = w81p = 1.0
        w25e = w25p = 0.92
    else:
        # the close shot reads its figures off the story poles; the ledger serves the wide shot
        a_e = eout(seg(t, 366.75, 367.20)) if shot >= 3 else 0.0
        a_p = eout(seg(t, 366.95, 367.40)) if shot >= 3 else 0.0
        done = smooth(seg(t, 368.95, 369.55))
        w81e = w81p = 1.0 - 0.50 * done
        w25e = w25p = 0.70 + 0.30 * done
    ledger_row(L, xr, y_e, k, 'ENTRY WALL', 'years of saving', '7.2', '9.5', a_e, w81e, w25e)
    ledger_row(L, xr, y_p, k, 'PAYMENT WALL', 'share of income', '41%', '28%', a_p, w81p, w25p)
    L.ledger_alpha = max(a_e, a_p)
    L.era_alpha = a_era
    return L


def finish(rgb, t, shot, year, seed=0, still=False, grain=0.011):
    a = np.asarray(rgb, dtype=np.float32) / 255.0
    a = grade(a, seed=seed, grain=0.0)
    a = a * scrim((rgb.width, rgb.height), 0.52)
    k = rgb.height / 1080.0
    L = titles((rgb.width, rgb.height), t, shot, year, still=still)
    if L.ledger_alpha > 0:
        a = a * burn((rgb.width, rgb.height), 0.34 * L.ledger_alpha)
    if L.era_alpha > 0:
        a = a * burn_tl((rgb.width, rgb.height), 0.50 * L.era_alpha)
    im = Image.fromarray((np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8))
    im = L.onto(im, k)
    if grain > 0:
        a = np.asarray(im, dtype=np.float32) / 255.0
        rng = np.random.default_rng(seed)
        n = rng.standard_normal(a.shape[:2]).astype(np.float32)
        n = (n + np.roll(n, 1, 0) * 0.35 + np.roll(n, 1, 1) * 0.35) / 1.25
        l = a @ np.array([0.2126, 0.7152, 0.0722], dtype=np.float32)
        a = np.clip(a + (n * grain * (0.4 + 0.6 * (1 - np.abs(2 * l - 1))))[..., None], 0, 1)
        im = Image.fromarray((a * 255 + 0.5).astype(np.uint8))
    return im


# ------------------------------------------------------------------ video
def _far(z, shot):
    """Soft mask of the far background (tree line, sky) from the 8-bit depth pass (0..80 m)."""
    lo, hi = (19.0, 23.0) if shot == 2 else (28.0, 33.0)
    return np.clip((z.astype(np.float32) / 255.0 * 80.0 - lo) / (hi - lo), 0, 1)


def _shift(a, dx, dy):
    """out[y, x] = a[y - dy, x - dx]; pixels with no source are zero."""
    out = np.zeros_like(a)
    h, w = a.shape[:2]
    x0, x1, y0, y1 = max(0, dx), min(w, w + dx), max(0, dy), min(h, h + dy)
    if x1 > x0 and y1 > y0:
        out[y0:y1, x0:x1] = a[y0 - dy:y1 - dy, x0 - dx:x1 - dx]
    return out


def _down(a, k):
    h, w = a.shape
    return a[:h - h % k, :w - w % k].reshape(h // k, k, w // k, k).mean(axis=(1, 3))


def _bg_shift(lc, mc, ln, mn):
    """Whole-pixel (dx, dy) that lays a neighbour frame's far background over the
    current frame's. A camera move slides the tree line across the frame; blending
    without this doubles every branch."""
    bx = by = 0
    for k, rx, ry in ((8, 6, 2), (4, 2, 2), (2, 1, 1), (1, 1, 1)):
        c, n = (lc, ln) if k == 1 else (_down(lc, k), _down(ln, k))
        wc, wn = (mc, mn) if k == 1 else (_down(mc, k), _down(mn, k))
        cx, cy = int(round(bx / k)), int(round(by / k))
        best = None
        for dy in range(cy - ry, cy + ry + 1):
            for dx in range(cx - rx, cx + rx + 1):
                w = wc * _shift(wn, dx, dy)
                tot = float(w.sum())
                if tot < 0.02 * w.size:
                    continue
                cost = float((w * np.abs(c - _shift(n, dx, dy))).sum()) / tot * (1 + 0.004 * (abs(dx) + abs(dy)))
                if best is None or cost < best[0]:
                    best = (cost, dx, dy)
        if best is None:
            return 0, 0
        bx, by = best[1] * k, best[2] * k
    return bx, by


_LUM = np.array([0.2126, 0.7152, 0.0722], dtype=np.float32)
GATE = 70.0   # 8-bit levels: how far a neighbour may differ before it stops contributing


def steady(cur, zc, shot, prev=None, zp=None, nxt=None, zn=None):
    """Average the far background (tree line, sky) with the two neighbouring frames.
    Path traced foliage at low sample counts sizzles. Each neighbour is first laid
    over the current frame's background, and it only contributes where both frames
    show background and agree, so a pole or a tag passing in front leaves no ghost.
    The foreground is left untouched."""
    if prev is None and nxt is None:
        return cur
    c = cur.astype(np.float32)
    mc = _far(zc, shot)
    lc = c @ _LUM
    out = c.copy()
    wsum = np.ones(mc.shape, dtype=np.float32)
    for nb, zb in ((prev, zp), (nxt, zn)):
        if nb is None or zb is None:
            continue
        n = nb.astype(np.float32)
        mn = _far(zb, shot)
        dx, dy = _bg_shift(lc, mc, n @ _LUM, mn)
        n2, m2 = _shift(n, dx, dy), _shift(mn, dx, dy)
        d = np.abs(n2 - c).max(axis=2)
        d = np.asarray(Image.fromarray(np.clip(d, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5)), dtype=np.float32)
        w = mc * m2 * np.exp(-(d / GATE) ** 2)
        w = np.asarray(Image.fromarray((np.minimum(mc, w) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)), dtype=np.float32) / 255.0 * 0.5
        out += n2 * w[..., None]
        wsum += w
    return (out / wsum[..., None] + 0.5).astype(np.uint8)


def shot_of(f):
    return 1 if f < CUT1 else 2 if f < CUT2 else 3


def video(frames_dir, wav, out, preview=False, f0=0, f1=600):
    def load(f):
        p = os.path.join(frames_dir, 'f_%04d.jpg' % f)
        return np.asarray(Image.open(p).convert('RGB')) if os.path.exists(p) else None
    first = load(f0)
    h, w = first.shape[:2]
    a0 = T0 + f0 / FPS
    dur = (f1 - f0) / FPS
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{w}x{h}', '-r', str(FPS), '-i', '-',
           '-ss', '%.4f' % a0, '-t', '%.4f' % dur, '-i', wav,
           '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'slow' if not preview else 'veryfast', '-crf', '15' if not preview else '22',
           '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-movflags', '+faststart',
           '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-af', 'afade=t=in:st=%.3f:d=0.02,afade=t=out:st=%.3f:d=0.05' % (a0, a0 + dur - 0.05),
           '-shortest', out]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    def loadz(f):
        p = os.path.join(frames_dir, 'z_%04d.png' % f)
        return np.asarray(Image.open(p).convert('L')) if os.path.exists(p) else None
    buf = {}
    for f in range(f0, f1):
        for g in (f - 1, f, f + 1):
            if g not in buf and 0 <= g < 600:
                buf[g] = (load(g), loadz(g))
        cur, zc = buf.get(f, (None, None))
        if cur is None:
            raise SystemExit('missing frame %d' % f)
        s = shot_of(f)
        prev, zp = buf.get(f - 1, (None, None)) if (f - 1 >= 0 and shot_of(f - 1) == s) else (None, None)
        nxt, zn = buf.get(f + 1, (None, None)) if (f + 1 < 600 and shot_of(f + 1) == s) else (None, None)
        if zc is not None:
            cur2 = steady(cur, zc, s, prev, zp, nxt, zn)
        else:
            cur2 = cur
        meta = json.load(open(os.path.join(frames_dir, 'f_%04d.json' % f)))
        im = finish(Image.fromarray(cur2), meta['t'], meta['shot'], meta['year'], seed=f, grain=0.010)
        pr.stdin.write(im.tobytes())
        buf.pop(f - 1, None)
        if f % 50 == 0:
            print('frame', f, flush=True)
    pr.stdin.close()
    pr.wait()
    print('wrote', out)


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'still':
        raw, meta, out = sys.argv[2:5]
        m = json.load(open(meta))
        im = finish(Image.open(raw).convert('RGB'), m['t'], m['shot'], m['year'], seed=3, still=True, grain=0.010)
        im.save(out)
        print('wrote', out, im.size)
    elif mode == 'frame':
        # one finished frame from a frames directory, for checking
        d, f, out = sys.argv[2], int(sys.argv[3]), sys.argv[4]
        m = json.load(open(os.path.join(d, 'f_%04d.json' % f)))
        im = finish(Image.open(os.path.join(d, 'f_%04d.jpg' % f)).convert('RGB'), m['t'], m['shot'], m['year'], seed=f)
        im.save(out, quality=93)
    elif mode == 'video':
        ap = argparse.ArgumentParser()
        ap.add_argument('frames'); ap.add_argument('wav'); ap.add_argument('out')
        ap.add_argument('--preview', action='store_true')
        ap.add_argument('--range', nargs=2, type=int, default=[0, 600])
        a = ap.parse_args(sys.argv[2:])
        video(a.frames, a.wav, a.out, a.preview, a.range[0], a.range[1])
