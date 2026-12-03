"""Style-frames builder (art-direction reset, 2026-12): the six review frames, built by the same pipeline as the episode.

    python3 epoch-ledger/episodes/is-the-ai-bubble-bigger-than-the-dot-com-bubble/styleframes_build.py [WS]
      → projects/is-the-ai-bubble-bigger-than-the-dot-com-bubble/styleframes/index.html (native 2560x1440, 30 fps)
    python3 epoch-ledger/scripts/render.py range WS --start a --end b --quality delivery -o OUT.mp4

Same workspace preparation and mandatory preflight as build.py; no narration or captions (frames are judged as pictures).
Original implementation.
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
ROOT = HERE.parents[2]
WS = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "projects/is-the-ai-bubble-bigger-than-the-dot-com-bubble/styleframes"
sys.argv = sys.argv[:1] + [str(WS)]
import build  # noqa: E402  (treatment gate, prepare, preflight, the episode's production modules)
from kit.assemble import Scene, assemble, prepare_workspace  # noqa: E402
import common as C  # noqa: E402
import styleframes as SF  # noqa: E402

FRAMES = [  # (id, builder) — order is the review order
    ("sf1", SF.frame_boom),
    ("sf2", SF.frame_business),
    ("sf3", SF.frame_collapse),
    ("sf4", SF.frame_loss),
    ("sf5", SF.frame_ai_build),
    ("sf6", SF.frame_chip),
]
ONLY = [s for s in os.environ.get("SF_ONLY", "").split(",") if s]


def main() -> None:
    build.prepare(WS)
    prepare_workspace(WS)          # vault3d.js / three_kit.js: every <script> the page heads load must exist (a failed load stops HyperFrames waiting)
    build.preflight(build.HERE, [WS])
    sc, js_heads = [], []
    frames = [f for f in FRAMES if not ONLY or f[0] in ONLY]
    for i, (sid, fn) in enumerate(frames):
        t0 = i * SF.FRAME_LEN
        html, js = fn(sid, t0)
        sc.append(Scene(sid, t0, SF.FRAME_LEN, f'<div class="shot" id="{sid}-shot">{html}</div>', js="{\n" + js + "\n}"))
    D = len(frames) * SF.FRAME_LEN
    page = assemble(title="Style frames · Is the AI Bubble Bigger Than the Dot-Com Bubble?", duration=D, scenes=sc,
                    extra_css=C.CSS + SF.CSS, resolution=os.environ.get("EPOCH_RESOLUTION", "1440p"), vignette=True, audio="",
                    head_scripts=["vendor/peeps.js"] + SF.HEAD, ready_gate=["peeps"] + SF.GATES, ready_timeout=180)
    page = page.replace('// asset readiness gate', 'Peeps.bind(tl, Math.max(tl.duration(), %.3f));\nPeeps.ready();\n// asset readiness gate' % D, 1)
    (WS / "index.html").write_text(page)
    print("wrote", WS / "index.html", ", ".join(f"{s.id} {s.start:.1f}+{s.duration:.1f} (still at {s.start + SF.STILL_AT:.2f}s)" for s in sc))


if __name__ == "__main__":
    main()
