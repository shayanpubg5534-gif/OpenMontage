"""The light-table shots of the revised opening, seen from straight above the table.

Copied from pilot/opening/table_shots.py and extended for production (December 2026):
- the lamp shot now runs to 8.83 s. After the push settles on the front door, a paper price tag slides onto the
  photograph; on "down payment" the scissors (a dark silhouette over the lit glass, near the lens and soft) cut one
  fifth off it, and that slice is the down payment; on "model" a rubber stamp marks the tag MODEL. The lamp then
  stutters out and the street comes up;
- the Heritage photograph is lit with a warmer white instead of the amber lamp, so it keeps its own colour
  (the pilot's amber tinted it);
- the title shot is 60.40 to 63.51 s, and a card with the first chapter's question is laid on it at 61.75 s.

The pilot's description of the three original shots follows.

    lamp      0.00 to  4.43 s   a black card with "9.5" cut out of it lies on the Springville photograph; the lamp
                                stutters on, the card is drawn off the table, the camera goes to a front door
    heritage 35.20 to 38.60 s   the 1982 slide of Heritage Savings and Loan on the amber lamp of 1981; a slip of
                                ledger paper with the rate slides in beside it
    title    60.40 to 63.33 s   the card comes back over the Springville photograph with the title cut out of it

What is on the table is a record: the two photographs are only cropped, scaled down and lit. They are decoded from
sRGB to linear light and treated as transparencies: lamp colour x fall-off of the lamp x the photograph. The card,
the film rebate, the slide mount and the paper slips are drawn here. Paper is lit dimly from above.

One exception, carried over from Act 1 (phase8/ASSETS_USE_ADDENDUM.md, Task #98, at the request of the series
producer): the house number on the porch post of the blue house in the Springville photograph is softened, because
the push ends on that door. The post's own pixels are blurred over a 12 x 64 pixel patch, feathered at every edge;
nothing is painted in or generated and the file on disk is not changed. SV_SOFTEN_NUMBER = False turns it off.

    light(st, t)  -> float32 linear light (H, W, 3); the caller runs st.bloom and st.develop and adds the footer
    foot(t)       -> (tags, note, alpha) for the footer line
    EVENTS        -> [(film seconds, what)] for sound

Coordinates are "table units": at the wide framing of the lamp shot the frame is 1920 x 1080 of them.

How a frame is made. Two 8-bit drawings of the table are made with Skia at the frame's own size: what each point
lets through of the lamp (glass, film, the photograph, paper) and what it gives back of the dim light from above
(paper, card, the sheen of film). Both are decoded to linear light; the first is multiplied by the lamp's colour and
by its fall-off, the second by the light from above, and they are added. Things that move fast (the black card, the
ledger slip) are separate layers, averaged over the half frame the shutter is open; the push in the lamp shot
averages up to four whole frames. The photographs are kept as a pyramid of reductions and are always scaled down.
While the card lies still in the lamp shot the drawings are kept, so those frames cost almost nothing.

Finished with st.bloom(L, 0.70, 0.78) and st.develop(L, exposure=1.55, grain=0.014), the paper theater's own
settings; the levels here were set for those.
"""
import math
import os
import sys

import numpy as np
import skia
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
PILOT = os.path.dirname(HERE)
RD = os.path.dirname(PILOT)
for _p in (RD, PILOT):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import lightbox as lb                      # noqa: E402
import rd                                  # noqa: E402
import common                              # noqa: E402
import craft                               # noqa: E402

lb.FONTS = rd.FONTS
FPS = common.FPS
SHUTTER = 0.5 / FPS                         # the shutter is open for half of each frame

SHOTS = {'lamp': (0.0, 265 / 30.0), 'heritage': (35.20, 38.60), 'title': (60.40, 1905 / 30.0)}     # film seconds, [start, end)

P_SPRINGVILLE = os.path.join(common.PHOTOS, 'p_springville_2022.jpg')
P_HERITAGE = os.path.join(common.PHOTOS, 'p_heritage_1982.jpg')

NOTE_SPRINGVILLE = 'Springville, Utah, 2022  ·  Carol M. Highsmith  ·  Library of Congress'
NOTE_HERITAGE = 'Heritage Savings and Loan, Winchester, Virginia, 1982  ·  John Margolies  ·  Library of Congress  ·  Rate: FHFA'

F_CUT, F_FIG, F_LAB, F_LABB, F_BODY_I = 'BigShouldersStencil-VF.ttf', 'Fraunces-600.ttf', 'Inter-Medium.otf', 'Inter-SemiBold.otf', 'CrimsonPro-Italic.ttf'

ss, ramp, lerp, clamp, eout, ein = lb.ss, lb.ramp, lb.lerp, lb.clamp, lb.eout, lb.ein

# ---- colour: everything drawn here is sRGB-encoded 8 bit and decoded to linear light with the sRGB curve -------------
_c = np.arange(256, dtype=np.float64) / 255.0
_SRGB = np.where(_c <= 0.04045, _c / 12.92, ((_c + 0.055) / 1.055) ** 2.4).astype(np.float32)


def _e(v):
    v = min(max(float(v), 0.0), 1.0)
    return 12.92 * v if v <= 0.0031308 else 1.055 * v ** (1 / 2.4) - 0.055


def _c4(r, g, b, a=1.0):
    """A colour given in linear light."""
    return skia.Color4f(_e(r), _e(g), _e(b), a)


def _b4(rgb255, a=1.0):
    """A colour given as sRGB 0..255 (the palette in rd.py)."""
    return skia.Color4f(rgb255[0] / 255.0, rgb255[1] / 255.0, rgb255[2] / 255.0, a)


def _fill(color4f, blend=None):
    p = skia.Paint(AntiAlias=True)
    p.setColor4f(color4f)
    if blend is not None:
        p.setBlendMode(blend)
    return p


def _stroke(color4f, width):
    p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=width)
    p.setColor4f(color4f)
    return p


def _soft(color4f, sigma):
    p = _fill(color4f)
    p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, sigma))
    return p


def _rr(ltrb, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(*ltrb), r, r)


def _keys(f, keys):
    """Piecewise-linear value at f from [(f0, v0), (f1, v1), ...]."""
    if f <= keys[0][0]:
        return keys[0][1]
    for (fa, va), (fb, vb) in zip(keys, keys[1:]):
        if f <= fb:
            return va + (vb - va) * (f - fa) / (fb - fa)
    return keys[-1][1]


# ---- the photographs --------------------------------------------------------------------------------------------
class _Photo:
    """A photograph and reductions of it. It is never drawn larger than its own pixels: draw() picks the smallest
    reduction that is still at least as fine as the screen needs and scales that down."""

    def __init__(self, path, soften=None):
        self.im = Image.open(path).convert('RGB')
        if soften:
            self.im = _soften(self.im, *soften)
        self.w, self.h = self.im.size
        self.levels = {}
        self.tightest = 0.0                 # the most screen pixels per source pixel asked for so far

    def level(self, need):
        n = 0
        while n < 16 and 0.5 ** ((n + 1) / 2.0) >= need:
            n += 1
        if n not in self.levels:
            sc = 0.5 ** (n / 2.0)
            im = self.im if n == 0 else self.im.resize((max(1, round(self.w * sc)), max(1, round(self.h * sc))), Image.LANCZOS)
            a = np.dstack([np.asarray(im), np.full((im.size[1], im.size[0]), 255, np.uint8)])
            self.levels[n] = skia.Image.fromarray(np.ascontiguousarray(a))
        return self.levels[n]

    def draw(self, c, dst, px_per_unit, paint=None):
        need = px_per_unit * dst.width() / self.w
        self.tightest = max(self.tightest, need)
        img = self.level(need)
        c.drawImageRect(img, skia.Rect.MakeWH(img.width(), img.height()), dst, skia.SamplingOptions(skia.FilterMode.kLinear), paint)


def _soften(im, box, sigma, feather):
    """Blur one small patch of a photograph with its own pixels (a privacy softening). box: (x0, y0, x1, y1), a
    patch of one even surface; the blur samples only columns inside the box, so nothing beside it bleeds in."""
    x0, y0, x1, y1 = box
    a = np.asarray(im).astype(np.float32).copy()
    pad = int(3 * sigma[1] + 1)
    face = a[y0 - pad:y1 + pad, x0:x1]

    def blur(v, sg, axis):
        r = int(3 * sg + 0.5)
        k = np.exp(-np.arange(-r, r + 1) ** 2 / (2.0 * sg * sg))
        k /= k.sum()
        width = [(0, 0)] * v.ndim
        width[axis] = (r, r)
        v = np.pad(v, width, mode='edge')
        return np.apply_along_axis(lambda q: np.convolve(q, k, mode='valid'), axis, v)

    b = blur(blur(face, sigma[1], 0), sigma[0], 1)[pad:-pad]
    h, w = b.shape[:2]

    def edge(n, f):
        i = np.arange(n, dtype=np.float32)
        return np.clip(np.minimum(i + 0.5, n - 0.5 - i) / f, 0, 1)

    al = np.outer(edge(h, feather[1]), edge(w, feather[0]))[..., None]
    a[y0:y1, x0:x1] = a[y0:y1, x0:x1] * (1 - al) + b * al
    return Image.fromarray(np.clip(a + 0.5, 0, 255).astype(np.uint8))


_PHOTOS = {}


def _photo(path, soften=None):
    if path not in _PHOTOS:
        _PHOTOS[path] = _Photo(path, soften)
    return _PHOTOS[path]


def tightest():
    """Screen pixels per source pixel at the closest framing drawn so far, for each photograph."""
    return {os.path.basename(k): v.tightest for k, v in _PHOTOS.items()}


