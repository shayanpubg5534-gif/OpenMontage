# Revision 5.1: authorized accuracy correction in segment c5_07

The user authorized one narration change in the Phase 6B request: add "across at least five metro areas" to the GAO definition in c5_07, after checking it against the approved evidence. Nothing else in the narration changed.

## Evidence check

| | |
|---|---|
| Source | GAO-26-108675 (March 24, 2026), archived at `research/data/raw/gao/gao-26-108675.pdf` |
| SHA-256 | `bd7ac76330b11a9b13882bf428022f58e92205faecceccf638f3f8a71dd92bb2`, matches `research/data/raw/gao/SHA256SUMS` |
| Page 2, footnote 2 | "we define institutional investors as those owning 5,000 or more single-family homes and with homes in at least five metropolitan statistical areas nationally. Definitions of institutional investors may vary across other research or analyses." |
| Notes to Figs. 1 to 9 | "We define institutional investors as those with 5,000 or more single-family homes in at least five metropolitan statistical areas nationally." |
| Earlier records | `research/10_GAO_INVESTOR_EVIDENCE.md`, `research/04_CLAIMS_REGISTER.md` (claims 33d to 33f), `phase6a/GAO_DEFINITIONS_VERIFICATION.md` §1 and §4 |

I read the text again from the archived PDF on 2026-12-10 (`pdftotext`, lines 88 to 90 and the figure notes). "Metro areas" is the spoken form of "metropolitan statistical areas", the same shortening the narration already uses for "six metro areas". Viewers see the full definition on screen in s17e: "owners of ≥5,000 homes, in ≥5 metros".

## The change

Revision 5 (preserved unchanged in `../../phase4_final/script_source.py`):

> In six metro areas GAO examined in 2024, investors with five thousand homes or more owned four to twenty-two percent of single-family rentals, but no more than about three percent of all single-family homes, and their holdings fell that year.

Revision 5.1 (`script_source.py` in this folder):

> In six metro areas GAO examined in 2024, investors with five thousand homes or more across at least five metro areas owned four to twenty-two percent of single-family rentals, but no more than about three percent of all single-family homes, and their holdings fell that year.

Every figure, qualifier, date and attribution in the sentence is the same. The rest of c5_07 and all other segments are identical to Revision 5; `diff` of the two clean narrations shows this one line only.

## Effect on length and timing

| | Revision 5 | Revision 5.1 |
|---|---|---|
| Words | 1,994 | 2,000 |
| Narration estimate | 17:05 to 17:14 | 17:08 to 17:16 |

The sentence gains six words, about 2.9 s at the Episode 005 rate (125.9 wpm). Every shot after s17e starts about 2.9 s later. The estimate is still provisional until Kokoro narration exists.

## Files brought into line

- `script_source.py`, `build_final.py` and its outputs here: `NARRATION_CLEAN.md`, `SCRIPT_ANNOTATED.md` (the c5_07 note now names the geographic test and the page), `RUNTIME_ESTIMATE.md`, `runtime_estimate.json`.
- `../../phase5/timing.py` reads this script. `build_treatment.py` and `build_storyboard.py` name Revision 5.1 as the source.
- `../../phase5/sb_scenes_b.py`, shot s17e. The text cues were moved to the new word positions ("twenty-two" now falls at 52% of the sentence and "three percent" at 74%). One development was added: the "in ≥5 metros" part of the header lights as the narrator says "across". Without it the longer sentence left 9.2 s with nothing new on a diagram shot, one over the pacing budget.
- Rebuilt: `../../treatment.json`, `../../treatment.md`, `../../phase5/scene_plan.json`, `../../phase5/STORYBOARD.md`, `../../phase5/checks.json`, `../../phase5/pacing_report.json`. `../attach_keyframes.py` puts the 17 Phase 6B key frames back into treatment.json with their shot times.
- Key-frame captions (`../keyframes/caps.json`): the K16 and K17 caption times move by 2.9 s; their words are unchanged. No key frame shows c5_07.

## Checks after the change

- `python -m kit.treatment …/treatment.json`: 13 sequences, 0 errors, 0 warnings.
- `python -m kit.scene_plan …/phase5/scene_plan.json`: 99 shots, 0 warnings.
- `python -m kit.pacing plan`: 0 high, 34 medium. These are the same 34 notes Phase 6A accepted; eight of them now sit about 3 s later.
- Licensing and sourcing: unchanged. No GAO figure image is displayed; the s17e credit stays "U.S. GAO analysis of ICE property records, GAO-26-108675".
