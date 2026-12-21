# EP006 full production: status and recovery

Last updated Dec 21, 2026. Authorization: `USER_NOTES_2026-12-20_full_production.md`; the Section A brief of Dec 21:
`USER_NOTES_2026-12-21_section_a.md`. QC: `FILM_QC_REPORT.md`. Phone access: `ANDROID_ACCESS.md`. Every backup:
`RECOVERY_INDEX.md`.

## Final state

The film (0:00 to 16:06.5, 28,995 frames, 30 fps) is complete and delivered:

- the captioned master, native 2560 x 1440, x264 slow CRF 16 with the film mix as FLAC, in 18 segments that join by
  stream copy (`join_master.sh`, `MASTER_SEGMENTS.json`); every segment is a verified backup;
- the upload edition, one continuous MP4 (2560 x 1440, 30 fps, H.264 about 12 Mbit/s, AAC 256k), made from those
  segments by `tools/upload_edition.py`, backed up whole and delivered as byte parts (`UPLOAD_EDITION.json`);
- six phone review parts (1920 x 1080, one per chapter, Section A as part a), captions (SRT, VTT), the film mix.

## The passes, and which one counts

| Pass | What changed | State |
|---|---|---|
| r1 | first full assembly | superseded (one-frame caption-box blanks) |
| r2 | chained caption pages, caption-band lifts in chapters 2 to 6 | superseded (35 one-frame flashes at cuts, AVERAGED TOGETHER under the captions) |
| r3 | cut hold (`stage.cut_hold`), lifts at 3:56 to 4:03; Section A Dec 21 pass (stack tabs, the ingredients' wide, deeper tag ground) | final for every segment but c2_01 |
| r4 | c2_01: the gap frame at 5:24.20 holds the old shot's items (`HOLD_ITEMS_AT`) | superseded by r5 |
| r5 | c2_01 again: also the lift at 5:21 that clears AMONG THE LOWEST IN THIS DATA from the caption box | final |

Nothing of an earlier pass was overwritten: each has its own folders in the vault (`RECOVERY_INDEX.md`).

## Lessons kept

- The container is reclaimed when the session is idle with nothing tracked running: a long job needs a tracked
  background watcher (re-armed every 2 hours) and a fallback check-in.
- Every step resumes from verified work: chunks from the manifest, segments from `progress.json`.
- A watcher's pattern must match only its own pipeline's final line (one matched an earlier pipeline's "pipeline done").

## To rebuild anything in a fresh container

1. Clone the renders repository (sparse) and this branch; `tools/vault.py restore REL DEST` downloads and checks any
   backed-up file against the manifest's SHA-256.
2. The master: restore the 18 segments listed in `join_master.sh`, then run it (stream copy, no re-encode).
3. A changed scene: `tools/render_dispatch.py` with a new `--vault-dir`, a new chunk set in `tools/assemble_film.py`,
   then `tools/assemble_film.py run` with a new `FILM_VAULT_SUFFIX` after clearing the affected segments from
   `progress.json`.
