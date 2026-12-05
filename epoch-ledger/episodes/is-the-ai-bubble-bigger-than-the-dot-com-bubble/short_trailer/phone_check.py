"""Mobile check for vertical stills: a simulated YouTube Shorts interface over each still, shown at phone size.

  python3 phone_check.py OUTDIR still1.png still2.png …   → OUTDIR/phone_<name>.png (412×732, a typical phone's
  CSS width) and OUTDIR/sheet_phone.jpg (all stills side by side, with and without the overlay).

The overlay is an approximation of the Shorts player chrome (positions in a 1080×1920 frame): top controls
(y < 170), right action column (x > 930, y 900–1640), channel + title + related-video link (y 1560–1810, x < 900),
progress bar (y > 1880). Red outlines mark the zones content must keep clear of.
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(n):
    try:
        return ImageFont.truetype(F, n)
    except OSError:
        return ImageFont.load_default()


def overlay(im: Image.Image, zones=True) -> Image.Image:
    im = im.convert("RGBA").resize((W, H))
    o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    for y in range(0, 260):  # top scrim and bottom scrim, as the player draws them
        d.line([(0, y), (W, y)], fill=(0, 0, 0, int(90 * (1 - y / 260))))
    for y in range(1450, H):
        d.line([(0, y), (W, y)], fill=(0, 0, 0, int(150 * (y - 1450) / (H - 1450))))
    wht = (255, 255, 255, 235)
    d.text((40, 60), "←", font=font(54), fill=wht); d.text((860, 60), "⌕   ⋮", font=font(50), fill=wht)
    for i, lab in enumerate(["♥ 12K", "✖", "💬 431", "↗ Share", "⟳ Remix"]):
        y = 960 + i * 140; d.ellipse([965, y, 1055, y + 90], fill=(255, 255, 255, 50)); d.text((975, y + 95), lab.split()[-1][:6], font=font(24), fill=wht)
    d.ellipse([40, 1590, 110, 1660], fill=(200, 160, 90, 255)); d.text((128, 1600), "@TheEpochLedger   Subscribe", font=font(34), fill=wht)
    d.text((40, 1680), "Is the AI Bubble Bigger Than the Dot-Com Bubble? #shorts", font=font(32), fill=wht)
    d.rounded_rectangle([40, 1745, 760, 1805], 30, fill=(255, 255, 255, 60)); d.text((62, 1755), "▶  Related video: Is the AI Bubble Bigger…", font=font(30), fill=wht)
    d.rectangle([0, 1890, W, 1896], fill=(255, 255, 255, 120)); d.rectangle([0, 1890, int(W * .6), 1896], fill=(255, 0, 0, 255))
    if zones:
        red = (255, 60, 60, 200)
        d.rectangle([0, 0, W - 1, 170], outline=red, width=4); d.rectangle([930, 900, W - 1, 1640], outline=red, width=4)
        d.rectangle([0, 1560, 900, 1820], outline=red, width=4)
    return Image.alpha_composite(im, o).convert("RGB")


if __name__ == "__main__":
    out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    tiles = []
    for p in map(Path, sys.argv[2:]):
        im = Image.open(p)
        ph = overlay(im, zones=False).resize((412, 732), Image.LANCZOS); ph.save(out / f"phone_{p.stem}.png")
        zo = overlay(im, zones=True).resize((412, 732), Image.LANCZOS)
        tiles.append((p.stem, im.convert("RGB").resize((412, 732), Image.LANCZOS), ph, zo))
    sheet = Image.new("RGB", (len(tiles) * 432 + 20, 3 * 752 + 60), (24, 24, 28)); d = ImageDraw.Draw(sheet)
    for i, (n, a, b, c) in enumerate(tiles):
        x = 20 + i * 432; d.text((x, 12), n, font=font(22), fill=(230, 230, 230))
        for j, t in enumerate((a, b, c)):
            sheet.paste(t, (x, 50 + j * 752))
    sheet.save(out / "sheet_phone.jpg", quality=86)
    print("sheet", out / "sheet_phone.jpg")
