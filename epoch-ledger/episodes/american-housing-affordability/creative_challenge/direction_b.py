#!/usr/bin/env python3
"""Direction B, "On the real street": the two walls drafted as translucent
planes and set into an authentic photograph of a present-day American street.

    python3 direction_b.py PHOTO.jpg OUT.png

Photograph: Carol M. Highsmith, Springville, Utah, 2022, Library of Congress
(LC-DIG-highsm-70710, no known restrictions on publication). The photograph is
cropped and tone graded. The house number on the porch column is softened by
blurring its own pixels, the privacy treatment already approved for this
photograph in Act 1. Nothing is painted in, removed or generated. Everything
drawn on the photograph is illustration and is labelled as such on the frame.

Figures (verified, locked): entry wall 7.2 years of saving in 1981, 9.5 in
2025; payment wall 41% of household income in 1981, 28% in 2025. Each wall is
drawn to its own scale, the same scales as direction A.
"""
import sys, os, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, 'fonts')
W, H = 2560, 1440
SS = 2                                   # supersampling of the drawn overlay
G = W / 1920.0                           # layout is written on a 1920 x 1080 grid
CROP = (0, 560, 3900, 560 + 3900 * 9 / 16)

CREAM = (244, 236, 218)
ORANGE = (255, 122, 58)
ORANGE_INK = (214, 84, 24)

# heights in metres, the same course-counted heights as the brick walls of direction A
E81, E25, P81, P25 = 1.442, 1.911, 2.112, 1.442
WALL_LEN = 5.498

# perspective read off the photograph (grid coordinates): vanishing point of the
# street, and camera height from the stop sign (0.76 m plate)
VP = (1990.0, 669.0)
CAM_H = 1.55
SLOPE = (897.0 - 669.0) / (520.0 - 1990.0)       # base line of the walls, along the gravel strip


def font(name, px):
    return ImageFont.truetype(os.path.join(FONTS, name), int(round(px)))


def base_y(x):
    return VP[1] + (x - VP[0]) * SLOPE


def scale_at(y):
    return (y - VP[1]) / CAM_H                    # grid pixels per metre at ground row y


def x_at_z(z):
    return VP[0] - 20087.0 / z                    # along the base line; z is distance from camera (m)


def find_coeffs(dst, src):
    """Perspective coefficients mapping output (dst) points to source points."""
    A = []
    B = []
    for (x, y), (u, v) in zip(dst, src):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y])
        A.append([0, 0, 0, x, y, 1, -v * x, -v * y])
        B += [u, v]
    return np.linalg.solve(np.array(A, dtype=np.float64), np.array(B, dtype=np.float64)).tolist()


# ---------------------------------------------------------------- elevations
PPM = 420                                         # elevation drawing: pixels per metre
HMAX = 2.30


def tracked(d, xy, s, fnt, fill, track=0, anchor='ls'):
    x, y = xy
    ws = [d.textlength(ch, font=fnt) for ch in s]
    tot = sum(ws) + track * (len(s) - 1)
    if anchor[0] == 'm':
        x -= tot / 2
    elif anchor[0] == 'r':
        x -= tot
    for ch, w in zip(s, ws):
        d.text((x, y), ch, font=fnt, fill=fill, anchor='l' + anchor[1])
        x += w + track
    return tot


