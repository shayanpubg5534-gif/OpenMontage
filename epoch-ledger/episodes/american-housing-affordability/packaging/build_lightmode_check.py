#!/usr/bin/env python3
"""Final packaging: YouTube light-mode (white page) and dark-mode feed check of the locked test set, same title.
Reads the existing exports only; no thumbnail is changed.     python3 build_lightmode_check.py"""
import subprocess
from pathlib import Path
HERE = Path(__file__).resolve().parent
OUT, STILL = HERE / "previews" / "final", HERE.parents[2] / "scripts" / "still.mjs"
TITLE = "Why Buying a House in America Got So Hard"
SET = [("../v3/thumb_C_how_many_years_1280x720.jpg", "PRIMARY · C V3"), ("../v4/thumb_A_out_of_reach_1280x720.jpg", "ALT 1 · A V4"),
       ("../v4/thumb_B_a_luxury_now_1280x720.jpg", "ALT 2 · B V4"), ("../v4/thumb_C_how_many_years_1280x720.jpg", "RESERVE · C V4")]

def page(bg, fg, sub, lab):
    css = f"""body{{margin:0;background:{bg};font-family:'Liberation Sans',Arial,sans-serif;color:{fg}}}.row{{display:flex;gap:24px;padding:22px}}
.lab{{font:700 14px Inter,sans-serif;color:{lab};margin:0 0 8px 2px}}.card{{position:relative;width:360px}}.card img{{display:block;width:360px;height:203px}}
.dur{{position:absolute;right:8px;top:177px;background:rgba(0,0,0,.8);color:#fff;font:600 12px Arial;padding:1px 4px;border-radius:4px}}
.meta{{display:flex;gap:10px;padding:10px 4px}}.av{{width:36px;height:36px;border-radius:50%;background:#14213d;flex:none;color:#d4a24c;
display:flex;align-items:center;justify-content:center;font:700 13px serif}}.t{{font-size:15px;line-height:20px;font-weight:500}}.c{{font-size:12px;color:{sub};margin-top:3px}}"""
    cards = "".join(f"""<div><p class="lab">{l}</p><div class="card"><img src="{s}"><span class="dur">00:00</span><div class="meta"><div class="av">EL</div>
<div><div class="t">{TITLE}</div><div class="c">The Epoch Ledger</div></div></div></div></div>""" for s, l in SET)
    return f"<html><head><style>{css}</style></head><body><div class='row'>{cards}</div></body></html>"

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, args in (("feed_light_mode", ("#ffffff", "#0f0f0f", "#606060", "#8a5a12")), ("feed_dark_mode", ("#0f0f0f", "#f1f1f1", "#aaaaaa", "#d4a24c"))):
        p = OUT / f"_{name}.html"; p.write_text(page(*args))
        subprocess.run(["node", str(STILL), str(p), str(OUT / f"{name}.png"), "--w", str(4 * 360 + 3 * 24 + 44), "--h", "330", "--scale", "2", "--wait", "500"], check=True)
        p.unlink()
