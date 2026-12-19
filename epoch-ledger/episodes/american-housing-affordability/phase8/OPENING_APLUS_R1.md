# Episode 006 opening, Treatment A+ implementation, review prototype 1

Dec 16, 2026. Status: stopped at the opening prototype approval gate. Task #98 (full rendering and the revised Act 1
assembly) stays pending until the opening is approved.

## What was built

- `phase8/anim/OPN.js`: a new, separately versioned opening module for 0 to 49.6 s, built to Fable's Treatment A+
  specification. It draws only in 2D (the archival canvas and an ink overlay), so it needs no WebGL.
- `phase8/anim/sfx_opn.py`: the opening's sound builder. It imports sfx8.py and the Phase 7, 7B and 7C synthesizers
  read-only and adds the new kinds: the door latch, split-flap modules, and three beds (1973 air, 1982 roadside, the
  board's room).
- `phase8/anim/data/sfx/OPN.json`: the opening's sound events, dumped from OPN.js.
- `phase8/ASSETS_USE_ADDENDUM.md`: the new crops of the three registered photographs (the Phase 7B register is locked).

BRO.js plays 49.6 to 63.2 s exactly as built. KD.js is unchanged and still builds the later kitchen (198.7 to 203.0 s)
and loan desk (203.0 to 220.6 s). The delivery pipeline is unchanged: rec.mjs, queue.sh, finish8.sh and sfx8.py were not
edited, and the prototype was recorded with the scratch copy of the recorder used for the R2 and R3 prototypes. Nothing
was uploaded anywhere except the private renders repository.

## Review files

In the private renders repository under `ep006-housing/phase8/opening_aplus_r1/`:

- `Ep006_opening_TreatmentAplus_prototype_r1.mp4`: 0 to 63.23 s continuous, 1920x1080, 30 fps, 1,897 frames, 27 MB,
  narration and sound, timecode at bottom left.
- `styleframes/`: 1080p frames at 0.0, 6.4, 17.0, 23.6, 30.0, 31.5, 38.5, 41.5, 46.5, 49.6 and 51.9 s, plus a
  contact sheet.
- `phone_412px_check.png`: the acceptance frames scaled to 412 px wide.
- `OPN_mix.wav`, `loudness.json`, `events.json`; `SHA256SUMS` covers everything.

## The thirteen acceptance criteria

| # | Criterion | Result | Evidence |
|---|---|---|---|
| 1 | Hook at 6.4 s, sound off | Met | 9.5 years, the full line "years of saving for a down payment · 2025" (complete at 5.94 s), the red door at the end of the hairline (prints at 6.05 s); Model chip from 0.4 s. |
| 2 | Authentic photograph every frame to 27.6 s | Met | Springville to 19.19 s; the 1973 aerial beside Springville to 24.79 s; Heritage lantern room, then the sign, to 27.6 s. No counter, jar, rule, desk, toy house or room. The board is the only built object. |
| 3 | Rhythm, 4 to 39 s | Met on the event timeline | Longest stretch without a new print or board event: 2.1 s (14.57 to 16.71 s, while the drift continues; 31.0 to 33.06 s on the board). kit.pacing reads scene plans, and this prototype has none yet, so this is a measurement of the OPN.js timeline. |
| 4 | Payoff at 23.6 s, 412 px | Met | On the phone sheet the two figures and two doors are the largest marks in the frame. 1970 door outer edge measured at 1091 px (target 1091.3); 2025 door at 1864 to 1920 px, entirely inside the frame. |
| 5 | One scale | Met | Door edges measured in the rendered pixels: 1920 (9.5 years), 1091 (5.4), 1455 (7.2), at 17.0, 23.6 and 46.5 s. 202.1 px per year from the left edge; no tick marks. |
| 6 | Board at 31.5, 38.5, 41.5 s, sound off | Met | Every value sits with its year, under a header that names the measure, beside a status plate (ILLUSTRATION · NOT OBSERVED PAYMENTS, or DATA). Bars start in the same cell. Page 1: 20 cells = 50% (41% = 16.4 cells, 28% = 11.2). Page 2: 20 cells = 5 years (3.6 = 14.4, 4.8 = 19.2). The longer bar moves from the 1981 row to the 2025 row at the flip; row order never changes. |
| 7 | Door promise | Met, one point for you | Red doors print at 6.05, 22.57 and 45.03 s. Above the line red appears only on the doors and the two model marks (one box of ten; the door bay of the house). The brochure's own doors at 51.9 s are navy panels in a red facade; ours share their shape (two panels, knob, lintel) in brick red as specified. Whether they read as the same door needs your eye. |
| 8 | Disclosures | Met, two timing notes | All texts verbatim, 34 px or larger, no collisions in the styleframes or the transition frames I checked. The Census source prints at 7.45 s, not 7.3 s, because its paper is still wiping in. The Illustration chip is off for about 0.2 s at the hand-off: it fades out by 49.57 s so that frame 49.6 matches BRO's first frame, and BRO fades its own chip in from 49.8 s as built. |
| 9 | Archive | Met, with one exception you approved as built | Place, real date and credit stay on screen; the 1973 tab reads "April 1973" throughout, and "1970" appears only in the model's ink. Photographs are cropped, graded (saturation and contrast), grained and vignetted only. Scale at the 2560 px master: 1973 at 0.78x, Heritage 1:1, Springville drift 0.76x. The exception: frame 0, kept as built, enlarges Springville 1.45x at the master (1.09x at 1080p), until the pull-out passes native size at 1.97 s. Starting the pull-out slightly wider (span 0.61) would remove it. |
| 10 | No repetition | Met | No rule, slip, coin, tick mark or count. Proportional panels twice (19.19 and 43.2 s); the flap transition once in (27.6 s) and once out (42.6 s). |
| 11 | Hand-offs | Met | Frame 1487 differs from BRO's first frame only by film grain (max 10/255, mean 0.9). BRO frames at 49.6, 49.633, 52.0, 58.0, 61.5 and 63.1 s render pixel-identical to the baseline. Brochure, door sequence, title and the cut to D at 63.2 s are unchanged. |
| 12 | Sound | Measured; needs your listening | See below. |
| 13 | The question by 30 s | Needs a first-time viewer | By 30 s the viewer has seen 9.5 years (2025) beside 5.4 years (1970) on one scale, then "MONTHLY PAYMENT, 1981, 41%" arriving on the board. I expect the question to read, but only a viewer who has not seen it can confirm. |

## Sound

The latch, beds, paper, stamps and flaps are synthesized from noise and sine partials. There is no music and there are no
samples.

| Measurement | Narration stem | Programme (WAV mix) | Programme (AAC in the MP4) |
|---|---|---|---|
| Integrated loudness | -16.2 LUFS | -16.2 LUFS | -16.2 LUFS |
| Sample peak | -4.51 dBFS | -4.17 dBFS | -4.2 dBFS |
| True peak | -4.5 dBTP | -4.1 dBTP | -4.2 dBTP |

The programme sits 0.1 LU under the -16.1 LUFS reference. I left the narration gain alone because the narration is
locked.

- Beds: -40.0 dBFS RMS for Springville (0 to 19.19 s), 1973 air (to 24.79), roadside (to 27.6), the board room (to
  43.2) and Springville again (to 49.6). BRO's desk bed stays as built at -44.9.
- Latches peak at -21.2 dBFS (6.05, 22.57, 45.03 s, and 60.97 s on the title, replacing the 60.5 s whoosh). Value
  landings peak at -21.9 to -20.3 dBFS.
- Flap cascades: the flip on "But" is the loudest event before the title (peak -21.1 dBFS, RMS -45.0). The flaps in
  peak at -27.2 (RMS -50.3) and out at -25.7 (RMS -49.2). At most 43 flap sounds fall in any one second: the 40 per
  second ripple plus the value and plate landings.
- Stamps -40.2 to -37.3 dBFS; paper -41.2 to -38.3; soft cuts -45.2 to -43.6. The middle stamp lands at 13.44 s with the
  red bay's ink, 0.13 s after the listed 13.31 s.
- Left with the bed alone: 17.89 to 19.19 s, 24.03 to 24.79 s, and after the title latch.

Whether the latches carry on a phone speaker without masking a word can only be settled by listening.

## The later scenes stay protected

- KD.js and the other 37 baseline files (BRO.js, brochure.js, page.html, rec.mjs, snap.mjs, sfx8.py, queue.sh,
  finish8.sh, WIN.js, LAY.js, the approved R3 WIN2.js and LAY2.js, rt.js, ph.js, rule.js, the Revision 5.2 timing and
  caption data, the working photographs, the Act 1 master and the sound event files) match their recorded checksums.
- The kitchen and loan desk frames (198.8 to 220.5 s, 11 frames) were rendered again and compared with the baseline.
  They differ by a mean of at most 0.058/255 (max 63). Two fresh renders of the same unchanged code differ from each
  other by the same amount (mean at most 0.057, max 64); the variation comes from the software WebGL renderer. KD's
  179 sound events are identical to the baseline.

## Fixed during internal inspection

- "years" overlapped every numeral (a text measurement error); the lockups now sit clear of their doors.
- The hook's dark scrim ended in a hard line; it now fades out downward.
- Board header: half-height cells were too small at phone size, so each header line now uses a full row of half-width
  modules. Decimal points share the digit's flap, so "3.6" no longer reads as "3 . 6".
- Flaps could skip a step when a wave began before the flip-in had finished; each module now waits for its last flip.
- The model marks crowded "years"; the terms and marks moved up 10 to 12 px.
- The 2025 door's red plate rested 0.8 px past the frame edge; registration now settles exactly.
- A 2 px navy line remained at the top of the hand-off frame; it now leaves with the band.
- At 19.19 s the travelling 9.5 crossed the term lines as they cleared; the terms now clear first.
- The Springville credit now shows from frame 0.

## Phone check at 412 px

Figures, doors, year tabs, board rows and board values read clearly. The qualifier, source and credit lines (34 to 40 px
in the frame, about 7 to 9 px tall on a 412 px screen) are legible but small. They are at the specified sizes, and the
band has no room to enlarge them without dropping the model marks.

## Still to do after approval

- Point the Act 1 assembly at OPN.js for 0 to 49.6 s and at sfx_opn.py's events. sfx8.py and the act assembly are
  locked, so that step needs your authorization as part of task #98.
- Render the opening at 1440p for delivery.