def dashed(d, p0, p1, fill, width, dash=34, gap=22):
    x0, y0 = p0
    x1, y1 = p1
    L = math.hypot(x1 - x0, y1 - y0)
    n = int(L // (dash + gap)) + 1
    for i in range(n):
        a = i * (dash + gap)
        b = min(a + dash, L)
        if a >= L:
            break
        d.line((x0 + (x1 - x0) * a / L, y0 + (y1 - y0) * a / L, x0 + (x1 - x0) * b / L, y0 + (y1 - y0) * b / L), fill=fill, width=width)


GLASS = (13, 20, 30)


def elevation(title, sub, h_solid, h_dash, v_solid, v_dash, unit, seed, num=0.47, inset=0.26):
    """Flat drafted elevation of one wall: luminous line work on a dark
    translucent plane. The 2025 wall is the solid body; the 1981 height is
    dashed (a line across the body when it was lower, a ghost above the body
    when it was higher)."""
    w, h = int(WALL_LEN * PPM), int(HMAX * PPM)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    Y = lambda m: h - m * PPM
    line = max(4, int(PPM * 0.012))
    # ghost of the 1981 wall where it stood taller than today's
    if h_dash > h_solid:
        d.rectangle((0, Y(h_dash), w, Y(h_solid)), fill=GLASS + (92,))
        hat = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        dh = ImageDraw.Draw(hat)
        gh = Y(h_solid) - Y(h_dash)
        for k in range(-int(gh), w + int(gh), 64):
            dh.line((k, Y(h_solid), k + gh, Y(h_dash)), fill=CREAM + (70,), width=3)
        mask = Image.new('L', (w, h), 0)
        ImageDraw.Draw(mask).rectangle((0, Y(h_dash), w, Y(h_solid)), fill=255)
        hat.putalpha(ImageChops.multiply(hat.getchannel('A'), mask))
        im.alpha_composite(hat)
        d = ImageDraw.Draw(im)
    # the wall as it stands in 2025: a dark glass plane, a little denser toward the ground
    body = np.zeros((h, w, 4), dtype=np.uint8)
    y0 = int(Y(h_solid))
    ramp = np.linspace(168, 205, h - y0).astype(np.uint8)
    body[y0:, :, 0], body[y0:, :, 1], body[y0:, :, 2] = GLASS
    body[y0:, :, 3] = ramp[:, None]
    im.alpha_composite(Image.fromarray(body, 'RGBA'))
    d = ImageDraw.Draw(im)
    # brick bond, drafted lightly
    P, MOD = 0.067, 0.204
    n = int(round((h_solid - 0.102) / P))
    for c in range(1, n + 1):
        y = Y(c * P)
        d.line((0, y, w, y), fill=CREAM + (46,), width=2)
    for c in range(n):
        off = 0 if c % 2 == 0 else MOD / 2
        x = off
        while x < WALL_LEN:
            if x > 0.01:
                d.line((x * PPM, Y(c * P), x * PPM, Y((c + 1) * P)), fill=CREAM + (34,), width=2)
            x += MOD
    yc0, yc1 = Y(h_solid), Y(h_solid - 0.102)
    x = 0.0
    while x < WALL_LEN:
        d.line((x * PPM, yc0, x * PPM, yc1), fill=CREAM + (60,), width=2)
        x += 0.067
    # outline: cream sides and foot, the 2025 top edge in orange
    d.line((line // 2, Y(h_solid), line // 2, h), fill=CREAM + (235,), width=line)
    d.line((w - 1 - line // 2, Y(h_solid), w - 1 - line // 2, h), fill=CREAM + (235,), width=line)
    d.line((0, h - line // 2 - 1, w, h - line // 2 - 1), fill=CREAM + (235,), width=line)
    d.rectangle((0, yc0, w, yc0 + int(PPM * 0.034)), fill=ORANGE + (255,))
    # lettering
    f1 = font('BigShoulders-Bold.ttf', 0.335 * PPM)
    f2 = font('BigShoulders-Bold.ttf', 0.112 * PPM)
    base = Y(0.52)
    tw = tracked(d, (0.34 * PPM, base), title, f1, CREAM + (245,), track=6)
    d.line((0.34 * PPM, base + 0.075 * PPM, 0.34 * PPM + tw, base + 0.075 * PPM), fill=CREAM + (215,), width=5)
    tracked(d, (0.34 * PPM, base + 0.235 * PPM), sub, f2, CREAM + (225,), track=5)
    # the two levels, written large at the far end of the face
    fn = font('Fraunces-600.ttf', num * PPM)
    fy = font('Inter-SemiBold.otf', 0.27 * num * PPM)
    xr = w - inset * PPM

    def level(z_base, val, year, col):
        tw = d.textlength(val, font=fn)
        d.text((xr, Y(z_base)), val, font=fn, fill=col + (255,), anchor='rs')
        tracked(d, (xr - tw - 0.09 * PPM, Y(z_base + 0.40 * num)), year, fy, col + (255,), track=5, anchor='rs')
        tracked(d, (xr - tw - 0.09 * PPM, Y(z_base + 0.07 * num)), unit, fy, col + (235,), track=4, anchor='rs')

    yd = Y(h_dash)
    dw = max(6, int(PPM * 0.017))
    if h_dash > h_solid:
        dashed(d, (0, yd), (w, yd), CREAM + (255,), dw, dash=44, gap=26)
        dashed(d, (dw // 2, yd), (dw // 2, Y(h_solid)), CREAM + (255,), dw, dash=34, gap=22)
        dashed(d, (w - 1 - dw // 2, yd), (w - 1 - dw // 2, Y(h_solid)), CREAM + (255,), dw, dash=34, gap=22)
        level(h_solid + 0.13, v_dash, '1981', CREAM)
        level(h_solid - 0.14 - 0.78 * num, v_solid, '2025', ORANGE)
    else:
        dashed(d, (0, yd), (w, yd), CREAM + (255,), dw, dash=44, gap=26)
        level(h_dash + 0.07, v_solid, '2025', ORANGE)
        level(h_dash - 0.10 - 0.76 * num, v_dash, '1981', CREAM)
    return im


def place(canvas, elev, z0):
    """Warp a flat elevation onto the photograph: the wall runs along the base
    line from distance z0, receding toward the vanishing point."""
    z1 = z0 + WALL_LEN * 0.904
    xa, xb = x_at_z(z0), x_at_z(z1)
    ya, yb = base_y(xa), base_y(xb)
    sa, sb = scale_at(ya), scale_at(yb)
    k = G * SS
    quad = [(xa * k, (ya - sa * HMAX) * k), (xb * k, (yb - sb * HMAX) * k), (xb * k, yb * k), (xa * k, ya * k)]
    w, h = elev.size
    co = find_coeffs(quad, [(0, 0), (w, 0), (w, h), (0, h)])
    warped = elev.transform(canvas.size, Image.PERSPECTIVE, co, resample=Image.BICUBIC)
    # keep only what falls inside the quad (the transform extrapolates outside it)
    m = Image.new('L', canvas.size, 0)
    ImageDraw.Draw(m).polygon(quad, fill=255)
    warped.putalpha(ImageChops.multiply(warped.getchannel('A'), m))
    canvas.alpha_composite(warped)
    return dict(xa=xa, xb=xb, ya=ya, yb=yb, sa=sa, sb=sb)


def ground_shadow(size, geo, strength=0.42):
    """Soft contact shadow so the drawn planes sit on the gravel."""
    k = G
    m = Image.new('L', size, 0)
    d = ImageDraw.Draw(m)
    for g in geo:
        d.polygon([(g['xa'] * k, g['ya'] * k - 2), (g['xb'] * k, g['yb'] * k - 2), (g['xb'] * k + 46 * k, g['yb'] * k + 9 * k), (g['xa'] * k + 84 * k, g['ya'] * k + 22 * k)], fill=255)
    return m.filter(ImageFilter.GaussianBlur(11 * k)).point(lambda v: int(v * strength))


def grade_photo(im):
    a = np.asarray(im, dtype=np.float32) / 255.0
    l = (a @ np.array([0.2126, 0.7152, 0.0722], dtype=np.float32))[..., None]
    a = l + (a - l) * 0.80                                   # ease the colour back so the drawing leads
    a = a * 0.90
    l = a @ np.array([0.2126, 0.7152, 0.0722], dtype=np.float32)
    l2 = l + 0.16 * (l * l * (3 - 2 * l) - l)
    a = a * (l2 / np.maximum(l, 1e-4))[..., None]
    a += ((1 - l2) ** 2)[..., None] * np.array([-0.010, 0.0, 0.014], dtype=np.float32) + (l2 ** 2)[..., None] * np.array([0.018, 0.006, -0.016], dtype=np.float32)
    h, w = l.shape
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    r = np.hypot((xx - w / 2) / (w / 2), (yy - h / 2) / (h / 2)) / math.sqrt(2)
    a *= (1 - 0.30 * r ** 2.3)[..., None]
    # darken the foot of the frame for the ledger and the notes
    y = np.linspace(0, 1, h, dtype=np.float32)
    a *= (1 - np.clip((y - 0.74) / 0.26, 0, 1) ** 1.5 * 0.40)[:, None, None]
    return np.clip(a, 0, 1)


# ---------------------------------------------------------------- titles
class Layer:
    def __init__(self, size):
        self.size = size
        self.im = Image.new('RGBA', size, (0, 0, 0, 0))
        self.sh = Image.new('L', size, 0)
        self.d = ImageDraw.Draw(self.im)
        self.ds = ImageDraw.Draw(self.sh)

    def text(self, xy, s, fnt, fill, alpha=1.0, anchor='ls', track=0.0):
        x, y = xy
        col = tuple(fill) + (int(255 * alpha),)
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
        self.d.rectangle(box, fill=tuple(fill) + (int(255 * alpha),))
        self.ds.rectangle(box, fill=int(255 * alpha))

    def outline(self, box, fill, alpha=1.0, width=2):
        self.d.rectangle(box, outline=tuple(fill) + (int(255 * alpha),), width=width)

    def onto(self, base, k):
        sh = self.sh.filter(ImageFilter.GaussianBlur(7 * k))
        dark = Image.new('RGB', self.size, (8, 7, 6))
        base = Image.composite(dark, base, sh.point(lambda v: int(min(255, v * 0.62))))
        base.paste(self.im, (0, 0), self.im)
        return base


def titles(size):
    w, h = size
    k = h / 1080.0
    L = Layer(size)
    mx = 76 * k
    # headline, top left over the sky
    L.text((mx - 3 * k, 150 * k), 'Two walls', font('Fraunces-600.ttf', 92 * k), CREAM)
    L.rect((mx, 178 * k, mx + 64 * k, 181 * k), ORANGE, 0.95)
    f_leg = font('Inter-SemiBold.otf', 20 * k)
    x = mx
    L.rect((x, 200 * k, x + 46 * k, 205 * k), ORANGE)
    x += 58 * k
    x += L.text((x, 210 * k), '2025', f_leg, ORANGE, 1.0, track=3.0 * k) + 34 * k
    for j in range(3):
        L.rect((x + j * 17 * k, 200 * k, x + j * 17 * k + 11 * k, 205 * k), CREAM)
    x += 58 * k
    L.text((x, 210 * k), '1981', f_leg, CREAM, 0.96, track=3.0 * k)
    # foot: tags, qualifier, credit
    fy = h - 54 * k
    f_tag = font('Inter-SemiBold.otf', 17 * k)
    x = mx
    for tag in ('PHOTOGRAPH + ILLUSTRATION', 'MODEL'):
        tw = sum(L.d.textlength(ch, font=f_tag) for ch in tag) + 2.4 * k * (len(tag) - 1)
        L.outline((x, fy - 23 * k, x + tw + 22 * k, fy + 9 * k), CREAM, 0.85, width=max(1, int(round(1.6 * k))))
        L.text((x + 11 * k, fy), tag, f_tag, CREAM, 0.95, track=2.4 * k)
        x += tw + 22 * k + 12 * k
    L.text((x + 8 * k, fy), 'Each wall drawn to its own scale  ·  Model: 20% down, 30-year loan, median household income  ·  Census, FHFA',
           font('Inter-Medium.otf', 22.5 * k), CREAM, 0.92)
    fc = font('Inter-Medium.otf', 20 * k)
    L.text((w - mx, fy - 104 * k), 'Springville, Utah, 2022', font('Inter-SemiBold.otf', 21 * k), CREAM, 0.95, anchor='rs', track=0.6 * k)
    L.text((w - mx, fy - 74 * k), 'Photograph: Carol M. Highsmith, Library of Congress', fc, CREAM, 0.88, anchor='rs')
    L.text((w - mx, fy - 46 * k), 'The walls are drawn over the photograph', fc, CREAM, 0.88, anchor='rs')
    return L


def build(photo, out):
    src = Image.open(photo).convert('RGB')
    base = src.crop(tuple(int(round(v)) for v in CROP)).resize((W, H), Image.LANCZOS)
    # privacy softening of the house number on the porch column, as in the approved Act 1 use of this photograph
    for bx in ((641, 572, 664, 618),):
        box = tuple(int(round(v * G)) for v in bx)
        base.paste(base.crop(box).filter(ImageFilter.GaussianBlur(7 * G)), box)
    a = grade_photo(base)
    canvas = Image.new('RGBA', (W * SS, H * SS), (0, 0, 0, 0))
    e1 = elevation('THE MONEY TO GET IN', 'ENTRY WALL  ·  YEARS OF SAVING FOR THE DOWN PAYMENT', E25, E81, '9.5', '7.2', 'YEARS', 1, num=0.44, inset=1.05)
    e2 = elevation('THE PAYMENT TO STAY IN', 'PAYMENT WALL  ·  SHARE OF INCOME FOR THE MONTHLY PAYMENT', P25, P81, '28%', '41%', 'OF INCOME', 2, num=0.56, inset=0.24)
    # far wall first, then the near one
    g2 = place(canvas, e2, 15.75)
    g1 = place(canvas, e1, 10.30)
    # the stop sign's post stands on the gravel in front of the near wall
    post = [(609.3, 590), (619.6, 590), (611.6, 904), (600.4, 904)]
    pm = Image.new('L', canvas.size, 255)
    ImageDraw.Draw(pm).polygon([(x * G * SS, y * G * SS) for x, y in post], fill=0)
    canvas.putalpha(ImageChops.multiply(canvas.getchannel('A'), pm.filter(ImageFilter.GaussianBlur(1.2))))
    over = canvas.resize((W, H), Image.LANCZOS)
    sh = ground_shadow((W, H), [g1, g2])
    a = a * (1 - np.asarray(sh, dtype=np.float32)[..., None] / 255.0)
    im = Image.fromarray((np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8))
    im.paste(over, (0, 0), over)
    k = H / 1080.0
    im = titles((W, H)).onto(im, k)
    # light grain over everything so drawing and photograph share one surface
    b = np.asarray(im, dtype=np.float32) / 255.0
    n = np.random.default_rng(5).standard_normal(b.shape[:2]).astype(np.float32)
    n = (n + np.roll(n, 1, 0) * 0.35 + np.roll(n, 1, 1) * 0.35) / 1.25
    l = b @ np.array([0.2126, 0.7152, 0.0722], dtype=np.float32)
    b = np.clip(b + (n * 0.011 * (0.4 + 0.6 * (1 - np.abs(2 * l - 1))))[..., None], 0, 1)
    Image.fromarray((b * 255 + 0.5).astype(np.uint8)).save(out)
    print('wrote', out)


if __name__ == '__main__':
    build(sys.argv[1], sys.argv[2])
