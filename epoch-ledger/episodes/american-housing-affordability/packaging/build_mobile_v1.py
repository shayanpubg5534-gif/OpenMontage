#!/usr/bin/env python3
"""Mobile comparison sheets for the Phase 3 thumbnails (generic feed layout, no platform branding).
    python3 build_mobile.py  -> previews/mobile_feed_{android360,iphone390}.png (2x), previews/small_sizes_actual_pixels.png (1x)
Original implementation."""
import subprocess
from pathlib import Path
HERE = Path(__file__).resolve().parent
STILL = HERE.parents[2] / "scripts" / "still.mjs"
T = [("thumb_A_out_of_reach", "A · OUT OF REACH", "Why Your Parents Could Afford a House and You Can't"),
     ("thumb_B_same_dream_new_price", "B · SAME DREAM. NEW PRICE.", "Why Your Parents Could Afford a House and You Can't"),
     ("thumb_C_how_many_years", "C · HOW MANY YEARS?", "Why Buying a House on One Income Got So Hard")]
CSS = """body{margin:0;background:#0f0f0f;font-family:Roboto,'Liberation Sans',Arial,sans-serif;color:#f1f1f1}
.row{display:flex;gap:28px;padding:24px}.lab{font:700 15px Inter,sans-serif;color:#d4a24c;margin:0 0 8px 4px}
.phone{background:#0f0f0f;border:2px solid #333;border-radius:26px;overflow:hidden;padding:14px 0 8px}
.card img{display:block}.meta{display:flex;gap:10px;padding:10px 12px}.av{width:36px;height:36px;border-radius:50%;background:#14213d;flex:none;
display:flex;align-items:center;justify-content:center;font:700 13px serif;color:#d4a24c}
.t{font-size:15px;line-height:20px;font-weight:500;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.c{font-size:12px;color:#aaa;margin-top:3px}"""

def feed(width):
    cards = "".join(f"""<div><p class="lab">{lab}</p><div class="phone" style="width:{width}px"><div class="card">
<img src="{n}_1280x720.jpg" width="{width}" height="{round(width * 9 / 16)}"><div class="meta"><div class="av">EL</div>
<div><div class="t">{t}</div><div class="c">The Epoch Ledger</div></div></div></div></div></div>""" for n, lab, t in T)
    return f"<html><head><style>{CSS}</style></head><body><div class='row'>{cards}</div></body></html>"

def small():
    rows = ""
    for w in (246, 168, 120):
        h = round(w * 9 / 16)
        rows += f"<div class='row' style='align-items:flex-start'><p class='lab' style='width:150px'>{w}×{h} px</p>" + "".join(
            f"<img src='{n}_1280x720.jpg' width='{w}' height='{h}'>" for n, _, _ in T) + "</div>"
    return f"<html><head><style>{CSS}</style></head><body>{rows}</body></html>"

def shot(html, name, w, h, scale):
    page = HERE / "previews" / "v1" / f"_{name}.html"
    page.write_text(html)
    subprocess.run(["node", str(STILL), str(page), str(HERE / "previews" / "v1" / f"{name}.png"), "--w", str(w), "--h", str(h),
                    "--scale", str(scale), "--wait", "500"], check=True)
    page.unlink()

if __name__ == "__main__":
    shot(feed(360), "mobile_feed_android360", 3 * 360 + 2 * 28 + 48, 420, 2)
    shot(feed(390), "mobile_feed_iphone390", 3 * 390 + 2 * 28 + 48, 440, 2)
    shot(small(), "small_sizes_actual_pixels", 150 + 3 * 246 + 4 * 28 + 48, 3 * 150 + 40, 1)
