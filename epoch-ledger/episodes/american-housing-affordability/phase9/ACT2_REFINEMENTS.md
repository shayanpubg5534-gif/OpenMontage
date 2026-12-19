# Act 2 refinements and production preflight

Episode 006 "Why Buying a House in America Got So Hard", Act 2 (220.567 to 550.400 s, frames 6617 to 16511, 9,895
frames at 30 fps). December 17, 2026. This file answers the seven points of the Act 2 approval note in order. The
creative treatment (`ACT2_TREATMENT.md`) is unchanged; Act 1 R2, the locked narration (Revision 5.2) and the Phase 8
review pipeline are untouched.

Modules: `anim/REL.js` (G), `anim/MONTH.js` (H), `anim/REC.js` (I), `anim/WALK.js` (J and K), `anim/FIELD.js` (L), shared
helpers in `anim/a2lib.js`. Production scripts for this act are new files in `anim/` (section 8); the Phase 8 scripts are
read only.

## 1. Readability and lighting

J and K (dusk and night) keep their atmosphere. What changed:

- Each wall has its own ground fixtures: a front wash plus two grazing uplights (2.2 at night, 1.8 at dusk), so the
  board-formed texture and the raised bronze numerals read against the dark yard instead of melting into it.
- The bronze shader was rebalanced shot by shot. In k3b2 (the low view up the payment wall, 431.4 to 437.7 s), the
  numerals were blowing out against the studio environment; that shot now uses a rougher bronze (roughness .52,
  environment .35) and a lower exposure (0.86), and the numerals read gold instead of white.
- The bollard light stays on through k1c so the rate rod insert is lit.
- The K4 mailbox read black at first and then chalk white (galvanized metal mirrored the bright environment). It is now
  painted dark gray metal with a low environment and a dedicated fill light that is on only for k4a (441.26 to 445.0 s).
- Chalk notes placed over lit windows carry a soft dark halo so they read on a phone.
- Bloom (post-processing glow) reduced: G 0.18 to 0.08, L 0.45 to 0.20, J and K 0.30 to 0.12. H stays at 0.25 (no
  highlights strong enough to bloom).

## 2. Variation in J and K

J and K run 131.2 s (340.40 to 471.59) in one front yard. They now use 22 camera setups (23 shot entries: k2a and
k2b are one continuous move, split only for their overlays), 6.0 s on average. The longest is k2 (12.5 s): a quick move in
from the sidewalk on "The other wall stayed where it was", then a slow approach that ends on the wall's chalk note. Scale, height and lens change from shot to shot, and the
two-wall picture is interrupted by four inserts that live outside it:

| Shots | Time (s) | Scale and perspective |
|---|---|---|
| j1, j1b | 340.4 to 350.4 | Street level up the walk; then close on the entry wall's face, pulling back as it rises to 9.5 |
| j2, j2b, j2c | 350.4 to 366.35 | Rising over the entry wall to reveal the payment wall behind it; a long-lens side elevation of both walls in profile with their units; low angle up the payment wall as it drops |
| j3 | 366.35 to 370.4 | High three-quarter wide: the whole yard, the street now 2025 |
| j4a, j4b | 370.4 to 386.94 | Insert: the bronze survey plaque in the walk (the series break); then a low lateral view along the steel rate rods |
| k1, k1a, k1b | 386.94 to 402.7 | Night: down at the walk; three-quarter view between the walls; frontal on the payment wall at 20.5% with the lit door above |
| k1c | 402.7 to 409.4 | Insert: one steel rate rod at ground level, sinking from 2019 (4.3%) to 2021 (3.1%) on "fell"; the camera pushes in slowly toward the rod through the setup |
| k2a, k2b | 409.4 to 421.9 | From the sidewalk, moving in to the entry wall and its chalk note (years of household income) |
| k3a, k3b, k3b2, k3c | 421.9 to 441.26 | High wide; sweep across the payment wall; low view up it (+52%); low along the rate rods (6.3%) |
| k4a, k4b, k4c | 441.26 to 456.38 | The curbside mailbox with a rack focus; then the statement on a table in its own small world (macro) |
| k5a, k5b | 456.38 to 471.59 | Down at the retaining wall as the 2019 to 2025 traces draw in; final frontal on both walls |

Cuts are motivated by the narration: a change of year (1981 to 2025, 2020 to 2021), a change of measure (share,
years of saving, rate, index) or a change of object (plaque, rod, mailbox, statement, retaining wall). No two
consecutive shots use the same move, and the walls move only on the words that change their heights.