# ---- what is kept for one frame size -------------------------------------------------------------------------------
def _glass_image(n=256, seed=5):
    """The ground glass over the lamp: almost even, a little cloudy. Tileable."""
    rng = np.random.default_rng(seed)
    a = rng.standard_normal((8, 8)).astype(np.float32)
    a = np.asarray(Image.fromarray(np.tile(a, (3, 3)), 'F').resize((3 * n, 3 * n), Image.BICUBIC))[n:2 * n, n:2 * n]
    v = 0.965 + 0.016 * a / (np.abs(a).max() + 1e-6) + 0.004 * rng.standard_normal((n, n)).astype(np.float32)
    v = np.clip(v, 0, 1)
    u8 = (np.where(v <= 0.0031308, 12.92 * v, 1.055 * v ** (1 / 2.4) - 0.055) * 255 + 0.5).astype(np.uint8)
    return skia.Image.fromarray(np.ascontiguousarray(np.dstack([u8, u8, u8, np.full_like(u8, 255)])))


class _Kit:
    def __init__(self, st):
        self.st = st
        self.W, self.H = st.W, st.H
        self.k = st.W / 1920.0
        info = skia.ImageInfo.MakeN32Premul(self.W, self.H)
        self.sT = skia.Surface.MakeRaster(info)             # what the table lets through of the lamp
        self.sC = skia.Surface.MakeRaster(info)             # what the things on it give back of the light from above
        self.sK = skia.Surface.MakeRaster(info)             # the black card
        yy, xx = np.mgrid[0:self.H, 0:self.W].astype(np.float32)
        self.xx, self.yy = xx + 0.5, yy + 0.5
        self.paints = {}
        self.memo = {}
        self.built = {}
        self.glass = craft.image_paint(craft.diffuser_image(), 640.0)          # the opal diffuser of the low table

    def mat(self, cx, cy, s):
        z = self.k * s
        m = skia.Matrix()
        m.setAll(z, 0, self.W / 2.0 - z * cx, 0, z, self.H / 2.0 - z * cy, 0, 0, 1)
        return m

    def paper(self, rgb, tile, blend=None, grain=1.0):
        """A paint for a sheet of paper: rgb (encoded 0..1) times the paper texture. tile: table units per repeat.
        grain: how much of the texture shows (1 all of it, 0 none)."""
        key = (tuple(round(v, 4) for v in rgb), tile, blend, grain)
        if key not in self.paints:
            m = skia.Matrix()
            m.setScale(tile / 512.0, tile / 512.0)
            tex = self.st.paper_img.makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), m)
            if grain < 1.0:
                g, o = grain, (1 - grain) * 0.93
                tex = tex.makeWithColorFilter(skia.ColorFilters.Matrix([g, 0, 0, 0, o, 0, g, 0, 0, o, 0, 0, g, 0, o, 0, 0, 0, 1, 0]))
            p = skia.Paint(AntiAlias=True)
            p.setShader(skia.Shaders.Blend(skia.BlendMode.kModulate, skia.Shaders.Color(skia.Color4f(rgb[0], rgb[1], rgb[2], 1.0)), tex))
            if blend is not None:
                p.setBlendMode(blend)
            self.paints[key] = p
        return self.paints[key]

    def card_paint(self):
        """Black card under a dim light from above: nearly black, its fibres a little lighter."""
        if 'card' not in self.paints:
            m = skia.Matrix()
            m.setScale(560 / 512.0, 560 / 512.0)
            tex = self.st.paper_img.makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), m)
            a, b = CARD_TEX
            cf = skia.ColorFilters.Matrix([a, 0, 0, 0, b, 0, a * 0.97, 0, 0, b * 0.965, 0, 0, a * 0.93, 0, b * 0.92, 0, 0, 0, 1, 0])
            p = skia.Paint(AntiAlias=True)
            p.setShader(tex.makeWithColorFilter(cf))
            self.paints['card'] = p
        return self.paints['card']

    def text(self, s, x, y, cap, font, wght=None, align='c', track=0.0):
        """Outline of a line of text, y down. cap: height of a capital; baseline at (x, y). Returns (path, width)."""
        f, capr = self.st.face(font, wght)
        k = cap / (capr * 100.0)
        glyphs = f.textToGlyphs(s)
        widths = [w * k for w in f.getWidths(glyphs)]
        total = sum(widths) + track * cap * (len(glyphs) - 1)
        ox = x - (total / 2 if align == 'c' else total if align == 'r' else 0)
        out = skia.Path()
        for g, w in zip(glyphs, widths):
            gp = f.getPath(g)
            if gp is not None:
                m = skia.Matrix()
                m.setAll(k, 0, ox, 0, k, y, 0, 0, 1)
                out.addPath(gp, m)
            ox += w + track * cap
        return out, total

    def fit(self, s, width, font, wght=None, track=0.0):
        """The cap height at which a line is exactly this wide."""
        _, w = self.text(s, 0, 0, 100.0, font, wght, 'l', track)
        return 100.0 * width / w


_KITS = {}


def _kit(st):
    key = (id(st), st.W, st.H)
    if key not in _KITS:
        _KITS[key] = _Kit(st)
    return _KITS[key]


def _dust(seed, area, n, hairs, big=2.0, avoid=None, tone=0.0, alpha=(0.25, 0.7)):
    """Specks and fibres lying on the glass, recorded once in table units."""
    rng = np.random.default_rng(seed)
    x0, y0, x1, y1 = area
    rec = skia.PictureRecorder()
    c = rec.beginRecording(skia.Rect.MakeLTRB(x0 - 50, y0 - 50, x1 + 50, y1 + 50))
    for _ in range(n):
        x, y = rng.uniform(x0, x1), rng.uniform(y0, y1)
        r = 0.35 + big * rng.uniform(0, 1) ** 3.2
        a = rng.uniform(*alpha)
        if avoid is not None and math.hypot(x - avoid[0], y - avoid[1]) < avoid[2]:
            continue
        c.drawCircle(x, y, r, _fill(skia.Color4f(tone, tone, tone, a)))
    for _ in range(hairs):
        x, y = rng.uniform(x0, x1), rng.uniform(y0, y1)
        ln, ang, bend = rng.uniform(8, 34), rng.uniform(0, math.pi), rng.uniform(-0.9, 0.9)
        a = rng.uniform(alpha[0], alpha[1]) * 0.8
        if avoid is not None and math.hypot(x - avoid[0], y - avoid[1]) < avoid[2] + 30:
            continue
        p = skia.Path()
        p.moveTo(x, y)
        p.quadTo(x + math.cos(ang + bend) * ln / 2, y + math.sin(ang + bend) * ln / 2, x + math.cos(ang) * ln, y + math.sin(ang) * ln)
        c.drawPath(p, _stroke(skia.Color4f(tone, tone, tone, a), rng.uniform(0.45, 0.85)))
    return rec.finishRecordingAsPicture()


# ---- light ------------------------------------------------------------------------------------------------------
UNIT = 2.3                                   # table units per millimetre in the overhead shots
SKY = ('z', 2400.0, (1000.0, 1900.0), (-420.0, 660.0), None)       # a skylight up and to the right (mm), mirrored in the glass
PRINTS_SV = [(985.0, 470.0, 30.0), (1185.0, 700.0, -20.0), (760.0, 650.0, 110.0), (1310.0, 415.0, 60.0), (600.0, 300.0, -40.0),
             (1420.0, 830.0, 150.0), (880.0, 820.0, 75.0)]
PRINTS_HE = [(1000.0, 250.0, 20.0), (1250.0, 900.0, -30.0), (420.0, 960.0, 100.0), (1420.0, 520.0, 170.0)]


def _over_glass(kit, name, area, prints):
    """Dust and fingerprints on the glass as the light from above catches them (the back pass)."""
    key = ('over', name)
    if key not in kit.built:
        dust = craft.dust_picture(31, area, 520, 46, big=0.9, tone=0.80, alpha=(0.15, 0.45), unit=UNIT)
        fp, _ = craft.fingerprint_picture(prints, UNIT, tone=0.92, seed=11)
        kit.built[key] = (dust, fp)
    return kit.built[key]


def _draw_over_glass(kit, c, name, area, prints):
    dust, fp = _over_glass(kit, name, area, prints)
    c.drawPicture(dust)
    c.saveLayer(None, _fill(skia.Color4f(0, 0, 0, 0.10)))
    c.drawPicture(fp)
    c.restore()


def _sheen(kit, cam, C=None, keep=None):
    """The skylight mirrored in the glass for this camera (linear), less where paper or the card covers it."""
    cx, cy, s = cam
    S = craft.sheen_map(craft.Cam.overhead(kit.W, kit.H, cx, cy, kit.k * s), window=0.9, win_at=SKY, unit=UNIT,
                        room=(0.004, 0.0035, 0.003), step=4, blur=90.0 * kit.k)
    if C is not None:
        S *= np.clip(1.0 - 9.0 * C.mean(axis=2), 0.0, 1.0)[..., None]
    if keep is not None:
        S *= keep[..., None]
    return S


def _fall(kit, cam, centre, r0):
    """Fall-off of the lamp under the glass: brightest over the lamp, darker towards the edges of the table."""
    cx, cy, s = cam
    z = kit.k * s
    px, py = kit.W / 2.0 + z * (centre[0] - cx), kit.H / 2.0 + z * (centre[1] - cy)
    q = (kit.xx - np.float32(px)) ** 2
    q += (kit.yy - np.float32(py)) ** 2
    q *= np.float32(1.0 / (r0 * z) ** 2)
    q *= q
    q += 1.0
    np.sqrt(q, out=q)
    return 1.0 / (q * np.sqrt(q))                               # (1 + (r / r0) ** 4) ** -0.75


def _lamp_rgb(base, v):
    """Colour of the lamp at drive v: a filament that is coming on or dying is redder."""
    if v <= 0:
        return np.zeros(3, np.float32)
    w = min(1.0, v) ** 0.6
    low = np.array([1.0, 0.44, 0.13], np.float32)
    return (low * (1 - w) + np.asarray(base, np.float32) * w) * np.float32(v)


def _read(surface):
    return _SRGB[surface.toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]]


