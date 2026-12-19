# Act 2 motion audit

Episode 006, Act 2 (220.567 to 550.400 s, 9,895 frames). Dec 17, 2026. Audited file: the 2560x1440 review video,
`projects/american-housing-affordability/phase9/renders/ACT2/ACT2_review.mp4` (sha256 ca20f765...). Outputs are in
`projects/american-housing-affordability/phase9/qc/ACT2/`: motion.json, drift.json, cuts.json, shots.json, and the
transitions/, shots/, strips/ and mobile/ sheets.

## Method

`anim/qc9.py` runs the Phase 7 motion audit (`phase7/anim/qc.py`, imported read only), the same code that audited
Act 1 R2:

- Every frame is reduced to 320x180 gray. The caption band (the bottom 22%) is left out, so the captions' word
  highlighting does not count as motion.
- A frame counts as moving when at least 90 pixels change by more than 6 gray levels from the frame before.
- A held stretch is 1 s or more of still frames in which a narrated word begins.
- A pop-in is a change over more than 0.15% of the frame with still frames on both sides, not counting frames within
  0.1 s of a cut.

The per-frame test does not see a slow camera move: a push that moves the picture a few pixels a second stays under 90
changed pixels on every frame. For this act, `anim/drift9.py` also compares each held stretch's second frame with its
third-to-last, in the same geometry, and reports the share of pixels that changed by more than 6 gray levels across
the whole stretch. A few percent means the frame is close to frozen. Ten percent or more is a camera move or a
development that the per-frame test cannot see.

## Results

| | Act 2, full render | Act 2, last low-resolution check | Act 1 R2 |
|---|---|---|---|
| Frames | 9,895 | 9,895 | 6,617 |
| Still share | 0.33 | 0.31 | 0.26 |
| Held stretches while the narrator speaks | 22, 45.4 s | 19, 33.2 s | 11, 18.5 s |
| Of those, close to frozen (under 6% change across the stretch) | 3, 4.2 s | | |
| Pop-ins over 1% of the frame | 3, none of them a content pop (below) | 3 | 0 |
| All pop-ins | 230 | 326 | 151 |
| Shots | 46: mean 7.2 s, median 5.9 s, longest l5 at 22.8 s | 46 | |

The full render shows more held time than the low-resolution check because the low-resolution file was noisier. At
960x540 and crf 20, encoder noise on a slow move was enough to push frames over the 90-pixel line; at 2560x1440 and
crf 16, reduced to 320x180, it is not. In the same windows, the median per-frame change was 177 pixels at low
resolution and 25 at full resolution in l1b (488.6 to 492.2 s), 70 and 36 in l4, and 56 and 18 in j2b. The picture is
the same; the stricter reading is the one from the full render, and it is the one reported here.

By this measure Act 2 holds more than Act 1 R2. Nineteen of the 22 stretches are slow camera moves (8 to 34% of the
picture changes across each); three are close to frozen, and they are listed first below.

## Held stretches

Times are narration seconds. "Change" is drift9's share of the picture that changes across the stretch.

### Close to frozen

| Shot | From | Held | Words | Change | On screen, and why it stays |
|---|---|---|---|---|---|
| h3 | 319.87 | 1.43 s | "of income," | 5.1% | The 1970 card's third row, "payment ≈ 19% of household income, among the lowest in this data", has just landed; the camera is easing into its rest before the pull-back to the three calendars at 321.25 s. A reading beat for the row that carries the comparison. |
| l5 | 545.37 | 1.07 s | "is" | 2.3% | The act's closing line, "They measure how far away 2020 is now." The push on the four columns settles as the act ends, so the last composition, with the three gaps and the full-time pay column, holds for reading. The act ends 2.9 s after the last word. |
| l5 | 546.47 | 1.73 s | "now." | 2.7% | As above (the two stretches are split by one frame). |

### Slow camera moves