## 3. Visual hierarchy

Floating label boxes were removed where the scene already carries the information:

- The wall names ("THE PAYMENT TO STAY IN", "THE WAY IN") and units ("OF HOUSEHOLD INCOME", "YEARS OF SAVING") are cut into
  the concrete faces. The side labels in j2b stand beside each wall, not over it.
- j2c lost its "higher wall" and "lower wall" labels; the chips and the walls say it.
- The k3 index card is split: the header "HOME PRICES · REPEAT-SALES INDEX" appears on "index", and "+52%" with "the index,
  2020 to 2025" appears only on "52%" (it had appeared 5 s early). The extra "(the index, not a price)" line was dropped;
  the header already names it.
- The rate tag moves to the left side of the frame whenever the right side holds an in-world figure.
- G: the 1979 Federal Reserve quote is engraved on the relief's legend plate instead of a card; plinth years are cut into
  the stone.

Kept on screen as required: evidence chips (MD model, IL illustration), qualifiers ("each wall drawn to its own scale",
"averages mix fixed and adjustable loans", "illustrative", "a different measure"), source credits and photo credits,
and the captions.

## 4. Data clarity

### 4.1 The 2020 payment share and the 2021 mortgage rate

- 20.5% is the 2020 payment share. It appears only as bronze numerals on the payment wall, under "OF HOUSEHOLD INCOME",
  with the lockup "2020 · monthly payment ≈ 20.5% of household income" (k1b, 394.6 to 402.7 s).
- 3.1% is the 2021 average purchase rate. It never appears on a wall and is never bronze. It gets its own insert (k1c,
  402.7 to 409.4 s): a steel rod in the walk, with the header "MORTGAGE RATE", "average on home-purchase loans", a small ring
  at the 2019 height labeled "2019 · 4.3%", and the rod sinking to "2021 · 3.1%" on the word "fell". The payment wall is
  out of frame for the whole insert, so the two numbers never share a picture.

### 4.2 Three different units

| Measure | Where it appears | How it looks |
|---|---|---|
| Years of saving (20% down at 10% of household income) | Entry wall | Bronze numerals, "YEARS OF SAVING" cut in the face |
| Payment share (P&I ÷ median household income) | Payment wall | Bronze numerals, "OF HOUSEHOLD INCOME" cut in the face |
| Years of household income (price ÷ income) | Chalk note on the entry wall's face | Dark crayon handwriting: "2020 · the median new home ≈ 4.9 years of household income", "2025 · 4.8 years" |

The crayon note is deliberately not bronze: it is a different measure written on the wall, not the wall's height.

### 4.3 L: the outstanding mortgage distribution

Each mark in the field stands for 10,000 outstanding mortgages, set in plots by rate band. On screen, with the quarter:
"each quarter is a snapshot of all outstanding loans; the mix changes as loans are paid off and new ones are made". No
mark travels from one plot to another: between quarters each plot's count changes in place (marks are removed from a
shrinking plot and added to a growing one), so nothing implies that an existing fixed-rate loan changed its rate or that
one loan can be followed from quarter to quarter. New purchase loans are a separate object (the lit blade at 6.1%).

### 4.4 Household model and full-time worker model

Everything in H, J and K is the household model (median household income). L5 switches to one median full-time
worker's pay. That switch is announced by a card headed "a different measure" ("the payment as a share of one median
full-time worker's pay ... not household income (20.5% in 2020, 28% in 2025)"), by a different object (a glass column
for a month's pay, not a wall) and by its own credit: "Model: P&I (20% down, 30 years) ÷ median full-time pay · Census,
FHFA". The 2020 line on the column reads "2020 · 27% of full-time pay".

### 4.5 The Act 2 end time: 550.39 versus 550.69

Checked against the locked Revision 5.2 timing (`phase8/narration_r52/data/timing.json`) and the Phase 7D plan:

- The last Act 2 sentence, c3_09.3, runs 543.579 to 547.499 s; its last word, "now.", ends at 547.499.
- The first Act 3 word, "Now," (c4_01.1), starts at 550.691 s.
- The Phase 7D scene plan and pacing map put the boundary at 550.39 (l5 ends and m1 starts at 550.39).
- 550.39 × 30 = 16,511.7, so Act 2 ends at frame 16512, which is 550.400 s. Act 2 is frames 6617 to 16511 (9,895 frames).
- 550.69 is the "at" time of m1's first development in `phase7d/plan/pacing/pacing.json`: the time of "Now,", 550.691,
  which is the first word of Act 3 and not the act boundary. It was carried into `STYLEFRAMES_ACT2.md` as the act end by
  mistake; that line is corrected.

