"""What kind of image is on screen, and where it comes from: one small tag at the top left of the frame.

Approved December 19, 2026: evidence and source labels move to the top left, so the caption owns the bottom of the
frame. The tag word (RECORD, MODEL, ILLUSTRATION) is 28 px semibold, tracked, with a short rule in its grade's
colour; the source line under it is 21 px. A soft shade in the corner keeps both readable on any picture.

    TAGS: [(from, to, tag, note)] in film seconds; each fades in and out over FADE seconds.
"""
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(os.path.dirname(HERE), 'fonts')
F_TAG = os.path.join(FONTS, 'Inter-SemiBold.otf')
F_NOTE = os.path.join(FONTS, 'Inter-Medium.otf')
FADE = 0.35
# Dec 21: in Section A (the opening and chapter 1, with its bright roofs, lit glass and blueprint) the soft dark ground
# behind a tag and the glyph halo are deeper; chapters 2 to 6, on darker tables, keep the values they were assembled with
A_END = 220.87
GRADE = {'RECORD': (236, 226, 204), 'MEASURED': (236, 226, 204), 'MODEL': (242, 198, 109), 'ILLUSTRATION': (132, 214, 204)}

SPRINGVILLE = 'Springville, Utah, 2022  ·  Carol M. Highsmith  ·  Library of Congress'
HERITAGE = 'Winchester, Virginia, 1982  ·  Library of Congress  ·  Rate: FHFA'      # the name and the photographer are on the card beside the picture
TAGS = [
    (0.45, 2.24, 'MODEL', '2025  ·  Census'),
    (2.40, 7.45, 'RECORD', SPRINGVILLE),
    (7.55, 8.80, 'MODEL', 'Not real savings: one fixed rule, applied to every year'),
    # r2 (Dec 20): no tag while cards move through the top of the frame (the crane, the cards dropping in, the yard's
    # labels going up), so its text never crosses one
    (9.10, 12.25, 'MODEL', 'Median household income: the household in the middle  ·  Census'),
    (14.45, 16.95, 'MODEL', '2025  ·  Census'),
    (18.95, 24.75, 'MODEL', 'A tenth of median household income a year, toward 20% down on the median new home  ·  Census'),
    (24.95, 35.15, 'ILLUSTRATION', 'Monthly payment on a 30-year loan with 20% down, as a share of median household income  ·  Census, FHFA'),
    (35.30, 38.55, 'RECORD', HERITAGE),
    (38.75, 54.50, 'MODEL', 'Median household: clock and payment  ·  Census, FHFA'),
    (54.70, 60.30, 'MODEL', 'The same model, for one kind of household; the people are illustrative  ·  Census'),
    (63.70, 84.70, 'MODEL', 'How the down-payment clock works'),
    # chapter 1, section A (December 19, 2026)
    (85.00, 115.75, 'MODEL', 'Median new-home price and median household income  ·  Census'),
    # r2 final check: the blueprint's FLOOR PLAN block rises through the corner as the camera pushes in (132.8 to 134.0):
    # the floor-area tag stays to "shrinking since" and the price-per-square-foot tag comes in after the push
    (116.00, 132.70, 'MEASURED', 'Median floor area of new single-family homes sold  ·  Census  ·  layouts are illustrative'),
    (134.15, 142.10, 'MEASURED', 'Median price per square foot of new homes sold, 2020 to 2025  ·  Census'),
    (142.40, 157.40, 'ILLUSTRATION', 'What a new home\u2019s price reflects'),
    # r2 final check: the stacks' heading card names the measure; the shorter note keeps clear of its corner (158.4 to 161)
    (157.70, 170.40, 'MEASURED', 'Median new-home price and income  ·  Census'),
    (170.75, 193.20, 'MODEL', 'One median full-time earner; people are illustrative  ·  Census'),
    (193.50, 203.00, 'MODEL', 'Households by number of paychecks; the people are illustrative'),
    (203.30, 217.45, 'MEASURED', 'Median new-home price in years of median household income  ·  Census'),
]

_F = {}

# Dec 22, for the user's phone-reading note: larger, brighter tags on their own dark label. Off until approved for the
# whole film; improve/ turns it on. At 412 px wide the source line is 7.3 px (the 21 px line was 4.5).
READABLE = False
# December 23: where the picture has lettering just under the corner, the kind and the source share one line (tag start times)
ONE_LINE = {9.10, 116.00, 134.15, 275.0}


