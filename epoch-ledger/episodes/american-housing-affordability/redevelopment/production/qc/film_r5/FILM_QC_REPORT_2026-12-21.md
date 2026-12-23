# EP006 final QC report (Dec 21, 2026)

The whole film, 0:00 to 16:06.5, after the Section A pass of Dec 21 and the chapter 2 fixes. Machine checks:
`qc/film_qc.json`, `qc/film_transients.json`, `qc/film_sheet_1.jpg` to `_5.jpg`, `qc/join_tests_manual_2026-12-21.txt`.
Earlier passes' QC is kept in `qc/film_r1/` and `qc/film_r2/`.

## Master

- 18 segments, 28,995 frames of 28,995, all native 2560 x 1440 at 30 fps, 4.80 GB;
  18 of 18 verified backups; 9 of 9 restore checks (first, middle and last segments, six phone parts).
- Joins: 15 tested during assembly; the other two (a_03 to c2_00, and c2_01 on both sides after its
  re-encode) tested by hand from restored backups, packet counts exact.
- No black and no frozen stretch in any part.

## Upload edition (one continuous file)

`EP006_film_1440p_upload.mp4`: 1,340,208,402 bytes, 28,995 frames, 2560 x 1440, 30 fps, 966.5 s; H.264 High, CRF 19 capped at 12 Mbit/s, closed 2 s GOPs;
AAC 256k 48 kHz, the film mix; -16.1 LUFS, true peak -4.3 dBTP. SHA-256:
`fc1ccf106adc56dc5b5e24e3dd81ddd0b13c80d8b876960b9def35f0e9225911`. Backed up whole; delivered as 16 byte parts (`UPLOAD_EDITION.json` lists each part's
SHA-256).

## Phone parts (1920 x 1080, AAC)

| Part | Size | Loudness | True peak | Sync lag (samples) | SHA-256 (start) |
|---|---|---|---|---|---|
| a | 84.02 MB | -16.2 LUFS | -4.3 dBTP | 0 | `c172aca0a8c0bb93` |
| c2 | 66.36 MB | -16.2 LUFS | -4.5 dBTP | -16 | `a67f7a7f224fdaca` |
| c3 | 66.15 MB | -16.0 LUFS | -3.0 dBTP | 32 | `90d5170676e03eed` |
| c4 | 39.14 MB | -16.2 LUFS | -4.4 dBTP | 0 | `c961108bc0c07a70` |
| c5 | 84.34 MB | -16.2 LUFS | -4.4 dBTP | 0 | `b7e2466081318eaf` |
| c6 | 43.57 MB | -16.1 LUFS | -4.4 dBTP | 0 | `62a83bac2b103f9c` |

The approved level is about -16.2 LUFS with a true peak near -4.2 dBTP. Part c3's -3.0 dBTP is the AAC encoder's
overshoot on that phone copy; the master's FLAC and the upload edition stay below -4 dBTP. Sync lags of 16 and 32
samples are under 1 ms.

## Fixed in this pass

- Section A (most of the brief was already fixed on Dec 20, commit 5e29057, and was checked again in the frames: the
  gold $87,000 strip stepped along the $417,000 receipt, COST TO BUILD whole, the stacks' key):
  - the stacks' plates read OF INCOME (the heading's and the narration's word) on bright cream with dark ink, unlike the
    clock's black sign;
  - the wide of cost to build, land and buyers sits a step left and wider, so COST TO BUILD has a margin at the edge;
  - a deeper soft ground and glyph halo behind Section A's source labels (bright roofs, glass and blueprint).
- Chapters 2 to 6: no in-between camera at 35 cuts; the label at 3:56 to 4:00 and the coupons lifted clear of the
  captions; the gap frame at 5:24.20 now holds the old shot whole; the camera eases back at 5:21 so AMONG THE LOWEST IN
  THIS DATA clears the caption box.

## Checked and left as they are

- Remaining transient flags: Section A's stamp moves at 0:07 and 1:12 to 1:14 (intended), the cut to the chapter 5
  card at 10:44.83, a board dropping at 11:59.33.
- The receipt running toward the lens at 1:45 to 1:49 passes behind the opaque caption box; it is the shot's point.
- Character walks (planted feet, the turn by steps, stride) after the r2 rework: no sliding found.
- Archival photographs under the captions (for example 4:01 to 4:03): picture, not text.
- Not checked by a person: the full 16 minutes at normal speed in one sitting. Final subjective sound approval stays
  with the user.