Result: Act 2 ends 2.9 s after its last word and 0.29 s before the first word of Act 3. All Act 2 modules, the sound
spans and the render ranges use 550.400 s (frame 16512, exclusive).

## 5. Archival photographs and documents

Both Library of Congress photographs (A2-P1, May 29, 1980, Warren K. Leffler; A2-P2, February 16, 1983, Chick Harrity)
were checked against their saved catalog records and against the collection rights statement you located
(`research/loc_rights_078_usnw.txt`): "There are no known restrictions on work taken by staff photographers", and both
photographers are named there as staff. Captions are taken from the catalog records; the Volcker photograph is labeled
with its own date. Details, checksums and credit lines: `ASSETS_ACT2.md`.

The two statute pages (82 Stat. 83 and 88 Stat. 1521) come from the approved GovInfo files and are shown as scanned in I.
The October 6, 1979 Federal Reserve release on FRASER is from the Volcker Papers at Princeton; its cover page asks for
Princeton's permission before any broadcast, so the scan is not shown. G engraves the release's own words as typeset text
on the relief's legend plate, credited to the Federal Reserve press release. The scan can replace it if permission is
granted.

## 6. Disk space and the sparse checkout

The renders repository (`/home/user/openmontage-renders`) was verified before anything left the working tree: HEAD
matched the remote branch, all 837 media files in the tree matched their committed blobs, and every entry of every
`SHA256SUMS*` manifest (1,852 entries, split files joined in order) hashed correctly from the committed Git objects.
Large media (`*.mp4`, `*.wav`, `*.tif`, `*.flac`, `*.zip`, `*.tgz`, `*.m4a` and their split parts) were then excluded from
the working tree with a sparse checkout. No commit, branch, object or remote copy was removed. The restore procedure is
in that repository's `SPARSE_CHECKOUT_RESTORE.md`; a test restore of one WAV matched its manifest checksum. Available
disk after the change: about 9.6 GB.

## 7. Sequence I and the K4 insert

- I (328.75 to 340.40 s): built (`anim/REC.js`). The two Statutes at Large pages in flat cool light, with labels read from
  the pages; on "model" the three marked months from H slide in on a strip and stop short of the pages.
- K4 (441.26 to 456.38 s): built. A generic curbside mailbox at night with a rack focus, then the monthly statement (an
  illustration with no dollar figures) on a table: the rate turns from 3.3% to 6.3% and the payment line grows by 41%.

Low-resolution checks before the full render: see section 8.

## 8. Production

### Low-resolution check

Before the full render, all 68 chunks of the act were rendered at 960x540 (`SCALE=0.5`, crf 20) from the production
modules, assembled with the act's mix (`finish9.py --lowres`) and checked with `qc9.py --lowres`: frame count, full
decode, stream tags per chunk, continuity at chunk joins, cuts against word onsets, the motion audit, loudness, and
the phone sheets (landscape, portrait, and the portrait band at 1:1, at 34 moments). Every defect below was fixed in
the module, its chunks were rendered again at low resolution, and the check was repeated. In all, 41 chunk renders were
superseded; they are kept in `projects/.../phase9/lowres/_superseded/`.

