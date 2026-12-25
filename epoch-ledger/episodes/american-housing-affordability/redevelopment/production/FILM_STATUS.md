# EP006 full production: status and recovery

Last updated Dec 25, 2026, evening. What changed last: one line of narration at 12:56 (`narration_r53/CHANGE.md`), ordered in
`USER_NOTES_2026-12-25_narration_correction.md`. The pass before: `IMPROVEMENTS_2026-12-25.md`. QC:
`FILM_QC_REPORT.md`. Phone access: `ANDROID_ACCESS.md`. Every backup: `RECOVERY_INDEX.md`. The films of Dec 21 (`finalB/`) and Dec 24
(`finalC/`) and the film of Dec 25 before the correction (`finalD/`) stay backed up whole.

## Final state

The film (0:00 to 16:27.7, 29,631 frames, 30 fps) is complete and delivered for the user's final review. It is not published.

- The captioned master, native 2560 x 1440, x264 CRF 16 with the film mix as FLAC, in 18 segments that join by stream copy
  (`join_master.sh`, `MASTER_SEGMENTS.json`, both in `finalE/delivery/`); every segment is a verified backup.
- `EP006_film_1440p_android.mp4`, the whole film as one MP4 of 410.0 MB, in `finalE/upload_1440p/` (the chat takes 400 MiB for one file).
- `EP006_film_1440p_upload.mp4`, the richer upload edition for YouTube, 1.90 GB, beside it; delivered in five parts (`epoch-ledger/scripts/parts.py`).
- Both were made from the approved files of `finalD/` with `epoch-ledger/scripts/replace_span.py`: about 99 percent of their frames are the same bytes.
- Captions (SRT, VTT) in `finalE/delivery/`; the film mix and the narration track (Revision 5.3) in `finalE/sound/`.
- No new 1080p phone parts were made: the single MP4 replaces them.

## The passes, and which one counts

| Pass | What changed | State |
|---|---|---|
| r1 to r5 (Dec 20 and 21, `finalB/`) | the first full film and its corrections, 28,995 frames | superseded, kept |
| Dec 23 and 24 (`finalC/`) | new Chapters 3 to 6 and ending, the corrected Chapter 2 cuts, the enhanced couple, the revised sound, the spoken sign-off, 29,631 frames | superseded, kept |
| final refinement (Dec 25, `finalD/`) | every supporting character on the couple's construction, figures that stay with their year, one-frame jumps, five caption pages | superseded at 12:56, kept |
| narration correction (Dec 25, evening, `finalE/`) | the line at 12:56, its captions, sign and sound; everything else copied | the film |

Which take of a piece counts is written in `tools/redrawn.json`: the keys `dec25`, `dec25_b`, `dec25_c`, `dec25_d` and `dec25_e` name the pieces drawn on
December 25 (later letter before earlier, all before the takes of December 24), and `tools/assemble_final.py` holds the folder of each key.
`tools/assemble_final.py plan` prints the source of every piece and `MASTER_SEGMENTS.json` the backup of every segment. The takes
within the December 24 pass are listed in `RECOVERY_INDEX.md`.

## Lessons kept

- Look at the export pieces before they are joined: a fault found then costs one segment (about ten minutes), after the join
  the whole export again. On December 25 this order found the last two label faults, at 6:43 and 12:58.
- Drawings beside an encoder share one memory limit (below): two at a time, never a second queue.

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
   folder with `tools/redraw.py run DIR --key KEY` (KEY names them in `tools/redrawn.json`, `tools/assemble_final.py` holds the folder), then
   `tools/retake.py PART INDEX "why" LETTER` makes the segment again and `tools/upload_edition.py --pieces` its export piece, which is looked at
   before the join. `tools/changed.py` says beforehand which pieces a change touches, source lines and captions included.