def draw_readable(arr, t):
    act = active(t)
    if not act:
        return arr
    im = Image.fromarray(arr).convert('RGBA')
    k = im.size[0] / 1920.0
    one = any(a in ONE_LINE and a <= t < b for a, b, _, _ in TAGS)
    for tag, note, al in act:
        if one:
            im = _one_line(im, k, tag, note, al)
            continue
        ft, fn = _font(F_TAG, int(round(31 * k))), _font(F_TAG, int(round(34 * k)))
        x0, y0, px, py = 40 * k, 34 * k, 22 * k, 13 * k
        tr = 3.0 * k
        tw = sum(ft.getlength(ch) + tr for ch in tag) - tr
        w = max(tw + 38 * k, fn.getlength(note)) + 2 * px
        h = 100 * k
        ov = Image.new('RGBA', im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        g = GRADE.get(tag, (236, 226, 204))
        d.rounded_rectangle((x0, y0, x0 + w, y0 + h), radius=int(12 * k), fill=(9, 14, 28, int(224 * al)), outline=(246, 238, 222, int(56 * al)), width=max(1, int(1.5 * k)))
        d.rounded_rectangle((x0 + px, y0 + py + 15 * k, x0 + px + 25 * k, y0 + py + 20 * k), radius=int(2 * k), fill=g + (int(255 * al),))
        x = x0 + px + 38 * k
        for ch in tag:
            d.text((x, y0 + py - 2 * k), ch, font=ft, fill=g + (int(255 * al),))
            x += ft.getlength(ch) + tr
        d.text((x0 + px, y0 + py + 36 * k), note, font=fn, fill=(250, 247, 240, int(255 * al)))
        im = Image.alpha_composite(im, ov)
    return np.asarray(im.convert('RGB'))


def _one_line(im, k, tag, note, al):
    ft, fn = _font(F_TAG, int(round(31 * k))), _font(F_TAG, int(round(34 * k)))
    x0, y0, px, tr = 40 * k, 30 * k, 22 * k, 3.0 * k
    tw = sum(ft.getlength(ch) + tr for ch in tag) - tr
    g = GRADE.get(tag, (236, 226, 204))
    ov = Image.new('RGBA', im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    d.rounded_rectangle((x0, y0, x0 + 2 * px + 38 * k + tw + 24 * k + fn.getlength(note), y0 + 60 * k), radius=int(12 * k), fill=(9, 14, 28, int(224 * al)), outline=(246, 238, 222, int(56 * al)), width=max(1, int(1.5 * k)))
    d.rounded_rectangle((x0 + px, y0 + 27 * k, x0 + px + 25 * k, y0 + 32 * k), radius=int(2 * k), fill=g + (int(255 * al),))
    x, base = x0 + px + 38 * k, y0 + 42 * k
    for ch in tag:
        d.text((x, base), ch, font=ft, fill=g + (int(255 * al),), anchor='ls')
        x += ft.getlength(ch) + tr
    d.text((x - tr + 24 * k, base), note, font=fn, fill=(250, 247, 240, int(255 * al)), anchor='ls')
    return Image.alpha_composite(im, ov)


def _font(path, px):
    if (path, px) not in _F:
        _F[(path, px)] = ImageFont.truetype(path, px)
    return _F[(path, px)]


def active(t):
    """[(tag, note, alpha)] at film second t."""
    out = []
    for a, b, tag, note in TAGS:
        if a <= t < b:
            al = min(1.0, (t - a) / FADE, (b - t) / FADE)
            if al > 0.004:
                out.append((tag, note, al))
    return out


def draw(arr, t):
    if READABLE:
        return draw_readable(arr, t)
    act = active(t)
    if not act:
        return arr
    im = Image.fromarray(arr).convert('RGBA')
    W, H = im.size
    k = W / 1920.0
    for tag, note, al in act:
        ft, fn = _font(F_TAG, int(round(28 * k))), _font(F_NOTE, int(round(21 * k)))
        x0, y0 = int(56 * k), int(46 * k)
        tw = sum(ft.getlength(ch) for ch in tag) + 3.2 * k * (len(tag) - 1)
        nw = fn.getlength(note)
        sh = Image.new('L', im.size, 0)
        ImageDraw.Draw(sh).rounded_rectangle((x0 - 30 * k, y0 - 26 * k, x0 + max(tw + 40 * k, nw) + 34 * k, y0 + 86 * k), radius=int(30 * k), fill=int((190 if t < A_END else 150) * al))
        sh = sh.filter(ImageFilter.GaussianBlur(26 * k))
        im = Image.composite(Image.new('RGBA', im.size, (8, 7, 6, 255)), im, Image.fromarray((np.asarray(sh) * (0.74 if t < A_END else 0.62)).astype(np.uint8)))
        ov = Image.new('RGBA', im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        g = GRADE.get(tag, (236, 226, 204))
        d.rounded_rectangle((x0, y0 + 9 * k, x0 + 24 * k, y0 + 13 * k), radius=int(2 * k), fill=g + (int(255 * al),))
        x = x0 + 36 * k
        for ch in tag:
            d.text((x, y0), ch, font=ft, fill=(248, 244, 234, int(255 * 0.95 * al)))
            x += ft.getlength(ch) + 3.2 * k
        d.text((x0, y0 + 44 * k), note, font=fn, fill=(246, 238, 222, int(255 * 0.80 * al)))
        # finishing pass: a tight dark halo around every glyph, so a tag that crosses a bright roof or blueprint grid stays legible
        bx = (0, 0, min(W, int(x0 + max(tw + 40 * k, nw) + 80 * k)), min(H, int(y0 + 110 * k)))
        a = ov.crop(bx).getchannel('A').filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(3.0 * k))
        reg = im.crop(bx)
        reg = Image.composite(Image.new('RGBA', reg.size, (8, 7, 6, 255)), reg, Image.fromarray((np.asarray(a) * (0.80 if t < A_END else 0.70)).astype(np.uint8)))
        im.paste(reg, bx[:2])
        im = Image.alpha_composite(im, ov)
    return np.asarray(im.convert('RGB'))
