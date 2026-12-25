---
description: Produce or revise an Epoch Ledger documentary episode (finance/economics/history) in the approved style — Open Peeps 2.5D people (kit/peeps.py), HyperFrames + Three.js where 3D helps, Kokoro narration, Whisper captions, scene-cached 30 fps render.
argument-hint: [episode topic or slug, plus what to do]
---

**Step 0, before anything else (mandatory, no exceptions):** restore and verify the production system:
`python3 epoch-ledger/scripts/restore_assets.py` (Open Peeps source, three.js runtimes, CC0 textures from the private
repository; attach `openmontage-renders` first), then `python3 epoch-ledger/scripts/preflight.py epoch-ledger/episodes/<slug> --tests`
(add `--stage cast` before the scene plan exists). The capability register `epoch-ledger/config/capabilities.json` says
which implementation is approved for each capability; never substitute an older one when an approved asset or
dependency is missing: stop, restore it, or ask. Every episode `build.py` calls the same preflight and stops on failure.

**Then read, before planning a new film:** the production retrospective in the private repository
(`standards/EPOCH_LEDGER_PRODUCTION_RETROSPECTIVE_AND_CREATIVE_STANDARDS.md`, start with §0A), `epoch-ledger/STANDARD.md`
(§3I holds the sound, caption, figure, character, ending and rendering rules) and `epoch-ledger/presets/README.md`. They are
the foundation; improve on them where you can show it is better.

Read `AGENT_GUIDE.md`, then `skills/creative/epoch-ledger.md` (pre-approved decisions, episode workflow, review checklist) and `epoch-ledger/README.md` (series bible, kit layout, render workflow), then do the work described below.

- Run it on the `animation` pipeline in atelier mode with `render_runtime: "hyperframes"`; log the pre-approved decisions from `epoch-ledger/config/production.json` in `decision_log`.
- New episode: `python epoch-ledger/scripts/new_episode.py "<Title>"` → write `script.json` + `art-direction.md` → `scripts/narrate.py` → `build.py` → lint + snapshot → `scripts/render.py`.
- Reuse the kit as the capability register lists it: people are Open Peeps 2.5D (`kit/peeps.py` + `kit/peeps.js`: locked identities, faces, blinks, nods, weight shifts, joints, light and shadows) or, for paper-theater worlds, the jointed paper people of Episode 006; `kit/sets.py`, `kit/depth.js`, `kit/three_kit.js`, `kit/motion.js`, `kit/helpers.js`, `kit/explain.py`, `kit/diegetic.py`, `kit/finstate.py`, `kit/captions.py`. The custom rigs (`kit/characters.py`, rig v1–v4) are legacy: only with an approved exception in the decision log. Author every scene fresh and key it to narration word times.
- Revisions: change only the affected scene and re-render with `scripts/render.py` (cached chunks are reused). Never re-render the whole film for a one-scene change.
- Targets: 2–3 episodes/week, 8–10 min (12–13 min only when depth or context requires it; never filler); powerful hook, no logo intro; priorities are visual quality, factual accuracy, storytelling, retention.
- Delivery is native 2560×1440, 30 fps, yuv420p BT.709, no watermark (`EPOCH_RESOLUTION=1440p`); draft and review at 1080p or below. Kokoro bm_george at 0.95. No paid APIs; avoid unnecessary AI usage. Ask before changing voice, runtime, caption engine or default resolution.

Request: $ARGUMENTS

Follow `epoch-ledger/STANDARD.md`, the authoritative production standard: hard requirements (facts, the Ledger, disclosure, readable figures, gold-highlight captions, continuity, determinism and technical quality, a meaning brief first) and creative principles (concepts and key moments rather than word-by-word sync, cinematic storytelling plus animated charts where they explain the mechanism, uncrowded frames, motivated camera, characters who act like people). Run the `epoch-ledger/QUALITY.md` checklist and `scripts/qc.mjs` before asking for approval.
Check `epoch-ledger/COMPONENTS.md` before writing new components; keep it updated in the same commit.
Before writing narration, design the explanation (STANDARD §3D; the treatment's `explanation` block: core ideas, misconception, approaches considered, payoffs). Before planning shots, direct: load `skills/creative/epoch-ledger-director.md` (skill `epoch-ledger-director`), write `treatment.json` and run `python -m kit.treatment` (STANDARD §3A); storyboard the hero sequences as stills with the production tools and batch them for approval before animating; review the rendered frames with the director's review in `QUALITY.md`.
Pace for a first viewing at normal speed and tell the story through action (STANDARD §3B adaptive pacing and cognitive load, `kit/pacing.py`; §3C every narrated beat lands, slow is not static, revisions keep what worked); the treatment's `pace`, `steps` and `beats` carry this.
Before building scenes, write the full-film `scene_plan.json` (`"direction": 2`; meaning, key moments, shot ideas, acting, worlds) and run `python -m kit.scene_plan` (errors must be fixed; pacing warnings need a reason); write `visual_map.json` and run `charlab/p11/visual_map.py check` and `python -m kit.pacing plan`; put every figure in `production/figures.py` (one `kit.finstate.Ledger`). The preflight refuses scene builds until these exist and pass. After approval of the finished film, run the lessons review (STANDARD §5, step 8). After rendering, run `visual_map inspect`, `kit.pacing film`, `scripts/quality_gates.py` and the director's, storytelling and explanation reviews on the rendered frames.
When building or revising scenes, load `skills/creative/epoch-ledger-motion-craft.md` (motion language, composition, kinetic type, diagrams, data, isometric, maps, 3D on CPU, end screen) and use `kit/motion.js` / `kit/motion.py` / `kit/three_kit.js`; run `scripts/layout_check.mjs` on every changed range. Its techniques are guidance, not formulas.
