"""Textures for T3, "The record under glass".

The two photographs are registered Library of Congress scans. They are only copied into a container Cycles reads
(8-bit grey PNG, same pixels): no crop, no retouching, no recolouring. The caption slips are typeset here.

    python3 t3_tex.py
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import rd

Image.MAX_IMAGE_PIXELS = None
ARCH = '/home/user/OpenMontage/projects/american-housing-affordability/phase9/arch'
OUT = '/tmp/claude-0/-home-user-OpenMontage/92250858-2334-5f2c-a5f5-e0f89b5b6510/scratchpad/fork_b'

SLIPS = {
    'slip_checkout.png': ('CHECK-OUT LINES AT A FOOD STORE', 'MAY 29, 1980',
                          'Warren K. Leffler  ·  U.S. News & World Report Collection',
                          'Library of Congress  ·  LC-DIG-ppmsca-98247'),
    'slip_volcker.png': ('PAUL VOLCKER AT THE SENATE BANKING COMMITTEE', 'FEBRUARY 16, 1983',
                         'Chick Harrity  ·  U.S. News & World Report Collection',
                         'Library of Congress  ·  LC-DIG-ppmsca-87454'),
}
PXMM = 28          # slip resolution, pixels per millimetre
SLIP_MM = (118, 21)


def tracked(d, x, y, s, font, fill, track):
    for ch in s:
        d.text((x, y), ch, font=font, fill=fill)
        x += d.textlength(ch, font=font) + track
    return x


def fit(d, s, path, size, track, width):
    while True:
        f = ImageFont.truetype(path, size)
        w = sum(d.textlength(ch, font=f) + track for ch in s)
        if w <= width or size < 10:
            return f
        size -= 1


def slip(name, head, date, l2, l3):
    w, h = SLIP_MM[0] * PXMM, SLIP_MM[1] * PXMM
    im = Image.new('RGB', (w, h), (244, 239, 226))
    d = ImageDraw.Draw(im)
    ink = (30, 28, 26)
    m = int(3.4 * PXMM)
    fd = ImageFont.truetype(rd.F_LABEL_B, int(3.3 * PXMM))
    dw = sum(d.textlength(ch, font=fd) + 0.16 * PXMM for ch in date)
    fh = fit(d, head, rd.F_LABEL_B, int(3.3 * PXMM), 0.16 * PXMM, w - 2 * m - dw - 4 * PXMM)
    tracked(d, m, int(2.4 * PXMM), head, fh, ink, 0.16 * PXMM)
    tracked(d, w - m - dw, int(2.4 * PXMM), date, fd, (150, 52, 30), 0.16 * PXMM)
    d.line([(m, int(8.2 * PXMM)), (w - m, int(8.2 * PXMM))], fill=(120, 150, 178), width=max(2, PXMM // 9))
    fb = ImageFont.truetype(rd.F_LABEL, int(3.1 * PXMM))
    d.text((m, int(9.6 * PXMM)), l2, font=fb, fill=ink)
    d.text((m, int(14.4 * PXMM)), l3, font=fb, fill=(70, 66, 62))
    im.save(os.path.join(OUT, name))


def main():
    os.makedirs(OUT, exist_ok=True)
    for src, dst in (('98247u.tif', 'film_checkout.png'), ('87454u.tif', 'film_volcker.png')):
        a = Image.open(os.path.join(ARCH, src))
        assert a.mode == 'L'
        a.save(os.path.join(OUT, dst), compress_level=3)
        b = Image.open(os.path.join(OUT, dst))
        assert b.size == a.size and b.tobytes() == a.tobytes(), 'pixels changed'
        print(dst, a.size, 'pixels identical to', src)
    for k, v in SLIPS.items():
        slip(k, *v)
        print(k)


if __name__ == '__main__':
    main()
