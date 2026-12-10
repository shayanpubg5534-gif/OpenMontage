"""Phase 5 storyboard builder: sb_scenes_a/b.py (data) + timing.py (sentence timings) →
  scene_plan.json   (kit.scene_plan, "direction": 2; also read by kit.pacing plan: shots, events, text)
  STORYBOARD.md     (narration-aligned, scene by scene, with the six STANDARD §3F choices per scene)
  checks.json       (the builder's own checks: evidence badges, sources, label length, reading time, order)
Run from this folder: python3 build_storyboard.py. Then, from epoch-ledger/:
  python -m kit.scene_plan episodes/american-housing-affordability/phase5/scene_plan.json
  python -m kit.pacing plan episodes/american-housing-affordability/phase5/scene_plan.json --out <dir>
Times are estimates (timing.py calibration); after narration exists, every shot is re-keyed to its cue word."""
import json
import re
from pathlib import Path

import timing
from sb_common import BADGES, BADGE_TEXT, SRC
from sb_scenes_a import SCENES_A
from sb_scenes_b import SCENES_B, END_SCREEN_S

HERE = Path(__file__).resolve().parent
SENT = timing.sentences()
IDX = {k: (t, a, b, c) for k, c, t, a, b in SENT}
SCENES = SCENES_A + SCENES_B
WORLD_NAMES = {w["id"]: w["place"] for w in json.loads((HERE.parent / "treatment.json").read_text())["worlds"]}
COMPONENTS = {
    "peeps": "kit/peeps.py Cast + peeps.js (Open Peeps 2.5D)", "scene3d": "kit/scene3d.js S3 sets, kit/plates.py cached plates, kit/depth.py layers",
    "lightfx": "kit/lightfx.py (sky, haze, beams, grade)", "diegetic": "kit/diegetic.py objects + finstate.Ledger figures",
    "motion.js": "kit/motion.js (mCount, mBars, mLine, mDrawOn, mCamera)", "kinetic-type": "kit/motion.py ktext + mReveal/mWordsAt",
    "standalone-chart": "kit/explain.py-style chart from the Ledger, mobile layout", "diagram": "kit/motion.py diagram_node/edge + mDiagram",
    "iso": "kit/motion.py iso, iso_box, iso_grid", "map": "kit/motion.py world_map_svg / regions from kit/data", "2.5d": "kit/depth.py layered plates",
    "three_kit": "kit/three_kit.js ELK3D.keyCam (crane)", "photo-archive": "document plate from the stored primary source (renders repo)",
}
NEW_COMPONENTS = ["hourglass (glass, deterministic sand stream, MODEL tag)", "split-flap rate board", "calendar of years (cell fill)",
                  "brick walls with course-level time-lapse and chalk lines", "rate-flag mailbox icon array (30 lots)",
                  "receding-door hallway (set extension while the camera is locked)"]


def at(a):
    """anchor → seconds. 'k' start, 'k+f' fraction of the sentence, 'k>s' seconds after its end"""
    m = re.fullmatch(r"([a-z0-9_]+\.\d+)(?:([+>])([0-9.]+))?", a)
    if not m: raise ValueError(a)
    t, s0, s1, _ = IDX[m.group(1)]
    if not m.group(2): return s0
    v = float(m.group(3))
    return s0 + v * (s1 - s0) if m.group(2) == "+" else s1 + v


def words(s): return len(re.findall(r"[A-Za-z0-9%$.,'’×→≈≤+-]+", s))


def fmt(t): return f"{int(t // 60)}:{t % 60:04.1f}"


TREAT = json.loads((HERE.parent / "treatment.json").read_text())
SEQ_WORLDS = {q["id"]: set(q["worlds"]) for q in TREAT["sequences"]}
world_errors = [f"{sc['id']}: world {w} is not in sequence {sc['seq']}'s worlds {sorted(SEQ_WORLDS[sc['seq']])}"
                for sc in SCENES for w in sc["world"].split("+") if w not in SEQ_WORLDS[sc["seq"]]]
USED_WORLDS = sorted({w for sc in SCENES for w in sc["world"].split("+")})
world_errors += [f"treatment world {w} is used by no scene" for w in WORLD_NAMES if w not in USED_WORLDS]
from sb_merges import MERGES


def _tat(sh, t0, t1):
    """absolute appearance time of each text item of a shot, as the builder would place it"""
    if sh.get("tat"): return [at(a) if isinstance(a, str) else a for a in sh["tat"]]
    return [t0 + min(0.7 + 0.8 * n, max(0.0, (t1 - t0) * 0.6)) for n in range(len(sh["txt"]))]


