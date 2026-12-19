# Episode 006 Act 2: review video and QC

Dec 17, 2026. Status: stopped at the Act 2 review. Act 3 has not been started. Nothing was published, pre-released or
uploaded, and the review delivery pipeline is unchanged. Act 1 R2 is locked and untouched: all 220 checksums in
`phase8/ACT1_R2_LOCK.sha256` match, and no commit since the lock (62bb447) changes anything outside `phase9/`. The
narration is Revision 5.2 as locked.

## Deliverables

| File (projects/american-housing-affordability/phase9/) | Bytes | SHA-256 |
|---|---|---|
| `renders/ACT2/ACT2_review.mp4`: 2560x1440, 30 fps, 9,895 frames (329.833 s), H.264 High crf 16, BT.709 tv range, AAC 256 kbps 48 kHz | 2,100,106,365 | ca20f765257922a851e494ebe59bceb608e800e27d8b8ad7fdfd3531da946eeb |
| `renders/ACT2/ACT2_review_1080p.mp4`: review copy made the same way as Act 1's (lanczos to 1920x1080, crf 21, AAC 192 kbps), 9,895 frames | 120,354,616 | 442ec09056b69d1b02b4d3a7b3d83ef471470899960b1be072fc40637f72e1b5 |
| `audio/ACT2_mix.wav`: 48 kHz 16-bit stereo, 329.833 s | 63,328,044 | fa85419a0a72f487f0013036751d172f21f166648f31c86a34c68effc84d8c80 |
| `renders/ACT2/list.txt`, `plan.json`: the concat list and segment plan | 7,357 / 10,238 | ded5964d... / 28399142... |
| `qc/ACT2/`: checks.json, motion.json, drift.json, cuts.json, shots.json, loudness.txt, captions.jpg, mobile/, shots/, strips/, transitions/ | | listed in the backup's SHA256SUMS |

The act was rendered as 68 chunks of 150 frames on four workers (`anim/queue9.sh`, `anim/rec9.mjs`), assembled with
`python3 finish9.py` (stream copy of the 68 chunks, one mux pass) and checked with `python3 qc9.py --strips`.

Documents in `epoch-ledger/episodes/american-housing-affordability/phase9/`: this file; `ACT2_REFINEMENTS.md`, which
answers the seven points of your approval note and records the production; `MOTION_AUDIT_ACT2.md`; and
`ASSETS_ACT2.md`, the archival and document register.

## What is in the act

| Frames | Time (s) | Sequence | Module | Shots |
|---|---|---|---|---|
| 6617 to 8238 | 220.567 to 274.633 | G. The price of money: the cast relief of rates and inflation, the October 1979 statement on its legend plate, and the 1980 and 1983 photographs | REL.js | 9 |
| 8239 to 9862 | 274.633 to 328.767 | H. The month: the hallway wall with the April calendars of 1981, 2025 and 1970, each marked off for the payment's share of household income | MONTH.js | 5 |
| 9863 to 10211 | 328.767 to 340.400 | I. Who they were: the Fair Housing Act and Equal Credit Opportunity Act pages from the Statutes at Large | REC.js | 3 |
| 10212 to 14147 | 340.400 to 471.600 | J and K. Two walls, then the window: the front yard at dusk and at night, with the survey plaque, rate rod, mailbox and statement inserts | WALK.js | 23 |
| 14148 to 16511 | 471.600 to 550.400 | L. Lock-in: the field of outstanding mortgages by rate band, 2021 Q4 to 2026 Q2, and the four columns measured back to 2020 | FIELD.js | 6 |

The captions, figures, qualifiers, sources and credits are those set out in `ACT2_REFINEMENTS.md` sections 3 and 4.
The act ends at frame 16512 (550.400 s), 2.9 s after its last word; section 4.5 there reconciles 550.39 and 550.69.

## Changes since the low-resolution check

All 68 chunks were first rendered at 960x540 and checked as a whole act. The thirteen defects that check found, and
their fixes, are listed in `ACT2_REFINEMENTS.md` section 8. The full render used the modules as they stood after those
fixes, with one more change found while preparing the motion audit:

- k1c, 402.7 to 409.4 s. About 3 s on the single rate rod were truly still before it falls. The camera now pushes in
  slowly toward the rod (from about 1.85 m to 1.3 m) through "In 2021, the average purchase rate fell to" and lands on
  the approved framing as the rod falls. Camera only; the sound cues are unchanged. The full render had not reached
  these frames when the change was made, so no full-resolution chunk was rendered twice. On the 1440p video the longest
  still run in the shot is 0.57 s.

## Sound

`anim/sfx9.py` builds the act's mix with the Phase 7C synthesizer (`phase7c/anim/sfx7c.py`, imported read only) over the
locked Revision 5.2 narration, with the same mix law as Act 1. Each module contributes the sound events of its own
segment; room beds are clipped to their segment, so the room changes at every cut. Effects are made from noise and sine
partials, with no samples and no music. The one sound change after the low-resolution check moved the air swell in h3
from the old cut to the pull-back at 321.6 s (d247160).

Narration sync: against the narration track, the mix's lag is 0 samples at eight points (225.6, 260.6, 300.6, 330.6,
370.6, 420.6, 480.6 and 540.6 s; correlation 0.9991 or higher), and the review video's sound matches the mix with 0
samples of lag at the same points (correlation 0.9998 or higher). Loudness of the review video: -16.1 LUFS integrated,
LRA 1.4 LU, true peak -4.3 dBTP (Act 1 R2: -16.2, 1.6, -4.1).

## Verification

