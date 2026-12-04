"""The B2 → ledger match cut: render B2's last frame clean (no caption, badge, label or vignette) and its line-screen
engraving, as the two stills the ledger page (shots_b.js BL) starts from.

  python3 bfreeze.py PAGES_DIR      # needs PAGES_DIR/B2.html (python3 anim.py pages PAGES_DIR B2)
"""
import math, subprocess, sys
from pathlib import Path
from PIL import Image, ImageOps
import anim

HERE = Path(__file__).resolve().parent
T = 31880 / 30   # B2's last frame


def engrave(src: Path, dst: Path):
    """luminance against a diagonal line screen, ink on paper (the storyboard's engraving, at 1920×1080)"""
    im = ImageOps.autocontrast(Image.open(src).convert("L").resize((1920, 1080), Image.LANCZOS), cutoff=2)
    W, H = im.size; out = Image.new("RGB", (W, H)); px, op = im.load(), out.load(); k = 1280 / 1920
    for y in range(H):
        for x in range(W):
            v = px[x, y] / 255; xs, ys = x * k, y * k
            s = .5 + .5 * math.sin((xs + ys) * .9) * (1 if (int(xs) // 3 + int(ys) // 3) % 2 else .8)
            op[x, y] = (27, 42, 74) if v < s * .85 + .05 else (244, 234, 213)
    out.save(dst)


if __name__ == "__main__":
    pages = Path(sys.argv[1]); anim.ASSETS.mkdir(parents=True, exist_ok=True)
    fz = anim.ASSETS / "b2_freeze.png"
    subprocess.run(["node", str(HERE / "freeze.mjs"), str(pages / "B2.html"), str(T), str(fz)], check=True)
    engrave(fz, anim.ASSETS / "b2_engraving.png"); print("ok", fz)