def apply_merges():
    """fold each absorbed shot into its kept shot (sb_merges.py); text keeps the times it had"""
    flat = [s for sc in SCENES for s in sc["shots"]]
    starts = {s["id"]: at(s["at"]) for s in flat}
    order = [s["id"] for s in flat]
    end_of = {sid: (starts[order[k + 1]] if k + 1 < len(order) else None) for k, sid in enumerate(order)}
    for gone, (keep, (med, what), ov) in MERGES.items():
        sc = next(sc for sc in SCENES if any(s["id"] == gone for s in sc["shots"]))
        A = next(s for s in sc["shots"] if s["id"] == keep); B = next(s for s in sc["shots"] if s["id"] == gone)
        cur = [s["id"] for c in SCENES for s in c["shots"]]
        assert cur.index(gone) == cur.index(keep) + 1, (keep, gone)      # adjacent once earlier merges are applied
        ta = _tat(A, starts[keep], starts[gone]); tb = _tat(B, starts[gone], end_of[gone])
        txt, tat = [], []
        for x, t in list(zip(A["txt"], ta)) + list(zip(B["txt"], tb)):
            if x in ov.get("drop", []): continue
            txt.append(ov.get("join", {}).get(x, x)); tat.append(t)
        A["txt"], A["tat"] = txt, tat
        A.pop("tend", None)
        A["see"] = A["see"] + " Then, without a cut: " + B["see"]
        A["dev"] = list(A.get("dev", [])) + [(B["at"], med, what)] + list(B.get("dev", []))
        A["act"] = list(A.get("act", [])) + list(B.get("act", []))
        A["badge"] = list(dict.fromkeys(A["badge"] + B["badge"])); A["src"] = list(dict.fromkeys(A["src"] + B["src"]))
        A["und"] = A["und"] + " " + B["und"]; A["cons"] = B["cons"]
        A["merged"] = gone
        for k in ("sz", "pace", "cam", "hold"):
            if k in ov: A[k] = ov[k]
        A.pop("ins", None) if A.get("sz") != "insert" else None
        sc["shots"].remove(B)


apply_merges()
shots = []
for sc in SCENES:
    for i, s in enumerate(sc["shots"]):
        shots.append((sc, i, s, at(s["at"])))
