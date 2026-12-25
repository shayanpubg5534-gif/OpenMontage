#!/usr/bin/env python3
"""Phase 3D (V4, environmental treatments) review sheets: same-title phone feeds (360/390 pt, 2x) with a duration-badge placeholder,
actual-pixel small sizes (246/168/120), a duration-overlay safe-zone check, and V3 vs V4 side by side, and V3 vs V4 at small sizes.
    python3 build_mobile_v4.py      (after v4/render_v4.sh)       Original implementation."""
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
HERE = Path(__file__).resolve().parent
P, P2, STILL = HERE / "previews" / "v4", HERE / "previews" / "v3", HERE.parents[2] / "scripts" / "still.mjs"
TITLE = "Why Buying a House in America Got So Hard"          # leading title, used for all three
T = [("thumb_A_out_of_reach", "A · OUT OF REACH"), ("thumb_B_a_luxury_now", "B · A LUXURY NOW?"), ("thumb_C_how_many_years", "C · HOW MANY YEARS?")]
BADGE = "00:00"   # placeholder only: the runtime is not yet known
CSS = """body{margin:0;background:#0f0f0f;font-family:'Liberation Sans',Arial,sans-serif;color:#f1f1f1}
.row{display:flex;gap:28px;padding:24px}.lab{font:700 15px Inter,sans-serif;color:#d4a24c;margin:0 0 8px 4px}
.phone{border:2px solid #333;border-radius:26px;overflow:hidden;padding:14px 0 8px}.card{position:relative}.card img{display:block}
.dur{position:absolute;right:8px;background:rgba(0,0,0,.8);color:#fff;font:600 12px 'Liberation Sans',Arial;padding:1px 4px;border-radius:4px}
.meta{display:flex;gap:10px;padding:10px 12px}.av{width:36px;height:36px;border-radius:50%;background:#14213d;flex:none;display:flex;
align-items:center;justify-content:center;font:700 13px serif;color:#d4a24c}.t{font-size:15px;line-height:20px;font-weight:500}.c{font-size:12px;color:#aaa;margin-top:3px}"""

def feed(width):
    h = round(width * 9 / 16)
    cards = "".join(f"""<div><p class="lab">{lab}</p><div class="phone" style="width:{width}px"><div class="card">
<img src="{n}_1280x720.jpg" width="{width}" height="{h}"><span class="dur" style="top:{h - 26}px">{BADGE}</span><div class="meta"><div class="av">EL</div>
<div><div class="t">{TITLE}</div><div class="c">The Epoch Ledger</div></div></div></div></div></div>""" for n, lab in T)
    return f"<html><head><style>{CSS}</style></head><body><div class='row'>{cards}</div></body></html>"

def small():
    """V3 (top line of each size) and V4 (bottom line) at actual pixels, so the environments can be compared on a phone scale."""
    rows = "".join(f"<div class='row' style='align-items:flex-start;padding-bottom:6px'><p class='lab' style='width:150px'>{w}×{round(w * 9 / 16)} px<br>{v.upper()}</p>" + "".join(
        f"<img src='{src}{n}_1280x720.jpg' width='{w}' height='{round(w * 9 / 16)}'>" for n, _ in T) + "</div>"
        for w in (246, 168, 120) for v, src in (("v3", "../v3/"), ("v4", "")))
    return f"<html><head><style>{CSS}</style></head><body>{rows}</body></html>"

def shot(html, name, w, h, scale):
    page = P / f"_{name}.html"; page.write_text(html)
    subprocess.run(["node", str(STILL), str(page), str(P / f"{name}.png"), "--w", str(w), "--h", str(h), "--scale", str(scale), "--wait", "500"], check=True)
    page.unlink()

def font(n): return ImageFont.truetype(str(HERE / "fonts" / "InterDisplay-ExtraBold.otf"), n)

def overlays():
    """Each 1280x720 frame with the zones YouTube can cover: duration badge (bottom-right, sized generously for an
    h:mm:ss runtime), the watched-progress bar (bottom 1.5%), and the hover icons (top-right, desktop only)."""
    zones = [((1280 - 190, 720 - 70, 1280, 720), "duration badge"), ((0, 720 - 11, 1280, 720), "progress bar"), ((1280 - 70, 0, 1280, 150), "hover icons")]
    G, W, H = 24, 640, 360
    sheet = Image.new("RGB", (3 * W + 4 * G, H + 2 * G + 40), "#101014"); d = ImageDraw.Draw(sheet)
    for k, (n, lab) in enumerate(T):
        im = Image.open(P / f"{n}_1280x720.jpg").convert("RGBA"); ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); o = ImageDraw.Draw(ov)
        for box, _ in zones: o.rectangle(box, fill=(255, 40, 40, 90), outline=(255, 60, 60, 255), width=3)
        o.rounded_rectangle((1280 - 8 - 92, 720 - 8 - 40, 1280 - 8, 720 - 8), 8, fill=(0, 0, 0, 205))
        o.text((1280 - 8 - 84, 720 - 8 - 37), "1:00:00", font=font(26), fill="#fff")
        x = G + k * (W + G)
        sheet.paste(Image.alpha_composite(im, ov).convert("RGB").resize((W, H), Image.LANCZOS), (x, G + 40))
        d.text((x, G), lab, font=font(24), fill="#d4a24c")
    sheet.save(P / "overlay_safe_zones.jpg", quality=92)

def compare():
    G, TH, LH = 24, 360, 54
    sheet = Image.new("RGB", (2 * 640 + 3 * G, 3 * (TH + LH + G) + G), "#101014"); d = ImageDraw.Draw(sheet)
    y = G
    for n, lab in T:
        d.text((G, y + 10), lab, font=font(26), fill="#d4a24c")
        for k, src in enumerate((P2, P)):
            x = G + k * (640 + G)
            sheet.paste(Image.open(src / f"{n}_1280x720.jpg").convert("RGB").resize((640, TH), Image.LANCZOS), (x, y + LH))
            d.text((x + 10, y + LH + TH - 40), "V3" if k == 0 else "V4", font=font(26), fill="#ffffff", stroke_width=3, stroke_fill="#000000")
        y += TH + LH + G
    sheet.save(P / "compare_v3_v4.jpg", quality=92)

if __name__ == "__main__":
    shot(feed(360), "mobile_feed_android360", 3 * 360 + 2 * 28 + 48, 440, 2)
    shot(feed(390), "mobile_feed_iphone390", 3 * 390 + 2 * 28 + 48, 460, 2)
    shot(small(), "small_sizes_v3_vs_v4_actual_pixels", 150 + 3 * 246 + 4 * 28 + 48, 6 * 150 + 40, 1)
    overlays(); compare()