# =====================================================================================================================
# The Springville table: shots "lamp" and "title"
# =====================================================================================================================
SV_PH = (270.0, 100.0, 1470.0, 900.0)        # the photograph, 1200 x 800 table units (it is 4200 x 2800 pixels)
SV_FILM = (240.0, 70.0, 1500.0, 930.0)       # the sheet of film with its rebate
SV_SLIP = (1705.0, 690.0, 370.0, 164.0, 2.0)  # the archive slip: centre, size, turn in degrees
SV_LAMP = (830.0, 480.0, 660.0)              # where the lamp sits under the glass, and how wide its pool is
SV_DOOR = (2235.0, 1830.0)                   # the front door of the blue house, in pixels of the photograph
SV_SOFTEN_NUMBER = True                      # the privacy softening approved for this photograph in Act 1
SV_NUMBER = ((2281, 1792, 2293, 1856), (1.6, 5.0), (1.5, 9.0))   # patch on the porch post, blur across and along it, feather
SV_END = 3.4                                 # the push ends 3.4 times closer: 1976 pixels of the photograph across the frame
CARD_TEX = (-0.39, 0.445)                    # card tone from the paper texture: encoded value = a * texture + b
CARD_MEAN = (0.0125, 0.0115, 0.0100)         # the card's average tone in linear light, for when it is a blur
CARD_RISE = 0.011                            # thickness of the card over the distance to the lens
CARD_WALL = (0.20, 0.16, 0.105)              # the wall of a cut, lit from below
AMB = (1.0, 0.95, 0.88)                      # the dim light from above
G_CARD, G_OPEN = 1.80, 1.10                  # the camera's exposure: opened up for the dark card, stopped down for the bare lamp

_LAMP_ON = [(0, 0), (2, 0), (3, .38), (4, .07), (5, 0), (6, 0), (7, .50), (8, .72), (9, .16), (10, .03), (11, 0), (12, .55), (13, .93), (14, 1.0),
            (15, .97), (16, .56), (17, .70), (18, .93), (19, .90), (20, .88), (21, .88), (45, 1.0), (257, 1.0), (258, .74), (259, .48), (260, .27),
            (261, .12), (262, .035), (263, 0), (265, 0)]             # lamp drive against frame number: two blips, on, a dip, warming; then it is switched off and dies away in one breath (December 24: no second flash)


def _sv_door():
    return (SV_PH[0] + SV_DOOR[0] * (SV_PH[2] - SV_PH[0]) / 4200.0, SV_PH[1] + SV_DOOR[1] * (SV_PH[3] - SV_PH[1]) / 2800.0)


def _sv_build(kit):
    if 'sv' in kit.built:
        return kit.built['sv']
    b = {}
    door = _sv_door()
    b['dust'] = _dust(21, (-300, -250, 2220, 1330), 150, 16, big=1.4, alpha=(0.2, 0.55), avoid=(door[0], door[1], 170))
    # the archive slip, in its own coordinates (origin at its middle)
    w, h = SV_SLIP[2], SV_SLIP[3]
    x0 = -w / 2 + 24
    cap1 = min(12.5, kit.fit('SPRINGVILLE, UTAH  ·  2022', w - 48, F_LABB, None, 0.14))
    l1, _ = kit.text('SPRINGVILLE, UTAH  ·  2022', x0, -h / 2 + 46, cap1, F_LABB, None, 'l', 0.14)
    l2, _ = kit.text('Photograph: Carol M. Highsmith', x0, -h / 2 + 98, 14.5, F_BODY_I, None, 'l')
    l3, _ = kit.text('Library of Congress', x0, -h / 2 + 130, 14.5, F_BODY_I, None, 'l')
    ink = skia.Path()
    for p in (l1, l2, l3):
        ink.addPath(p)
    b['slip_ink'] = ink
    # the card with 9.5 cut out of it, in its own coordinates (origin where the middle of the frame is when it lies still)
    cut, _ = kit.text('9.5', 0, 150, 440.0, F_CUT, 800, 'c', 0.0)
    yrs, _ = kit.text('YEARS', 0, 296, 84.0, F_CUT, 800, 'c', 0.30)
    cut.addPath(yrs)
    b['card95'] = _card_build(cut, (-1320, -860, 1320, 860), 31)
    # the card with the title cut out of it (origin at the middle of the photograph)
    wt = 1040.0
    lines = ['WHY BUYING A HOUSE', 'IN AMERICA', 'GOT SO HARD']
    caps = [kit.fit(s, wt, F_CUT, 800, 0.03) for s in lines]
    gap = 36.0
    small = 25.0
    total = sum(caps) + gap * 2 + 46.0 + small
    y = -total / 2 - 8.0
    cut = skia.Path()
    for s, cp in zip(lines, caps):
        y += cp
        p, _ = kit.text(s, 0, y, cp, F_CUT, 800, 'c', 0.03)
        cut.addPath(p)
        y += gap
    y += 46.0 - gap + small
    p, _ = kit.text('THE EPOCH LEDGER', 0, y, small, F_CUT, 800, 'c', 0.55)
    cut.addPath(p)
    b['cardT'] = _card_build(cut, (-1200, -760, 1200, 760), 37)
    kit.built['sv'] = b
    return b


def _card_build(cut, rect, seed):
    whole = skia.Path()
    whole.addRRect(_rr(rect, 6))
    body = skia.Op(whole, cut, skia.PathOp.kDifference_PathOp)
    shade = skia.Paint(AntiAlias=True)
    shade.setShader(skia.GradientShader.MakeLinear(points=[(rect[0] * 0.6, rect[1] * 0.6), (rect[2] * 0.6, rect[3] * 0.6)], colors=[0x00000000, 0x66000000]))
    return {'body': body, 'cut': cut, 'rect': rect, 'shade': shade,
            'dust': _dust(seed, rect, 150, 16, big=1.6, tone=0.42, alpha=(0.10, 0.34))}


def _card_mat(origin, d, deg, pivot):
    m = skia.Matrix()
    m.setRotate(deg, pivot[0], pivot[1])
    m.postTranslate(origin[0] + d[0], origin[1] + d[1])
    return m


def _card_draw(kit, card, cam, cm, face):
    """Draw the card into kit.sK. face: with its fibres, cut edges and dust; otherwise only where it is (white).

    The card has thickness. Its upper surface is nearer the lens than the film it lies on, so it is drawn a little
    larger about the axis of the lens; between the upper edge of a cut and its lower edge the far wall of the cut
    shows, lit from below."""
    M = kit.mat(*cam)
    low = skia.Matrix.Concat(M, cm)
    up = skia.Matrix()
    up.setScale(1.0 + CARD_RISE, 1.0 + CARD_RISE, cam[0], cam[1])
    top = skia.Matrix.Concat(M, skia.Matrix.Concat(up, cm))
    c = kit.sK.getCanvas()
    c.resetMatrix()
    c.clear(skia.Color4f(0, 0, 0, 0))
    c.setMatrix(top)
    white = skia.Color4f(1, 1, 1, 1)
    c.drawRRect(_rr(card['rect'], 6), kit.card_paint() if face else _fill(white))
    if face:
        c.drawRRect(_rr(card['rect'], 6), card['shade'])
        c.drawPicture(card['dust'])
        c.drawPath(card['cut'], _stroke(_c4(0.070, 0.062, 0.050, 0.85), 2.0))      # the upper edge of the cut catches the light
    c.drawPath(card['cut'], _fill(white, skia.BlendMode.kClear))
    c.save()
    c.setMatrix(low)
    c.clipPath(card['cut'], skia.ClipOp.kDifference, True)
    c.setMatrix(top)
    c.drawPath(card['cut'], _fill(_c4(*CARD_WALL) if face else white))               # the wall of the cut
    c.restore()
    return kit.sK.toarray(colorType=skia.kRGBA_8888_ColorType)