END = SENT[-1][4] + END_SCREEN_S
checks = {"worlds": world_errors, "order": [], "evidence": [], "sources": [], "label_words": [], "text_lines": [], "reading_time": [], "acting": []}
plan_shots, events, texts = [], [], []
for j, (sc, i, s, t0) in enumerate(shots):
    t1 = shots[j + 1][3] if j + 1 < len(shots) else END
    if t1 - t0 <= 0: checks["order"].append(f"{s['id']}: ends before it starts ({t0:.1f}–{t1:.1f})")
    narr = " ".join(t for k, c, t, a, b in SENT if a < t1 - 0.05 and b > t0 + 0.05)
    data_txt = [x for x in s["txt"] if re.search(r"\d", x) and not re.match(r"^\d · ", x) and not re.fullmatch(r"\d{4}", x) and "chapters" not in x]  # bare years and chapter refs are not figures
    if data_txt and not set(s["badge"]) & {"M", "MD", "E", "D", "R"}:
        checks["evidence"].append(f"{s['id']}: figures on screen without a data badge: {data_txt}")
    if data_txt and not s["src"]: checks["sources"].append(f"{s['id']}: figures on screen without a source: {data_txt}")
    for x in (ln for t in s["txt"] for ln in t.split(" ¶ ")):         # a block (a tag, a card) is one item of short lines
        if words(x) > 7 and not x.startswith("Why Buying") and not x.startswith("Sources:"):
            checks["label_words"].append(f"{s['id']}: '{x}' has {words(x)} words (labels ≤ 7)")
    if len(s["txt"]) > 4: checks["text_lines"].append(f"{s['id']}: {len(s['txt'])} text items (≤ 4 besides captions)")
    if s.get("tat"):                                                  # explicit stagger: each line keyed to its own word
        assert len(s["tat"]) == len(s["txt"]), s["id"]
        ta = [at(a) if isinstance(a, str) else a for a in s["tat"]]
        ends = [at(e) if (s.get("tend") and s["tend"][n]) else t1 for n, e in enumerate(s.get("tend") or [None] * len(s["txt"]))]
        need = max(0.0, max(a - t0 + 0.5 + words(x) / 3 - (e - t1) for a, x, e in zip(ta, s["txt"], ends)))
    else:
        need = sum(0.5 + words(x) / 3 for x in s["txt"]) * 0.8      # staggered reveals overlap: 80 % of the serial sum
    if s["txt"] and need > (t1 - t0) + 0.01:
        checks["reading_time"].append(f"{s['id']}: on-screen text needs ≈{need:.1f} s, shot is {t1 - t0:.1f} s")
    if "peeps" in s["tech"] and not s.get("act"): checks["acting"].append(f"{s['id']}: people on screen without acting")
    graphics = []
    for x in s["txt"]:
        kind = "diegetic" if ("diegetic" in s["tech"] or "map" in s["tech"] or "iso" in s["tech"]) else ("standalone" if "standalone-chart" in s["tech"] else "overlay")
        g = {"kind": kind, "what": x.replace(" ¶ ", " / ")}
        if kind == "overlay": g["why"] = "kinetic label on the narration's words; the figure or term must be readable on a phone without sound"
        graphics.append(g)
    for b in s["badge"]:
        graphics.append({"kind": "overlay", "what": f"evidence badge: {BADGE_TEXT[b]}", "why": "the evidence class must be visible so a model, estimate or metaphor is never read as an observation"})
    if not graphics: graphics.append({"kind": "caption", "what": "captions only", "why": "the picture carries the beat"})
    tr = s.get("tr") or (f"cut on the cue word '{s['cue']}' inside {sc['title']} (same world, next development)" if i else sc["anim"].split(".")[0])
    shot = {
        "id": s["id"], "scene": sc["id"], "sequence": sc["seq"], "beat": {"t": f"{t0:.2f}-{t1:.2f}", "narration": narr or "(no narration: breath or end screen)", "cue": s["cue"]},
        "understanding": s["und"], "shot": s["sz"], "focal_point": s["see"].split(".")[0], "camera": s["cam"], "lighting": sc["light"],
        "technique": s["tech"], "components": [COMPONENTS[t] for t in s["tech"] if t in COMPONENTS],
        "graphics": graphics, "rationale": s["why"], "meaning": {"what": s["und"], "why": s["why"], "consequence": s["cons"]},
        "world": f"{sc['world']}: {sc['title']}", "transition_in": {"motive": tr}, "pace": s["pace"],
        "picture": s["see"], "on_screen_text": [x.replace(" ¶ ", " / ") for x in s["txt"]], "evidence": [BADGES[b][0] for b in s["badge"]], "sources": [SRC[k] for k in s["src"]],
    }
    if s.get("act"): shot["acting"] = [dict(zip(("who", "wants", "does", "feels"), a)) for a in s["act"]]
    if s.get("hold"): shot["hold_reason"] = s["hold"]
    if s.get("ins"): shot["insert_reason"] = s["ins"]
    plan_shots.append(shot)
    events.append({"id": f"{s['id']}-cut", "t": round(t0, 2), "medium": "cut", "shot": s["id"]})
    for n, (a, med, what) in enumerate(s.get("dev", [])):
        t = at(a)
        if not (t0 - 0.05 <= t <= t1 + 0.05): checks["order"].append(f"{s['id']}: development '{what}' at {t:.1f}s is outside the shot ({t0:.1f}–{t1:.1f})")
        if abs(t - t0) < 0.35 and med in ("reveal", "camera"): continue   # the cut itself carries it
        e = {"id": f"{s['id']}-d{n}", "t": round(t, 2), "medium": med, "shot": s["id"], "what": what}
        if med == "camera": e["motivated"] = s["cam"]
        events.append(e)
    for n, x in enumerate(s["txt"]):
        if s.get("tat"): a = at(s["tat"][n]) if isinstance(s["tat"][n], str) else s["tat"][n]
        else: a = t0 + (0.05 if s["pace"] == "transition" and s["cue"] == "(breath)" else min(0.7 + 0.8 * n, max(0.0, (t1 - t0) * 0.6)))  # chapter cards: text is the only element
        e1 = at(s["tend"][n]) if s.get("tend") and s["tend"][n] else t1      # a label that stays in frame into later shots
        texts.append({"text": x.replace(" ¶ ", " / "), "t0": round(a, 2), "t1": round(e1, 2), "role": "key" if n == 0 else "support"})

plan = {"episode": "american-housing-affordability", "direction": 2,
        "_note": "Phase 5 plan for approval. Times are estimates from timing.py (125.9 wpm + 0.55 s per sentence + 2.5 s per chapter); every shot is re-keyed to its cue word in words.json after narration is generated.",
        "duration": round(END, 2), "shots": plan_shots, "events": events, "text": texts,
        "new_components": NEW_COMPONENTS}