| Check | Result |
|---|---|
| Frame count | 9,895 in the 1440p video and in the 1080p copy (expected 9,895) |
| Duration | 329.833 s video; 329.834 s container in the 1080p copy |
| Full decode | no errors |
| Stream and color tags | all 68 chunks: 2560x1440, 30/1, yuv420p, High profile, BT.709 primaries, transfer and matrix, tv range; each chunk's frame count matches its plan |
| Continuity at chunk joins | 67 joins measured against the frame-to-frame change around them; none flagged |
| Cuts | 45 cuts; 10 fall inside a narrated word, and `MOTION_AUDIT_ACT2.md` accounts for each. Sheets of every cut in `transitions/` |
| Captions | 22 frames at word midpoints across the act; each shows the expected word highlighted as it is spoken, two of them mid-fade at a caption page change (321.46 and 333.77 s) (`captions.jpg`) |
| Phone legibility | `mobile/` sheets at 34 moments in landscape, portrait, and the portrait band at 1:1: figures, units, qualifiers and credits read at phone size, including J and K at night |
| Full-resolution frame review | every sequence checked on stills from the 1440p video against the low-resolution check: G's numerals, legend plate, photographs and credits; H's calendars clear of the cards and credit; I's statute text; J and K's lighting, bronze numerals and chalk; L's bloom and labels |
| Motion audit | still share 0.33 (Act 1 R2: 0.26); 22 stretches of 1 s or more held while the narrator speaks, 45.4 s in all, 19 of them slow camera moves and 3 close to frozen; 3 pop-in flags over 1% of the frame, none of them content appearing in one frame |
| Protected files | Act 1 R2 lock: 220 of 220 checksums match. Phase 5 to 8 files, the narration and scripts are unchanged (no commit since the lock touches anything outside `phase9/`) |

## Motion audit

`MOTION_AUDIT_ACT2.md` has the full audit. By the same measure that audited Act 1 R2, Act 2 holds more: 22 stretches
(45.4 s) against Act 1 R2's 11 (18.5 s). A second test, `anim/drift9.py`, compares the first and last frames of each
held stretch. Nineteen of the stretches change 7.8% to 34.5% of the picture from start to end: slow pushes and drifts
that the per-frame test does not register. Three are close to frozen:

- h3 at 319.87 s (1.43 s, "of income,"), a reading beat on the 1970 card's third row before the pull-back.
- l5 at 545.37 and 546.47 s (2.8 s in all, "is now."), where the act's last composition holds as the act ends.

The full render reads stricter than the low-resolution check (19 stretches, 33.2 s), because encoder noise in the
low-resolution files had counted as motion on slow moves. The picture is the same in both.

## Archival photographs and documents

- The two Library of Congress photographs (May 29, 1980, Warren K. Leffler, g3b at 246.3 s; February 16, 1983, Chick
  Harrity, g4b at 256.3 s) were checked against their saved catalog records and the collection rights statement you
  located. Captions come from the catalog records, and the Volcker photograph is labeled with its own date. Credit
  lines and checksums are in `ASSETS_ACT2.md`.
- The Fair Housing Act page (82 Stat. 83) and the Equal Credit Opportunity Act page (88 Stat. 1521) come from the
  approved GovInfo files and are shown as scanned in I.
- The October 6, 1979 Federal Reserve press release on FRASER is in the Volcker Papers at Princeton, and its cover page
  asks for Princeton's permission before any broadcast. The scan is not shown and is not copied to the backup. G
  carries the release's own words as typeset text on the relief's legend plate, credited to the Federal Reserve press
  release. The scan can replace it if permission is granted.

## Disk and backup

Free disk after QC: 5.1 GB. No production file, asset, render or backup was deleted. The backup goes to the private
renders repository under `ep006-housing/phase9_act2/ACT2/`, branch `claude/pensive-darwin-9kc9yq`. The review video,
the 1080p copy and the mix are stored as parts of 95 MiB (`split -b 95M -d -a 2` boundaries), written straight into
Git's object store; the sparse checkout described in `ACT2_REFINEMENTS.md` section 6 keeps them out of this container's
working tree. `REASSEMBLED.sha256` holds the SHA-256 of each whole file, and `SHA256SUMS` every file in the folder,
parts included. To restore a file: `cat ACT2_review.mp4.part* > ACT2_review.mp4` and check it against
`REASSEMBLED.sha256`. To bring the media back into a working tree, follow `SPARSE_CHECKOUT_RESTORE.md` in that
repository.

Backup record. The backup is three commits on `claude/pensive-darwin-9kc9yq` (5cc08cf, ca7981d, 1a7b29e), pushed one at a
time: a single 2.2 GB push was refused by GitHub with HTTP 500, so the same tree was split into commits of 0.6 to 0.9 GB,
the size of the Act 1 R2 pushes. After the last push, `git ls-remote` gives 1a7b29e for the remote branch, the same as
the local head. `python3 anim/backup9.py --verify 1a7b29e` rejoined each split file from that commit's blobs: the
1440p video (22 parts), the 1080p copy (2 parts) and the mix match their SHA-256 values above, and all 98 checksummed
files in the folder match `SHA256SUMS`. Free disk after the backup: 2.9 GB.

## For your review

- The full act at 1080p, with attention to the cuts into H at 274.6 s, into I at 328.8 s, into J at 340.4 s and into L
  at 471.6 s.
- J and K at night (386.9 to 471.6 s) on a phone: the lit walls, the bronze numerals, the rate rod insert (k1c,
  402.7 s) and the mailbox and statement (441.3 to 456.4 s).
- The household model through H, J and K, and the switch to one full-time worker's pay in L5 (527.6 s).
- The three near-frozen holds named above, h3 at 319.9 s and the end of l5.
- Final subjective audio approval remains yours.