def _card(kit, card, cam, mats, travel):
    """(A, K): how much of each pixel the card covers, averaged over the open shutter (mats: where the card is at
    each instant), and the light from above it gives back, premultiplied."""
    sharp = clamp(1.0 - (travel - 1.0) / 7.0)
    if len(mats) == 1:
        a = _card_draw(kit, card, cam, mats[0], True)
        return a[..., 3].astype(np.float32) * np.float32(1 / 255.0), _SRGB[a[..., :3]]
    acc = None
    for cm in mats:
        a = _card_draw(kit, card, cam, cm, False)[..., 3]
        acc = a.astype(np.float32) if acc is None else acc + a
    acc *= np.float32(1.0 / (255.0 * len(mats)))
    K = acc[..., None] * (np.asarray(CARD_MEAN, np.float32) * np.float32(1 - sharp))
    if sharp > 0:
        K += _SRGB[_card_draw(kit, card, cam, mats[len(mats) // 2], True)[..., :3]] * np.float32(sharp)
    return acc, K


def _sv_table(kit, cam, slip=True, t=None):
    """The Springville transparency on the glass, without the card. Returns (through, back) in linear light."""
    b = _sv_build(kit)
    M = kit.mat(*cam)
    ph = _photo(P_SPRINGVILLE, SV_NUMBER if SV_SOFTEN_NUMBER else None)
    z = kit.k * cam[2]
    sx, sy, sw, sh, sdeg = SV_SLIP
    srect = skia.Rect.MakeLTRB(-sw / 2, -sh / 2, sw / 2, sh / 2)

    c = kit.sT.getCanvas()
    c.resetMatrix()
    c.clear(skia.ColorWHITE)
    c.setMatrix(M)
    c.drawPaint(kit.glass)
    c.drawRRect(_rr(SV_FILM, 9), _fill(_c4(0.026, 0.020, 0.015)))                 # the rebate: film at its densest
    c.save()
    c.clipRRect(_rr(SV_PH, 4), skia.ClipOp.kIntersect, True)
    ph.draw(c, skia.Rect.MakeLTRB(*SV_PH), z)
    c.restore()
    c.drawPicture(b['dust'])
    if slip:
        c.save()
        c.translate(sx, sy)
        c.rotate(sdeg)
        c.drawRect(srect.makeOffset(5, 8), _soft(skia.Color4f(0, 0, 0, 0.42), 9.0))
        c.drawRect(srect, kit.paper((_e(0.105), _e(0.085), _e(0.055)), 300, None, 0.5))
        c.drawPath(b['slip_ink'], _fill(skia.Color4f(0, 0, 0, 0.8)))
        c.restore()
    if t is not None:
        _tag_draw(kit, c, t, True)
    T = _read(kit.sT)

    c = kit.sC.getCanvas()
    c.resetMatrix()
    c.clear(skia.ColorBLACK)
    c.setMatrix(M)
    c.drawRRect(_rr(SV_FILM, 9), _fill(_c4(0.010, 0.010, 0.011)))                 # the film's own sheen
    c.drawRRect(_rr(SV_FILM, 9), _stroke(_c4(0.09, 0.085, 0.08, 0.9), 1.1))       # its cut edge
    if slip:
        c.save()
        c.translate(sx, sy)
        c.rotate(sdeg)
        c.drawRect(srect, kit.paper((rd.CARD[0] / 255.0, rd.CARD[1] / 255.0, rd.CARD[2] / 255.0), 300, None, 0.42))
        c.drawLine(-sw / 2 + 24, -sh / 2 + 62, sw / 2 - 24, -sh / 2 + 62, _stroke(_b4(rd.RULE_RED, 0.55), 0.9))
        c.drawPath(b['slip_ink'], _fill(_b4((36, 34, 33), 0.94)))
        c.restore()
    _draw_over_glass(kit, c, 'sv', (0.0, -100.0, 2300.0, 1200.0), PRINTS_SV)
    if t is not None:
        _tag_draw(kit, c, t, False)
    C = _read(kit.sC)
    return T, C


def _compose(kit, T, C, cam, lamp_at, lamp_rgb, amb_rgb, A=None, K=None):
    """lamp x fall-off x what the table lets through, plus what the light from above gives back."""
    fall = _fall(kit, cam, lamp_at[:2], lamp_at[2])
    if A is not None:
        keep = 1.0 - A
        fall *= keep
    L = T * (fall[..., None] * np.asarray(lamp_rgb, np.float32))
    if A is not None:
        C = C * keep[..., None]
        if K is not None:
            C += K
    L += C * np.asarray(amb_rgb, np.float32)
    return L


def _lamp_drive(t):
    return _keys(t * FPS, _LAMP_ON)


def _lamp_geo(t):
    """Where the card and the camera are in the lamp shot."""
    e = ss((t - 1.75) / 1.05)                                  # the card is drawn off, up and to the left
    up = clamp((t - 2.60) / 2.30)
    ez = up * up * up * (up * (up * 6 - 15) + 10)              # the push eases in and settles on the door by 4.9 s
    s = math.exp(ez * math.log(SV_END))
    door = _sv_door()
    ox, oy = (door[0] - 960.0) * (1 - ez), (door[1] - 540.0) * (1 - ez)
    dr = ss((t - 4.55) / 4.30)                                 # then drifts right and in, to hold the house and the tag
    cam = (door[0] - ox / s + 58.0 * dr, door[1] - oy / s - 6.0 * dr, s * (1.0 + 0.08 * dr))
    return e, ez, cam


def _lamp_card_mat(e):
    return _card_mat((960.0, 540.0), (-2500.0 * e, -1650.0 * e), -6.5 * e, (-1200.0, -760.0))


def _shot_lamp(kit, t, tn):
    v = _lamp_drive(tn)
    if v <= 0:
        return np.zeros((kit.H, kit.W, 3), np.float32)
    if 0.70 < tn < 4.25:                                       # a steady lamp is never quite steady
        v *= 1.0 + 0.007 * math.sin(2 * math.pi * 7.3 * tn) + 0.004 * math.sin(2 * math.pi * 19.7 * tn + 0.6)
    b = _sv_build(kit)
    e, ez, cam = _lamp_geo(t)
    g = lerp(G_CARD, G_OPEN, ramp(t, 1.95, 2.65)) * lerp(1.0, 1.10, ez)
    card = b['card95']
    tagt = t if t >= TAG_IN[0] - 0.01 else None
    key = ('lamp', round(e, 7), tuple(round(x, 6) for x in cam), tagt)
    if kit.memo.get('key') != key:
        T, C = _sv_table(kit, cam, t=tagt)
        A = K = None
        if e < 0.9995:
            e2 = ss((t + SHUTTER - 1.75) / 1.05)
            travel = math.hypot(2500.0, 1650.0) * abs(e2 - e) * kit.k * cam[2]          # pixels while the shutter is open
            n = int(clamp(math.ceil(travel / 1.2), 1, 96))
            A, K = _card(kit, card, cam, [_lamp_card_mat(lerp(e, e2, (j + 0.5) / n)) for j in range(n)] if n > 1 else [_lamp_card_mat(e)], travel)
        fall = _fall(kit, cam, SV_LAMP[:2], SV_LAMP[2])
        keep = None
        if A is not None:
            keep = 1.0 - A
            fall *= keep
            C *= keep[..., None]
            C += K
        skey = tuple(round(x, 3) for x in cam)
        if kit.memo.get('skey') == skey and keep is None and tagt is None:
            S = kit.memo['S']
        else:
            S = _sheen(kit, cam, C, keep)
        T *= fall[..., None]
        kit.memo = {'key': key, 'T': T, 'C': C, 'S': S, 'skey': skey}
    m = kit.memo
    L = m['T'] * (_lamp_rgb(rd.TABLE_GLOW_LIN, v) * np.float32(g))
    L += m['C'] * (np.asarray(AMB, np.float32) * np.float32(0.40 * g * min(1.0, v)))
    L += m['S'] * np.float32(g * min(1.0, v))
    if tagt is not None:
        gl = _slice_glow(kit, t)
        if gl is not None:
            L += gl * np.float32(g * min(1.0, v))
        A, K = _tag_occluders(kit, cam, t)
        if A is not None:
            L *= (1.0 - A)[..., None]
            L += K * np.float32(g)
    return L



# ---- the price tag, the scissors and the stamp (lamp shot, 4.45 to 8.83 s) ----------------------------------------
TAG_AT = (1046.0, 596.0, -6.0)               # where the tag settles: centre in table units, turn in degrees
TAG_W, TAG_H = 230.0, 112.0                  # one fifth of it is 46 units
TAG_IN = (4.52, 5.12)                        # slides in on "Just to save"
SNIP = 5.86                                  # the blades meet: "down" is 5.71, "payment" 6.05
SLICE_OFF = (6.00, 6.62)                     # the slice is drawn a little away from the tag
STAMP = (7.24, 7.53, 7.76, 8.10)             # down, contact on "model," (7.55), lift, gone
GOLD_LIN = (1.00, 0.66, 0.26)


def _tag_build(kit):
    if 'tag' in kit.built:
        return kit.built['tag']
    b = {}
    w, h = TAG_W, TAG_H
    x0, x1, y0, y1 = -w / 2, w / 2, -h / 2, h / 2
    xc = x1 - w / 5                                                     # the cut: one fifth from the right end
    body = skia.Path()
    for i, (x, y) in enumerate([(x0 + 24, y0), (xc, y0), (xc, y1), (x0 + 24, y1), (x0, y1 - 24), (x0, y0 + 24)]):
        body.moveTo(x, y) if i == 0 else body.lineTo(x, y)
    body.close()
    hole = skia.Path()
    hole.addCircle(x0 + 19, 0, 6.5)
    b['body'] = skia.Op(body, hole, skia.PathOp.kDifference_PathOp)
    sl = skia.Path()
    sl.addRect(skia.Rect.MakeLTRB(xc, y0, x1, y1))
    b['slice'] = sl
    b['xc'] = xc
    cap = 26.0
    b['price'], _ = kit.text('PRICE', (x0 + 40 + xc) / 2 + 14, -8.0, cap, F_CUT, 800, 'c', 0.12)
    house = skia.Path()                                                 # a small house printed beside the word
    hx, hy = x0 + 52, -19.0
    for i, (x, y) in enumerate([(hx - 13, hy + 12), (hx - 13, hy - 2), (hx, hy - 14), (hx + 13, hy - 2), (hx + 13, hy + 12)]):
        house.moveTo(x, y) if i == 0 else house.lineTo(x, y)
    house.close()
    b['house'] = house
    # the slice is a ticket stub: its words run up its length
    lab, lw = kit.text('DOWN PAYMENT', 0, 0, min(10.0, kit.fit('DOWN PAYMENT', TAG_H - 18, F_LABB, None, 0.16)), F_LABB, None, 'c', 0.16)
    m = skia.Matrix()
    m.setRotate(-90)
    m.postTranslate((xc + x1) / 2 + 4.0, 0)
    stub = skia.Path()
    lab.transform(m, stub)
    b['stub'] = stub
    st, _ = kit.text('MODEL', 0, 12.0, 30.0, F_CUT, 800, 'c', 0.16)
    b['stamp_word'] = st
    frame = skia.Path()
    frame.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-62, -24, 62, 24), 5, 5))
    inner = skia.Path()
    inner.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-57.5, -19.5, 57.5, 19.5), 3, 3))
    b['stamp_frame'] = skia.Op(frame, inner, skia.PathOp.kDifference_PathOp)
    rng = np.random.default_rng(12)                                     # ink that did not take: a stamp is never even
    spots = skia.Path()
    for _ in range(70):
        spots.addCircle(float(rng.uniform(-62, 62)), float(rng.uniform(-24, 24)), float(rng.uniform(0.6, 2.6)))
    b['stamp_gaps'] = spots
    # the string, lying on the glass from the hole
    string = skia.Path()
    string.moveTo(x0 + 19, 0)
    string.cubicTo(x0 - 30, -10, x0 - 50, 40, x0 - 110, 22)
    string.cubicTo(x0 - 150, 10, x0 - 170, 60, x0 - 230, 70)
    b['string'] = string
    kit.built['tag'] = b
    return b


