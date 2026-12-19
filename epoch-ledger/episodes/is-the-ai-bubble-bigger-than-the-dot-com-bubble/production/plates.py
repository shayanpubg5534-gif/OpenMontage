"""Background plates for the production shots: each shot's set drawn once at 2x density (3840x2160) and cached.

A plate is the static world (sky, set, baked lamp glows) seen from the shot's camera. Characters, props, money,
charts and light changes run live over it (shots.py). Cameras here are kit.camera3d.Camera, so Python projects the
same points the plate was drawn with (foot points, road paths, window positions). Original implementation.
"""
from __future__ import annotations

import json
import shutil
import sys
from dataclasses import dataclass
from pathlib import Path

HERE = Path(__file__).resolve().parent
EL = HERE.parents[2]
sys.path.insert(0, str(EL))
sys.path.insert(0, str(HERE))
from kit import lightfx as LF  # noqa: E402
from kit.camera3d import Camera  # noqa: E402
from kit.plates import plate  # noqa: E402
import worlds as W  # noqa: E402

# lamp glows baked into plates: (world point, radius px at ~14 m, colour)
CAMPUS_GLOWS = [([8.85, 10.05, z], 34, "#ffe6b0") for z in range(-8, -400, -30)] + [([-4.4, 8.25, -10.1], 46, "#fff2d0")]
CHAIN_GLOWS = []
for pts in W.CHAIN_ROADS.values():
    for i in range(0, len(pts) - 1):
        CHAIN_GLOWS.append(([pts[i][0] + 2.2, 3.2, pts[i][1] + 1], 9, "#ffe2b0"))

GLOW_JS = r"""
const GL = (cam, list) => list.map(([p, r, c], i) => { const q = cam.project(p); if (!q || q[2] < .5) return '';
  const rr = r * Math.min(2.6, 14 / q[2]) + r * .25;
  return `<radialGradient id="pg${i}"><stop offset="0" stop-color="${c}" stop-opacity=".95"/><stop offset=".2" stop-color="${c}" stop-opacity=".42"/><stop offset="1" stop-color="${c}" stop-opacity="0"/></radialGradient><circle cx="${q[0]}" cy="${q[1]}" r="${rr}" fill="url(#pg${i})"/>`; }).join('');
"""


@dataclass
class Shot:
    name: str
    world: str            # trench | campus | chain
    cam: Camera
    opts: dict
    sky: str = ""         # lightfx sky/haze html (behind the set)
    post: str = ""        # lightfx haze/glow html (over the set, under baked glows)


def _sun(cam: Camera, d) -> tuple[float, float]:
    p = cam.project([cam.pos[0] + d[0] * 2000, cam.pos[1] + d[1] * 2000, cam.pos[2] + d[2] * 2000])
    return (round(p[0]), round(p[1])) if p else (960, 470)


def trench_sky(cam: Camera, seed=5, bright=1.0):
    sx, sy = _sun(cam, [-.04, .14, -1])
    return (LF.sky("dusk", sun=(sx, sy), sun_r=560, clouds=7, seed=seed),
            LF.haze(y=sy - 30, height=220, color="#f6b98a", strength=.5) + LF.glow([(sx, sy, 250, "#ffe2a8")], opacity=.85 * bright))


WORLD = {
    "trench": (W.TRENCH, "trench", W.TRENCH_LIGHT, []),
    "campus": (W.CAMPUS, "campus", W.CAMPUS_LIGHT, CAMPUS_GLOWS),
    "chain": (W.CHAIN, "chain", W.CHAIN_LIGHT, CHAIN_GLOWS),
    "floor": (W.FLOOR, "floor", W.FLOOR_LIGHT, [(l, 30, "#fff0cc") for l in W.FLOOR_LAMPS]),
}


def page(shot: Shot) -> str:
    js, fn, light, glows = WORLD[shot.world]
    if shot.world == "floor" and shot.opts.get("dark"):
        light, glows = W.FLOOR_LIGHT_DARK, [(l, 30, "#fff0cc") for l in W.FLOOR_LAMPS if l[2] < -40]
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>html,body{{margin:0;width:1920px;height:1080px;overflow:hidden;background:#000}}
.full{{position:absolute;left:0;top:0;width:1920px;height:1080px}}</style><script src="scene3d.js"></script></head><body>
{shot.sky}<svg id="set" class="full" viewBox="0 0 1920 1080"></svg>{shot.post}
<svg id="gl" class="full" viewBox="0 0 1920 1080" style="mix-blend-mode:screen"></svg>
<script>const TEX = 'tex/';
{js}
{GLOW_JS}
const cam = {shot.cam.js()};
{light}
const sc = {fn}(S3.scene(), {json.dumps(shot.opts)});
document.getElementById('set').innerHTML = S3.render(sc, cam, L, {{ ow: 1.8, shadowBlur: 5, uid: 'p' }});
document.getElementById('gl').innerHTML = GL(cam, {json.dumps(glows)});
</script></body></html>"""


def prepare(plates_dir: Path) -> None:
    plates_dir.mkdir(parents=True, exist_ok=True)
    src = (EL / "kit/scene3d.js").read_text()
    if not (plates_dir / "scene3d.js").exists() or (plates_dir / "scene3d.js").read_text() != src:
        (plates_dir / "scene3d.js").write_text(src)
    tex = plates_dir / "tex"
    tex.mkdir(exist_ok=True)
    for f in (EL / "kit/assets/textures").glob("*.jpg"):
        if not (tex / f.name).exists():
            shutil.copy(f, tex / f.name)


def render(plates_dir: Path, name_or_shot, shot: Shot | None = None) -> str:
    """Render (or reuse) the plate; returns its path relative to the workspace (plates/<name>-<hash>.png)."""
    shot = shot or name_or_shot
    prepare(plates_dir)
    p = plate(plates_dir, shot.name, page(shot), assets=(EL / "kit/scene3d.js",), wait_ms=1200)
    return f"{plates_dir.name}/{p.name}"
