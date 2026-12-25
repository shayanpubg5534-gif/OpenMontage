# EP006 final QC report (December 25, 2026)

The film of the final refinement, 0:00 to 16:27.7 (29,631 frames, 30 fps). What changed: `IMPROVEMENTS_2026-12-25.md`.
Results as data: `qc/export_check.json`, `qc/steps_export.txt`, `qc/RESTORE_CHECK.json`, `qc/caption_audit.json`. Pictures:
`qc/export_sheet_*.jpg`, `qc/export_years_*.jpg`, `qc/evidence_*.jpg`. The report on the December 24 film is `qc/film_r6/FILM_QC_REPORT.md`.

## The files

| File | Size | Picture | Sound | SHA-256 |
|---|---|---|---|---|
| `EP006_film_1440p_single_410MB.mp4`, delivered as `EP006_film_1440p_final_Dec25.mp4` | 410.0 MB | H.264 High, 2560 x 1440, 30 fps, yuv420p | AAC LC | `6b0d09591a3a73fae5aefe1505c44bee402d60018e3082e10d9fcd232c720079` |
| `EP006_film_1440p_upload.mp4` | 1.90 GB | H.264 High, CRF 19 capped at 16 Mbit/s, closed 2 s GOPs | AAC 320k 48 kHz, the film mix | `a7982a1f6525b274fe13230437604547106dac786cfe3b758ca63c2becfa84b2` |
| `EP006_captions.srt`, `.vtt` | 415 cues each | | | `delivery/SHA256SUMS` |

Both films are 29,631 frames, 987.7 seconds. The master behind them (18 segments, lossless sound) and both films were downloaded from the private backup
and compared by SHA-256: all identical.

## Measured by program, on the exported files

- Android file: 29631 frames, 0 gaps between time stamps other than one frame; complete decode of 29631 frames with 0 errors; index at the front of
  the file: yes; color tags bt709, range tv.
- Upload edition: complete decode of 29631 frames with 0 errors.
- The two exports compared frame by frame (29631 frames, 8827 with enough movement to judge one by one): no frame is missing, repeated or out of
  order. The first run of this check raised an alarm on 248 frames. They stand in nearly still shots, where the grain of the small file
  outweighs the movement. The rule now asks a neighboring frame to win by more than half of the picture's movement. Tested by planting
  faults at 60 random places, it found every repeated and swapped frame that stood in a moving picture (14 places) and 52 of 60 shifts of two
  seconds. In a still picture a single repeated frame cannot be told apart, nor can it be seen. Largest difference between the exports: 0.91 of 255 levels.
- Sound: -16.2 LUFS, true peak -4.3 dBTP in the Android file; -16.2 and -4.4 in the upload edition. Compared with the approved mix at twelve
  places the sound is off by 0 samples (48,000 make a second), likeness at least 0.9998. The mix itself is the one approved on December 24, file for file.
- Black stretches of 0.3 s or more: 10:47.9 (0.3 s, the dark change between Chapters 4 and 5). Still stretches of 2 s or more: none.
- One-frame steps: `qc/steps_export.txt` lists every place where part of the picture changes in one frame and then stands. Compared
  with the December 24 film: thirteen sudden jumps are gone. Every remaining place that was not already in the approved film (34 small ones) was sorted by
  size, and the largest were looked at: they are movement (the 41% sheet leaving at 4:48) and a display lighting up (14:13).

## Looked at, as still pictures

- The whole film, one frame every 4 seconds, in the pieces the upload edition was joined from (stream copy, so the pictures are the same).
- Frame by frame or in steps of a few frames: 0:08 fade, 0:54 walk, 4:48, 5:08 to 5:24, 5:25, 6:41 to 6:47, 8:13 to 8:25, 9:31, 9:51 to 10:06, 10:32,
  11:41 to 11:48, 12:43, 12:57, 14:07 to 14:14, 15:09 to 15:21, 15:51, 16:02 to the last frame.
