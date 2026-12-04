"""Episode builder: Is the AI Bubble Bigger Than the Dot-Com Bubble? (Epoch Ledger).

  .venv/bin/python epoch-ledger/scripts/narrate.py epoch-ledger/episodes/is-the-ai-bubble-bigger-than-the-dot-com-bubble   # narration + timings first
  python3 epoch-ledger/episodes/is-the-ai-bubble-bigger-than-the-dot-com-bubble/build.py [WS]
      → projects/is-the-ai-bubble-bigger-than-the-dot-com-bubble/hyperframes/index.html (native 2560x1440, 30 fps)
  EPOCH_RESOLUTION=540p python3 …/build.py projects/is-the-ai-bubble-bigger-than-the-dot-com-bubble/draft          # 960x540 draft

The opening (q01–q02) is one top-level clip per shot (production/opening_v3.py, the mixed-media editorial direction
approved 2026-12-03), so render.py caches and renders it shot by shot and an isolated chunk loads only its own 3D scene.
Other sequences are one clip each. Every time comes from the locked narration (production/common.py).
Sequences produced so far: q01, q02 (the opening, H1), q03–q07 (Act 1, production/act1.py), q08–q13 (Act 2, production/act2.py; editorial direction, 2026-12-04) q14–q18 (Act 3, production/act3.py) and q19–q21 (Act 4, production/act4.py): the whole film. Original implementation.
"""
from __future__ import annotations

import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
KIT_ROOT = HERE.parents[1]
sys.path.insert(0, str(KIT_ROOT))
sys.path.insert(0, str(HERE / "production"))
sys.path.insert(0, str(KIT_ROOT / "scripts"))

from kit.assemble import Scene, assemble  # noqa: E402
from kit.treatment import require  # noqa: E402
from preflight import require as preflight  # noqa: E402
import common as C  # noqa: E402
import opening_v3  # noqa: E402
import act1  # noqa: E402
import act2  # noqa: E402
import act3  # noqa: E402
import act4  # noqa: E402
import financing  # noqa: E402

require(HERE)   # STANDARD §3A: no animation before the treatment checks and the hero storyboard is approved
WS = Path(sys.argv[1]) if len(sys.argv) > 1 else C.WS
C.PLATES = WS / "plates"
financing.PLATES = C.PLATES


def prepare(ws: Path) -> None:
    ws = Path(ws).resolve()
    (ws / "vendor").mkdir(parents=True, exist_ok=True)
    for f in ("scene3d.js", "depth.js", "peeps.js"):
        shutil.copy(KIT_ROOT / "kit" / f, ws / "vendor" / f)
    src = C.WS
    if ws != src:
        for d in ("fonts",):
            if not (ws / d).exists():
                shutil.copytree(src / d, ws / d)
        for f in ("hyperframes.json", "package.json", "meta.json"):
            if not (ws / f).exists():
                shutil.copy(src / f, ws / f)
        # every runtime the scene heads load must be present in every workspace (a draft without three.min.js
        # silently drops all Three.js layers: PRODUCTION_AUDIT.md, item C1)
        for f in ("vendor/gsap.min.js", "vendor/three.min.js"):
            if not (src / f).exists():
                raise SystemExit(f"missing runtime {src / f}: run scripts/vendor.sh {src}")
            shutil.copy(src / f, ws / f)
        if not (ws / "narration.wav").exists():
            (ws / "narration.wav").symlink_to(src / "narration.wav")


def sequence(qid: str, parts) -> tuple[str, str]:
    html, js = [], []
    for sid, h, j, a, b in parts:
        html.append(f'<div class="shot" id="{sid}" style="visibility:hidden">{h}</div>')
        js.append(f"tl.set('#{sid}', {{ visibility: 'visible' }}, {a:.3f}); tl.set('#{sid}', {{ visibility: 'hidden' }}, {b:.3f});\n{{\n{j}\n}}")
    return "".join(html), "\n".join(js)


def scenes() -> list[Scene]:
    out = []
    for sid, a, b, html, js in opening_v3.build():
        out.append(Scene(sid, round(a, 3), round(b - a, 3), html, js="{\n" + js + "\n}"))
    for sid, a, b, html, js in act1.build():
        out.append(Scene(sid, round(a, 3), round(b - a, 3), html, js="{\n" + js + "\n}"))
    for sid, a, b, html, js in act2.build():   # Act 2 (q08–q13) in the editorial direction; financing.py kept on disk, no longer scheduled
        out.append(Scene(sid, round(a, 3), round(b - a, 3), html, js="{\n" + js + "\n}"))
    for sid, a, b, html, js in act3.build():   # Act 3 (q14–q18) in the editorial direction
        out.append(Scene(sid, round(a, 3), round(b - a, 3), html, js="{\n" + js + "\n}"))
    for sid, a, b, html, js in act4.build():   # Act 4 (q19–q21) in the editorial direction; the film's end
        out.append(Scene(sid, round(a, 3), round(b - a, 3), html, js="{\n" + js + "\n}"))
    return out


def main() -> None:
    prepare(WS)
    preflight(HERE, [WS])   # PRODUCTION_AUDIT.md B: runtime, assets, capabilities, plans; stops and names what is missing
    sc = scenes()
    resolution = os.environ.get("EPOCH_RESOLUTION", "1440p")
    page = assemble(title="Is the AI Bubble Bigger Than the Dot-Com Bubble?", duration=round(C.D, 3), scenes=sc,
                    caption_pages=C.PAGES, extra_css=C.CSS + opening_v3.CSS + act1.CSS, resolution=resolution, vignette=True,
                    head_scripts=["vendor/scene3d.js", "vendor/depth.js", "vendor/peeps.js"], ready_gate=["peeps"] + sorted(set(opening_v3.GATES.values())), ready_timeout=180,
                    shared_js="const TEX = 'plates/tex/';\n" + C.SHARED_JS)
    # people (Open Peeps, kit/peeps.js): one tween poses everyone; the render waits until every layer is rasterised
    page = page.replace('// asset readiness gate', 'Peeps.bind(tl, Math.max(tl.duration(), %.3f));\nPeeps.ready();\n// asset readiness gate' % C.D, 1)
    (WS / "index.html").write_text(page)
    print("wrote", WS / "index.html", f"({C.D:.2f}s narration, {resolution}, scenes: " + ", ".join(f"{s.id} {s.start:.2f}+{s.duration:.2f}" for s in sc) + ")")


if __name__ == "__main__":
    main()
