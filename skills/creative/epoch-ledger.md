# The Epoch Ledger — series production (creative skill)

> Series: finance, economics and history documentaries · Kit: `epoch-ledger/` · Runtime: HyperFrames (atelier) + Three.js
> Approved pilot: `epoch-ledger/episodes/how-banks-create-money/` (31.6 s, 1080p30)

**What it is:** the locked production method for The Epoch Ledger channel — a warm editorial
illustration look (Open Peeps 2.5D people: the artist's multicolour hand-drawn parts with locked identities, acting
through faces, head motion, weight shifts and joints, lit and shadowed in painted sets; brass-and-ink palette,
layered parallax, Three.js where 3D genuinely explains), Kokoro narration, Whisper word-synced captions, and a
scene-cached render path. It is a **series kit, not a pipeline**: episodes run on the
`animation` pipeline with `render_runtime: "hyperframes"` and atelier composition.

Read `epoch-ledger/README.md` (series bible, layout, workflow, performance) before authoring. It opens with the
mandatory reading for every new film: the production retrospective (start with §0A), then `STANDARD.md` and `presets/`.
The approved system is the foundation; look for better ways inside it (STANDARD, "A foundation, not a ceiling").

**Step 0 (mandatory):** `python3 epoch-ledger/scripts/restore_assets.py`, then
`python3 epoch-ledger/scripts/preflight.py epoch-ledger/episodes/<slug> --tests`. The capability register
`epoch-ledger/config/capabilities.json` is the single source for which implementation is approved; entries marked
legacy (the custom rigs `kit/characters.py`, rig v1–v4) need an approved exception in the decision log. A missing
approved asset or dependency stops the work; nothing falls back to an older implementation.
For HyperFrames mechanics read `skills/core/hyperframes.md`; for motion principles see
`skills/meta/bespoke-composition.md`.

## Production targets (approved — `config/production.json → production`)

- **Cadence:** 2–3 high-quality documentaries per week (replaces the earlier 20-per-month plan).
  Quality beats volume: never trade accuracy, visuals or story for speed.
- **Length:** 8–10 minutes by default. Go longer (12–13 minutes, or what the user approves for the film) only when the
  topic genuinely needs deeper explanation, historical context or detailed storytelling. **Never add filler**:
  no repeated points, padded recaps, slow holds or tangents to reach a length. Shorter and
  tight beats longer and slack.
- **Output:** 16:9, 30 fps; delivery is native 2560×1440 (Episodes 005 and 006). Draft and review at 1080p or below.
- **Narration:** Kokoro `bm_george` at 0.95 — unchanged.
- **Priorities, in order:** visual quality, factual accuracy, storytelling, audience retention.
- **Visual priorities:** detailed full-colour illustration, cinematic 3D, animated charts and
  diagrams, every visual synchronized to the narration.
- **Opening:** a powerful hook in the first seconds; never a logo intro or title card.
- **Cost:** free local tools only; no paid external APIs; avoid unnecessary AI usage
  (snapshot before rendering, preview single scenes, rely on the render cache, no speculative
  full re-renders).

## When to use

- The user asks for an Epoch Ledger episode, a "documentary for the channel", or a finance /
  economics / history explainer in the approved pilot's style (8–13 min long-form).
- Any request that names the series characters (Maya, the loan officer) or the ledger look.

## Pre-approved decisions (do not re-ask; do log them)

The user approved these with the pilot. Record each in `decision_log` at proposal with
`category` as shown, citing `epoch-ledger/config/production.json`:

| Category | Decision |
|---|---|
| `voice_selection` | Kokoro `bm_george`, speed 0.95 (free, local) |
| `render_runtime_selection` | HyperFrames for visuals (+ Three.js); captions drawn with the frames (`presets/captions.json`) |
| `composition_mode` | atelier (series kit = engine + series bible; each episode authors its own scenes) |
| `playbook_override` | Epoch Ledger series look (palette/type/illustration rules in the kit README) |
| `music_source` | original score made with free local tools, a cleared track, or none; decided per film at proposal, always under the voice (STANDARD §3I.1) |

Still ask before: changing voice, runtime, caption engine (`config → captions.engine`),
resolution/fps, adding paid providers, or using generated imagery.

The series kit is the one sanctioned exception to atelier's "never reuse creative components":
characters, palette and type are **series identity** and must stay consistent across episodes.
Scenes, compositions, metaphors and the signature device are still authored fresh per episode.

## Episode workflow

1. **Research** (animation pipeline research stage): 3–5 sourced data points; finance claims
   must be correct (cite central-bank, government or academic sources). Also gather the *explanatory material*
   (STANDARD §3D):
   - the mechanism in cause-and-effect steps;
   - the common misconception;
   - concrete cases and real numbers that convey scale;
   - the chain of consequences of the key events;
   - surprising, verifiable facts.
