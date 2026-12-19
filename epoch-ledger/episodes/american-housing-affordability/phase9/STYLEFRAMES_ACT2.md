# Act 2 styleframes

Episode 006 "Why Buying a House in America Got So Hard", Act 2 (220.57 to 550.40 s; corrected from 550.69, see `ACT2_REFINEMENTS.md` §4.5). December 17, 2026. For review with
`ACT2_TREATMENT.md` before any full-resolution production.

Fifteen frames at 2560×1440, rendered with the production stack (three.js r0.186.1 through the Phase 7 runtime, imported
read-only) from the new Act 2 modules in `phase9/anim/`: `REL.js` (G), `MONTH.js` (H), `WALK.js` (J and K) and `FIELD.js`
(L), with shared helpers in `a2lib.js`. Captions come from the locked Revision 5.2 timing; every figure on screen is read
from the research files at render time. Each frame is the exact picture the module draws at that narration second.

Files are in the private renders repository, branch `claude/pensive-darwin-9kc9yq`, folder `ep006-housing/phase9_act2/`:
`styleframes/` (the PNGs), `sheets/contact_sheet_act2.jpg`, `sheets/phone_check_412px.jpg`, `masters/` (the two Library of
Congress TIFF masters) and `SHA256SUMS`.

## The frames

| Frame | Time (s) | Beat | What it shows |
|---|---|---|---|
| SF01_G_relief_1981 | 236.5 | g2 | The relief from the front: the steel step profile of mortgage rates, 1978 to 1984, cast "14.1%" and "14.5%" on the 1981 and 1982 treads, the brass plate "averages mix fixed and adjustable loans", years cut into the plinth. |
| SF01b_G_relief_back_1981 | 246.1 | g3 | The walk-round ends behind the relief: the window light comes through the amber glass profile of consumer price inflation, standing in front of the taller steel. |
| SF02a_G_shoppers_1980 | 249.5 | g3b | Library of Congress photograph, May 29, 1980 (Warren K. Leffler): shoppers at a discount food store, tagged "illustrative". |
| SF02_G_volcker | 258.0 | g4b | Library of Congress photograph, February 16, 1983 (Chick Harrity): Paul Volcker before the Senate Banking Committee, labeled with its own date while the narration speaks of 1979. |
| SF03_G_lag | 272.6 | g5 | Along the back of the relief, low: the amber profile has fallen to about 3% by 1983 while the steel stays above 10% until 1986. "the lag" is cut into the plinth. |
| SF04_H_1981_april | 286.2 | h1 | The 1981 kitchen calendar, April, days crossed off in red felt-tip to 41% of the month, "ILLUSTRATION" stamped on the corner. |
| SF05_H_three_eras | 327.4 | h4 | One hallway wall in three eras (1970 wallpaper, 1981 paneling, 2025 paint) with each era's April: 19%, 41%, 28%. |
| SF06a_J_entry_wall_1981 | 348.0 | j1b | Up the front walk at dusk, 1981: the entry wall at 7.2 years in bronze, the chalk outline above it at the 2025 height (9.5 years). |
| SF06_J_1981_walls | 363.0 | j2b | Both walls, 1981: payment 41% (near the door), entry 7.2 years (near the street). |
| SF07_J_2025_reversed | 370.2 | j3 | Same camera, 2025: the street has changed era, the entry wall stands at 9.5 years and the payment wall has dropped to 28%. |
| SF08_K_2020_window | 408.0 | k1 | Night, between the walls: the payment wall down to 20.5%, low enough to see the lit door over it. |
| SF09_K_retaining_wall_chart | 466.0 | k5 | The walls' 2019 to 2025 heights inlaid in the low retaining wall at the sidewalk (pale stone for the clock, bronze for the payment share), the 2022 and 2023 peaks marked; the walls themselves stand behind at the 2023 values. |
| SF10_L_field_2021 | 481.0 | l1b | The field at blue hour, 2021 Q4: one mark for 10,000 outstanding mortgages, set in five plots by rate band; the two plots under 4% glow. |
| SF10b_L_blade_mid2026 | 493.0 | l1b | 2026 Q2: the low plots have drained and the 6%-or-more plot has grown; new purchase loans stand as a lit blade at 6.1%. |
| SF11_L_routes | 546.5 | l5 | A median full-time worker's month as a glass column, the payment as the bronze part (40% in 2025), the 2020 share (27%) as a dashed line; three ghost columns for rates near 3%, prices 31% lower and pay 46% higher, each with its dimension line. |

The treatment named eleven frames; four extra frames (SF01b, SF02a, SF06a, SF10b) show the reveal behind the relief, the
1980 photograph, the J opening and the blade.

## Review fixes made before delivery

- The cast numerals on the relief read mirrored from behind. They now fade out as the camera passes behind the relief.
- The plinth years in SF01 sat under the captions. The frontal camera was lowered so the years read above them.
- The 2019 to 2025 chart in the retaining wall was visible in the 1981 frames. It now appears only in K.
- Night lighting in K was washed out (streetlight too strong, window glow blooming); the windows now have interiors.
- The payment fill in the L5 columns was hidden by an opacity setting; fixed, and the columns resized to fit the frame.
- Wall labels, the field's plot names, the K5 notes and the L5 labels were enlarged for phones (see below).

## Phone check (412 px wide)

`sheets/phone_check_412px.jpg` shows all fifteen frames at 412 px, the width of a phone in portrait with the video inline.
At that size the captions, the headline figure cards (for example "1981 · 41%", "2025 · 9.5 years", "under 4% · end of
2021 · almost two-thirds", "how far away 2020 is · none is a forecast") and the large in-world figures (20.5%, 7.2, 9.5,
the 1981 calendar) read. Secondary labels were raised to 36 to 42 px at 1920 and now read with effort; the field's plot
names moved from text on the ground to overlay type for the same reason. The source credits and the small numerals cut
into the relief plinth and on the K5 years do not read at 412 px. The credits are there for full-screen viewing, and the
narration states the plinth years and the K5 years whenever they matter.

## Not shown in these frames

- I (328.75 to 340.40 s, the Statutes at Large pages): no styleframe. It is a still record of two document pages, and the
  pages are not in hand (the Library of Congress item returned 503; govinfo.gov needs your approval).
- Motion beats are built in the modules and checked at 960×540, without final frames: the relief rising (g1), the October
  1979 blade (g4), the change of era with the streetlight dip (j3), the caution plaque (j4), the price and rate snap-back
  (k3), the payment bars at 3% and 6% and "lock-in" (l2), the measured gap (l3) and the 6%-or-more replay (l4).
- K4 (the mailbox statement) and the eye-height view in j2b are in the treatment and not yet built. SF06 is the crane
  position at the end of j2.
