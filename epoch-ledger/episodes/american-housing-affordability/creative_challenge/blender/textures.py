"""Generates the hand-made textures for direction A (painted wall lettering,
staff gauges, small signs). Run with the system Python (needs Pillow):
    python3 textures.py <out_dir>
All lettering is original; fonts are SIL OFL (see ../fonts)."""
import sys, os, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, '..', 'fonts')
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
os.makedirs(OUT, exist_ok=True)

# model constants shared with walls.py (metres)
P = 0.067            # one brick course (57 mm brick + 10 mm joint)
CAP = 0.102          # rowlock cap course
W = 27 * 0.204 - 0.010   # wall width, 5.498 m
H81_ENTRY = 20 * P + CAP     # 7.2 years
H25_ENTRY = 27 * P + CAP     # 9.5 years
H81_PAY = 30 * P + CAP       # 41 %
H25_PAY = 20 * P + CAP       # 28 %
M_PER_YEAR = (H81_ENTRY / 7.2 + H25_ENTRY / 9.5) / 2
M_PER_PCT = (H81_PAY / 41 + H25_PAY / 28) / 2


def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


def tracked(draw, xy, text, fnt, fill, track=0, anchor='ls'):
    """Draw text with letter spacing; returns total width."""
    x, y = xy
    widths = [draw.textlength(ch, font=fnt) for ch in text]
    total = sum(widths) + track * (len(text) - 1)
    if anchor[0] == 'm':
        x -= total / 2
    elif anchor[0] == 'r':
        x -= total
    for ch, w in zip(text, widths):
        draw.text((x, y), ch, font=fnt, fill=fill, anchor='l' + anchor[1])
        x += w + track
    return total


def wall_paint(fn, line, sub, px_w=4096, max_w=4.72):
    """White-on-black paint mask for a wall face. Covers x 0..W and z 0..W/4.
    The right-hand 0.45 m is left clear for the staff gauge."""
    px_h = px_w // 4
    ppm = px_w / W
    im = Image.new('L', (px_w, px_h), 0)
    d = ImageDraw.Draw(im)
    cap = 0.34
    while True:
        f = font('BigShoulders-Bold.ttf', int(cap * ppm / 0.70))
        tr = int(0.028 * ppm)
        tw = sum(d.textlength(ch, font=f) for ch in line) + tr * (len(line) - 1)
        if tw <= max_w * ppm or cap < 0.2:
            break
        cap -= 0.005
    cx = (0.14 + max_w / 2) * ppm
    base_z = 0.70
    y = px_h - base_z * ppm
    tracked(d, (cx, y), line, f, 255, track=tr, anchor='ms')
    ry = y + 0.075 * ppm
    d.rectangle((cx - tw / 2, ry, cx + tw / 2, ry + 0.014 * ppm), fill=240)
    f2 = font('BigShoulders-Bold.ttf', int(0.105 * ppm / 0.70))
    tracked(d, (cx, ry + 0.185 * ppm), sub, f2, 240, track=int(0.022 * ppm), anchor='ms')
    im = im.filter(ImageFilter.GaussianBlur(0.8))
    im.save(os.path.join(OUT, fn))
    return cap


def gauge(fn, unit_m, n_major, major_every, minor_per_major, label, numerals, px_per_m=2000, width_m=0.14, height_m=2.46):
    w = int(width_m * px_per_m)
    h = int(height_m * px_per_m)
    im = Image.new('RGB', (w, h), (238, 234, 222))
    d = ImageDraw.Draw(im)
    fn_num = font('BigShoulders-Bold.ttf', int(0.058 * px_per_m / 0.70))
    fn_lab = font('BigShoulders-Bold.ttf', int(0.024 * px_per_m / 0.70))
    red = (176, 38, 30)
    blk = (24, 24, 26)
    # alternating half-unit blocks on the left edge, the classic staff gauge pattern
    step = unit_m / minor_per_major
    k = 0
    z = 0.0
    while z < height_m - 0.16:
        y1 = h - z * px_per_m
        y0 = h - (z + step) * px_per_m
        if k % 2 == 0:
            d.rectangle((0, y0, w * 0.22, y1), fill=blk)
        d.rectangle((w * 0.22, y1 - 2, w * 0.36, y1 + 1), fill=blk)
        k += 1
        z += step
    for i in range(1, n_major + 1):
        z = i * unit_m
        if z > height_m - 0.17:
            break
        y = h - z * px_per_m
        d.rectangle((0, y - 4, w * 0.56, y + 3), fill=red if i % major_every == 0 else blk)
        if i % major_every == 0:
            d.text((w * 0.95, y - 0.008 * px_per_m), numerals(i), font=fn_num, fill=red, anchor='rd')
    # header
    d.rectangle((0, 0, w, 0.125 * px_per_m), fill=blk)
    for j, ln in enumerate(label):
        d.text((w / 2, (0.036 + j * 0.05) * px_per_m), ln, font=fn_lab, fill=(238, 234, 222), anchor='mm')
    im.save(os.path.join(OUT, fn))