def _tag_pose(t):
    """(x, y, degrees) of the tag; None before it arrives."""
    if t < TAG_IN[0]:
        return None
    u = eout(clamp((t - TAG_IN[0]) / (TAG_IN[1] - TAG_IN[0])), 3.2)
    x, y, d = TAG_AT
    return x + 560.0 * (1 - u), y - 60.0 * (1 - u), d - 9.0 * (1 - u)


def _slice_pose(t):
    """Offset and turn of the slice from where it was cut."""
    u = eout(clamp((t - SLICE_OFF[0]) / (SLICE_OFF[1] - SLICE_OFF[0])), 2.6)
    return 28.0 * u, 8.0 * u, 9.0 * u


def _tag_draw(kit, c, t, through):
    """Draw the tag on the glass into the current canvas (table units already set)."""
    pose = _tag_pose(t)
    if pose is None:
        return
    b = _tag_build(kit)
    x, y, d = pose
    if through:
        stock = (_e(0.110), _e(0.090), _e(0.060))
        ink = _fill(skia.Color4f(0, 0, 0, 0.82))
    else:
        stock = (rd.LEDGER[0] / 255.0, rd.LEDGER[1] / 255.0, rd.LEDGER[2] / 255.0)
        ink = _fill(_b4(rd.GRAPHITE, 0.95))
    lift = 0.0 if t >= TAG_IN[1] else 6.0 * (1.0 - eout(clamp((t - TAG_IN[0]) / (TAG_IN[1] - TAG_IN[0])), 3.2))
    c.save()
    c.translate(x, y)
    c.rotate(d)
    c.drawPath(b['string'], _stroke(skia.Color4f(0, 0, 0, 0.55) if through else _b4((150, 128, 96), 0.9), 1.6))
    # the body: card stock, its cut edges glowing against the lamp, the far end lifting a little
    craft.paper(c, kit, b['body'], through, stock, unit=UNIT * 0.7, tile=300, grain=0.5, seed=3, curl=((-1.0, -0.3), 0.7),
                shadow=0.46, lift=lift)
    c.drawPath(b['price'], ink)
    c.drawPath(b['house'], ink)
    dash = _stroke(skia.Color4f(0, 0, 0, 0.55) if through else _b4(rd.GRAPHITE, 0.55), 1.1)
    dash.setPathEffect(skia.DashPathEffect.Make([4.0, 4.0], 0))
    for i in range(1, 4):                                               # the fifths, so the slice reads as one of five
        xi = -TAG_W / 2 + TAG_W * i / 5
        c.drawLine(xi, -TAG_H / 2 + 6, xi, TAG_H / 2 - 6, dash)
    # the stamp's ink: broken where the rubber did not take, heavier on the side pressed harder
    if t >= STAMP[1]:
        c.save()
        c.translate(-14.0, 30.0)
        c.rotate(-5.0)
        c.scale(0.86, 0.86)
        inkc = skia.Color4f(0.34, 0.02, 0.0, 0.92) if through else _b4(rd.VERMILION, 0.92)
        craft.impression(c, [b['stamp_frame'], b['stamp_word']], inkc, seed=5, pressure=0.80, bounds=(-62, -24, 62, 24), double=0.9)
        c.restore()
    # the stamp's shadow from the light above, closing in on the tag as it comes down (the back pass only)
    if not through and STAMP[0] <= t < STAMP[3]:
        h = _stamp_height(t)
        c.save()
        c.translate(-14.0 + 0.30 * _stamp_drift(h)[0] - 40.0 * h, 30.0 + 0.30 * _stamp_drift(h)[1] + 30.0 * h)
        c.rotate(-5.0)
        r = skia.Rect.MakeLTRB(-60, -26, 60, 26)
        c.drawRRect(skia.RRect.MakeRectXY(r, 8, 8), _soft(skia.Color4f(0, 0, 0, 0.62 * (1.0 - h) ** 1.5), 3.0 + 30.0 * h))
        c.restore()
    # the slice: still part of the tag until the blades meet, then drawn away
    ox, oy, od = _slice_pose(t) if t >= SNIP else (0.0, 0.0, 0.0)
    c.save()
    pv = (b['xc'], TAG_H / 2)
    c.translate(pv[0] + ox, pv[1] + oy)
    c.rotate(od)
    c.translate(-pv[0], -pv[1])
    craft.paper(c, kit, b['slice'], through, stock, unit=UNIT * 0.7, tile=300, grain=0.5, seed=4,
                curl=((1.0, 0.6), 0.9) if t >= SNIP else None, shadow=0.46, lift=lift + (3.0 * ramp(t, SNIP, SNIP + 0.3) if t >= SNIP else 0.0),
                edge=1.0 if t < SNIP else 1.6)
    c.drawPath(b['stub'], ink)
    if t < SNIP:
        cut = _stroke(skia.Color4f(0, 0, 0, 0.6) if through else _b4(rd.GRAPHITE, 0.7), 1.2)
        cut.setPathEffect(skia.DashPathEffect.Make([4.0, 4.0], 0))
        c.drawLine(b['xc'], -TAG_H / 2 + 6, b['xc'], TAG_H / 2 - 6, cut)
    c.restore()
    c.restore()


def _slice_glow(kit, t):
    """The cut edges of the slice catch the lamp: a thin gold line, then a soft halo (linear light, or None)."""
    if t < SNIP:
        return None
    pose = _tag_pose(t)
    b = _tag_build(kit)
    g = ramp(t, SNIP, SNIP + 0.25) * (0.75 + 0.25 * math.exp(-max(0.0, t - SNIP - 0.25) / 0.6))
    x, y, d = pose
    ox, oy, od = _slice_pose(t)
    e_, ez_, cam = _lamp_geo(t)
    c = kit.sK.getCanvas()
    c.resetMatrix()
    c.clear(skia.Color4f(0, 0, 0, 1))
    c.setMatrix(kit.mat(*cam))
    c.translate(x, y)
    c.rotate(d)
    pv = (b['xc'], TAG_H / 2)
    c.translate(pv[0] + ox, pv[1] + oy)
    c.rotate(od)
    c.translate(-pv[0], -pv[1])
    c.drawPath(b['slice'], _stroke(skia.Color4f(1, 1, 1, 1), 2.2))
    halo = _stroke(skia.Color4f(1, 1, 1, 0.55), 7.0)
    halo.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 9.0))
    c.drawPath(b['slice'], halo)
    m = _SRGB[kit.sK.toarray(colorType=skia.kRGBA_8888_ColorType)[..., 0]]
    return m[..., None] * (np.asarray(GOLD_LIN, np.float32) * np.float32(1.6 * g))


def _scissors_path():
    """Scissors seen from above, pivot at the origin, blades pointing up (-y), handles down. Returns (blade, blade, handles)
    as functions of the opening angle."""
    blade = skia.Path()
    for i, (x, y) in enumerate([(-1.0, 14.0), (8.0, 10.0), (7.5, -40.0), (3.0, -118.0), (-1.5, -116.0), (-4.0, -40.0)]):
        blade.moveTo(x, y) if i == 0 else blade.lineTo(x, y)
    blade.close()
    handle = skia.Path()
    handle.moveTo(-3.0, 8.0)
    handle.lineTo(4.0, 8.0)
    handle.lineTo(10.0, 46.0)
    handle.lineTo(2.0, 48.0)
    handle.close()
    ring = skia.Path()
    ring.addOval(skia.Rect.MakeLTRB(-6.0, 44.0, 34.0, 92.0))
    hole = skia.Path()
    hole.addOval(skia.Rect.MakeLTRB(2.0, 52.0, 26.0, 84.0))
    ring = skia.Op(ring, hole, skia.PathOp.kDifference_PathOp)
    half = skia.Op(handle, ring, skia.PathOp.kUnion_PathOp)
    return blade, half


def _scissors_state(t):
    """None, or (pivot x, y in tag units, half-opening in degrees, blur in table units, scale)."""
    a, b = 5.22, 6.60
    if t < a or t > b:
        return None
    come = eout(clamp((t - a) / 0.38), 2.4)
    go = ein(clamp((t - 6.08) / 0.52), 2.2)
    open_ = 15.0 * clamp((t - 5.30) / 0.25) * (1 - clamp((t - (SNIP - 0.10)) / 0.10))
    if t > SNIP + 0.12:
        open_ = 6.0 * clamp((t - SNIP - 0.12) / 0.2)                   # they relax a little as they leave
    px = TAG_W / 2 - TAG_W / 5 + 2.0 + 190.0 * (1 - come) + 140.0 * go
    py = TAG_H / 2 + 58.0 + 260.0 * (1 - come) + 220.0 * go - 46.0 * ss(clamp((t - 5.55) / 0.31)) * (1 - go)   # pushed up into the tag as they close
    return px, py, open_, 3.0 + 6.0 * (1 - come) + 6.0 * go, 1.28


def _occluder(kit, cam, draw, blur):
    """Coverage of a dark object held above the glass, soft because it is near the lens. Returns (A, K)."""
    c = kit.sK.getCanvas()
    c.resetMatrix()
    c.clear(skia.Color4f(0, 0, 0, 0))
    c.setMatrix(kit.mat(*cam))
    p = _fill(skia.Color4f(1, 1, 1, 1))
    if blur > 0.3:
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    draw(c, p)
    a = kit.sK.toarray(colorType=skia.kRGBA_8888_ColorType)[..., 3].astype(np.float32) * np.float32(1 / 255.0)
    K = a[..., None] * np.asarray((0.010, 0.009, 0.008), np.float32)
    return a, K


