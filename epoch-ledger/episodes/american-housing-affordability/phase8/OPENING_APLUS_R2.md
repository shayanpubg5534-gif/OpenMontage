# Episode 006 opening, Treatment A+ R2 (final targeted refinement)

Dec 16, 2026. Status: stopped at the final opening approval gate. Task #98 (full rendering and the revised Act 1
assembly) stays pending. The concept, narration and duration are unchanged.

## Files

- `phase8/anim/OPN2.js`: the R2 opening module, a separate copy of R1. OPN.js (R1) is byte-identical to commit 6bbc729.
  OPN2.js draws 0 to 49.6 s as R1 did, then shows BRO.js's own frames from 49.6 to 50.25 s with the Illustration chip
  held on. BRO.js takes over at frame 1508 (50.27 s) and is unchanged.
- `phase8/anim/sfx_opn2.py` and `data/sfx/OPN2.json`: the R2 sound. It imports sfx_opn.py read-only, so R1's mix can
  still be rebuilt exactly.
- `phase8/ASSETS_USE_ADDENDUM.md`: an R2 section for the two new 1:1 crops of the Library of Congress original.
- Private renders repository, `ep006-housing/phase8/opening_aplus_r2/`: `Ep006_opening_TreatmentAplus_prototype_r2.mp4`
  (0 to 63.23 s, 1920x1080, 30 fps, 1,897 frames, BT.709, AAC 48 kHz, timecode bottom left), 16 styleframes taken from
  that MP4 with a contact sheet, `phone_412px_check.png`, the mix WAV, `loudness.json`, `events.json` and `SHA256SUMS`.

## Changes, by your numbered items

1. **Pull-out.** Frame 0 now shows Springville at the working copy's native resolution (2,562 source px across a
   2,560 px master), a wider view than R1's 1.45x start. It reaches R1's framing at 3.95 s as before. Hook text, timing
   and the 6.05 s door are as in R1.
2. **Disclosure timing.** The Census source prints from 7.07 s and is complete at 7.30 s (R1: 7.68 s). Over the
   photograph it prints in cream on a soft scrim, and the paper re-inks it navy as the wipe passes. To make room, the
   Springville credit moves from the top-right chips to its paper tab at 6.85 s; it is on screen without a break. The
   Illustration chip is now continuous from 27.6 to 63.2 s: at 47.95 s it holds its place while the band rises, settles
   to the brochure chip's size and position by 48.65 s and hands over to BRO.js's own chip at 48.72 s. The brochure
   module is untouched.
3. **Board.** Re-gridded with 112 px margins on both sides. The 1981 and 2025 values are 124 px (R1: 60 px), the years
   88 px; the header and rate label use narrow 48 px modules. All content reads between y 250 and 850, and the two rows
   under the captions stay blank. The flap animation, cell counts (20 cells = 50% of income, then 5 years), colors and
   word-synced landings are kept.
4. **Denominator.** Both header lines, MONTHLY PAYMENT and SHARE OF MEDIAN HOUSEHOLD INCOME, now land together with the
   1981 row on "payment": the header is complete at 28.99 s and 41% at 29.05 s (R1's second line arrived at 33.76 s).
   28% lands at 30.99 s under the same header.
5. **Attribution.** "FHFA, Monthly Interest Rate Survey, Table 10" stays from 34.7 s to the end of the board (42.6 s).
   At 39.2 s the Census page-2 source prints above it. The calculation source stays while page 1 is on screen (to
   39.0 s; R1 removed it at 34.7 s).
6. **Readability.** Qualifiers are 46 px (R1: 40), sources 38 px (R1: 34), credits 34 px, model terms 44 px bold. The
   two optional model marks are removed, as Fable's fallback allows. No disclosure or credit was removed or reworded.
   On the 412 px sheet the qualifiers, both board plates and every value read; the 38 px sources are small but legible.
7. **7.3 to 19.2 s.** The band now holds the hero, two term lines beside it, the qualifiers on two rows at the top left
   and the source block at the top right, with no marks. The photograph keeps the lower two thirds of the frame and
   changes with the narration (next section).
8. **Doors.** Unchanged: red graphic doors, navy brochure doors.
9. **Audio.** The narration stem is byte-identical to R1. Programme: -16.2 LUFS integrated, true peak -4.1 dBTP in the
   WAV and -4.2 dBTP in the MP4's AAC; sample peak -4.17 dBFS. The only sound change is a soft cut (cut_soft at 0.35
   gain, peaking at -48.4 dBFS) on each of the three new compositions. Your listening approval is still needed.
10. **Preservation.** See the checks below.

## Springville, 6.4 to 19.2 s

The first 6.4 s and the delayed down-payment reveal are unchanged. Three held compositions follow the narration, each
from the Library of Congress original and none enlarged past 1:1 at the 2,560 px master:

| Time (s) | Narration | Picture |
|---|---|---|
| 9.85 | "A tenth of median household income" | The blue house's gables under the Wasatch Range (1:1 crop of the TIFF) |
| 12.39 | "put toward 20% down on the median new home" | The same house's porch and front door (1:1 crop of the TIFF) |
| 16.09 | "in 2025" | The wide street, its vanishing point under the 2025 door (R1's resting framing, kept to 24.79 s) |

Each is a cut, with no zoom or effect. The credit tab and every disclosure stay on screen through all three.

## Checks on the rendered output

- Frames were inspected from the encoded MP4 at 0, 3, 6.4, 7.3, 11, 14, 17, 19.6, 23.6, 29.1, 31.5, 38.5, 39.4, 41.5,
  46.5, 48.3, 49.6 and 50.3 s, and from the renderer around every change (7.0 to 7.45 s, each cut, 47.9 to 48.8 s).
- 38 protected files (masters, approved modules, WIN2 and LAY2 R3, KD, BRO, the Act 1 master, archival working copies,
  sound event lists) match their checksums from before R1. OPN.js matches its R1 hash.
- BRO.js frames at 49.6, 49.633, 52.0, 58.0, 61.5 and 63.1 s are pixel-identical to the baseline. KD.js frames at 11
  times from 198.8 to 220.5 s differ by the software-WebGL noise measured in R1 (mean at most 0.058, max 58/255). The KD
  and BRO sound event lists are identical to the baseline.
- At 49.6 and 49.633 s the prototype differs from BRO.js's own frame only inside the chip's box (x 63 to 287, y 49 to
  114), where the Illustration chip is held on.

## For your review

- Final subjective audio approval.
- The entrance composition sits under "the median new home". The photograph's place and date stay on its tab and the
  model's wording stays in ink, but this is the closest the opening comes to pairing a real house with a model figure.
  The porch number is small but legible at full size.
