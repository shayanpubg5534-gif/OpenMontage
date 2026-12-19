# Narration Revision 5.2

Revision 5.2 is Revision 5.1 with one correction, authorized in your Act 1 review notes (point 6). Nothing else in the
narration was voiced again, transcribed again or edited.

| | |
|---|---|
| line | c5_03.2 (chapter 5) |
| Revision 5.1 | "Across the 2010s, the country completed about eighty-four new homes for every hundred households it added, the lowest of any decade since the 1970s." |
| Revision 5.2 | "Across the 2010s, the country completed about eighty-four new homes for every hundred households it added, the lowest among the five decades shown." |
| why | With the 1970s at 98 and the 2010s at 84, "since the 1970s" could be heard as saying the 1970s were lower. The new wording matches the on-screen comparison of five decades. |
| grammar | "the lowest among the five decades shown" is an appositive to the ratio, as the old phrase was; the sentence reads the same way up to the comma. |

## How it was made

- `script.json` here is a copy of `phase7/script.json` (Revision 5.1) with only that line's text changed.
- `epoch-ledger/scripts/narrate.py` voiced only the changed line (Kokoro bm_george, speed 0.95) and transcribed only
  that line (Whisper small.en). Every other line came from the Revision 5.1 cache by content address.
- The 5.2 track is a splice, so every other line keeps its exact samples. It is the 5.1 track up to 687.5 s, then the
  new line at the old line's start (687.752 s), then the 5.1 track from 700.65 s, 1.742 s earlier than before. The new
  line was gain-matched to the old line's level in the 5.1 mix and limited to the 5.1 track's peak (`artifacts/splice.json`).
- `build_r52.py` writes the animation pages' timing and caption pages (`data/`) the same way Phase 7 did for 5.1.

## Checks

| check | result |
|---|---|
| audio before 687.5 s | bit-identical to Revision 5.1 |
| audio after the line | bit-identical to Revision 5.1, shifted 1.742 s earlier |
| new line loudness | −16.5 LUFS (the old line in the 5.1 mix: −16.4), peak −4.5 dBFS (5.1 track peak: −4.5) |
| whole track | −16.1 LUFS (5.1: −16.1); 966.50 s (5.1: 968.24 s) |
| Whisper on the new line | every word heard as written; pronunciation mismatches across the track: 20, the same 20 as 5.1 |
| sentence timings before c5_03.2 | identical to 5.1 |
| caption pages before c5_03.2 | identical to 5.1; total pages 421 (5.1: 422, one fewer for the shorter line) |
| c5_03.2 | 687.752 to 698.432 s (5.1: 687.752 to 700.252 s) |
| later sentences | shifted −1.742 s (or −1.743 s by millisecond rounding, under a twentieth of a frame) |

## What now uses Revision 5.2

- `phase8/anim/page.html` loads `narration_r52/data/` (timing and captions).
- `phase8/anim/sfx8.py` mixes the act sound over the 5.2 track.
- `phase8/plan/build_plan.py` anchors the plan to 5.2; `scene_plan.json`, `pacing_map.json` and `shot_table.md` were
  rebuilt. 21 shots from n4 (683.8 s) onward moved; nothing earlier changed. One event anchored to the removed word
  "1970s" (n5, "rows labeled") now falls on "decades".

Act 1 ends at 220.6 s, so its picture, captions and sound are the same under either revision.

## Kept

Revision 5.1 is untouched: `phase7/script.json`, `phase7/artifacts/`, `phase7/anim/data/` and
`projects/american-housing-affordability/phase7/hyperframes/narration.wav`. The 5.2 track is at
`projects/american-housing-affordability/phase7/hyperframes_r52/narration.wav` and is backed up to the private renders
repo.