1a. **Explanation design** (STANDARD §3D; director's guide §6C): before writing narration, fill the treatment's
   short `explanation` block:
   - core ideas;
   - the misconception;
   - two or three explanatory approaches for each core idea, the chosen one and why;
   - the payoffs that will show why the key events mattered.

   A few lines; no approval stage.
2. **Script** → `epoch-ledger/episodes/<slug>/script.json`: one entry per narration line
   (`id`, `text`, optional `pause_after`). Budget ≈ 150 words per minute at 0.95 speed (the
   pilot measured 156 incl. pauses): 8–10 min ≈ 1,200–1,500 words; 12–13 min ≈ 1,800–1,950.
   Justify any length over 10 minutes in the proposal (what depth or context needs it).
   Write the narration from the explanation design: concrete before abstract, cause before effect, set-ups that pay
   off. Open on the hook — never a logo or title card. Structure for retention: hook → stakes →
   mechanism → turn/reveal → consequence, with a fresh visual question every 30–60 s. Pace each sequence for a first
   viewing at normal speed (STANDARD §3B): develop compositions progressively and give text and diagrams time to be read.
   Make each important beat land through the most effective action, reaction, object, metaphor or consequence (§3C).
3. **Reuse first** → check `epoch-ledger/COMPONENTS.md` (component index) before reading
   source or writing new code; update the index in the same commit as any new reusable part.
4. **Standard** → `epoch-ledger/STANDARD.md` is the authoritative production standard (hard requirements,
   creative principles, process). Craft techniques and the helper library are in
   `skills/creative/epoch-ledger-motion-craft.md` (skill `epoch-ledger-motion-craft`); they are guidance, not
   formulas.
4a. **Direction** (STANDARD §3A) → load `skills/creative/epoch-ledger-director.md` (skill `epoch-ledger-director`).
   - Write `treatment.json` (template `templates/episode/treatment.json`): thesis (understand and feel), through-line,
     story worlds, and per sequence the concepts considered (the literal baseline included), the choice and its
     reason, accuracy notes, the human anchor, acting and motivated transitions.
   - Run `python -m kit.treatment`; it writes `treatment.md`.
   - Storyboard the 3–5 hero sequences as stills with the production tools and batch them for approval
     (`--gate motion`) before animating. Every other sequence is still directed.
   - Creative quality is judged on the rendered frames (`QUALITY.md` director's review), not on fields or tests.
5. **Brief + plan** → for each passage write `meaning` (what / why / consequence), the key moments and the shot
   ideas with reasons, in the full-film `scene_plan.json` (`"direction": 2`: world, acting and transition_in per shot), then the
   narration-to-visual map `visual_map.json` (`charlab/p11/visual_map.py check`) and `python -m kit.pacing plan`; `python -m kit.scene_plan` reports errors (objective
   problems) and warnings (pacing — answer with a reason). Figures come from one `kit/finstate.Ledger` in
   `production/figures.py`. The preflight refuses scene builds until all of these exist and pass. Tools:
   `kit/scene3d.js` + `kit/plates.py` (sets), `kit/depth.js` (camera, parallax), `kit/lightfx.py`,
   `kit/peeps.py` + `kit/peeps.js` (people), `kit/three_kit.js` (selective 3D),
   `kit/money.py`, `kit/explain.py` (charts), `kit/finmech.py`, `kit/diegetic.py`; stills via `scripts/still.mjs`
   for approval before motion when the look changes.
6. **Narration** → `python epoch-ledger/scripts/narrate.py epoch-ledger/episodes/<slug>`
   (per-line TTS, trimmed, breaths, −16 LUFS, Whisper `small.en` words, caption pages, SRT).
7. **Build** → `episodes/<slug>/build.py` using `kit.assemble.Scene`. Land each beat's **key moments** on the
   Whisper time of the words that name them (`W("semiconductor", "c05_02")` raises if a word is missing, so script
   edits cannot silently desync); other motion may lead or follow (STANDARD §3). People are Open Peeps 2.5D:
   `peeps.Cast(BODIES, IDENTITIES)` locks each identity (head parts, skin, hair, wardrobe by role) and validates every
   variant; `cast.add_js(...)` places a person in a shot with faces, blinks, nods, tilts, weight shifts, a path and
   jointed limbs keyed to the narration (`kit/peeps.js`, behind the `ready_gate=["peeps"]` asset gate). The custom
   rigs (`kit/rig3.py`/`rig4.py`, `kit/rig.py`, `kit.characters`) are legacy, kept for the pilot scenes and usable only
   with an approved exception. Use `kit/motion.js`, `kit/helpers.js` and `kit/three_kit.js` where they serve the
   scene (3D only where it improves understanding).
8. **Check** → `npx --yes hyperframes@0.9.88 lint` (0 errors); `snapshot` contact sheets at the key moments;
   `node epoch-ledger/scripts/layout_check.mjs WS/index.html --start a --end b` (text);
   `node epoch-ledger/scripts/qc.mjs WS/index.html [--video OUT.mp4]` (determinism, black/flash/frozen frames,
   loudness, timing study). Render a short motion sample of each priority sequence
   (`render.py range WS --start a --end b`) and watch it with sound and muted, then run
   `epoch-ledger/QUALITY.md` (the approval checklist) before asking for approval.
9. **Preview** changed scenes only: `render.py scene WS <id> --preview`.
10. **Final** → `render.py render WS -o projects/<slug>/renders/final.mp4`, built with
   `EPOCH_RESOLUTION=1440p` (scenes stay authored at 1920×1080; each scene is zoomed 4/3 so vectors
   and 3D re-rasterise sharply). Captions are drawn with the frames (`presets/captions.json`).
   Render only after a complete low-resolution version is approved; back up each piece as it is
   finished (`scripts/vault.py`). The kit sizes the root to the output frame and zooms each
   top-level clip (never the root); confirm in a snapshot that the frame is filled edge to edge.
11. **Verify the exported file** → the `QUALITY.md` list "The exported file": `ffprobe` (2560×1440,
   30 fps, yuv420p, BT.709, AAC 48 kHz), `scripts/check_frames.py`, `check_color.py` and
   `audit_effects.py`, loudness on the decoded AAC, captions against the voice, master restored from backup.
12. **Learn** → after the user approves the film, the lessons review in STANDARD §5, step 8.

## Reuse without repetition

Reusing kit components is expected; looking the same every week is not. Per episode:

- Re-stage kit pieces: new camera moves, framing, scale, lighting and accent colours; new
  vault shots rather than the pilot's; characters in new poses, places and props.
- Every scene's primary subject differs from its neighbours; no episode reuses a previous
  episode's hero shot or signature device.
- Each episode gets at least one new illustrated set or 3D scene and its own signature device.
- Charts and diagrams are built for this episode's data (accurate scales, labelled sources),
  never copied from a previous episode.
- Distinctness review before final render: "Could this frame belong to last week's episode?"
  If yes, re-stage it.

## Factual accuracy

- Every number, date and claim in narration or on screen traces to a cited source recorded in
  the research brief; prefer central banks, statistics offices, official histories and
  peer-reviewed work. Charts show real data with correct units and time ranges.
- Simplify without misleading: name the important caveat when a simplification hides one.

## Authoring rules that keep renders cheap

- One `Scene` per narrative beat; its CSS/JS stay inside the scene (the assembler wraps them in
  `/*scene:<id>*/` regions). Shared code changes invalidate every cached chunk — keep helpers stable.
- Give the vault (or any long-lived layer) explicit `shots`; it only draws inside them.
- Prefer HTML for text (webfonts do not apply inside SVG `<text>`); keep SVG for drawings.
- Deterministic only: no `Math.random()` / `Date.now()`; use the seeded helpers.

## End screen

Last 5–20 s only: `endscreen_html()` + `mEndScreen()` over a live continuation of the final
world. There is no logo intro or sting anywhere in an episode.

## Narration and dialogue (permanent standard)

Narration is an independent voice-over, not character dialogue.
- **Characters never lip-sync to the narrator.** No mouth motion is driven by, or timed to, the
  Kokoro narration track. A narrated scene with a character on screen has closed or resting mouths.
- **Narrated scenes are acted, not voiced.** Prioritise natural body language, subtle breathing,
  blinking, eye movements and gaze that leads the head, emotional expressions, meaningful gestures
  and interaction with the environment (documents, desks, tools, other people).
- **Lip sync is opt-in, per line.** It is enabled only when the script gives a character an
  explicit line of dialogue with an assigned speaking voice (a Kokoro voice distinct from the
  narrator). Then, and only for that line's time range:
  - Rig v4: `say(id, start, end)`; nothing else moves a Rig v4 mouth.
  - Character lab: `charlab/lipsync.py` (line → voice → visemes), `charlab/splice_dialogue.py`
    (places it between narration lines), and an actor `speech: [{t, src}]` entry in the shot.
- **Off by default.** Without `say()` calls or a `speech` entry, no mouth moves. The lip-sync tools
  stay in the kit as an optional capability; do not remove them, and do not add them to
  narrator-only scenes.
- Captions still follow the voice: narration and dialogue alike.
- **Judge the narration by ear, without the picture, before it is locked** (STANDARD §3I.3): what each one has and what all have
  together go in two sentences. `epoch-ledger/scripts/ear_check.py` marks likely misreadings; a person decides.
- **A late change of one line** follows Episode 006 `narration_r53/CHANGE.md` (same voice shown first, the words fitted to the
  time, everything else bit-identical) and `epoch-ledger/scripts/replace_span.py` for the finished films (STANDARD §3I.7).

## Known limits (say them up front)

- People are the Open Peeps artist's drawings: they act through the artist's poses and expressions (face swaps),
  head motion, weight shifts and the joints cut for a pose (`charlab/p10/rigs`); a new gesture needs a new rig cut
  for that pose, and actions the drawing cannot perform use film-language inserts (hands, objects). No lip-sync.
- 3D is low-poly procedural geometry (no downloaded models, no GPU): good lighting, shadows and
  camera work, but not photoreal.
- No free music source in the cloud environment; no GPU, so CPU rendering ≈ 14 min per minute
  of video for a first render at 1080p (≈ 2–3 h for a 10-minute episode; see the kit README
  for the cached path). 1440p has 1.78× the pixels; Episode 006 took about 5 s of one core per frame at 1440p.