- At full resolution, faces, hands, grips and feet of every redesigned character at one or more moments, and the couple's handclasp.
- The start and end of every newly drawn piece, against the piece beside it.
- The Android file itself: the sheets `qc/export_sheet_*.jpg`, the evidence sheets, every spoken year, and frames reduced to phone width.
- Kept as they are: the small years sign beside the tower (14:07 to 14:28) appears dark in one frame and lights over the next five, on its word. It
  is a display being switched on and works the same way at every measurement in the approved film.
- At phone width (412 pixels, a phone held upright): captions, signs, prices, years and percentages read. The source lines at the top, the words OFFER and
  LEASE on the notes at 11:46, and the lettering on the tower's blocks are small there and read well only in full screen.
- At full size the Android file is a little smoother than the upload edition: the paper grain is softer, and flat grass shows faint square patches. That is
  the price of 410 MB for 16 minutes at 1440p. The upload edition does not have it to the same degree and is the better source for YouTube.

## Figures and their years

- The 9:59 change, frame by frame in the export: 4.8 is gone with 1987 by 9:58.4, the sign stands blank, 2025 lights at 9:59.0,
  5.8 comes from 9:59.3 on.
- 15:20.00: the number changes from 9.5 to 11.5 in one frame, the same frame in which the ONE EARNER label and "one-earner
  household" stand. No value between them is ever drawn. The couple is out of the frame by 15:17.7, the sidewalk is empty for half
  a second, and she walks in from 15:18.2 without touching anyone.
- 5:08 to 5:24: about 19% lights on the 1970 board when it is spoken, 41% stays on 1981, 28% on 2025.
- The search for the same fault elsewhere found 14:07 (years and values ran past between 1970 and 2008, none of them in the narration), 15:09 to 15:14 (41% stood while the
  wall already sank toward 2025) and, while the export was being inspected, 6:42 (2020's 20.5% stood beside "In 2021"). All three are corrected.
- 12:57 to 13:11: a source line that had been corrected in one piece went back to its old wording in the next two. Found by looking at the
  export; the comparison of old and new code had not covered source lines and does now. Compared for the whole film: no other difference.
- For every year spoken in the narration, the frame at the word and the frame 0.9 s later were looked at in the export. A figure on screen
  either belongs to that year or carries its own year beside it.
- Kept on purpose: in the last scene the counter over the path runs from 5.4 to 9.5 while stones are laid. It counts stones, carries no
  year beside it, and is part of the approved ending. Signs that count years (1970 to 2025) are clocks, not figures.

## Captions

- 1,905 words, before and now. The proposal said 1,894: that is the narration alone. The other 11 are the spoken sign-off ("This is The
  Epoch Ledger. Understanding the past. Decoding the present."), which the SRT and VTT carry as well. Two ways of counting, no missing word.
- The new files have 415 cues in place of 420, because five very short pages joined the page beside them. Compared word by word with the
  files delivered on December 24 and with the locked narration: no word is missing, added or changed. The largest difference
  between a word's time in the locked timing and its time on screen is one thousandth of a second.
- Three words are written differently from the bare narration text, as before: "$9,000", "$87,000." and "17" without its comma.
- No cue overlaps the next; none starts more than 0.35 s from its first word.

## The private backup repository is nearly full

GitHub now answers each push with "Repository is approaching its size quota". The repository holds about 101 GB of verified backups. How much
room is left is not shown, and I could not find the exact limit for this account. Everything of this film is in, verified. Nothing was removed. Episode 007
needs a decision on storage before its first render.

## Not verified, and what that means

- I cannot hear the film or watch it play. Sound was measured (levels, peaks, sync, alignment with the approved mix). Whether it sounds right is
  the user's judgment.
- Movement was judged from single frames, from sequences of neighboring frames and from joint positions in the code. How natural
  the walking, sitting and turning feel at normal speed is for the user to judge.
- Phone reading was judged from frames reduced to phone width, not on a phone.
- How YouTube's own compression will treat the paper texture is unknown until a private upload.
