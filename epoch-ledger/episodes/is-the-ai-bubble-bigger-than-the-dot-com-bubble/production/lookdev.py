#!/usr/bin/env python3
"""Look-development stills for the production sets (not part of the build): one set, one camera, one still.

  python lookdev.py trench  '[-0.75,1.55,3.2]' '[-0.75,0.9,-40]' 50 OUT.jpg
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EP = HERE.parent
EL = EP.parents[1]
sys.path.insert(0, str(EL))
sys.path.insert(0, str(HERE))
from kit import lightfx as LF  # noqa: E402
import worlds as W  # noqa: E402

WS = EL.parent / "projects/is-the-ai-bubble-bigger-than-the-dot-com-bubble/lookdev"

SETS = {
    "trench": (W.TRENCH, "trench", W.TRENCH_LIGHT, lambda: LF.sky("dusk", sun=(960, 470), sun_r=560, clouds=7, seed=5)
               + LF.haze(y=440, height=200, color="#f6b98a", strength=.5) + LF.glow([(960, 470, 260, "#ffe2a8")], opacity=.85)),
    "chain": (W.CHAIN, "chain", W.CHAIN_LIGHT, lambda: LF.sky("night", sun=None, clouds=4, seed=21)),
    "campus": (W.CAMPUS, "campus", W.CAMPUS_LIGHT, lambda: LF.sky("night", sun=None, clouds=5, seed=11)),
}


def still(name: str, pos, look, fov, out: Path, extra_js: str = "", opts: str = "{}") -> Path:
    js_set, fn, light, sky = SETS[name]
    WS.mkdir(parents=True, exist_ok=True)
    for f in ("scene3d.js",):
        (WS / f).write_text((EL / "kit" / f).read_text())
    tex = WS / "tex"
    if not tex.exists():
        tex.symlink_to(EL / "kit/assets/textures")
    page = WS / f"{name}.html"
    page.write_text(f"""<!doctype html><html><head><meta charset="utf-8"><style>html,body{{margin:0;width:1920px;height:1080px;overflow:hidden;background:#000}}
.full{{position:absolute;left:0;top:0;width:1920px;height:1080px}}</style><script src="scene3d.js"></script></head><body>
{sky()}<svg id="set" class="full" viewBox="0 0 1920 1080"></svg>
<script>const TEX='tex/';
{js_set}
const cam = S3.camera({{ pos: {json.dumps(pos)}, look: {json.dumps(look)}, fov: {fov} }});
{light}
const sc = {fn}(S3.scene(), {opts});
{extra_js}
document.getElementById('set').innerHTML = S3.render(sc, cam, L, {{ ow: 1.8, shadowBlur: 5, uid: 'ld' }});
</script></body></html>""")
    png = WS / f"{name}.png"
    r = subprocess.run(["node", str(EL / "scripts/still.mjs"), str(page), str(png), "--wait", "800"], capture_output=True, text=True)
    if r.returncode or "error" in r.stdout.lower():
        print(r.stdout[-2000:], r.stderr[-2000:])
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(png), "-q:v", "3", str(out)], check=True)
    return out


if __name__ == "__main__":
    a = sys.argv[1:]
    print(still(a[0], json.loads(a[1]), json.loads(a[2]), float(a[3]), Path(a[4]), opts=a[5] if len(a) > 5 else "{}"))