def _stamp_height(t):
    """Height of the stamp above the paper, 1 = high (out of frame), 0 = on the paper."""
    d_, c_, l_, g_ = STAMP
    if t < c_:
        return 1.0 - eout((t - d_) / (c_ - d_), 2.0)
    if t < l_:
        return 0.0
    return ein((t - l_) / (g_ - l_), 1.8)


def _stamp_drift(h):
    return 430.0 * h ** 1.4, -330.0 * h ** 1.4            # in from beyond the top right of the frame, and back out


def _overhead_light(kit, cam, lamp=1.0):
    """The room above the overhead table, for things held over it: the skylight, a dim room, the lamp's glass below."""
    glow = np.asarray(rd.TABLE_GLOW_LIN, np.float32) * np.float32(0.9 * lamp)
    env = craft.Env((-4000.0, -4000.0, 6000.0, 5000.0), lambda X, Y: np.tile(glow, (len(X), 1)), unit=UNIT, window=0.35,
                    room=(0.006, 0.005, 0.004), win_at=SKY)
    return craft.Light(env, key_dir=(0.55, -0.10, 0.83), key_rgb=(0.10, 0.085, 0.07), room=(0.008, 0.007, 0.006))


def _layer_read(kit, sigma=0.0):
    """(A, K) of what was drawn into kit.sK, defocused by a gaussian of sigma pixels (only around what is there)."""
    K, A = craft.read_lin(kit.sK)
    if sigma > 0.4:
        ys, xs = np.nonzero(A > 0.002)
        if len(xs):
            m = int(3 * sigma + 2)
            y0, y1 = max(0, ys.min() - m), min(kit.H, ys.max() + m + 1)
            x0, x1 = max(0, xs.min() - m), min(kit.W, xs.max() + m + 1)
            A[y0:y1, x0:x1] = craft._gblur(A[y0:y1, x0:x1], sigma, wrap=False)
            for i in range(3):
                K[y0:y1, x0:x1, i] = craft._gblur(np.ascontiguousarray(K[y0:y1, x0:x1, i]), sigma, wrap=False)
    return A, K


def _scissors_layer(kit, cam, pose, sc):
    """Steel blades with a sheen that runs along them as they close, a pivot screw, black lacquered bows; soft because
    they are near the lens. Returns (A, K) in linear light."""
    px, py, op, bl, sz = sc
    blade, half = _scissors_path()
    z = kit.k * cam[2]
    c = kit.sK.getCanvas()
    c.resetMatrix()
    c.clear(skia.Color4f(0, 0, 0, 0))
    sig = bl * z * sz
    c.save()
    c.setMatrix(kit.mat(*cam))
    c.translate(pose[0], pose[1])
    c.rotate(pose[2])
    c.translate(px, py)
    c.scale(sz, sz)
    dark, mid = _c4(0.020, 0.021, 0.024), _c4(0.075, 0.078, 0.085)
    edge = []
    for sgn in (-1, 1):
        c.save()
        c.rotate(sgn * op)
        if sgn > 0:
            c.scale(-1, 1)
        ph = 0.52 + 0.30 * math.sin(math.radians(op) * 7.0 + (1.1 if sgn > 0 else 0.0))      # the sheen slides as the blade turns
        hi = _c4(0.55, 0.57, 0.62) if sgn < 0 else _c4(0.34, 0.35, 0.38)
        g = skia.Paint(AntiAlias=True)
        g.setShader(skia.GradientShader.MakeLinear([(-5.0, -60.0), (9.0, -50.0)], [dark, mid, hi, mid, dark],
                                                   [0.0, max(0.05, ph - 0.24), ph, min(0.95, ph + 0.16), 1.0]))
        c.drawPath(blade, g)
        bev = skia.Path()                                                            # the ground bevel of the cutting edge
        bev.moveTo(-1.2, 12.0)
        bev.lineTo(-3.6, -40.0)
        bev.lineTo(-1.2, -114.0)
        c.drawPath(bev, _stroke(_c4(0.30, 0.31, 0.34, 0.9), 0.9))
        c.drawPath(half, _fill(_c4(0.010, 0.009, 0.009)))                          # the bow, black lacquer
        hl = _stroke(_c4(0.16, 0.15, 0.14, 0.8), 1.6)
        hl.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 0.8))
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(-10, 40, 14, 96))
        c.drawOval(skia.Rect.MakeLTRB(-4.0, 46.0, 32.0, 90.0), hl)
        c.restore()
        c.restore()
    c.drawCircle(0, 0, 5.2, _fill(_c4(0.20, 0.20, 0.22)))                          # the pivot screw
    c.drawCircle(-0.8, -0.9, 3.2, _fill(_c4(0.42, 0.43, 0.46, 0.8)))
    c.save()
    c.rotate(35.0)
    c.drawRect(skia.Rect.MakeLTRB(-4.6, -0.6, 4.6, 0.6), _fill(_c4(0.01, 0.01, 0.01)))
    c.restore()
    c.restore()
    return _layer_read(kit, sig)


def _stamp_layer(kit, cam, pose, t):
    """The rubber stamp seen from straight above: walnut handle, brass ferrule, maple block, in perspective as it
    comes down out of the lens and goes back. Returns (A, K) in linear light."""
    h = _stamp_height(t)
    dx, dy = _stamp_drift(h)
    lx, ly = -14.0 + dx, 30.0 + dy
    a = math.radians(pose[2])
    wx = pose[0] + lx * math.cos(a) - ly * math.sin(a)
    wy = pose[1] + lx * math.sin(a) + ly * math.cos(a)
    z = kit.k * cam[2]
    ocam = craft.Cam.overhead(kit.W, kit.H, cam[0], cam[1], z)
    it = craft.stamp_item(ocam, wx, wy, 255.0 * h, deg=pose[2] - 5.0, scale=1.0)
    c = kit.sK.getCanvas()
    c.resetMatrix()
    c.clear(skia.Color4f(0, 0, 0, 0))
    it.draw(c, ocam, _overhead_light(kit, ocam))
    return _layer_read(kit, (0.6 + 8.0 * h) * z)


def _tag_occluders(kit, cam, t):
    """The scissors and the stamp over the tag, as one (A, K) in linear light, or (None, None)."""
    out = []
    pose = _tag_pose(t)
    sc = _scissors_state(t)
    if sc is not None and pose is not None:
        out.append(_scissors_layer(kit, cam, pose, sc))
    if pose is not None and STAMP[0] <= t < STAMP[3]:
        out.append(_stamp_layer(kit, cam, pose, t))
    if not out:
        return None, None
    A, K = out[0]
    for a, k_ in out[1:]:
        K = K * (1 - a[..., None]) + k_
        A = 1 - (1 - A) * (1 - a)
    return A, K

# ---- title ----------------------------------------------------------------------------------------------------
T_CAM0, T_CAM1 = 1.18, 1.25                  # a slow push through the title
T_SETTLE = 61.30


def _title_geo(t):
    a, b = SHOTS['title']
    u = clamp((t - a) / (b - a))
    s = T_CAM0 * (T_CAM1 / T_CAM0) ** u
    mid = ((SV_PH[0] + SV_PH[2]) / 2, (SV_PH[1] + SV_PH[3]) / 2)
    e = (1.0 - clamp((t - a) / (T_SETTLE - a))) ** 2.6           # how far the card still is from where it settles
    pan = Q_PAN * ss((t - Q_TILT[0]) / (Q_TILT[1] - Q_TILT[0]))    # the camera tilts down to the question
    return e, (mid[0], mid[1] + pan, s), mid


Q_IN = (61.55, 62.10)                        # the question card is laid on the title card
Q_TILT = (61.70, 62.55)
Q_PAN = 320.0
Q_AT = (60.0, 470.0, -2.5)                   # its centre relative to the middle of the photograph, and its turn
Q_W, Q_H = 700.0, 236.0
QUESTION = ('CHAPTER ONE', 'How do you measure', '\u201charder\u201d?')


def _question_layer(kit, cam, t, mid):
    """(A, K) of the chapter card: a white index card under the dim light from above, or (None, None)."""
    if t < Q_IN[0]:
        return None, None
    b = kit.built.setdefault('q', {})
    if 'ink' not in b:
        x0, y0 = -Q_W / 2, -Q_H / 2
        l1, _ = kit.text(QUESTION[0], 0, y0 + 50, 15.0, F_LABB, None, 'c', 0.34)
        l2, _ = kit.text(QUESTION[1], 0, y0 + 126, 40.0, F_FIG, None, 'c')
        l3, _ = kit.text(QUESTION[2], 0, y0 + 190, 40.0, F_FIG, None, 'c')
        b['head'] = l1
        ink = skia.Path()
        ink.addPath(l2)
        ink.addPath(l3)
        b['ink'] = ink
    u = eout(clamp((t - Q_IN[0]) / (Q_IN[1] - Q_IN[0])), 3.0)
    x = mid[0] + Q_AT[0] + 900.0 * (1 - u)
    y = mid[1] + Q_AT[1] + 120.0 * (1 - u)
    d = Q_AT[2] + 8.0 * (1 - u)
    c = kit.sK.getCanvas()
    c.resetMatrix()
    c.clear(skia.Color4f(0, 0, 0, 0))
    c.setMatrix(kit.mat(*cam))
    c.translate(x, y)
    c.rotate(d)
    r = skia.Rect.MakeLTRB(-Q_W / 2, -Q_H / 2, Q_W / 2, Q_H / 2)
    c.drawRect(r.makeOffset(7, 10), _soft(skia.Color4f(0, 0, 0, 0.55), 12.0))
    craft.paper(c, kit, craft.rect_path(r.left(), r.top(), r.right(), r.bottom()), False, (rd.CARD[0] / 255.0, rd.CARD[1] / 255.0, rd.CARD[2] / 255.0),
                unit=UNIT * 0.7, tile=300, grain=0.4, seed=8, curl=((1.0, -1.0), 0.6), shadow=0.0)
    c.drawLine(-Q_W / 2 + 30, -Q_H / 2 + 70, Q_W / 2 - 30, -Q_H / 2 + 70, _stroke(_b4(rd.RULE_RED, 0.6), 1.4))
    for i in range(1, 3):
        yy = -Q_H / 2 + 70 + i * 64
        c.drawLine(-Q_W / 2 + 30, yy + 6, Q_W / 2 - 30, yy + 6, _stroke(_b4(rd.RULE_BLUE, 0.35), 1.0))
    c.drawPath(b['head'], _fill(_b4(rd.RULE_RED, 0.95)))
    c.drawPath(b['ink'], _fill(_b4((34, 32, 30), 0.96)))
    a = kit.sK.toarray(colorType=skia.kRGBA_8888_ColorType)
    A = a[..., 3].astype(np.float32) * np.float32(1 / 255.0)
    st = np.clip(a[..., :3].astype(np.float32) / np.maximum(A[..., None], 1e-4), 0, 255).astype(np.uint8)
    K = _SRGB[st] * A[..., None]
    return A, K


