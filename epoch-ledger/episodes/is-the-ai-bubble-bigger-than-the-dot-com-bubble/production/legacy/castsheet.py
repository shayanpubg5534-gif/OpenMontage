#!/usr/bin/env python3
"""Cast sheet: this episode's characters in three views, beside the previous episode's cast for a distinctness check.

  python castsheet.py OUT.jpg
Not part of the build. Original implementation.
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EP = HERE.parent
EL = EP.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(EP / "storyboard"))
sys.path.insert(0, str(EL / "episodes/profitable-and-broke"))
import common as C  # noqa: E402

WS = EL.parent / "projects/is-the-ai-bubble-bigger-than-the-dot-com-bubble/lookdev"


def main(out: Path, heads: bool = False) -> None:
    import cast as old  # previous episode's cast, for comparison only
    cast = json.loads(C.cast_json())
    for k in ("maya", "daniel", "okafor"):
        cast["old_" + k] = {"look": old.CAST[k]["look"], "build": old.CAST[k]["build"]}
    rows = [("THIS EPISODE · Dale (1999, 2000, 2002, 2026)", ["dale99", "dale00", "dale02", "dale26"]),
            ("THIS EPISODE · Ines (2026, 2009) and the packing-floor workers", ["ines26", "ines09", "pack1", "pack2"]),
            ("PREVIOUS EPISODE (comparison only)", ["old_maya", "old_daniel", "old_okafor"])]
    yaws = [-12, 38, 88]
    cells, js = [], []
    y = 40
    for title, who in rows:
        cells.append(f'<div class="h" style="top:{y}px">{title}</div>')
        y += 50
        x = 30
        for w in who:
            for yaw in yaws:
                pid = f"p_{w}_{yaw + 100}"
                vb, wh = (f"120 {195 if w == 'ines09' else 20} 160 190", (118, 140)) if heads else ("0 0 400 1000", (132, 330))
                cells.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:150px;height:330px">'
                             f'<svg viewBox="{vb}" width="{wh[0]}" height="{wh[1]}" overflow="hidden"><g id="{pid}"></g></svg></div>')
                js.append(f"R4.create('{pid}', {{ look: CAST['{w}'].look, build: CAST['{w}'].build || {{}}, x: 200, yaw: {yaw}, ground: 990 }}); DECO.add('{pid}', '{w}');")
                x += 118
            cells.append(f'<div class="n" style="left:{x - 330}px;top:{y + (150 if heads else 336)}px">{w}</div>')
            x += 28
        y += 220 if heads else 400
    WS.mkdir(parents=True, exist_ok=True)
    shutil.copy(EL / "kit/rig4.js", WS / "rig4.js")
    page = WS / "castsheet.html"
    H = y + 20
    page.write_text(f"""<!doctype html><html><head><meta charset="utf-8"><style>html,body{{margin:0;width:1920px;height:{H}px;overflow:hidden;background:#e9e2d2;font:600 22px sans-serif}}
.h{{position:absolute;left:30px;color:#14213d}} .n{{position:absolute;width:330px;text-align:center;color:#4a4038;font-size:18px}}</style>
<script src="rig4.js"></script></head><body>{''.join(cells)}
<script>const CAST = {json.dumps(cast)};
{C.DECO_JS.replace('const SPR = {};', 'const SPR = {};')}
{chr(10).join(js)}
R4.draw(1); DECO.draw(1);
</script></body></html>""")
    png = WS / "castsheet.png"
    r = subprocess.run(["node", str(EL / "scripts/still.mjs"), str(page), str(png), "--wait", "400", "--h", str(H)], capture_output=True, text=True)
    if r.returncode:
        print(r.stdout[-1500:], r.stderr[-1500:])
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(png), "-q:v", "3", str(out)], check=True)
    print(out)


if __name__ == "__main__":
    main(Path(sys.argv[1]), '--heads' in sys.argv)
