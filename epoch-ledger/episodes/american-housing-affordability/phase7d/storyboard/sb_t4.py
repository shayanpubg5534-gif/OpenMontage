"""Phase 7D storyboard frames for the revised T4 ratio passage (c5_03 to c5_03.3). Drawn frames, not renders: they fix
composition, hierarchy and wording for production. Plat palette from phase7c/anim/T4.js.
Figures: completions per 100 households added, by decade (research files; method in phase7c/anim/T4.js header):
1970s 98, 1980s 118, 1990s 117, 2000s 122, 2010s 84.
    python3 sb_t4.py OUTDIR"""
import sys, pathlib
from PIL import Image, ImageDraw, ImageFont, ImageFilter

PAPER, DIAZO, INK, RED, ORANGE, WASH = '#efe8d6', '#3f63a6', '#1e2f57', '#b3261e', '#de6a1c', '#eec46a'
F = '/usr/share/fonts/opentype/inter/Inter-{}.otf'
def font(w, s): return ImageFont.truetype(F.format(w), s)
W, H = 1920, 1080


def sheet():
    im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im)
    import random; r = random.Random(3)
    for _ in range(9000): x, y = r.randrange(W), r.randrange(H); c = r.randrange(222, 238); d.point((x, y), (c, c - 6, c - 20))
    d.rectangle([40, 40, W - 40, H - 40], outline=DIAZO, width=3)
    return im, d


def dot(d, x, y, r=7, ring=False):
    if ring: d.ellipse([x - r - 7, y - r - 7, x + r + 7, y + r + 7], outline='#8a2a20', width=3)
    d.ellipse([x - r, y - r, x + r, y + r], fill=RED, outline='#fbf3e4', width=2)


def home(d, x, y, s=14, fill=INK):
    d.polygon([(x - s * .5, y - s * .1), (x + s * .1, y - s * .1), (x + s * .1, y - s * .6), (x + s * .5, y - s * .6), (x + s * .5, y + s * .6), (x - s * .5, y + s * .6)], fill=fill)


def row(d, x0, y, n_homes, gap=15.2, hh=100, ties=True, ringgap=False, homes_fill=INK):
    for i in range(hh): dot(d, x0 + i * gap, y, 5, ring=ringgap and i >= n_homes)
    for i in range(n_homes): home(d, x0 + i * gap, y + 34, 11, homes_fill)
    if ties:
        for i in range(min(hh, n_homes)): d.line([(x0 + i * gap, y + 7), (x0 + i * gap, y + 26)], fill=DIAZO, width=2)


def frame1(out):
    """687.8 to 695: the 2010s, matched one to one: 100 households added, 84 new homes completed."""
    im, d = sheet(); x0, gap = 150, 16.2
    d.text((150, 110), 'DETAIL A · THE 2010s', font=font('ExtraBold', 44), fill='#8a2a20')
    d.text((150, 166), 'new homes completed, matched to households added', font=font('SemiBold', 40), fill=INK)
    y = 470
    for i in range(100): dot(d, x0 + i * gap, y, 6, ring=i >= 84)
    for i in range(84): home(d, x0 + i * gap, y + 50, 12)
    for i in range(84): d.line([(x0 + i * gap, y + 9), (x0 + i * gap, y + 36)], fill=DIAZO, width=2)
    d.text((150, y - 80), '100 households added', font=font('Bold', 40), fill=RED)
    d.text((150, y + 82), '84 new homes completed', font=font('Bold', 40), fill=INK)
    xa, xb = x0 + 84 * gap - 6, x0 + 99 * gap + 6
    d.line([(xa, y - 34), (xa, y - 22)], fill='#8a2a20', width=4); d.line([(xb, y - 34), (xb, y - 22)], fill='#8a2a20', width=4); d.line([(xa, y - 34), (xb, y - 34)], fill='#8a2a20', width=4)
    d.rounded_rectangle([xa - 420, y - 200, xb + 20, y - 60], 12, fill='#fbf6ec', outline='#8a2a20', width=3)
    d.text((xa - 396, y - 188), '16 per 100', font=font('ExtraBold', 56), fill='#8a2a20')
    d.text((xa - 396, y - 116), 'no new home to match', font=font('SemiBold', 40), fill=INK)
    d.text((150, 900), 'Per 100 households added, March 2010 to March 2020 · completions: Census Bureau; households: CPS HH-1', font=font('Medium', 26), fill='#5a5a5a')
    im.save(out / 'T4D_A_2010s_matched.png')


