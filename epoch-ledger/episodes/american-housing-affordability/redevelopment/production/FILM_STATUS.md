# EP006 full production: status and recovery

Last updated Dec 24, 2026. Approval: `USER_NOTES_2026-12-23_final_production.md`. QC: `FILM_QC_REPORT.md`. Phone access:
`ANDROID_ACCESS.md`. Every backup: `RECOVERY_INDEX.md`. The Dec 21 film (16:06.5) stays backed up under `finalB/`.

## Final state

The film (0:00 to 16:27.7, 29,631 frames, 30 fps) is complete and delivered for the user's evaluation. It is not published.

- The captioned master, native 2560 x 1440, x264 CRF 16 with the film mix as FLAC, in 18 segments that join by stream copy
  (`join_master.sh`, `MASTER_SEGMENTS.json`, both in `finalC/delivery/`); every segment is a verified backup.
- `EP006_film_1440p_single_410MB.mp4`, the whole film as one MP4 of 410.0 MB, the file delivered (`tools/single_edition.py`). The 489.5 MB version was too
  large for the chat (400 MiB for one file) and stays backed up.
- `EP006_film_1440p_upload.mp4`, the richer upload edition, 1.90 GB (`tools/upload_edition.py`).
- Six phone parts (1920 x 1080), captions (SRT, VTT), the film mix (`finalC/sound/`).

## The passes, and which one counts

| Pass | What changed | State |
|---|---|---|
| r1 to r5 (Dec 20 and 21, `finalB/`) | the first full film and its corrections, 28,995 frames | superseded, kept |
| final (Dec 23 and 24, `finalC/`) | new Chapters 3 to 6 and ending, the corrected Chapter 2 cuts, the enhanced couple, the revised sound, the spoken sign-off, 29,631 frames | the film |

Drawn more than once within the final pass: opening pieces 13 and 14 (`section_a_b`), 14 and 15 (`section_a_c`, which count),
payment pieces 4 and 5 (`street_b`), and last the pieces in `tools/redrawn.json` (`section_a_d`, `section_a_e`, `section_a_f`, `chapter_2_b`, `chapter_2_c`, `chapter_2_d`, `street_c`, `street_d`, `street_e`), which
count wherever they exist, the later letter before the earlier one. The segments that show them are in `master_1440p_c`; those made
again are in `master_1440p_d` (the first of Chapter 6, for the board at 15:17) and `master_1440p_e` (the opening, for the source note at 0:11 and
the card at 0:22; the first and third of Chapter 2, for the card at 4:14, the label at 6:18 and the bars at 6:22; the last, for the framing at
15:25). The phone parts are in `review_1080p_c` (Chapters 3 to 5) and `review_1080p_e` (the opening and Chapters 1, 2 and 6); earlier
assemblies stay in `master_1440p`, `master_1440p_b` and the matching phone folders. `tools/assemble_final.py plan` prints the
source of every piece and `MASTER_SEGMENTS.json` the backup of every segment.

## Lessons kept

- The container is reclaimed when the session is idle with nothing tracked running: a long job needs a tracked
  background watcher (re-armed every 2 hours) and a fallback check-in.
- Every step resumes from verified work: chunks from the manifest, segments from `progress.json`.
- A watcher's pattern must match only its own pipeline's final line (one matched an earlier pipeline's "pipeline done").

- The container's own disk (`/tmp`, `/root`, `/home`) has a fixed write allowance. It ran out at 04:20 on December 24, mostly from the session's
  own record of viewed images; `df` shows 0 available. Draw and encode in `/dev/shm`, view few and small images late in a session, and free space
  only from local copies whose remote backup is verified.
- Files in shared memory, the encoders' buffers and git's own memory share one limit (13.35 GiB here). Five assemblies stopped
  before the causes were all found: pieces restored a chapter at a time, git compressing video (`tools/vault.py` MEDIA), and four
  pieces drawing beside an assembly (two is the limit; an encoder at 1440p holds about 0.9 GB).

## To rebuild anything in a fresh container

1. Clone the renders repository (sparse) and this branch; `tools/vault.py restore REL DEST` downloads and checks any
   backed-up file against the manifest's SHA-256.
2. The master: restore the 18 segments listed in `join_master.sh`, then run it (stream copy, no re-encode).
3. A changed scene: draw its pieces with `street/render.py` (Chapters 3 to 6) or `section_a.py` / `section_b.py chunks` into a new
   folder, name them in `tools/redrawn.json` with their folder in `tools/assemble_final.py` (`L_LAST`), clear the segments they touch
   from `progress.json`, and run `tools/assemble_final.py run --only PART` with a new `FILM_TAKE`.
