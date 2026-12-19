# Production-system audit — "Is the AI Bubble Bigger Than the Dot-Com Bubble?"

Date: 2026-12-03 · branch `claude/pensive-darwin-9kc9yq` (contains every commit of `main`; `main` head `4c0fe52`).
Sources of truth: `charlab/VERSIONS.md` (approval register), `STANDARD.md` §2–§3D, `QUALITY.md`, the director and
motion-craft skills, `direction/VISUAL_LANGUAGE.md`, `AI_BUBBLE_HANDOVER.md`, the P8–P13R2 reports, and the code.
Evidence was gathered by running the code, not only by reading the documentation: the full Epoch Ledger test
suite, the toolchain, the Open Peeps pipeline from its restored source, and a cross-session recovery run in a separate
container (§5).

Status words used below:
- **PRODUCTION**: approved for production use.
- **APPROVED DIRECTION / FOUNDATION**: approved as the way forward, with no production implementation approved.
- **EXPERIMENTAL**: an opt-in pilot feature.

## 1. Root cause of the character regression

1. You approved the Open Peeps 2.5D style as the primary direction for human characters at the P9 review. At the P11
   review you approved P10 as its foundation. `VERSIONS.md` records both, and `STANDARD.md` §3A.7 ("2.5D illustration
   for people"), the director's guide §3 ("What our art can do (Open Peeps 2.5D, P10–P12)") and `VISUAL_LANGUAGE.md`
   all say the same.
2. The register also says "no implementation approved for production yet". The production entry points were never
   updated, and they still route people to the custom rigs:
   - the `/epoch-ledger` command description and its kit line (`kit/characters.py`);
   - `skills/creative/epoch-ledger.md` steps 5 and 7 ("Characters use rig v3");
   - the README kit table;
   - the "Characters and acting" section of `COMPONENTS.md`;
   - `templates/episode/build.py`, which imports `maya_svg`.
3. The binding handover on `main` (`AI_BUBBLE_HANDOVER.md`) lists `kit/rig3.*` and `kit/rig4.*` under "Reuse
   (capabilities)" and never mentions the Open Peeps pipeline.
4. I followed the handover and the production skill. I did not reconcile them with the register and the director's
   guide, and my provenance check compared only against the custom-rig cast. No check existed that would have stopped
   this. It was a silent substitution, which is exactly what §6 is designed to prevent.

## 2. Capability audit

Column key:
- **Survived:** did it survive the session transition?
- **Ops:** is it operational in this container?
- **Used:** is this documentary using it?

| # | Capability | Stored in | Survived | Approval | Ops | Used | Replaced by an older implementation? | Corrective action |
|---|---|---|---|---|---|---|---|---|
| 1 | Motion-craft skill and library | `skills/creative/epoch-ledger-motion-craft.md`, `.claude/skills/epoch-ledger-motion-craft`, `kit/motion.js`, `kit/motion.py`, `kit/helpers.js`, `scripts/layout_check.mjs` | yes | PRODUCTION | yes (tests pass; one test fails only on a missing vendor file, item 18) | **partly**: craft principles yes; `motion.js` and `helpers.js` not loaded; `layout_check` not run | no | load `motion.js` where it serves a shot; run `layout_check` on every scene |
| 2 | Director skill and creative direction (§3A) | `skills/creative/epoch-ledger-director.md`, `.claude/skills/epoch-ledger-director`, `kit/treatment.py`, storyboard gate | yes | PRODUCTION | yes (treatment: 21 sequences, 0 errors) | yes | no | keep |
| 3 | **Open Peeps 2.5D characters (multicolour)** | `charlab/p8` (decoder, composer), `p9` (acting), `p10` (fast compositor, joints, wardrobe v2), `p12/cast.py` (identities, continuity) | code yes; **source assets no** (restored today, §4) | APPROVED DIRECTION + P10 FOUNDATION; implementation **EXPERIMENTAL** | yes after restore (P8 cast and P12 continuity reproduced; P8, P9 and P10 tests pass) | **no** | **yes: rig v4 custom characters** | §6, actions A1 and B1–B3 |
| 4 | Expressions, gestures, physical interactions | Open Peeps: 33 face swaps, blinks, nods, tilts, weight shifts, P10 jointed forearm and wrist (`p10/rig.mjs`). rig4: `reach`, `hold`, `express` | yes | Open Peeps techniques: FOUNDATION (P10). rig4: production kit, but not the approved look | yes | rig4 only | yes | act through Open Peeps poses, faces and joints; film-language inserts where the art cannot perform (director's guide §3) |
| 5 | Cinematic camera and composition | `kit/depth.js` (`DL.move`), `kit/camera3d.py`, P10 `cam2d` with depth parallax | yes | PRODUCTION (`depth.js`); P10 camera: FOUNDATION | yes | `depth.js` yes | no | keep; use P10 parallax for character shots |
| 6 | Depth, parallax, lighting, shadows | `kit/depth.py`/`.js`, `kit/lightfx.py`, `kit/scene3d.js` (art direction v2); P10 occlusion from the depth pass; P12 plate-matched light | yes | PRODUCTION (kit); P10 and P12 lighting: EXPERIMENTAL / FOUNDATION | yes | kit yes | no | add contact and cast shadows for Open Peeps (P9/P10 technique) |
| 7 | Three.js and selective 3D | `kit/three_kit.js` (production), `charlab/p12/three_shot.mjs`, `shot_render.mjs` (P5, "preferred experimental path for cinematic 3D") | code yes; **three r0.186.1 runtime and CC0 textures missing** | `three_kit`: PRODUCTION. P5 and P12: EXPERIMENTAL | `three_kit` yes; P5/P12 **no** until reinstalled | **no Three.js at all**: `scene3d.js` is a pure-JS vector renderer | — | use Three.js where 3D carries meaning (scale, the rack, the chip's four lives); reinstall the runtime (C2) |
| 8 | Animated financial diagrams | `kit/explain.py`, `kit/diegetic.py`, `kit/money.py`, `kit/finstate.py` (the Ledger), `scripts/figure_check.mjs` | yes | PRODUCTION; **one Ledger for figures is a hard requirement (STANDARD §2)** | yes | **no**: charts are hand-coded and figures are not drawn from one Ledger | partly | route every figure through `kit/finstate.Ledger`; use `explain` and `diegetic` builders; run `figure_check` |
| 9 | Storytelling through action (§3C) | STANDARD §3C, treatment `beats`, storytelling review | yes | PRODUCTION | yes | treatment yes; review of the rendered frames not yet done | no | run the storytelling review on the rebuilt previews |
| 10 | Adaptive pacing (§3B) | `kit/pacing.py`, treatment `pace` and `steps` | yes | PRODUCTION | yes | **no**: no `scene_plan.json`, `pacing plan` never run (workflow step 8 skipped) | — | write the scene plan (`"direction": 2`); run `kit.pacing plan` and `film` |
| 11 | Narration-to-visual sync | word-anchored builds (`W()`), `charlab/p11/visual_map.py check/inspect` (method approved at P12) | yes | `W()` PRODUCTION; method APPROVED | yes | `W()` yes; **`visual_map` check and inspect not used** | no | add the episode map; run `check` before building and `inspect` after |
| 12 | Explanatory intelligence (§3D) | STANDARD §3D, `explanation_design.md`, treatment `explanation` | yes | PRODUCTION | yes | yes (design written) | no | explanation review on the previews |
| 13 | The four creative standards (§3A–§3D) | STANDARD, QUALITY, `scripts/quality_gates.py` | yes | PRODUCTION | yes | treatment level only; **`quality_gates` never run**; no director's, storytelling or explanation review on rendered frames | — | run all gates and reviews on every preview |
| 14 | Native HyperFrames captions | `kit/captions.py` via `assemble(caption_pages=…)` | yes | PRODUCTION (required at 1440p) | yes | yes (565 pages) | no | record in the decision log that this episode overrides the `remotion` config default |
| 15 | Native 1440p 30 fps | `render.py --resolution`, `EPOCH_RESOLUTION` | yes | **optional** in config ("not the default until benchmarked"); benchmarked on this episode | yes (q01, q02 and q11 rendered) | yes | no | record the benchmark; keep 1440p for this film as you directed |
| 16 | Scene cache, isolation, private store | `scripts/render.py`, `tools/scene_store.py`, `openmontage-renders` | yes | PRODUCTION (render); store adopted (d-017) | yes | yes | no | keep |
| 17 | Narration (Kokoro `bm_george` 0.95) and Whisper | `scripts/narrate.py`, `.venv` (kokoro-onnx, faster-whisper; models cached) | yes | PRODUCTION | yes (only in `.venv`: the system Python lacks kokoro) | yes | no | preflight checks the interpreter |
| 18 | Workspace vendoring | `scripts/vendor.sh`, episode `build.py` `prepare()` | yes | PRODUCTION | **defect**: draft workspaces lack `vendor/three.min.js`; pages request it (404) | — | — | `prepare()` copies `three.min.js`; preflight checks every workspace |

### Pilot-only artefacts not recovered (not needed for production)
Eight tests fail because the pilot narration files (`projects/charlab_p10/p12/p13r/.../words.json`) were never
committed. These are development artefacts. Proposed fix: those tests skip with an explicit reason when the files
are absent, so a red test means a real regression.

## 3. Approved production vs experimental, for this documentary

- **Production (use as is):**
  - STANDARD, QUALITY, the director's and motion-craft guides;
  - assemble, captions, narrate, render, scene store;
  - treatment, scene_plan, pacing, gates and the QC scripts;
  - motion, helpers, three_kit, scene3d, depth, lightfx, plates;
  - finstate, explain, diegetic, money;
  - layout, figure and contact checks.
- **Approved direction and foundation (to be promoted with your approval):**
  - the Open Peeps 2.5D character layer;
  - P10 joints, wardrobe and fast compositor;
  - P12 cast identities and continuity;
  - the P11 narration-to-visual method.
- **Experimental (opt-in, only where a shot needs it):**
  - P5 continuous-session cinematic shot renderer;
  - P12 selective-3D renderer;
  - P12 plate-matched light;
  - P9 painterly plate filter.
- **Archived (not for this film):**
  - MPFB, converted or stylised 3D characters, the Fab businessman.
  - The pilots' casts, sets and signature devices (handover list).

## 4. Assets: restored and still missing

- **Restored and verified:**
  - `open-peeps.fig` (SHA-256 `d32f1937…`) and `Flat Assets.zip` (`2e0a4e79…`), matching the P8 register.
  - Both are stored in the private repository (`sources/open-peeps/`); CC0 permits this.
  - Restore procedure: `scripts/restore_assets.py` and `charlab/p8/ASSETS.md`.
- **Missing but reproducible:**
  - three.js r0.186.1 and its single-file bundle (npm, reachable; MIT);
  - Poly Haven CC0 textures (`charlab/assets/fetch_textures.py`; API reachable).
  - Needed only if P5/P12 3D shots are used. Proposed: install them and add them to the private store and to
    `restore_assets.py`.
- **Not recoverable, not needed:** the pilot narration and pilot renders.
- **Production backups (private):**
  - 412 files with checksums;
  - original and corrected narration, all 376 segment files, timings;
  - the 15 validated 1440p chunks and three scene renders;
  - previews, review sheets and pronunciation excerpts.

## 5. Cross-session recovery

**PASSED (2026-12-03).** A separate read-only session (`session_01M6wjYs2CsMP3iNqVExMpj8`) did the following:
1. Attached the private repository and confirmed `private = true`.
2. Cloned it and verified all 412 production checksums and both Open Peeps checksums, with 0 failures.
3. Ran `restore_assets.py`, which restored both originals and reported both present on `--check`.
4. Checked the stored narration FLAC against the committed manifest: sha256 matches, and the decoded WAV matches
   `wav_sha256` byte for byte; length 1394.75 s.

It ran in a different container (boot_id `38cb10bd…`; this session's is `021211d1…`) and committed and pushed nothing.
Chunk reuse after recovery was proven earlier in a fresh clone (all 15 chunks byte-identical, 5,011 frames reused).

## 6. Corrective action plan (for your approval)

### A · Resolve conflicting instructions (no creative change)
1. Promote the Open Peeps 2.5D layer to production status for people:
   - built on P12 `cast.py` identities, P10 joints and wardrobe, face swaps and depth occlusion;
   - mark rig v3/v4 and `kit/characters.py` as **legacy**: kept, never deleted, usable only with an approved
     exception recorded in the decision log.
   - Update `VERSIONS.md`, `COMPONENTS.md`, the README, the `/epoch-ledger` command, `skills/creative/epoch-ledger.md`
     steps 5 and 7, and `templates/episode/build.py`.
2. Correct `AI_BUBBLE_HANDOVER.md`:
   - characters: Open Peeps, not rig3/rig4;
   - resolution: 1440p for this film;
   - add a pointer to this audit.
3. Add one **capability register**, `config/capabilities.json`. For each capability it records the approved
   implementation, its status, its tests and its required assets. It becomes the single source that the entry
   points cite.

### B · Mandatory production preflight (no silent substitution)
1. `scripts/preflight.py EPISODE` checks four groups and exits non-zero on any failure.
   - **Runtime:** HyperFrames 0.9.88, Node, ffmpeg, Chromium, the `.venv` with Kokoro and Whisper and their models.
   - **Assets:** `restore_assets.py --check` for Open Peeps (plus three.js and textures when the episode uses 3D
     shots); every workspace's vendor files.
   - **Capabilities:** each registry entry the episode needs is importable and its tests pass.
   - **Compliance:**
     - the treatment checks;
     - `scene_plan.json` and the pacing plan exist;
     - the visual map checks;
     - people use the production character layer;
     - figures come from one Ledger;
     - the private store is reachable.
2. Episode `build.py` calls `preflight.require()` next to the existing treatment gate. If an approved asset or
   implementation is missing, the build stops and names it. It never falls back to an older one. The episode
   template gets the same call.
3. `/epoch-ledger` step 0 runs the preflight and `restore_assets.py` before any scene work.

### C · Restore missing runtime and fix defects
1. Vendoring: `prepare()` copies `three.min.js` into every workspace.
2. Install three r0.186.1 and its bundle, and fetch the textures if the plan uses P5/P12 3D shots. Store both in the
   private repository and add them to `restore_assets.py`.
3. Pilot-artefact tests skip with an explicit reason (item 2, last row).

### D · This documentary (creative, after A–C)
1. **Cast:**
   - fresh Open Peeps identities for Dale (1999, 2002, 2026), Ines (2009, 2026) and two packers;
   - no part reused from earlier Open Peeps casts;
   - one garment set per identity across all bodies.
   - Sheet for your approval first. The draft attached to this audit is not yet ready: its standing and bust bodies
     wear different garments, and it needs another pass.
2. **Scene plan:**
   - `scene_plan.json` (`"direction": 2`) for the whole film;
   - `kit.pacing plan`;
   - the episode visual map (`visual_map check`).
3. **Figures:** move every figure into one `kit/finstate.Ledger`; rebuild the charts with the `explain` and
   `diegetic` builders.
4. **Rebuild the opening and q11:**
   - Open Peeps people, acted through poses, faces, joints and inserts;
   - Three.js only where 3D carries meaning;
   - keep the approved one-subject-per-beat structure and q11's explanation.
5. **Checks and reviews before you see the previews:**
   - QC, layout, figure and contact checks;
   - `quality_gates`;
   - `visual_map inspect`, `pacing film`;
   - the director's, storytelling and explanation reviews.
   - Then 540p previews.
6. **Unchanged:** locked script, corrected narration, captions, 1440p30 delivery, private backups. No full render
   until you approve the previews.
