"""Plate studio: detailed Three.js models (studio3d.js) rendered once to transparent PNG plates, placed in the shots' SVG
with the same isometric arithmetic as act2.Iso.

The studio camera is an exact isometric orthographic view, so a model built in iso units lines up with the Iso
drawing: at zoom Z one unit along x is (.866 Z, .5 Z) px, along y (-.866 Z, .5 Z), one unit up (0, -Z). A plate is
cropped to its pixels and remembers where the model's origin landed; `image()` puts that origin on `iso.p(x, y, z)`
at the shot's iso scale. Anchors (pipe ends, pylon arm tips, window corners) are model points, projected the same way.

Plates are cached by a hash of (model source, model name, options, view), written to the workspace's plates/ folder
(served next to index.html), and backed up with the render chunks. Original models; no real company's branding.
"""
from __future__ import annotations

import hashlib
import json
import subprocess
from dataclasses import dataclass
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
EL = HERE.parents[2]
ROOT = EL.parent
WS = ROOT / "projects/is-the-ai-bubble-bigger-than-the-dot-com-bubble/hyperframes"
PLATES = WS / "plates"
JS = HERE / "studio3d.js"
THREE = WS / "vendor/three.min.js"
STILL = EL / "scripts/still.mjs"
DENSITY = 2                       # device pixels per css px in the PNG (1440p output needs 1.33)


@dataclass
class Plate:
    name: str
    href: str                     # path relative to the workspace (plates/<name>-<hash>.png)
    w: float                      # css px at the plate's zoom
    h: float
    ox: float                     # the model origin inside the cropped plate (css px)
    oy: float
    zoom: float

    def at(self, s: float):
        """size and origin offset when shown at iso scale s"""
        f = s / self.zoom
        return self.w * f, self.h * f, self.ox * f, self.oy * f


def _page(name: str, opts: dict, view: dict) -> str:
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>html,body{{margin:0;background:transparent;overflow:hidden}}
canvas{{display:block}}</style><script src="../vendor/three.min.js"></script><script src="studio3d.js"></script></head><body>
<canvas id="c"></canvas><script>renderPlate({json.dumps(name)}, {json.dumps(opts)}, {json.dumps(view)});</script></body></html>"""


def render(name: str, model: str | None = None, opts: dict | None = None, zoom: float = 1.0, size=(1600, 1100), origin=None) -> Plate:
    """render model `model` (default: name) with `opts` to a cropped transparent plate; cached"""
    model, opts = model or name, opts or {}
    w, h = size
    ox, oy = origin or (w / 2, h * .62)
    view = {"w": w, "h": h, "ox": ox, "oy": oy, "zoom": zoom}
    html = _page(model, opts, view)
    key = hashlib.sha256(html.encode() + JS.read_bytes() + THREE.read_bytes()).hexdigest()[:12]
    png, meta = PLATES / f"st_{name}-{key}.png", PLATES / f"st_{name}-{key}.json"
    if not (png.exists() and meta.exists()):
        PLATES.mkdir(parents=True, exist_ok=True)
        js = PLATES / "studio3d.js"
        if not js.exists() or js.read_bytes() != JS.read_bytes():
            js.write_bytes(JS.read_bytes())
        page = PLATES / f"st_{name}.html"
        page.write_text(html)
        raw = PLATES / f"st_{name}-{key}.raw.png"
        r = subprocess.run(["node", str(STILL), str(page), str(raw), "--w", str(w), "--h", str(h), "--scale", str(DENSITY),
                            "--wait", "800", "--transparent"], capture_output=True, text=True)
        if r.returncode != 0:
            raise RuntimeError(f"plate {name}: {r.stdout} {r.stderr}")
        im = Image.open(raw).convert("RGBA")
        bb = im.getchannel("A").point(lambda v: 255 if v > 3 else 0).getbbox()
        if not bb:
            raise RuntimeError(f"plate {name} rendered empty")
        if bb[0] <= 1 or bb[1] <= 1 or bb[2] >= im.width - 1 or bb[3] >= im.height - 1:
            raise RuntimeError(f"plate {name} touches the page edge {bb} of {im.size}: enlarge size/origin")
        pad = 6
        bb = (max(0, bb[0] - pad), max(0, bb[1] - pad), min(im.width, bb[2] + pad), min(im.height, bb[3] + pad))
        im.crop(bb).save(png, optimize=True)
        raw.unlink()
        meta.write_text(json.dumps({"w": (bb[2] - bb[0]) / DENSITY, "h": (bb[3] - bb[1]) / DENSITY,
                                    "ox": ox - bb[0] / DENSITY, "oy": oy - bb[1] / DENSITY, "zoom": zoom}))
    m = json.loads(meta.read_text())
    return Plate(name, f"{PLATES.name}/{png.name}", m["w"], m["h"], m["ox"], m["oy"], m["zoom"])


class Iso:
    """the iso projection of act2.Iso (for modules that cannot import act2)"""
    def __init__(self, ox, oy, s=1.0):
        self.ox, self.oy, self.s = ox, oy, s

    def p(self, x, y, z=0):
        return self.ox + (x - y) * .866 * self.s, self.oy + (x + y) * .5 * self.s - z * self.s


_CACHE: dict = {}


def get(name: str, model: str | None = None, zoom: float = 1.0, **opts) -> Plate:
    """memoised render(); size grows with zoom"""
    k = (name, model, zoom, json.dumps(opts, sort_keys=True))
    if k not in _CACHE:
        big = name.startswith(("hall",))
        w, h = (2000, 1400) if big else (1600, 1100)
        _CACHE[k] = render(name, model, opts, zoom, (int(w * zoom), int(h * zoom)), (700 * zoom, 500 * zoom) if big else None)
    return _CACHE[k]


def proj(s: float, x: float, y: float, z: float = 0.0):
    """iso offset (px) of a model point at iso scale s"""
    return (x - y) * .866 * s, (x + y) * .5 * s - z * s


def image(p: Plate, iso, x=0.0, y=0.0, z=0.0, idd="", cls="", extra="") -> str:
    """an SVG <image> of plate p with its model origin on iso.p(x, y, z)"""
    w, h, ox, oy = p.at(iso.s)
    px, py = iso.p(x, y, z)
    a = (f' id="{idd}"' if idd else "") + (f' class="{cls}"' if cls else "")
    return (f'<image{a} href="{p.href}" x="{px - ox:.2f}" y="{py - oy:.2f}" width="{w:.2f}" height="{h:.2f}" '
            f'preserveAspectRatio="none" {extra}/>')


def anchor(iso, x, y, z, ax, ay, az):
    """screen point of model anchor (ax, ay, az) for a model placed at iso (x, y, z)"""
    return iso.p(x + ax, y + ay, z + az)
