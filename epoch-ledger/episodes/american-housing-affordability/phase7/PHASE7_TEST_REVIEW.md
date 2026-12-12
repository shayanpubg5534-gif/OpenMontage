# Phase 7 animated tests: review for Android

Episode 006, "Why Buying a House in America Got So Hard". Seven sequences on the locked Revision 5.1 narration (Kokoro bm_george at 0.95, Whisper small.en timings), rendered on the pinned pipeline (three r0.186.1 in headless Chromium, 2560×1440, 30 fps, H.264 CRF 16, AAC 256k). Nothing in the script was rewritten.

Each test was checked on the rendered MP4: a frame-difference motion audit, pop-in detection, contact strips per shot, portrait and landscape phone sheets, a cut list against the narration, and loudness.

## The clips

| Test | Narration | Length | Loudness |
|---|---|---|---|
| T1 Cold open, 2025 kitchen to 1970 to the 1981 desk | 0:00 to 0:47.6 | 47.6 s | −16.3 LUFS |
| T7 One paycheck, then two | 2:50.0 to 3:23.1 | 33.1 s | −16.1 LUFS |
| T2 The two walls | 5:49.8 to 6:10.4 | 20.5 s | −16.1 LUFS |
| T3 The rate-flag neighbourhood and lock-in | 7:51.1 to 8:47.4 | 56.3 s | −15.9 LUFS |
| T4 Construction, 2005 / 2011 / 2025 | 10:57.5 to 11:23.8 | 26.3 s | −16.1 LUFS |
| T5 The ending, the receding doorway | 15:39.2 to 16:10.3 | 31.1 s | −16.0 LUFS |
| T6 Phone readability | sheets for every test | | |

Total running time is 214.9 s (3 min 35 s). True peak is −4.3 dBFS on every clip. The narration sits more than 20 LU above the effects throughout.

The planned "0:00 to 0:53" cold open is T1. The real read is shorter than the Phase 6A estimate, so the same passage (to the end of c0_05, before the title) now ends at 47.6 s.

## What each test shows

**T1.** One kitchen, two eras. On "1970" a time front sweeps the room left to right and rebuilds the counter, wall, glass and jar in place while the light swings from cool morning to warm afternoon. Nothing dissolves; the same physical room is rebuilt. A match cut on the counter edge takes us to the 1981 loan desk, where the coupon book lands on "heavier", the split-flap board clacks to 14%+ on "fourteen", and the qualifier card names "share of median household income" with a highlighter sweep on those words.

**T7.** Seen from inside the payroll booth. The brass drawer carries one envelope out on "single"; each worker's hourglass grows from its 1970 height to its 2025 height behind a small time front; the camera slides to the woman's window, then pulls back to both. A graphic match on "household" turns her envelope into a pay statement, and on "It has two." the second statement drops beside it.

**T2.** A crane finds the low gate wall (getting in) and the tall porch wall (staying in). Chalk marks go on each story pole at the 1981 height, then the camera locks and the day runs as a time-lapse: the mason takes courses off one wall and lays them on the other. The 1981 marks never move.

**T3.** The street of 30 houses, each about 1/30 of outstanding mortgages. Flags rise to the end-of-2021 bands and flip to mid-2026 on "about half" while the camera pushes slowly in. On "When owners stay put" the camera moves in to the street: ghost FOR SALE signs rise at the low-rate houses, only two solid signs go up on "sale", and small buyer tokens walk in and crowd them on "buyers compete for fewer listings". It pulls back for "the rate gap is measured", and the inferred layer is named from "how many".

**T4.** One lot, one locked tripod, twenty years. A framing crew in 2005; the frame coming apart and weeds taking the slab by 2011; the walls and trusses going back up in 2025. The camera pushes in to the chalkboard while each year's figures are chalked and returns to the tripod before each time-lapse, so the comparison stays locked.

**T5.** The three hourglasses on the evening counter, the still PRICE tag, then a match cut through the 2025 glass into the hall. The door slides away down the hall from the 10× mark to the 18× mark with the tag swinging, a chalk ghost frame stays behind, the income ribbon unrolls to the ghost and the price ribbon to the door, the floor between them lights on "That gap", and 5.4 becomes 9.5 on its words.

## Fixes made during review

- T1: a glass highlight smeared by bloom at 40.4 s (removed by fading bloom on the desk); a 3.8 s hold on the qualifier card (now a highlighter sweep from "as" through "income").
- T7: four chunks lost to a memory limit were re-rendered.
- T2: the year chip sat half empty for six seconds holding room for "→ 2025"; it now opens only when the time-lapse starts.
- T3: a 4.4 s hold over the rate board and an almost static street for "When owners stay put…" (about 20 s of the clip had no visible change). Restaged as above, the legend folds when the rate board arrives, and the inferred-layer qualifier now reads for about 4.4 s instead of 1.5 s.
- T4: about 17 s of hold at the locked tripod. Board push-ins now carry each year's figures.
- T5: the heading snapped when the Data and Model chips appeared, and the 5.4 card held a gap for "→ 9.5". Both glide now.