def frame2(out):
    """695 to 700.2: '...the lowest of any decade since the 1970s': the same matching, one row per decade."""
    im, d = sheet(); x0, gap = 330, 10.4
    d.text((150, 100), 'NEW HOMES COMPLETED PER 100 HOUSEHOLDS ADDED', font=font('ExtraBold', 40), fill='#8a2a20')
    rows = [('1970s', 98), ('1980s', 118), ('1990s', 117), ('2000s', 122), ('2010s', 84)]
    for k, (dec, n) in enumerate(rows):
        y = 220 + k * 150; last = k == 4; col = INK if last else '#6d7a96'
        d.text((150, y - 8), dec, font=font('Bold', 40), fill=INK if last else '#4a5570')
        for i in range(100): d.ellipse([x0 + i * gap - 3, y - 3, x0 + i * gap + 3, y + 3], fill=RED if last else '#c98b84')
        for i in range(n): home(d, x0 + i * gap, y + 30, 8, col)
        if n < 100:
            xa = x0 + n * gap - 4; d.rectangle([xa, y + 18, x0 + 99 * gap + 4, y + 42], outline='#8a2a20' if last else '#b08a84', width=3)
        d.text((x0 + max(n, 100) * gap + 30, y - 2), str(n), font=font('ExtraBold', 56 if last else 44), fill='#8a2a20' if last else '#4a5570')
    d.text((150, 975), 'Same method for every decade · households: CPS HH-1; completions: Census Bureau', font=font('Medium', 26), fill='#5a5a5a')
    im.save(out / 'T4D_B_decades.png')


def frame3(out):
    """701 to 709.4: competition shown as arithmetic, never as an observed outcome."""
    im, d = sheet(); x0, gap = 150, 16.2; y = 330
    for i in range(100): dot(d, x0 + i * gap, y, 6, ring=i >= 84)
    for i in range(84): home(d, x0 + i * gap, y + 50, 12)
    for i in range(84): d.line([(x0 + i * gap, y + 9), (x0 + i * gap, y + 36)], fill=DIAZO, width=2)
    # the 16 stay where they are: unmatched, with no destination drawn
    d.text((150, 120), '100 households added', font=font('ExtraBold', 60), fill=RED)
    d.text((150, 196), 'for every 84 new homes completed', font=font('ExtraBold', 52), fill=INK)
    bx = 150; d.rounded_rectangle([bx, 520, bx + 1010, 760], 12, fill='#fbf6ec', outline=INK, width=3)
    d.text((bx + 26, 540), 'more buyers and renters for each home', font=font('Bold', 42), fill=INK)
    d.text((bx + 26, 600), 'can push prices and rents up', font=font('SemiBold', 40), fill=INK)
    d.text((bx + 26, 664), 'a possible effect · not measured here', font=font('SemiBold', 40), fill='#6a4a3a')
    # dashed arrow: possibility, never solid
    ax = 1290
    for yy in range(760, 560, -26): d.line([(ax, yy), (ax, yy - 14)], fill='#8a2a20', width=6)
    d.polygon([(ax - 22, 560), (ax + 22, 560), (ax, 520)], fill='#8a2a20')
    d.text((ax + 40, 600), 'prices', font=font('Bold', 40), fill='#8a2a20'); d.text((ax + 40, 650), 'and rents', font=font('Bold', 40), fill='#8a2a20')
    d.text((150, 840), 'The ratio does not show where those households live.', font=font('SemiBold', 36), fill='#4a5570')
    d.text((150, 900), 'Illustration of the narrated ratio · no outcome for any household is shown', font=font('Medium', 26), fill='#5a5a5a')
    im.save(out / 'T4D_C_competition_arithmetic.png')


if __name__ == '__main__':
    out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    frame1(out); frame2(out); frame3(out); print('ok')
