# EP006 final QC report (December 24, 2026)

The finished film, 0:00 to 16:27.7 (29,631 frames, 30 fps). Machine checks: `qc/film_qc.json`, `qc/film_transients.json`,
`qc/film_sheet_1.jpg` to `_6.jpg`, `qc/RESTORE_CHECK.json`,
`qc/single_film_check.json`. The Dec 21 film's report and checks are in `qc/film_r5/`.

## Master

- 18 segments, 29,631 frames of 29,631, all native 2560 x 1440 at 30 fps, 6.85 GB, x264 CRF 16 with the film mix as FLAC. Drawn
  at 1440p from the scene files; no part is an upscale.
- Every one of the 18 segments was downloaded back from its backup and matched the encoded file byte for byte (SHA-256 and
  size): `qc/RESTORE_CHECK.json`.
- Joins by stream copy: 17 of 17 tested, packet counts exact. The 6 joins around the four remade segments were tested again.
- No black and no frozen stretch in any part.

## Files to watch and upload

| File | Size | Picture | Sound | Loudness | SHA-256 |
|---|---|---|---|---|---|
| `EP006_film_1440p_single_410MB.mp4`, one complete MP4, the file delivered | 410.0 MB | 2560 x 1440, H.264 High, two passes, 3113 kbit/s | AAC 192k 48 kHz | -16.2 LUFS, -4.3 dBTP | `228bac18061e1b4559a0b7e33ff446c0304f8df29f04015155b7242d8c6a3652` |
| `EP006_film_1440p_upload.mp4`, the richer upload edition | 1897.7 MB | 2560 x 1440, H.264 High, CRF 19 capped at 16 Mbit/s, closed 2 s GOPs | AAC 320k 48 kHz | -16.2 LUFS, -4.4 dBTP | `474077c34628911fa3453e4dcc70a7cf05e2401f21bb48b53a8eada9bae1a797` |
| `EP006_film_1440p_single.mp4`, the same at a higher rate | 489.5 MB | 2560 x 1440, H.264 High, two passes, 3757 kbit/s | AAC 192k 48 kHz | -16.2 LUFS, -4.3 dBTP | `ef834047b98885ab42fd4937fa3154b0d208fcb8ffae4f3cb4caf0ffa3de9777` |

All three hold all 29,631 frames, and all three were downloaded back from the backup and are identical byte for byte. The chat refused the
489.5 MB file (its limit is 400 MiB for one file), so the film was encoded once more from the upload edition at 410.0 MB.
The delivered file's sound sits 0 samples at 60 s, 0 samples at 500 s, 0 samples at 900 s from the film mix. It decodes from the first to the last frame without an
error, and compared with the upload edition frame by frame its picture is nearly the same (SSIM 0.983 on average, 0.897 at the
lowest, in a fade to black; 1 is identical): `qc/single_film_check.json`.

## Phone parts (1920 x 1080, AAC)

| Part | Size | Loudness | True peak | Sync lag (samples) | SHA-256 (start) |
|---|---|---|---|---|---|
| a | 84.0 MB | -16.2 LUFS | -4.3 dBTP | 0 | `42a160ac2332c570` |
| c2 | 66.1 MB | -16.2 LUFS | -4.4 dBTP | -16 | `5ea13f2c9c6489ff` |
| c3 | 65.4 MB | -16.0 LUFS | -4.4 dBTP | 32 | `e23ae9cb9329f3bf` |
| c4 | 39.5 MB | -16.1 LUFS | -4.5 dBTP | 0 | `b57d8a2c19f1cc18` |
| c5 | 84.2 MB | -16.2 LUFS | -4.3 dBTP | 0 | `11fed4cc559a9239` |
| c6 | 49.9 MB | -16.4 LUFS | -4.3 dBTP | -32 | `79991b501694edb3` |

The approved level is about -16.2 LUFS with a true peak near -4.2 dBTP.

## Looked at in the exported files

- One frame every four seconds of the whole film, and the ten most abrupt moments of each part with their neighbors. All
  are intended: boards and signs arriving, the stamp, the scissors, camera moves, years counting.
