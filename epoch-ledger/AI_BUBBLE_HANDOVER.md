# Handover: "Is the AI Bubble Bigger Than the Dot-Com Bubble?" (first full production)

Written 2026-11-28, from main at `299f7ca` (PR #6). Read this before doing anything on this documentary.

> **Corrected 2026-12-03 (production audit, approved by the user).** Read
> `episodes/is-the-ai-bubble-bigger-than-the-dot-com-bubble/PRODUCTION_AUDIT.md` first. Binding corrections:
> - **People are Open Peeps 2.5D** (`kit/peeps.py` + `kit/peeps.js`), a fresh episode-specific cast in the approved
>   multicolour hand-drawn style. Rig v3/v4 (`kit/rig3.*`, `kit/rig4.*`) and `kit/characters.py` are legacy and were
>   rejected for this film; they are not to be used.
> - **Delivery is native 2560×1440 at 30 fps** (no upscaling); 540p drafts for previews.
> - **Step 0:** `scripts/restore_assets.py`, then `scripts/preflight.py EPISODE --tests`; the episode build runs the
>   same preflight and stops on any failure. The capability register is `config/capabilities.json`.
> - Selective Three.js where 3D genuinely helps comprehension (three.js runtimes and textures restore from the
>   private repository).
Nothing has been produced yet: no narration, renders, treatment or storyboard exist for the new production.

## Decisions made by the user (binding)

1. **This is real production, not a pilot.** General system development is paused until one or two documentaries
   are produced and evaluated. No new pilots and no experimental development.
2. **Start from the beginning of the complete workflow** (below). Do not reuse previous pilot visuals, footage,
   scene compositions or creative sequences. The previous pilots were development experiments, not templates.
3. **Reuse capabilities and standards, not creative execution.** Create new characters, environments, visual
   concepts, examples, metaphors and sequences specifically for this documentary. Preserve the channel identity
   (palette, Fraunces/Inter type, gold-highlight captions, Kokoro `bm_george` at 0.95, 30 fps (this film: native 1440p), no music, no logo
   intro) and the technical kit. Creative direction is not restricted to previous pilots.
4. **Fresh episode folder.** Scaffold a new folder; keep `episodes/ai-bubble-vs-dot-com/` untouched as an archive
   (see its `ARCHIVED.md`).
5. **Length: about 18 minutes is an accepted exception** if the content genuinely justifies it. No filler, and do
   not cut valuable explanation just to shorten it.
6. **Script:** the user holds the complete 10-chapter script; the repo copy is
   `episodes/ai-bubble-vs-dot-com/script.json`. Do not rewrite it unilaterally. If explanation design (STANDARD §3D)
   finds a stronger example or analogy, propose the change for approval. Confirm with the user that their copy
   matches the refined script (1,986 words, with the 78% and $2,200 corrections).
7. **Verify before production:** every financial figure, historical comparison and the October and November 2026
   IMF and ECB references against the original sources.
8. Every established standard applies: creative direction, adaptive pacing, storytelling through action and
   explanatory intelligence (`STANDARD.md` §2, §3, §3A–§3D; `QUALITY.md`). The aim is memorable explanations, exact
   visual metaphors, clear financial mechanisms, cinematic storytelling and strong cause and effect: make the audience
   understand through the visuals, do not just illustrate the narration.

## Recovery result

**Narration audio: lost.** The ~18-minute WAV, the per-line voice cache and the v3 previews were under
`projects/ai-bubble-vs-dot-com/` (git-ignored) in an earlier container. No branch or PR (#1–#6) ever held audio for
this episode. Narration must be generated again once the script is final, with new word timings.

Recovered in `episodes/ai-bubble-vs-dot-com/` (committed):

| Material | Use in the new production |
|---|---|
| `script.json`, `refined_script.md`, `approved_script.md` | **Carry over:** the script text (10 chapters, 166 lines, 1,986 words) |
| `fact_check.md` | **Carry over** as the list of claims to re-verify (not as proof) |
| `data/` (Nasdaq Composite daily/monthly closes from Nasdaq; World Bank internet users) | **Carry over** as research data; re-check |
| `artifacts/narration_timing.json`, `words.json`, `caption_phrases.json`, `captions.srt`, `audio_check.json` | Reference only (old takes; 18:19.5). Obsolete once narration is regenerated. `audio_check.json` notes the pronunciation issues found |
| `artifacts/script_changes.json`, `production_plan.md`, `artifacts/decision_log.json` | Reference only (history of the earlier pre-production) |
| storyboard, `scenes_*.py`, `floor.py`, `railway_sets.py`, `money_cutaways.py`, `die.py`, `js/ai3d.js`, `assets/globe.json`, `styleframes/`, `motiontest/`, `sfx*.py`, `art-direction.md` | **Do not reuse.** Earlier creative execution |

## Capabilities to reuse vs creative work to avoid

**Reuse (capabilities and standards):** `STANDARD.md`, `QUALITY.md`, the director's guide
(`skills/creative/epoch-ledger-director.md`), the motion-craft guide; `config/production.json`; `kit/assemble.py`,
`kit/captions.py`, `scripts/narrate.py`, `scripts/render.py`; `kit/treatment.py`, `kit/scene_plan.py`,
`kit/pacing.py`, `scripts/quality_gates.py`, `layout_check.mjs`, `figure_check.mjs`, `contact_check.mjs`, `qc.mjs`;
`kit/motion.js`/`motion.py`, `kit/three_kit.js`, `kit/scene3d.js`, `kit/depth.py`/`depth.js`, `kit/lightfx.py`,
`kit/plates.py`, `kit/peeps.py`/`peeps.js` (people), `kit/finstate.py`, `kit/finmodel.py`, `kit/gates.py`, the general chart
and diegetic-data builders (`kit/explain.py`, `kit/diegetic.py`), maps (`kit/data/`), CC0 textures. Use them for new
designs, re-staged.

**Do not reuse (previous creative execution):**
- the pilots' cast and sets: Maya, the loan officer, the bank street and office sets, the vault (`kit/characters.py`,
  `kit/sets.py`, `kit/vault3d.js`). The user excluded these; the new film gets its own cast;
- the P13 mortgage-passage devices (kitchen table, pooled loans, building and flood) and the
  `direction/used_devices.json` signatures;
- the earlier AI-bubble drafts: trading floor, 1999 CRT desktop, railway and station, the cash furnace (cutaway
  startup, VC tower, capital pipe, cash tank), fab/cloud/lab cutaways, the processor die, the data-hall, rack, chip,
  campus and diorama 3D worlds, the railway charts. The glass cash tank, pipes and valves in `kit/finmech.py` came
  from that draft: do not use them unless the new treatment independently arrives at that idea with a reason.
- `COMPONENTS.md` still lists the episode items above; treat them as archive.

## Environment (blocker found on 2026-11-28)

The handover session ran on the **Default** cloud environment: no setup script, no network allowlist, no Python
dependencies, Kokoro or Whisper, and HuggingFace, jsdelivr, ECB, IMF and Nasdaq were unreachable. Production must
run in a session on the **OpenMontage** environment (setup script plus allowlist for the model, CDN and source
hosts). In the next session, first confirm that environment, the dependencies and the registry preflight
(`AGENT_GUIDE.md` → Mandatory Preflight). nber.org is not on the allowlist (the NBER paper behind the ECB estimate).

## Fact verification still open

Verified earlier against primary sources (re-check that the documents still say this): the Nasdaq figures (+85.6% in
1999; 5,048.62 → 1,114.11, −77.93%; $10,000 → about $2,207); ECB FSR Nov 2026 ($5.5 trillion cumulative capex by
seven companies by 2030, broker estimates; >3% of US GDP a year 2025–2032; internet boom 1.10% 1996–2003; Northern
Pacific Railway 2.24% 1870–1890).
Still open: the IMF GFSR Oct 2026 claim (secondary coverage only; imf.org was CDN-blocked); "trillions" lost in the
dot-com crash (no source cited); the fibre-optic overbuild (no source cited); ChatGPT release on 30 Nov 2022 (no
source cited); the NBER paper itself (not opened).

## Workflow for this production (`animation` pipeline, atelier, HyperFrames; ✋ = user approval)

1. Preflight and decision log (pre-approved decisions from `config/production.json`; music: none).
2. Research: verify all claims above against the original documents; gather explanatory material (mechanisms,
   misconceptions, numbers for scale, chains of consequence, surprising facts).
3. Proposal ✋ (plan, the 18-minute justification, render cost).
4. Explanation design (§3D) and review of the script against it; proposed script changes ✋.
5. Scaffold the fresh folder: `python epoch-ledger/scripts/new_episode.py "Is the AI Bubble Bigger Than the Dot-Com Bubble?"`
   (slug `is-the-ai-bubble-bigger-than-the-dot-com-bubble`); copy the script into it.
6. Treatment (`treatment.json`, `python -m kit.treatment`): new concepts per sequence with the literal baseline
   rejected in writing, new story places, through-line, a new signature device, pace, steps, beats.
7. Hero storyboard stills (3–5 sequences) in one batch ✋ (`--gate motion`).
8. Scene plan (`"direction": 2`) and `python -m kit.pacing plan` ✋.
9. Narration (`scripts/narrate.py`), after the script is final.
10. Build, previews, checks and reviews (QC, gates, first viewing, storytelling, explanation, director's review) ✋.
11. Final render at native 1440p (the 1080p estimate was ≈ 4.3 h first render for ~18 min on 4 vCPU) and publish ✋.
