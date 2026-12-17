# Episode 006 Act 1, revision 2 (Task #98): review reel and QC

Dec 17, 2026. Status: stopped at the Act 1 approval gate. Act 2 has not been started. Nothing was pre-released or
uploaded, and the review delivery pipeline is unchanged. The Act 1 master (`renders/ACT1/ACT1_review.mp4`, sha256
0adb75abcd132616...) and every earlier render are untouched.

## Deliverables

| File (projects/american-housing-affordability/phase8/) | Bytes | SHA-256 |
|---|---|---|
| `renders/ACT1_r2/ACT1_r2_review.mp4`: 2560x1440, 30 fps, 6,617 frames (220.567 s), H.264 High crf 16, BT.709 tv range, AAC 256 kbps 48 kHz | 1,410,973,235 | 88c97a11df7b5a8c253c1db7c4bfe95fc21bf3c9984bdc87f490f7834d38f054 |
| `renders/ACT1_r2/ACT1_r2_review_1080p.mp4`: review copy made the same way as ACT1's (lanczos to 1920x1080, crf 21, AAC 192 kbps), 6,617 frames | 121,702,122 | 5b59d182b9283e69a614c91e933e6d5eabd11797ff0a348fc636e7f0a1ace33a |
| `audio/ACT1_r2_mix.wav`: 48 kHz 16-bit stereo, 220.567 s | 42,348,844 | d4da021c3fad15dcbbb639e5d3ee9228c78a7394e7e49fa9365d1a78550455f4 |
| `renders/ACT1_r2/list.txt`, `plan.json`: the concat list and segment plan | 4,530 / 6,239 | b7b71e38... / 9d5aeea7... |
| `qc/ACT1_r2/`: checks.json, motion.json, loudness.txt, captions.jpg, flicker_pairs.jpg, mobile/, strips/ | | listed in the backup's SHA256SUMS |

The Act was assembled with `python3 finish8r2.py` (stream copy of 42 chunks, one mux pass) and checked with
`python3 qc8r2.py`. The sound was built with `python3 sfx8r2.py <workdir>`; a second run reproduced the WAV bit for bit.

## What is in the act

| Frames | Time (s) | Passage | Picture |
|---|---|---|---|
| 0-1507 | 0.00-50.27 | Opening A+ R2 (OPN2.js) with the two fixes below | new 1440p render |
| 1508-1637 | 50.27-54.60 | Brochure (BRO.js, unchanged) | new 1440p render; the act's brochure now starts at 1508, and the master's chunk began at 1488 |
| 1638-1896 | 54.60-63.23 | Brochure | master's chunks reused |
| 1897-3471 | 63.23-115.73 | Sequence D, R3 (WIN2.js) | new 1440p render; 1897-2646 through WIN2R.js (below) |
| 3472-5112 | 115.73-170.43 | Sequence E, R3 (LAY2.js) | new 1440p render |
| 5113-5961 | 170.43-198.73 | Paycheck (T7) | master's chunk reused |
| 5962-6616 | 198.73-220.57 | Kitchen and loan desk returns (KD.js) | master's chunks reused (protected) |

The narration is Revision 5.2 as locked; the captions, figures, qualifiers, sources and credits are those of the
approved modules.

## The two pre-render fixes

1. Board, 39.2 to 41.0 s. The six value modules of the 41% and 28% rows now flap to blank at 39.33 to 39.53 s, before
   the first module of the PRICE IN YEARS OF INCOME header lands (39.55 s). No percentage is readable under the new
   header at any frame. The new values then land as before: 3.6 at about 40.3 s and 4.8 at about 40.9 s. The blanks are
   added as direct flap events, so every other face, timing and the word sync are unchanged. In the sound, the only
   change is the level of three flap events at 39.33 to 39.40 s, where the extra flaps raise the density. Checked on the
   1440p render, eleven frames from 39.20 to 41.00 s.
2. House number. In the porch composition (12.39 to 16.09 s), the three digits on the porch column are covered by a
   27 x 146 px patch made from the photograph's own pixels, blurred and feathered (`phase8/anim/redact_ent.py`,
   patch sha256 c27a1bd6...). The column reads as a soft, even surface. The framing, the crop and the rest of the
   photograph are unchanged. The unaltered Library of Congress crop stays in the project and in the R2 backup; only the
   rendered picture is softened. Method and checksums are in `ASSETS_USE_ADDENDUM.md`.

OPN2.js was edited in place for these fixes; the R2 opening as you reviewed it is commit 2eaec9d and can be rebuilt
from it.

## One integration fix found during the render

WIN2.js draws an empty credit pill (a small blank white bar, top right) from about 63.9 to 84.79 s, where the era
credit is intentionally empty. `WIN2R.js` imports WIN2.js unchanged and removes
only empty credit elements from its overlay; it renders 1897 to 2646, and WIN2.js renders the rest directly (it draws
no empty credit after 84.79 s). WIN2.js is byte-identical to the approved R3 file (cfc6156f...).

