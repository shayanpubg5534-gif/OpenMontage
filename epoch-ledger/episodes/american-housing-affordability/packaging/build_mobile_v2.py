#!/usr/bin/env python3
"""Phase 3B (V2) comparison sheets: phone feeds (360/390 pt, 2x), actual-pixel small sizes, and V1 vs V2 side by side.
    python3 build_mobile_v2.py      (after render_v2.sh)       Original implementation."""
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
HERE = Path(__file__).resolve().parent
P, STILL = HERE / "previews" / "v2", HERE.parents[2] / "scripts" / "still.mjs"
T = [("thumb_A_out_of_reach", "A · OUT OF REACH", "Why Your Parents Could Afford a House and You Can't"),
     ("thumb_B_a_luxury_now", "B · A LUXURY NOW?", "Why Buying a House in America Got So Hard"),
     ("thumb_C_how_many_years", "C · HOW MANY YEARS?", "Why Buying a House on One Income Got So Hard")]
CSS = """body{margin:0;background:#0f0f0f;font-family:'Liberation Sans',Arial,sans-serif;color:#f1f1f1}
.row{display:flex;gap:28px;padding:24px}.lab{font:700 15px Inter,sans-serif;color:#d4a24c;margin:0 0 8px 4px}
.phone{border:2px solid #333;border-radius:26px;overflow:hidden;padding:14px 0 8px}.card img{display:block}
.meta{display:flex;gap:10px;padding:10px 12px}.av{width:36px;height:36px;border-radius:50%;background:#14213d;flex:none;display:flex;
align-items:center;justify-content:center;font:700 13px serif;color:#d4a24c}.t{font-size:15px;line-height:20px;font-weight:500}.c{font-size:12px;color:#aaa;margin-top:3px}"""

def feed(width):
    cards = "".join(f"""<div><p class="lab">{lab}</p><div class="phone" style="width:{width}px"><div class="card">
<img src="{n}_1280x720.jpg" width="{width}" height="{round(width * 9 / 16)}"><div class="meta"><div class="av">EL</div>
<div><div class="t">{t}</div><div class="c">The Epoch Ledger</div></div></div></div></div></div>""" for n, lab, t in T)
    return f"<html><head><style>{CSS}</style></head><body><div class='row'>{cards}</div></body></html>"

def small():
    rows = "".join(f"<div class='row' style='align-items:flex-start'><p class='lab' style='width:150px'>{w}×{round(w * 9 / 16)} px</p>" + "".join(
        f"<img src='{n}_1280x720.jpg' width='{w}' height='{round(w * 9 / 16)}'>" for n, _, _ in T) + "</div>" for w in (246, 168, 120))
    return f"<html><head><style>{CSS}</style></head><body>{rows}</body></html>"

def shot(html, name, w, h, scale):
    page = P / f"_{name}.html"; page.write_text(html)
    subprocess.run(["node", str(STILL), str(page), str(P / f"{name}.png"), "--w", str(w), "--h", str(h), "--scale", str(scale), "--wait", "500"], check=True)
    page.unlink()

def compare():
    v1 = HERE / "previews" / "v1"
    pairs = [("A · OUT OF REACH", v1 / "thumb_A_out_of_reach_1280x720.jpg", P / "thumb_A_out_of_reach_1280x720.jpg"),
             ("B · V1 SAME DREAM. NEW PRICE.  →  V2 new concept: A LUXURY NOW?", v1 / "thumb_B_same_dream_new_price_1280x720.jpg", P / "thumb_B_a_luxury_now_1280x720.jpg"),
             ("C · HOW MANY YEARS?", v1 / "thumb_C_how_many_years_1280x720.jpg", P / "thumb_C_how_many_years_1280x720.jpg")]
    W, TH, LH, G = 1280, 360, 54, 24
    sheet = Image.new("RGB", (2 * 640 + 3 * G, len(pairs) * (TH + LH + G) + G), "#101014")
    d = ImageDraw.Draw(sheet)
    f = ImageFont.truetype(str(HERE / "fonts" / "InterDisplay-ExtraBold.otf"), 26)
    y = G
    for lab, a, b in pairs:
        d.text((G, y + 10), lab, font=f, fill="#d4a24c")
        d.text((G + 640 + G, y + 10), "", font=f, fill="#d4a24c")
        for k, im in enumerate((a, b)):
            x = G + k * (640 + G)
            sheet.paste(Image.open(im).convert("RGB").resize((640, TH), Image.LANCZOS), (x, y + LH))
            d.text((x + 10, y + LH + TH - 40), "V1" if k == 0 else "V2", font=f, fill="#ffffff", stroke_width=3, stroke_fill="#000000")
        y += TH + LH + G
    sheet.save(P / "compare_v1_v2.jpg", quality=92)

if __name__ == "__main__":
    shot(feed(360), "mobile_feed_android360", 3 * 360 + 2 * 28 + 48, 440, 2)
    shot(feed(390), "mobile_feed_iphone390", 3 * 390 + 2 * 28 + 48, 460, 2)
    shot(small(), "small_sizes_actual_pixels", 150 + 3 * 246 + 4 * 28 + 48, 3 * 150 + 40, 1)
    compare()
