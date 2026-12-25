# EP006 final QC report: narration correction at 12:56 (December 25, 2026, evening)

One line of narration, its captions, its sign and the sound under it were changed. The rest is the film approved earlier that day; its report is
`qc/film_dec25/FILM_QC_REPORT.md`. The line and why it is worded this way: `narration_r53/CHANGE.md`.

Heard now, 12:56.7 to 13:09.6: "By June 2022, 32 investors each owned more than a thousand homes. Together, nearly 450,000: about 3% of
single-family rentals nationally." Source: GAO-24-106643, page 13 and note 31.

## The files

| File | Size | Picture and sound | SHA-256 |
|---|---|---|---|
| `EP006_film_1440p_android.mp4` | 410.0 MB | H.264 High, 2560 x 1440, 30 fps; AAC | `31b26706484f9e3e9fd7a1ab66bf7d75b7c5c0f9f13910e81553bf929b54956d` |
| `EP006_film_1440p_upload.mp4` (for YouTube) | 1,899,036,873 bytes | the same at higher quality; AAC 320k | `9ed9391354f0f503dd40e52e6a674e74fb1ae3ad6ef0402fb205eb08bd8ce830` |
| `EP006_captions.srt`, `.vtt` | 415 cues each | | `delivery/SHA256SUMS` |

## Measured by program, on the exported files

- What stayed: 29,271 of 29,631 compressed frames of the upload edition and 29,175 of the Android edition are the same bytes as in the approved
  files. Only the stretch around the change was encoded again (12:57.9 to 13:09.9 and 12:56.5 to 13:11.7). `qc/replace_span.json`.
- Both films: 29,631 frames, 16:27.7, no gap between time stamps, complete decode without an error, index at the front of the file.
- The two editions against each other, frame by frame: none missing, repeated or out of order. Largest difference 0.91 of 255 levels.
- Sound: the lossless mix differs from the approved one only from 12:56.35 to 13:10.16; every sample outside is identical. Loudness -16.2 LUFS, true
  peak -4.4 dBTP (upload) and -4.3 (Android), as before. Lag against the mix 0 samples at twelve places.
- The sound was encoded once more over its whole length from the lossless mix, with the same settings: one encoding, as before.
- The line: speaking level -18.0 dBFS, its neighbors -17.1 to -18.3. No click at either edge: the high-frequency content of the passage peaks at the same
  level as in the approved film. The pause after the line is 0.48 s (it was 0.55 s).
- Voice: the old line voiced again gave the film's recording byte for byte, so the narrator and settings are the same.
- Speech recognition on the sound of both exported files returns the new line word for word, and the sentences before and after it whole.
- Captions: 1,904 words, one fewer than before, because the line has one word less (1,893 of narration and 11 of the sign-off). Every other
  cue is identical, text and time. SRT, VTT and the words in the picture agree; no cue overlaps another.
- 80 figures recomputed from the source tables: none disagrees with its words.
- At every join the step from one frame to the next is the approved film's own, within 0.05 of 255 levels. One sudden change inside the
  passage: the sign going from 32 OWNERS to NEARLY 450,000, on its word, as intended.

## Looked at, as still pictures

- Both editions at the frames before and after every join and through the passage: `qc/correction_1256_upload.jpg`, `qc/correction_1256_android.jpg`.
- The arrival of the sign and both changes of its number, frame by frame: `qc/correction_1256_sign.jpg`. The old number is gone before the new one lights.
- 24 full-size frames of the new pictures: lettering, captions, source line.

## The narration read without the picture

The whole script was read as a listener hears it, and `scripts/ear_check.py` was run on it. It marks the old line at 12:56 and passes the new
one. No other sentence mixes "each" with a total. Two marks remain, both accurate, neither changed:

- 13:21, the 5,000-home investors: six quantities in one sentence. Dense, no wrong reading found.
- 11:27, "the lowest among the five decades shown" leans on the picture. It is still understood without it.

## Not verified

- I cannot hear the film or watch it play. That the voice sounds like one take across 12:56 and 13:10, and that the emphasis falls well on
  "each" and "Together", is for a person to judge.
- Nothing was tried on a real phone: neither the joining of the five parts nor the upload.
- How YouTube compresses the paper texture is unknown until an upload.