## Shadow flicker

The flicker identified earlier was in the master's b1 kitchen shot (19.09 to 24.77 s), where KD.js refreshed the shadow
map only while objects moved. That passage is replaced by the R2 opening, which is drawn in 2D from photographs and
artwork and has no real-time shadows. WIN2 and LAY2 refresh their shadow maps on every frame with a fixed frustum per
shot. `qc/ACT1_r2/flicker_pairs.jpg` shows consecutive frames at eleven moments in D and E with the differences
amplified eight times: the differences are edge motion from the camera moves, the same in both pairs, with no
shadow-area flashes. KD.js is unchanged, and its returns at 198.73 to 220.57 s are reused frame for frame as protected.

## Sound

`sfx8r2.py` (new; sfx8.py and sfx_opn2.py are imported read-only) routes three sources into one WAV:

- 0 to 63.23 s: the R2 opening's own build, identical sample for sample except a 0.30 s fade of its bed at the end and
  the three flap levels above.
- 63.23 to 170.43 s: D and E built with Act 1's sound law (sfx8.py) from the WIN2 and LAY2 event dumps.
- 170.43 to 220.57 s: copied sample for sample from the master's mix (`ACT1_mix.wav`), so the protected scenes keep
  their exact sound. A rebuild would not give the same samples, because the shared noise generator's state depends on
  every earlier event.

At both joins (63.23 and 170.43 s) the largest step is 2 LSB. Narration lag against the mix is 0 samples at eight points
in the final MP4 (10, 30, 63.3, 90, 140, 170.5, 200, 215 s; correlation 0.9997 or higher). Loudness of the MP4:
-16.2 LUFS integrated, LRA 1.6 LU, true peak -4.1 dBTP (master: -16.2, 1.6, -4.2).

## Verification

| Check | Result |
|---|---|
| Frame count | 6,617 in the 1440p reel and in the 1080p copy (master: 6,617) |
| Duration | 220.567 s video; 220.586 s container in the 1080p copy, the same as the master's |
| Stream and color tags | all 42 chunks: 2560x1440, 30/1, yuv420p, High profile, BT.709 primaries, transfer and matrix, tv range; each chunk's frame count matches its plan |
| Continuity at chunk joins | 41 joins measured against the frame-to-frame change around them; none flagged. The five segment boundaries are cuts or designed transitions |
| Reused passages | decoded-frame MD5 identical to the master: frames 1638-1896 (259) and 5113-6616 (1,504), which includes the protected 198.7-220.6 s |
| Re-rendered brochure frames 1508-1637 | PSNR 43.3 dB against the master's same frames (18.8 dB when offset by one frame, so alignment is exact); the difference is from separate encoding |
| Captions | 22 frames at word midpoints across the act; each shows the expected word highlighted as it is spoken, two of them mid-fade at a caption page change (0.28 and 43.01 s) (`captions.jpg`) |
| Phone legibility | `mobile/` sheets at 22 moments: values and qualifiers read at phone size; the smallest source lines are small but legible |
| Motion audit | still share 0.26 (master 0.21); no pop-in larger than 1% of the frame (master: 2); 151 small ones (91 in the opening, 3 in D and E, 57 in the reused paycheck and kitchen passages; master: 214) |
| Protected files | all 38 baseline checksums match; OPN.js, WIN2.js, LAY2.js, KD.js, BRO.js, sfx_opn.py, sfx_opn2.py, sfx8.py, finish8.sh, qc8.py, queue.sh and rec.mjs unchanged; Act 1 master sha256 unchanged |

The motion audit lists 11 stretches of 1 s or more where the picture holds while the narrator speaks. Nine are in the
approved opening (held photographs between the composition changes, the board between word-synced landings, and the
brochure artwork), one
is in D at 99.03-100.67 s ("years.") and one in E at 137.10-139.23 s ("the median price per square foot still"). They
are in the approved R2 and R3 designs and were left as they are under this authorization.

## Disk and backup

Free space fell to 2.2 GB during assembly. The npm download cache (468 MB) and the pip cache (216 MB) were cleared; no
production file, asset, render or backup was deleted. The backup is in the private renders repository under
`ep006-housing/phase8/ACT1_r2/`. The 1440p reel is stored as 15 parts of 95 MiB (`split -b 95M -d -a 2` boundaries),
written directly into git's object store and left out of this container's working tree by a local sparse-checkout
rule, because a second full copy did not fit on the disk; the parts reassemble to the reel's SHA-256. To restore:
`cat ACT1_r2_review.mp4.part* > ACT1_r2_review.mp4` and check it against `SHA256SUMS`.

## For your review

- The full act at 1080p: the opening into the brochure at 50.27 s, the brochure into D at 63.23 s, the match cut into E
  at 115.73 s, and E into the paycheck at 170.43 s.
- The board at 39.2 to 41.0 s and the porch composition at 12.4 to 16.1 s.
- Final subjective audio approval remains yours.
