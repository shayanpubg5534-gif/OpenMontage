"""Episode builder: __TITLE__ (Epoch Ledger).

  python epoch-ledger/scripts/narrate.py epoch-ledger/episodes/__SLUG__     # narration + timings first
  python epoch-ledger/episodes/__SLUG__/build.py                          # → projects/__SLUG__/hyperframes/index.html
  EPOCH_RESOLUTION=1440p python epoch-ledger/episodes/__SLUG__/build.py WS  # optional 2560x1440 build
  EPOCH_RESOLUTION=540p python epoch-ledger/episodes/__SLUG__/build.py projects/__SLUG__/draft  # 960x540 draft

Every scene is a kit.assemble.Scene with its own html/css/js so render.py can cache it.
Key every animation to narration times (`line(id)`) or Whisper word times (`word(...)`),
never to hand-typed seconds.
"""
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
KIT_ROOT = HERE.parents[1]
sys.path.insert(0, str(KIT_ROOT))
sys.path.insert(0, str(KIT_ROOT / "scripts"))

from kit.assemble import Scene, assemble, prepare_workspace  # noqa: E402
from kit.gates import Gates  # noqa: E402
from kit.treatment import require  # noqa: E402
from kit import peeps  # noqa: E402   people: Open Peeps 2.5D (config/capabilities.json "characters")
from preflight import require as preflight  # noqa: E402
from kit.sets import bank_street, street_foreground  # noqa: E402

require(HERE)   # STANDARD §3A: no animation before the treatment checks and the hero storyboard is approved
WORKSPACE = Path(sys.argv[1]) if len(sys.argv) > 1 else KIT_ROOT.parent / "projects" / "__SLUG__" / "hyperframes"
prepare_workspace(WORKSPACE)
preflight(HERE, [WORKSPACE])   # mandatory: runtime, assets, capabilities, scene plan, pacing, visual map, figures Ledger
ART = HERE / "artifacts"
timing = json.loads((ART / "narration_timing.json").read_text())
words = json.loads((ART / "words.json").read_text())
pages = json.loads((ART / "caption_phrases.json").read_text())
D = timing["total"]
LINES = {s["id"]: s for s in timing["segments"]}
# Quality-gate settings are generated from this build (never written by hand). When the episode shows money, pass
# finance=kit.finmodel.Scenario(...) and draw every figure from G.value(...); tag figures with G.fig(...), charts with
# G.chart(...) and their marks with G.mark(...). Prop holds (R4.hold) are found in the built page automatically.
G = Gates(words=ART / "words.json")


def line(i):
    """(start, end) of a narration line by id."""
    return LINES[i]["start"], LINES[i]["end"]


def word(text, after=0.0):
    """Start time of the first Whisper word matching `text` at or after `after` seconds."""
    t = text.lower().strip(".,!?")
    return next(w["start"] for w in words if w["start"] >= after and w["word"].lower().strip(".,!?") == t)


# The episode's people: one locked identity each (head parts, skin, hair, wardrobe by garment role), wearing only
# bodies that depict the same garments. Role maps come from `node epoch-ledger/charlab/p10/wardrobe2.mjs IN.svg --probe`.
# Legacy custom rigs (kit/characters.py, rig v3/v4) need an approved exception in the decision log.
BODIES = {"pose/standing/pointing_finger-1": {0: "skin", 1: "shoes", 2: "top"}}
CAST = peeps.Cast(BODIES, {"customer": dict(
    head={"HEAD": "head/Short 4", "FACIAL HAIR": "facial-hair/* None", "ACCESORIES": "accessories/* None"},
    skin="#c8946d", hair="#2a1d16", wardrobe={"top": "#2f5d73", "shoes": "#3a2a20"}, bodies=list(BODIES))})

XF = 0.3  # crossfade overlap between scenes
h0, h1 = line("hook")
c0, c1 = line("customer")
r0, r1 = line("reveal")

scenes = [
    Scene("s1", 0, round(c0 - 0.1 + XF, 2),
          html='<div class="label" id="s1-kicker" style="position:absolute;left:110px;top:100px;color:#d4a24c">The question</div>',
          js=f"tl.fromTo('#s1-kicker',{{opacity:0,y:16}},{{opacity:1,y:0,duration:.5,ease:'power3.out'}},0.1);"),
    Scene("s2", round(c0 - 0.1, 2), round(r0 - c0 + XF, 2),
          html=bank_street("s2") + '<div class="stage" style="position:absolute;inset:0"></div>' + street_foreground("s2"),
          # act on the narration: walk in, look up at the bank (face), point as the line lands (elbow joint)
          js=(f"tl.fromTo('#s2',{{opacity:0}},{{opacity:1,duration:{XF}}},{c0 - 0.1});"
              + CAST.add_js("s2-customer", "customer", "pose/standing/pointing_finger-1", host="#s2 .stage", x=520, y=900,
                            height=460, rig="pointing_finger-1", disc_role="top", path=[[c0, 300, 900], [c0 + 2.4, 520, 900]],
                            faces=[[c0, "Calm"], [c0 + 2.6, "Serious"]], blinks=peeps.blinks(2, c0, r0), nods=[[c0 + 3.0, .5]],
                            joints={"fore": [[c0, 0], [c0 + 3.2, 0], [c0 + 3.7, -32]]}))),
]

vault = {"shots": [
    {"start": 0, "end": c0 + 0.2, "dur": c0, "camFrom": [-0.6, -0.5, 13.8], "camTo": [-1.9, 0.3, 10.6],
     "lookAt": [-3.4, -0.5, 0], "coins": True, "hubSpin": 0.05, "lock": False, "materialize": False},
    {"start": r0 - 0.3, "end": float("inf"), "dur": r1 - r0 + 1, "camFrom": [-4.4, -0.6, 9.0], "camTo": [-2.6, 0.4, 12.6],
     "lookAt": [-2.4, -2.2, 1.2], "coins": False, "hubSpin": 0, "lock": True, "materialize": True}],
    "materialize": {"start": r0 + 1, "dur": 1.5, "notesStart": r0 + 1.5, "notesDur": 1.0, "spinStart": r0 + 1.1,
                    "spinDur": 3.4, "glowFadeStart": r0 + 2.5, "glowFadeDur": 1.5, "at": [-2.4, 3.6]}}

CONFIG = json.loads((KIT_ROOT / "config" / "production.json").read_text())
engine = CONFIG["captions"]["engine"]
# 1080p is the default; EPOCH_RESOLUTION=1440p builds the optional QHD variant (not default until benchmarked).
resolution = os.environ.get("EPOCH_RESOLUTION", CONFIG["render"]["default_resolution"])
html = assemble(title="__TITLE__", duration=D, scenes=scenes, vault=vault, resolution=resolution,
                caption_pages=pages if engine == "hyperframes" else None, head_scripts=["vendor/peeps.js"], ready_gate=["peeps"])
# the people layer registers once for the whole film; the gate holds the timeline until every layer is rasterised
html = html.replace('window.__timelines["main"] = tl;', f'Peeps.bind(tl, {D:.3f});\nPeeps.ready();\nwindow.__timelines["main"] = tl;', 1)
(WORKSPACE / "index.html").write_text(html)
gates = G.write(WORKSPACE, scenes=scenes, video=WORKSPACE.parent / "renders" / "final.mp4")
print("wrote", WORKSPACE / "index.html")
print("gates", gates, "→ python epoch-ledger/scripts/quality_gates.py", gates, "--out", WORKSPACE.parent / "gates")