| # | Where | Found | Fix (commit) |
|---|---|---|---|
| 1 | G g1, 220.6 to 223.7 s | the cast numerals read translucent in the close-up | fully opaque, fade ramp moved off the faces (0019c07) |
| 2 | H h2b, 294.4 to 307.6 s | an empty stretch of wall between the calendars | restaged: the 1981 calendar on "parents bought in 1981", a move along the wall to the 2025 tablet on "2025" (565c07c) |
| 3 | H h3, 1970 calendar | pencil marks too faint at phone width | heavier pencil (53353b8) |
| 4 | K3, from 421.9 s | the wall figures step from 2021 to 2025 with no year in frame | a small bronze year plate beside each figure (2d0ad1d) |
| 5 | K4 statement | the "at 6.3%" label printed over "at 3.3%" | the 6.3% label appears only once it clears the 3.3% label (2d0ad1d) |
| 6 | k4b | the chips sat over the MONTHLY STATEMENT heading | end framing lowered (2d0ad1d) |
| 7 | first frame (6617) | showed g5b for one frame, because g1 started at 220.567 s, after that frame's time | g1 starts at 220.55 s (7ad5b29) |
| 8 | H h1, 274.6 to 288.6 s | the calendar drifted under the credit and the "1981 · 41%" card | the camera keeps the calendar left of the cards and below the credit for the whole shot (7ad5b29) |
| 9 | L5, 527.6 to 550.4 s | "2020 · 27%" and "pay +46%" outside title-safe; the "payment −31%" boxes over the neighboring columns | slightly wider lens (37.5 degrees) and an eased final push; the three gap figures set as two-line notes on the scene without boxes; "2025 / 40%" on two lines (7ad5b29) |
| 10 | k1c, 402.7 to 409.4 s | the rod labels touched the lit rod cap | moved clear of the cap (7ad5b29) |
| 11 | H h3, 307.6 to 323.9 s | the motion audit found 12.7 s of the 16.3 s shot still while the narrator speaks | the camera settles onto the 1970 calendar on "If they bought in 1970"; on "among the lowest in this data" it pulls back along the wall to the three calendars and comes to rest on h4's first frame, so the comparison arrives without a cut; the sound's air swell moved from the old cut to the pull-back and the mix was rebuilt (a7eb9d9) |
| 12 | L3 into L4, 517.2 s | the field and its quarter stamp snapped back to 2021 Q4 a quarter second before the cut | the reset happens on the cut, 517.45 s (a7eb9d9) |
| 13 | L2 into L3, 505.3 s | the two payment blocks vanished in one frame 0.2 s after the cut | they leave with the cut (a7eb9d9) |
| 14 | k1c, 402.7 to 409.4 s | found while preparing the motion audit, after the full render had started: the one stretch that was truly still, about 3 s on the single rod before it falls ("In 2021, the average purchase rate fell to"); the camera circled the rod at a constant distance against the dark yard | a slow push toward the rod (from about 1.85 m to 1.3 m) that builds through the setup and lands as the rod falls; the final framing is the approved one; camera only, the sound cues are unchanged. The two low-resolution chunks were rendered again: the longest still run in the shot fell from 2.97 s to 0.33 s. The full render had not reached these frames |

Result of the final low-resolution check: 9,895 of 9,895 frames, no decode errors, identical stream tags on all 68
chunks, no flagged join; 46 shots (mean 7.2 s, median 5.9 s, longest l5 at 22.8 s); loudness -16.1 LUFS integrated,
LRA 1.4 LU, true peak -4.3 dBTP. Motion audit: still share 0.31; 19 stretches of 1 s or more held while the narrator
speaks (33.2 s in all, down from 38.3 s), discussed in `MOTION_AUDIT_ACT2.md`; three pop-in flags larger than 1% of the
frame, two of them where a low-resolution chunk begins (the encoder starts a new keyframe; the join check passes them)
and one a one-pixel step of three labels as the l5 camera creeps in.

Items noted and left as designed: the j3 and k1b chalk lockups cross a lit window but stay readable, and the j4a credit
briefly overlaps the plaque's lower text.

### Full render

The 68 chunks were rendered at 2560x1440 (crf 16) on four workers from 07:42 to 11:55, 13 to 20 minutes per chunk,
with no failures. The k1c change (item 14) was made while the render ran, before it reached those frames, so every
chunk was rendered once from the final modules. Assembly (`finish9.py`) and QC (`qc9.py --strips`) gave: 9,895 of
9,895 frames, no decode errors, identical stream tags and the planned frame count on all 68 chunks, no flagged join;
46 shots; 45 cuts; loudness -16.1 LUFS integrated, LRA 1.4 LU, true peak -4.3 dBTP; narration lag 0 samples at eight
points. Motion audit on the full render: still share 0.33; 22 stretches of 1 s or more held while the narrator speaks
(45.4 s), 19 of them slow camera moves and 3 close to frozen; three pop-in flags over 1% of the frame, none of them
content appearing in one frame. The low-resolution files read lower (19 stretches, 33.2 s) because their encoder
noise counted as motion on slow moves; `MOTION_AUDIT_ACT2.md` gives the comparison. On the 1440p video the longest still
run in k1c is 0.57 s. Deliverables, checksums and the backup: `REVIEW_ACT2.md`.