def _title_card_mat(e, mid):
    return _card_mat(mid, (-2150.0 * e, -1330.0 * e), -6.0 * e, (-1100.0, -700.0))


def _shot_title(kit, t, tn):
    b = _sv_build(kit)
    a0 = SHOTS['title'][0]
    e, cam, mid = _title_geo(t)
    card = b['cardT']
    T, C = _sv_table(kit, cam)
    e2 = _title_geo(min(t + SHUTTER, SHOTS['title'][1]))[0]
    travel = math.hypot(2150.0, 1330.0) * abs(e2 - e) * kit.k * cam[2]
    n = int(clamp(math.ceil(travel / 1.2), 1, 96))
    A, K = _card(kit, card, cam, [_title_card_mat(lerp(e, e2, (j + 0.5) / n), mid) for j in range(n)] if n > 1 else [_title_card_mat(e, mid)], travel)
    g = lerp(G_OPEN, G_CARD, ramp(t, a0 + 0.30, a0 + 1.15))
    dim = 1.0 - 0.10 * clamp(tn * FPS - 1900.0, 0.0, 4.0)        # the last four frames dim before the cut to the clock
    v = (1.0 + 0.006 * math.sin(2 * math.pi * 7.3 * tn)) * dim
    L = _compose(kit, T, C, cam, SV_LAMP, _lamp_rgb(rd.TABLE_GLOW_LIN, 1.0) * np.float32(v * g), np.asarray(AMB, np.float32) * np.float32(0.40 * g * dim), A, K)
    L += _sheen(kit, cam, C, 1.0 - A) * np.float32(g * dim)
    qa, qk = _question_layer(kit, cam, t, mid)
    if qa is not None:
        L *= (1.0 - qa)[..., None]
        L += qk * (np.asarray(AMB, np.float32) * np.float32(0.55 * g * dim))
    return L


# =====================================================================================================================
# The Heritage table: shot "heritage"
# =====================================================================================================================
HE_AP = (150.0, 40.0, 150.0 + 1000.0 * 3132.0 / 4658.0, 1040.0)      # the opening of the mount: the whole photograph
_hs = 1000.0 * 50.0 / 34.0                                           # a 50 mm mount around a 34 mm opening
_hm = ((HE_AP[0] + HE_AP[2]) / 2, (HE_AP[1] + HE_AP[3]) / 2)
HE_MOUNT = (_hm[0] - _hs / 2, _hm[1] - _hs / 2, _hm[0] + _hs / 2, _hm[1] + _hs / 2)
HE_LAMP = (_hm[0] + 30.0, _hm[1] + 40.0, 700.0)
HE_ZOOM = 1.45                                                       # the push over the shot
HE_END = (112.0, 215.0)                                              # top left of what the frame shows at the end
HE_TYPED = (1132.0, 330.0, 500.0, 172.0, -1.4)                       # the typed archive slip: centre, size, turn
HE_RATE = (1146.0, 652.0, 500.0, 404.0, 1.8)                         # the ledger slip where it settles
HE_SLIDE = (36.79, 37.50)                                            # it starts on "more than" and has settled by the figure
HE_LAMP_RGB = (1.00, 0.84, 0.62)                                     # a warm white: the photograph keeps its own colour (the pilot's amber tinted it)
HE_AMB = (1.00, 0.80, 0.58)                                          # the room is still the amber of 1981
HE_MOUNT_RGB = (0.74, 0.72, 0.68)            # the mount's card, encoded
HE_LAMP_V = 1.10
HE_AMB_V = 0.36


def _he_build(kit):
    if 'he' in kit.built:
        return kit.built['he']
    b = {}
    b['dust'] = _dust(44, (-300, -250, 2220, 1330), 150, 14, big=1.4, alpha=(0.2, 0.55))
    w, h = HE_TYPED[2], HE_TYPED[3]
    x0 = -w / 2 + 26
    l1, _ = kit.text('HERITAGE SAVINGS AND LOAN', x0, -h / 2 + 44, 13.0, F_LABB, None, 'l', 0.14)
    l2, _ = kit.text('WINCHESTER, VIRGINIA  ·  1982', x0, -h / 2 + 72, 13.0, F_LABB, None, 'l', 0.14)
    s3 = 'Photograph: John Margolies  ·  Library of Congress'
    cap3 = min(15.0, kit.fit(s3, w - 52, F_BODY_I))
    l3, _ = kit.text(s3, x0, -h / 2 + 132, cap3, F_BODY_I, None, 'l')
    ink = skia.Path()
    for p in (l1, l2, l3):
        ink.addPath(p)
    b['typed_ink'] = ink
    w, h = HE_RATE[2], HE_RATE[3]
    tx = 16.0                                                         # the type sits right of the margin rule
    cap_mt = kit.fit('more than', 372.0, F_FIG)
    b['mt'], _ = kit.text('more than', tx, -h / 2 + 62 + cap_mt, cap_mt, F_FIG, None, 'c')
    cap_14 = 150.0
    b['fig'], _ = kit.text('14%', tx, -h / 2 + 62 + cap_mt + 44 + cap_14, cap_14, F_FIG, None, 'c')
    b['lab'], _ = kit.text('AVERAGE MORTGAGE RATE, 1981', tx, h / 2 - 40, 13.5, F_LABB, None, 'c', 0.16)
    kit.built['he'] = b
    return b


def _he_geo(t):
    a, bb = SHOTS['heritage']
    u = clamp((t - a) / (bb - a))
    s = HE_ZOOM ** u
    cend = (HE_END[0] + 960.0 / HE_ZOOM, HE_END[1] + 540.0 / HE_ZOOM)
    fx, fy = (cend[0] * HE_ZOOM - 960.0) / (HE_ZOOM - 1), (cend[1] * HE_ZOOM - 540.0) / (HE_ZOOM - 1)     # the point the push closes on
    cam = (fx + (960.0 - fx) / s, fy + (540.0 - fy) / s, s)
    q = (t - HE_SLIDE[0]) / (HE_SLIDE[1] - HE_SLIDE[0])
    sl = None if q < 0 else 1.0 - eout(q, 3.0)                       # how far the slip still is from where it settles
    return cam, sl


def _he_slip_at(sl):
    x, y, w, h, deg = HE_RATE
    return x + 1010.0 * sl, y + 70.0 * sl, deg + 6.0 * sl


def _he_rate_face(kit, b, c):
    """The ledger slip with the rate, drawn in its own coordinates (origin at its middle)."""
    rw, rh = HE_RATE[2], HE_RATE[3]
    rect = skia.Rect.MakeLTRB(-rw / 2, -rh / 2, rw / 2, rh / 2)
    c.drawRect(rect, kit.paper((rd.LEDGER[0] / 255.0, rd.LEDGER[1] / 255.0, rd.LEDGER[2] / 255.0), 320, None, 0.5))
    c.save()
    c.clipRect(rect, skia.ClipOp.kIntersect, True)
    rule = _stroke(_b4(rd.RULE_BLUE, 0.30), 0.9)
    y = -rh / 2 + 31.0
    while y < rh / 2:
        c.drawLine(-rw / 2, y, rw / 2, y, rule)
        y += 31.0
    red = _stroke(_b4(rd.RULE_RED, 0.50), 1.0)
    c.drawLine(-rw / 2 + 44, -rh / 2, -rw / 2 + 44, rh / 2, red)
    c.drawLine(-rw / 2 + 49, -rh / 2, -rw / 2 + 49, rh / 2, red)
    c.restore()
    ink = _fill(_b4(rd.INK_1981))
    c.drawPath(b['mt'], ink)
    c.drawPath(b['fig'], ink)
    c.drawPath(b['lab'], _fill(_b4(rd.GRAPHITE, 0.95)))


def _he_rate_layer(kit, b, cam, sl0, sl1):
    """(A, K) for the ledger slip: how much of each pixel it covers, averaged over the open shutter (it is sl0 from
    where it settles when the shutter opens, sl1 when it closes), and the light from above it gives back."""
    M = kit.mat(*cam)
    z = kit.k * cam[2]
    travel = 1010.0 * abs(sl1 - sl0) * z
    n = int(clamp(math.ceil(travel / 1.2), 1, 96))
    A = np.zeros((kit.H, kit.W), np.float32)
    K = np.zeros((kit.H, kit.W, 3), np.float32)
    rw, rh = HE_RATE[2], HE_RATE[3]
    for j in range(n):
        x, y, deg = _he_slip_at(lerp(sl0, sl1, (j + 0.5) / n) if n > 1 else sl0)
        c = kit.sK.getCanvas()
        c.resetMatrix()
        c.clear(skia.Color4f(0, 0, 0, 0))
        c.setMatrix(M)
        c.translate(x, y)
        c.rotate(deg)
        _he_rate_face(kit, b, c)
        r = math.hypot(rw, rh) / 2 * z + 3                              # only the part of the frame the slip can be in
        px, py = kit.W / 2.0 + z * (x - cam[0]), kit.H / 2.0 + z * (y - cam[1])
        x0, x1 = int(max(0, px - r)), int(min(kit.W, px + r + 1))
        y0, y1 = int(max(0, py - r)), int(min(kit.H, py + r + 1))
        if x1 <= x0 or y1 <= y0:
            continue
        a = kit.sK.toarray(colorType=skia.kRGBA_8888_ColorType)[y0:y1, x0:x1]
        K[y0:y1, x0:x1] += _SRGB[a[..., :3]]
        A[y0:y1, x0:x1] += a[..., 3]
    K *= np.float32(1.0 / n)
    A *= np.float32(1.0 / (255.0 * n))
    return A, K, travel / z