def small_sign(fn, lines, size=(1024, 640), bg=(244, 241, 232), fg=(150, 30, 26), border=True, fnt='BigShoulders-Bold.ttf', scale=1.0):
    im = Image.new('RGB', size, bg)
    d = ImageDraw.Draw(im)
    if border:
        d.rectangle((18, 18, size[0] - 19, size[1] - 19), outline=fg, width=10)
    n = len(lines)
    y = size[1] / 2 - (n - 1) * 0.5 * size[1] * 0.3 * scale
    for txt, rel in lines:
        f = font(fnt, int(size[1] * rel * scale))
        d.text((size[0] / 2, y), txt, font=f, fill=fg, anchor='mm')
        y += size[1] * 0.3 * scale
    im.save(os.path.join(OUT, fn))


def _value_noise(size, cells, rng):
    """Tileable value noise with smooth interpolation."""
    import numpy as np
    g = rng.random((cells, cells))
    t = np.arange(size) * cells / size
    i0 = np.floor(t).astype(int) % cells
    i1 = (i0 + 1) % cells
    f = t - np.floor(t)
    f = f * f * (3 - 2 * f)
    a = g[np.ix_(i0, i0)] * np.outer(1 - f, 1 - f) + g[np.ix_(i1, i0)] * np.outer(f, 1 - f) \
        + g[np.ix_(i0, i1)] * np.outer(1 - f, f) + g[np.ix_(i1, i1)] * np.outer(f, f)
    return a


def noise_pack(fn, size=1024, seed=7):
    """RGB tileable noise used in place of procedural noise nodes (much cheaper
    to shade on CPU). R = broad mottling, G = fine grain, B = sparse specks."""
    import numpy as np
    rng = np.random.default_rng(seed)

    def fbm(base, octs, gain=0.55):
        out = np.zeros((size, size))
        amp = 1.0
        tot = 0.0
        c = base
        for _ in range(octs):
            out += amp * _value_noise(size, c, rng)
            tot += amp
            amp *= gain
            c *= 2
        return out / tot
    r = fbm(4, 6)
    g = fbm(48, 4, 0.7)
    b = fbm(96, 3, 0.8)
    b = np.clip((b - np.quantile(b, 0.93)) / (b.max() - np.quantile(b, 0.93) + 1e-6), 0, 1)

    def norm(a):
        a = (a - a.min()) / (a.max() - a.min())
        return (a * 255).astype('uint8')
    im = Image.merge('RGB', [Image.fromarray(norm(r)), Image.fromarray(norm(g)), Image.fromarray((b * 255).astype('uint8'))])
    im.save(os.path.join(OUT, fn))


def pointer(fn, year, value, bg, fg, size=(1300, 260)):
    """Face of a level marker clipped to a staff gauge (the arrow outline is
    geometry). The text is fitted to the plate."""
    im = Image.new('RGB', size, bg)
    d = ImageDraw.Draw(im)
    x0 = size[0] * 0.125
    avail = size[0] * 0.965 - x0
    fs = int(size[1] * 0.64)
    while True:
        f1 = font('BigShoulders-Bold.ttf', fs)
        tmp = Image.new('RGB', (10, 10))
        dt = ImageDraw.Draw(tmp)
        w1 = tracked(dt, (0, 0), year, f1, fg, track=3, anchor='lm')
        w2 = tracked(dt, (0, 0), value, f1, fg, track=3, anchor='lm')
        gap = size[0] * 0.03
        if w1 + w2 + 2 * gap + 6 <= avail or fs < 40:
            break
        fs -= 4
    x = x0
    tracked(d, (x, size[1] * 0.5), year, f1, fg, track=3, anchor='lm')
    x += w1 + gap
    d.rectangle((x, size[1] * 0.2, x + 6, size[1] * 0.8), fill=fg)
    x += gap + 6
    tracked(d, (x, size[1] * 0.5), value, f1, fg, track=3, anchor='lm')
    d.rectangle((size[0] * 0.095, 4, size[0] - 5, size[1] - 5), outline=fg, width=8)
    im.save(os.path.join(OUT, fn))


if __name__ == '__main__':
    wall_paint('paint_entry.png', 'THE MONEY TO GET IN', 'YEARS OF SAVING FOR THE DOWN PAYMENT')
    wall_paint('paint_pay.png', 'THE PAYMENT TO STAY IN', 'SHARE OF INCOME FOR THE MONTHLY PAYMENT')
    gauge('gauge_years.png', M_PER_YEAR, 12, 1, 2, ['YEARS', 'OF SAVING'], lambda i: str(i))
    gauge('gauge_pct.png', M_PER_PCT * 5, 9, 2, 5, ['% OF', 'INCOME'], lambda i: str(i * 5))
    small_sign('tag_2025.png', [('2025', 0.62)], size=(512, 256), bg=(250, 96, 20), fg=(20, 20, 20), border=False)
    small_sign('for_sale.png', [('FOR SALE', 0.36), ('NEW HOME', 0.2)], size=(1024, 720), scale=1.0)
    noise_pack('noise_pack.png')
    cream, ink, orange = (236, 230, 214), (28, 26, 24), (250, 104, 28)
    pointer('ptr_e81.png', '1981', '7.2 YEARS', cream, ink)
    pointer('ptr_e25.png', '2025', '9.5 YEARS', orange, ink)
    pointer('ptr_p81.png', '1981', '41 %', cream, ink)
    pointer('ptr_p25.png', '2025', '28 %', orange, ink)
    print('M_PER_YEAR', M_PER_YEAR, 'M_PER_PCT', M_PER_PCT, 'W', W)
    print('entry 1981', H81_ENTRY, '2025', H25_ENTRY, 'pay 1981', H81_PAY, '2025', H25_PAY)