## Motion audit on the final renders

The audit flags any second or more of narration with no frame-to-frame change above threshold, outside the caption band.

| Test | Flagged holds | What they are |
|---|---|---|
| T1 | 4 holds, 1.0 to 3.8 s | The price-tag macro, the 1970 room settling, and the 1981 desk while the highlighter sweeps and the sand runs. Both developments are too low in contrast for the audit to see; on a viewing the picture is never frozen. |
| T7 | 2 holds, 1.6 and 1.7 s | The camera settling at each window before the figures arrive. |
| T2 | none | |
| T3 | 5 holds, 1.0 to 4.4 s | Three short ones while the flags settle under the slow push-in, then two reading holds: 4.4 s on the new rate board (6.1% against 4.4%) and 3.2 s on the inferred card. Both are left long on purpose so the numbers and the qualifier can be read on a phone. |
| T4 | 1 hold, 1.4 s | The final image on "that peak". |
| T5 | 1 hold, 1.6 s | The income ribbon unrolls under the caption band, where the audit does not look. |

## Phone readability (T6)

Every test has portrait and landscape sheets at phone size. The essential qualifiers read in landscape and in the portrait 1:1 band: "Model", "Illustration", "Concept · not to scale", "Inferred · not measured", "median full-time, year-round pay", "share of median household income", "Illustration, not observed payments", "each wall compared only with itself", "each house ≈ 1/30 · rounded", "ribbons: ratio of the two changes only · not to scale", "medians · nominal dollars" and every source credit. Long qualifiers arrive line by line on their words rather than all at once.

Two things are small on a phone. The source credits are legible but small, and in T1 the MODEL tag rules on the desk become hard to read once the camera pulls back.

## Pacing

See `PACING_RESULTS.md` for the 34 notes and the per-test plan and film results.

## Remaining weaknesses

- The Open Peeps figures are rigid. They stand, turn and change pose, and the explanations are carried by mechanisms (drawers, glasses, walls, signs) rather than by hand acting. Pose changes read as small jumps (T2 at 6.8 s).
- The time-lapse grammar in T2 and T4 makes people appear and disappear between eras (the 1981 couple and the 2025 couple, the crew in T4). That is intended, but it is a jump.
- Wall heights in T2 are a concept only; each wall is compared with itself.
- T4's lot carries the Illustration badge; the house and crew are not a specific project.
- In T2 the woman's leg partly covers the inner wall's painted sign. The floating label above repeats it, so nothing is lost.
- T5 has faint shimmer at sconce height while the tag swings (under 1% of the frame).
- Several plan load notes stay high (T3, T5, T7). The planner counts every persistent badge, credit and qualifier as load; the rendered clips bring them in one at a time on their words, and none of them fails the phone check. These are the places to simplify further in the full build.
- The motion audit cannot see slow or low-contrast developments, so a few of its flags are false alarms; each one was checked by eye.

## Backups

Private renders repository, branch `claude/pensive-darwin-9kc9yq`, folder `ep006-housing/phase7_tests/`:

- `masters/`: the six 1440p masters, split into 95 MB parts. Rebuild one with `cat <name>.part?? > <name>` and check it with `sha256sum -c MASTERS_SHA256`.
- `review/`: the six review copies (H.264 High, 12 Mbps, AAC 192k, fast start), each under 95 MB.
- `audio/`: the narration and effects mix for each test.
- `qc/`: probe, motion audit, strips, phone sheets, cut list and loudness for each test.
- `docs/`: this review, `PACING_RESULTS.md` and the pacing maps and plans.
- `SHA256SUMS` covers every file in the folder.

Master checksums (SHA-256 of the whole file):

| Master | SHA-256 |
|---|---|
| T1 | `5dc7f9d5ef9d7d5b7876384d9895a4d44ca3274fafe6fca5df774939f800b302` |
| T7 | `0029ffa40f18adc28263933b4b4d316403f994bd4c075b592b8100d740ffba70` |
| T2 | `edece432fd619d41e65fdccb97981fc9b2034ced99a1460b058e9fc444b39f0d` |
| T3 | `58ed3dac217bfb6513ffca1af80d5417a4856294ade9185cbee1fb0cfc269ecf` |
| T4 | `fb1a0c93737954ec4e1d890bd490a49d1d93276acc1c205200bcb95bed89b138` |
| T5 | `a9103f15cfe33ee743099ba9a53b1d1bcd52c34d13ca015b8c03f81801c2763b` |

The animation source (test modules, page, recorder, QC and sound scripts) is in OpenMontage on the same branch under `epoch-ledger/episodes/american-housing-affordability/phase7/anim/`. Phase 6A, Phase 6B and all earlier material are untouched.