| Shot | From | Held | Words | Change | On screen |
|---|---|---|---|---|---|
| g4b | 256.80 | 1.00 s | "changed" | 17.0% | The February 16, 1983 Volcker photograph under its slow push |
| g4b | 259.37 | 1.17 s | "with" | 15.8% | The same photograph, push continuing |
| h1 | 276.24 | 1.60 s | "With 20%" | 9.6% | The April 1981 calendar as the model note ("illustration · 20% down · 30-year loan") lands; slow dolly |
| h1 | 285.20 | 3.40 s | "of median household income." | 13.7% | The crosses have filled the month and the "1981 · 41%" card has landed; the dolly continues to the cut to 2025 |
| h3 | 310.44 | 1.83 s | "the same math shows both advantages:" | 10.4% | The camera has settled on the 1970 calendar; the first pencil strokes appear |
| h3 | 314.17 | 1.50 s | "three years of income," | 17.6% | The card's first row lands (price under 3 years of household income) |
| h3 | 316.10 | 1.77 s | "a little over 8%," | 19.0% | The second row lands (mortgage rates a little over 8%) |
| h3 | 317.90 | 1.50 s | "and a payment of about" | 16.7% | Between the second and third rows |
| i1 | 329.40 | 3.30 s | "on who they were: access to homes and" | 34.5% | The Fair Housing Act page (82 Stat. 83) with its label; a slow move across the scan |
| j1 | 341.17 | 1.07 s | "in the rest:" | 7.8% | Street level up the front walk at dusk; slow approach |
| j2b | 357.14 | 2.83 s | "with 2025, the" | 10.3% | Long-lens side elevation of both walls in profile; slow lateral move |
| k1b | 395.67 | 2.10 s | "and a half percent of household income," | 9.5% | Frontal on the payment wall at 20.5% as the lockup lands; slow push |
| k1b | 400.04 | 2.67 s | "1972." | 10.8% | The same wall with "the lowest share since 1972" and the 1972 · 19% line |
| k4b | 445.77 | 1.87 s | "average of" | 14.9% | The statement at 3.3% (2020 average), before the rate turns; macro drift |
| k4c | 453.50 | 1.07 s | "by about" | 8.1% | The payment line at its 6.3% length; "+41%" lands on "41%" |
| l1 / l1b | 479.57 | 3.97 s | "mortgages carried a rate under 4%." | 19.7% | The 2021 Q4 field with "under 4% · end of 2021 · almost two-thirds"; a slow move over the field (l1 and l1b are one continuous move) |
| l1b | 488.50 | 3.77 s | "at the end of 2025 averaged about" | 22.7% | The 2026 Q2 field, "about half", and the lit blade for new purchase loans at 6.1% |
| l2 | 502.80 | 1.13 s | "call it" | 11.9% | The two payment blocks at 3% and 6% ("Economists call it lock-in.") |
| l4 | 522.77 | 3.60 s | "since 2021, to more than one in" | 18.6% | The field with "outstanding mortgages at 6% or more 7.8% → 22.5%"; slow move |

## Pop-ins over 1% of the frame

| Time | Shot | Area | What it is |
|---|---|---|---|
| 319.84 s | h3 | 1.31% | The last step of a five-frame top-down reveal of the card's third row (frames 9591 to 9595): the row's height opens over five frames and its smaller second line, "among the lowest in this data", is uncovered on the last one. Not a one-frame appearance. |
| 450.40 s | k4b | 1.21% | Frame 13512, the first frame of a chunk. The encoder starts a new keyframe there during a slow macro drift; the change is spread thinly over the whole page (mean 1.4 gray levels against 1.2 on the frames around it) and is not visible. The join check passes it. Nothing in the content changes on that frame (the rate turns at 449.6 to 450.2 s). |
| 542.50 s | l5 | 1.11% | Three labels step by one pixel as the l5 camera creeps in. |

The other 227 pop-ins are under 1% of the frame: word-timed landings of small labels, chalk strokes, pencil marks and
the marks of the field changing count in place.

## Changes made because of the audit

| Where | Found | Change |
|---|---|---|
| h3, 307.6 to 323.9 s | 12.7 s of the 16.3 s shot held (low-resolution audit) | The camera settles onto the 1970 calendar and then pulls back to the three calendars, arriving on h4's first frame; the sound's air swell moved with it (a7eb9d9) |
| L3 into L4, 517.2 s | the field and its quarter stamp snapped back a quarter second before the cut | the reset happens on the cut (a7eb9d9) |
| L2 into L3, 505.3 s | the two payment blocks vanished in one frame after the cut | they leave with the cut (a7eb9d9) |
| k1c, 402.7 to 409.4 s | about 3 s truly still on the rate rod before it falls | a slow push toward the rod through the setup (23fc2ac); on the full render the longest still run in the shot is 0.57 s, and 72 of the 94 frames from 403.2 to 406.3 s move |

## Cuts and transitions

45 cuts. Ten fall inside a narrated word. Six of those are within 0.06 s of the start of the next word, so the cut
lands with it. k3b2 (431.4 s) cuts 0.18 s ahead of "52%", so the figure arrives in its own shot. k4c (451.0 s) and l1b
(479.6 s) are continuous camera moves split only for their overlays (change across the cut 0.5 and 1.4), so nothing
visibly cuts. One is a cut well inside a word: j1b at 344.9 s, 0.62 s into "1981,". It moves from the street to the
entry wall's face as the narrator gives the 1981 figure, and it is kept as designed. The
transition sheets (`transitions/`) show the frames 0.3 s before, just before, just after and 0.3 s after every cut.