(HERE / "scene_plan.json").write_text(json.dumps(plan, indent=1, ensure_ascii=False) + "\n")
(HERE / "checks.json").write_text(json.dumps(checks, indent=1, ensure_ascii=False) + "\n")

# ---------- STORYBOARD.md ----------
L = ["# Episode 006 storyboard: Why Buying a House in America Got So Hard", "",
     "Phase 5 planning for approval. Nothing here is animated, voiced or rendered.", "",
     f"- Narration: Revision 5.1 (`../phase6b/script/`: Revision 5 in `../phase4_final/` plus the authorized c5_07 accuracy correction), {len(SENT)} sentences, estimated {fmt(SENT[-1][4])} plus a {END_SCREEN_S:.0f} s end screen.",
     f"- {len(SCENES)} scenes, {len(plan_shots)} shots, {len(USED_WORLDS)} worlds (all new to the series). Treatment: `../treatment.md`. Production plan, execution plans, transitions, retention and test scenes: `PRODUCTION_PLAN.md`.",
     "- Times are estimates from the narration calibration. After narration is generated, each shot is re-keyed to its cue word (Whisper word times), so a shot's length can move by a second or two.",
     "", "## Evidence labels used on screen", "", "Every element that carries a number or a claim shows one of these. Its wording on screen is in brackets.", ""]
L += [f"- **{v[0]}** [{BADGE_TEXT[k]}]: {v[1]}." for k, v in BADGES.items()]
L += ["", "## Scene index (environment variety, STANDARD §3F)", "", "| Scene | Time | World | Palette | Light |", "|---|---|---|---|---|"]
for sc in SCENES:
    a = at(sc["shots"][0]["at"])
    cut = lambda x, n: (x.split(". ")[0] if len(x.split(". ")[0]) <= n else x[:n].rsplit(" ", 1)[0] + "…").rstrip(".")
    L.append(f"| {sc['id']} {sc['title']} | {fmt(a)} | {sc['world']} | {cut(sc['pal'], 95)} | {cut(sc['light'], 80)} |")
for sc in SCENES:
    a = at(sc["shots"][0]["at"])
    L += ["", f"## {sc['id']} · {sc['title']} ({fmt(a)})", "", f"**Purpose.** {sc['purpose']}", "",
          "**STANDARD §3F choices**", "",
          f"1. Environment and historical setting: {sc['env']}",
          f"2. Colour palette: {sc['pal']}",
          f"3. Lighting and atmosphere: {sc['light']}",
          f"4. Composition and camera perspective: {sc['comp']}",
          f"5. Depth and spatial relationships: {sc['depth']}",
          f"6. Animation and transition language: {sc['anim']}", ""]
    for sh in [p for p in plan_shots if p["scene"] == sc["id"]]:
        t0, t1 = (float(x) for x in sh["beat"]["t"].split("-"))
        L += [f"**{sh['id']}** · {fmt(t0)}–{fmt(t1)} ({t1 - t0:.1f} s) · {sh['shot']} · pace: {sh['pace']} · cue: “{sh['beat']['cue']}”", "",
              f"- Narration: {sh['beat']['narration']}",
              f"- Picture: {sh['picture']}",
              f"- Camera: {sh['camera']}",
              f"- On screen: {' / '.join(sh['on_screen_text']) if sh['on_screen_text'] else 'captions only'}",
              f"- Evidence: {', '.join(sh['evidence']) if sh['evidence'] else 'title card'}"]
        if sh["sources"]: L.append(f"- Source credit: {'; '.join(sh['sources'])}")
        for ac in sh.get("acting", []): L.append(f"- Acting: {ac['who']} wants {ac['wants']}; {ac['does']}; feels {ac['feels']}.")
        L += [f"- Transition in: {sh['transition_in']['motive']}", f"- Why: {sh['rationale']}", ""]
L += ["## New components this plan needs", "", "Each is built with the existing kit at its pinned versions and indexed in `COMPONENTS.md` when built.", ""] + [f"- {c}" for c in NEW_COMPONENTS]
(HERE / "STORYBOARD.md").write_text("\n".join(L) + "\n")
print(f"{len(SCENES)} scenes, {len(plan_shots)} shots, {len(events)} events, {len(texts)} text items, duration {fmt(END)}")
for k, v in checks.items(): print(f"{k}: {len(v)}", *(f"\n   {x}" for x in v[:12]))