def _shot_heritage(kit, t, tn):
    b = _he_build(kit)
    cam, sl = _he_geo(t)
    M = kit.mat(*cam)
    z = kit.k * cam[2]
    ph = _photo(P_HERITAGE)
    tx_, ty_, tw, th, tdeg = HE_TYPED
    trect = skia.Rect.MakeLTRB(-tw / 2, -th / 2, tw / 2, th / 2)
    rw, rh = HE_RATE[2], HE_RATE[3]
    rrect = skia.Rect.MakeLTRB(-rw / 2, -rh / 2, rw / 2, rh / 2)
    mod = skia.BlendMode.kModulate
    ap = _rr(HE_AP, 7)
    A = K = None
    if sl is not None:
        sl1 = _he_geo(min(t + SHUTTER, SHOTS['heritage'][1]))[1]
        A, K, smear = _he_rate_layer(kit, b, cam, sl, sl1)
        rate_at = _he_slip_at((sl + sl1) / 2)

    c = kit.sT.getCanvas()
    c.resetMatrix()
    c.clear(skia.ColorWHITE)
    c.setMatrix(M)
    c.drawPaint(kit.glass)
    c.drawPicture(b['dust'])
    c.drawRRect(_rr((HE_MOUNT[0] + 6, HE_MOUNT[1] + 9, HE_MOUNT[2] + 6, HE_MOUNT[3] + 9), 34), _soft(skia.Color4f(0, 0, 0, 0.45), 11.0))
    c.drawRRect(_rr(HE_MOUNT, 34), _fill(_c4(0.010, 0.007, 0.004)))               # card lets almost nothing through
    c.save()
    c.clipRRect(ap, skia.ClipOp.kIntersect, True)
    ph.draw(c, skia.Rect.MakeLTRB(*HE_AP), z)
    sh = _stroke(skia.Color4f(0, 0, 0, 0.55), 12.0)                               # the mount stands above the film: its edge shades it
    sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 4.0))
    c.drawRRect(ap, sh)
    c.restore()

    def slips(c, through):
        """The typed slip, and the shadow of the ledger slip (the slip itself is laid on afterwards)."""
        if sl is not None:
            c.save()
            c.translate(rate_at[0], rate_at[1])
            c.rotate(rate_at[2])
            c.drawRect(rrect.makeOffset(6, 9), _soft(skia.Color4f(0, 0, 0, (0.40 if through else 0.50) / (1.0 + smear / 60.0)), 10.0 + smear / 3.0))
            c.restore()
        c.save()
        c.translate(tx_, ty_)
        c.rotate(tdeg)
        c.drawRect(trect.makeOffset(6, 9), _soft(skia.Color4f(0, 0, 0, 0.40 if through else 0.50), 10.0))
        if through:
            c.drawRect(trect, kit.paper((_e(0.085), _e(0.068), _e(0.045)), 320, mod, 0.5))
            c.drawPath(b['typed_ink'], _fill(skia.Color4f(0, 0, 0, 0.6)))
        else:
            c.drawRect(trect, kit.paper((rd.CARD[0] / 255.0, rd.CARD[1] / 255.0, rd.CARD[2] / 255.0), 320, None, 0.42))
            c.drawLine(-tw / 2 + 26, -th / 2 + 92, tw / 2 - 26, -th / 2 + 92, _stroke(_b4(rd.RULE_RED, 0.55), 0.9))
            c.drawPath(b['typed_ink'], _fill(_b4((36, 34, 33), 0.94)))
        c.restore()

    slips(c, True)
    T = _read(kit.sT)

    c = kit.sC.getCanvas()
    c.resetMatrix()
    c.clear(skia.ColorBLACK)
    c.setMatrix(M)
    mount = skia.Path()
    mount.addRRect(_rr(HE_MOUNT, 34))
    hole = skia.Path()
    hole.addRRect(ap)
    body = skia.Op(mount, hole, skia.PathOp.kDifference_PathOp)
    c.drawPath(body, kit.paper(HE_MOUNT_RGB, 420, None, 0.22))
    seam = (HE_AP[0] - 52, HE_AP[1] - 52, HE_AP[2] + 52, HE_AP[3] + 52)           # where the two halves of the mount are pressed together
    c.drawRRect(_rr(seam, 16), _stroke(skia.Color4f(0, 0, 0, 0.22), 2.6))
    c.drawRRect(_rr((seam[0] + 1.6, seam[1] + 1.6, seam[2] + 1.6, seam[3] + 1.6), 16), _stroke(skia.Color4f(1, 1, 1, 0.16), 1.4))
    c.save()
    c.clipPath(body, skia.ClipOp.kIntersect, True)
    c.drawRRect(ap, _stroke(skia.Color4f(1, 1, 1, 0.30), 3.0))                    # the cut edge of the opening
    c.drawRRect(_rr(HE_MOUNT, 34), _stroke(skia.Color4f(1, 1, 1, 0.22), 2.4))
    c.restore()
    _draw_over_glass(kit, c, 'he', (HE_MOUNT[0] - 300.0, HE_MOUNT[1] - 300.0, HE_MOUNT[2] + 900.0, HE_MOUNT[3] + 300.0), PRINTS_HE)
    slips(c, False)
    C = _read(kit.sC)

    v = 1.0 + 0.010 * math.sin(2 * math.pi * 9.3 * tn) + 0.006 * math.sin(2 * math.pi * 23.1 * tn + 1.0)
    L = _compose(kit, T, C, cam, HE_LAMP, np.asarray(HE_LAMP_RGB, np.float32) * np.float32(HE_LAMP_V * v), np.asarray(HE_AMB, np.float32) * np.float32(HE_AMB_V), A, K)
    L += _sheen(kit, cam, C, None if A is None else 1.0 - A) * np.float32(0.8)
    return L


# =====================================================================================================================
# The interface
# =====================================================================================================================
def which(t):
    """The shot that holds film time t, or None."""
    for name, (a, b) in SHOTS.items():
        if a - 1e-6 <= t < b - 1e-6:
            return name
    return None


def _subframes(kit, name, t):
    """How many instants of the open shutter to average, from how far things travel across the frame in it."""
    if name == 'lamp':
        s0, s1 = _lamp_geo(t)[2][2], _lamp_geo(t + SHUTTER)[2][2]
        px = 960.0 * kit.k * abs(s1 / s0 - 1.0)
        return int(clamp(math.ceil(px / 4.0), 1, 4))
    return 1


def light(st, t):
    """Linear light of the frame at film time t, float32 (H, W, 3). t must lie inside one of SHOTS."""
    name = which(t)
    if name is None:
        raise ValueError('table_shots.light: %.4f s is in none of the three table shots' % t)
    kit = _kit(st)
    fn = {'lamp': _shot_lamp, 'heritage': _shot_heritage, 'title': _shot_title}[name]
    end = SHOTS[name][1] - 1e-4
    n = _subframes(kit, name, t)
    if n <= 1:
        return fn(kit, t, t)
    acc = None
    for j in range(n):
        Lj = fn(kit, min(t + SHUTTER * (j + 0.5) / n, end), t)
        if acc is None:
            acc = Lj
        else:
            acc += Lj
    acc *= np.float32(1.0 / n)
    return acc


def foot(t):
    """(tags, note, alpha) of the footer line at film time t."""
    name = which(t)
    if name == 'lamp':
        return 'RECORD', NOTE_SPRINGVILLE, float(ramp(t, 2.30, 2.75) * clamp(_lamp_drive(t) / 0.5))
    if name == 'heritage':
        return 'RECORD', NOTE_HERITAGE, 1.0
    if name == 'title':
        a = SHOTS['title'][0]
        return 'RECORD', NOTE_SPRINGVILLE, float(0.6 * (1.0 - ramp(t, a + 0.40, a + 0.90)))
    return '', '', 0.0


EVENTS = [
    (0.020, 'switch click'),
    (0.100, 'lamp blip 1 (one frame, weak, then an afterglow frame)'),
    (0.233, 'lamp blip 2 (two frames, stronger, then two afterglow frames)'),
    (0.400, 'lamp catches and comes on (full by 0.467)'),
    (0.533, 'lamp dip (two frames)'),
    (0.700, 'lamp steady; hum from here, warming until 1.5'),
    (1.750, 'card slide start (card on film, up and to the left, turning)'),
    (2.250, 'the cut numerals leave the frame'),
    (2.600, 'push to the front door starts (eases in, still moving at the cut)'),
    (2.800, 'card slide stop (the card has left the frame by about 2.65)'),
    (4.267, 'lamp stutter: dim'),
    (4.300, 'lamp stutter: back'),
    (4.333, 'lamp stutter: nearly out'),
    (4.367, 'lamp out: two black frames, then the cut at 4.433'),
    (35.200, 'cut in: amber lamp of 1981, hum'),
    (36.790, 'rate slip slide start (paper on glass, in from the right, fast then settling)'),
    (37.500, 'rate slip slide stop'),
    (38.600, 'cut out'),
    (60.400, 'cut in: table lamp; card slide start (in from up and left, fast then settling)'),
    (61.300, 'card slide stop (card settles on the film)'),
    (63.200, 'lamp dims over the last four frames'),
]
