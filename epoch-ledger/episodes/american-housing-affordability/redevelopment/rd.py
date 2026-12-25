"""Shared design tokens for the redevelopment styleframes ("The light table").

Everything here is a constant or a small finishing helper, so the skia frames and the path-traced frames agree on
colour, type and the footer line. Colours are sRGB 0..255 unless the name ends in _LIN (linear light, 0..1 and above).
"""
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, 'fonts')
PJ = '/home/user/OpenMontage/projects/american-housing-affordability/redevelopment'
OUT = os.path.join(PJ, 'styleframes')
WORK = os.path.join(PJ, 'work')
W, H = 2560, 1440

# ---- the year is carried by colour: every figure wears the colour of its year ---------------------------------------
INK_1970 = (122, 104, 20)        # olive gold, printed
INK_1981 = (190, 92, 18)         # amber, printed
INK_2025 = (10, 118, 120)        # teal, printed
INK_2020 = (96, 100, 108)        # the 2020 to 2021 window: a pale graphite, the colour of overexposure
LAMP_1970_LIN = (1.00, 0.80, 0.30)
LAMP_1981_LIN = (1.00, 0.54, 0.13)
LAMP_2025_LIN = (0.07, 0.88, 0.84)
LAMP_2020_LIN = (1.00, 0.98, 0.92)

# ---- paper stocks ---------------------------------------------------------------------------------------------------
LEDGER = (242, 232, 208)         # cream ledger paper: models are cut from it, figures are printed on it
CARD = (247, 243, 234)           # white card: pop-ups, houses
KRAFT = (176, 138, 91)
NEWS = (216, 212, 200)
BLUEPRINT = (22, 55, 107)
BLACK_CARD = (27, 25, 23)
TRACING = (236, 236, 228)        # tracing paper: estimates that did not clear the checks
RULE_BLUE = (120, 150, 178)      # ledger rulings
RULE_RED = (196, 84, 72)
VERMILION = (200, 55, 31)        # stamps
GRAPHITE = (58, 56, 54)          # pencil: working marks, assumptions
TABLE_GLOW_LIN = (1.00, 0.93, 0.82)   # the light table's own light

# ---- type -----------------------------------------------------------------------------------------------------------
F_FIGURE = os.path.join(FONTS, 'Fraunces-600.ttf')              # figures printed on paper
F_LABEL = os.path.join(FONTS, 'Inter-Medium.otf')               # labels, credits, the footer
F_LABEL_B = os.path.join(FONTS, 'Inter-SemiBold.otf')
F_BODY = os.path.join(FONTS, 'CrimsonPro-Regular.ttf')          # document text
F_BODY_I = os.path.join(FONTS, 'CrimsonPro-Italic.ttf')
F_CUT = os.path.join(FONTS, 'BigShouldersStencil-VF.ttf')       # lettering that is cut out of card, signage


def _tracked(draw, xy, text, font, fill, track):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=font, fill=fill)
        x += draw.textlength(ch, font=font) + track
    return x


def footer(im, tags, note, alpha=0.80, shade=0.34):
    """One quiet line at the foot of the frame: what kind of image this is, the qualifier and the source.

    tags: e.g. 'MODEL' or 'RECORD  ·  ILLUSTRATION'. Replaces floating chips and source boxes."""
    im = im.convert('RGB')
    w, h = im.size
    k = w / 2560.0
    band = int(150 * k)
    grad = Image.new('L', (1, band))
    for i in range(band):
        grad.putpixel((0, i), int(255 * shade * (i / (band - 1)) ** 1.6))
    dark = Image.new('RGB', (w, band), (8, 7, 6))
    im.paste(dark, (0, h - band), grad.resize((w, band)))
    ov = Image.new('RGBA', im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    fb = ImageFont.truetype(F_LABEL_B, int(25 * k))
    fm = ImageFont.truetype(F_LABEL, int(25 * k))
    col = (246, 238, 222, int(255 * alpha))
    x = _tracked(d, (int(64 * k), h - int(64 * k)), tags.upper(), fb, col, 2.6 * k)
    d.text((x + int(22 * k), h - int(64 * k)), note, font=fm, fill=(246, 238, 222, int(255 * alpha * 0.86)))
    return Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB')


def phone(im, width=412):
    """The frame as it is seen on a phone held upright: 412 px wide."""
    return im.resize((width, round(im.size[1] * width / im.size[0])), Image.LANCZOS)