- Every sign, card and label at large size, two readings that together show a frame about every 2 seconds to 6:28 and every 3 seconds after it.
- The five corrected cuts of Chapter 2 (240.77, 275.50, 330.10, 350.40 and 375.37 s): each changes in one frame.
- The 46 places where a redrawn piece meets an older one: 43 compared frame by frame in the exported parts, and the only two strong changes are planned cuts (7:51.5 and 10:20.3); the other three are the first frames of Chapters 2, 3 and 5, seen as clean cuts in the exported film.
- The caption files: 420 cues, 1,905 words, no cue overlaps the next (43 did, by at most 16 ms; corrected on the last day in the files
  only, the captions in the picture never overlapped).
- Figures: 80 drawn figures compared with the evidence files by `tools/audit_figures.py`, none disagrees.

## Found and fixed during the final render

- The man in the opening looked bald at phone size for about four seconds near 0:57: his nape and hair were redrawn.
- "In 2021 to 17," stood alone for three seconds at 9:45 before "and a half": one caption page now. The earlier claim that this
  was fixed everywhere was wrong for this place; a script over all 420 final pages finds no other.
- The income sign at 9:40 to 9:51 hung over the house and its door: it hangs in the open sky now, in a slightly wider shot.
- The color conversion inside the two assembly encoders used the wrong matrix, a slight shift of the reds and greens in the
  Dec 21 film: given explicitly now and measured against the scene files.

- Small holes where tree limbs fork let the sky show through, in most street scenes: the limbs are one shape without holes
  now (`closed_trees.py`). The approved previews had them too, and so did my earlier checks, which used reduced frames.
- Chapters 1 and 2: five labels were wider than their paper (the clearest "One year of median household income = 100 coupons",
  about 4:36 to 4:58), "Mortgage rates 1986" ran out of the frame at about 4:33, and six cards near 4:25 to 4:35 and 5:54 to 6:15 had dark
  lettering on a dark card. The paper fits its words, the card stands in the frame, and the cards catch the table's light.
  67 street pieces, 18 pieces of the opening and Chapter 1 and 27 of Chapter 2 were drawn again at 1440p for these faults
  (`tools/redrawn.json`); each was compared with the piece it replaced.
- On the opening sign "The household in the middle" (about 0:10 to 0:13) the two lines of lettering touched: the card is taller and they stand apart, and the
  source note above it is on one line so that it clears the card.
- The label "Newer series: a few tenths higher" in Chapter 2 (about 6:18 to 6:26) ran past both sides of the close shot and under the
  caption: it is smaller and stands whole above the caption. The approved previews had this too, and two of my checks had passed it.
- At about 15:32 the camera came to rest with half of the Northeast tower's sign at the left edge: it rests a little further right
  now, and the two "2.9 years" boards hang clear of the roof.
- At 15:17.4 the dark "28% of income" board vanished for one frame (a thirtieth of a second) between its lamps going out and its
  folding away. It stands until it folds now. The approved preview had this too. A scan of the whole film for frames unlike both
  neighbors marked 115 places; all were looked at, and this was the only fault.
- Reading the finished file at large size, twice, one frame every two to three seconds, found four more. The approved previews had them too:
  - 0:22 to 0:24: the arm of the clock sign covered the end of "5.4 years"; the card hangs clear above it.
  - 4:14 to 4:23: the red rule of the "October 1979" card ran through "The Federal Reserve changes"; the words stand below it.
  - 6:22 to 6:24: the bar for 14% and its number stood partly above the frame while the narrator compares 14 with six; both bars use one
    smaller scale and stand whole.
  - 15:25 to 15:30: half of the woman in red stood cut off at the right edge while the camera rested; it rests a little further left.
  Eight pieces were drawn again and the four segments that show them were made again.

## Left as it is

- At about 1:13 a caption passes over the lower edge of the MODEL stamp for a moment, as in the approved version.

## Not verified

- Nobody has listened to the finished film or watched it at normal speed. Sound was measured (level, peaks, sync, the level of
  every softened effect); picture was judged from still frames. Both judgments are the user's.
- How YouTube's own compression treats the film.
