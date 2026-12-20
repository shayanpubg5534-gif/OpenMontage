# EP006 full production: status and recovery

Last updated Dec 20, 13:25 UTC. Authorization: `USER_NOTES_2026-12-20_full_production.md`.

## Where things stand

| Step | State | Where |
|---|---|---|
| Section A picture (0:00 to 3:40.87, 56 chunks) | Done, every chunk a verified backup | `finalA/1440p_fin/chunks` (16), `finalA/1440p_r2/chunks_fix` (chunk 25), `finalA/1440p_r2/chunks` (other r2 chunks), `finalA/1440p/chunks` (r1, unchanged); the mapping is in `tools/assemble_film.py` |
| Chapters 2 to 6 scenes | Done, code c32e6f9 | `b/c2.py` to `b/c6.py`, `b/stage.py`, `section_b.py` |
| Chapters 2 to 6 picture (187 chunks) | Rendering at 2560 x 1440 since 12:42, about 26 chunks an hour | `finalB/1440p/chunks`; progress `/dev/shm/w/progress_B.json`, log `/dev/shm/w/logs/render_B.log` |
| Chapters 2 to 6 sound | Done: effects (`sound/fx_b.py`), score (`sound/score_b.py`), mix (`sound/mix_b.py`) | `finalB/sound/mix/` (mix, stems, report) |
| Film mix (0 to 966.5 s) | Done: Section A's approved mix (`sound_r2b`) then chapters 2 to 6, sample for sample; -16.1 LUFS, AAC 192k true peak -4.2 dBTP | `finalB/sound/mix/film_mix.flac` |
| Captions | Chapters 2 to 6 re-paged by rule (`captions.repage`); SRT and VTT from `tools/assemble_film.py srt` | `/dev/shm/w/film/EP006_captions.srt`, `.vtt` |
| Film assembly | Chained: `/dev/shm/w/launch_film.sh` waits for the render, checks 187 of 187 verified, then runs `tools/assemble_film.py run` | log `/dev/shm/w/logs/film.log`; output `/dev/shm/w/film/` |
| QC | `tools/qc_film.py check` and `sheets` after assembly | `qc/film_qc.json`, `qc/film_sheet_N.jpg` |

## Master format

The captioned master is native 2560 x 1440, 30 fps, x264 slow CRF 16 with the film mix as FLAC, written in segments of
about a minute inside each chapter (Section A's r1 master used CRF 14; the whole film at 14 would be about 9 GB, more than
memory can hold beside its sources). Each segment is checked, joined to the previous one by stream copy as a test, backed
up and verified in `finalB/master_1440p/`, then removed locally. `join_master.sh` (written with `MASTER_SEGMENTS.json` at
the end) restores nothing itself; it joins the restored segments into one file without re-encoding.

The phone copy is one MP4 per chapter (1920 x 1080, about 3 Mbps, AAC 192k), each under 90 MB, backed up in
`finalB/review_1080p/`.

## How to resume after an interruption

Environment first (see `SECTION_A_STATUS.md`): the code clone in `/dev/shm/w/code`, the vault clone in `/dev/shm/w/rr`,
and for renders the skia paths:

```bash
export LD_LIBRARY_PATH=/home/user/el_lab/showcase_lib/eglshim PYTHONPATH=/home/user/el_lab/showcase_lib TMPDIR=/dev/shm/w/tmp
```

1. Render: run the dispatcher again with the same arguments. It skips chunks that are already verified backups.

```bash
python3 tools/render_dispatch.py --section b --size 2560x1440 --max 3 --drop-local 1 --vault-dir ep006-housing/redevelopment/finalB/1440p/chunks --progress /dev/shm/w/progress_B.json --label B --log /dev/shm/w/logs/render_B.log
```

2. Film mix, if `/dev/shm/w/sound_b/mix/film_mix.flac` is gone: restore it (`tools/vault.py restore ep006-housing/redevelopment/finalB/sound/mix/film_mix.flac /dev/shm/w/sound_b/mix/film_mix.flac`).
3. Assembly: `python3 tools/assemble_film.py run`. It reads `/dev/shm/w/film/progress.json` and skips segments and
   phone parts already backed up; a chapter whose phone part is unfinished is decoded again from its start.
4. QC: `python3 tools/qc_film.py check`, then `python3 tools/qc_film.py sheets`.

Never delete a remote backup or the recovery manifest. Local copies may be removed only after their backup is verified
(standing authorization of Dec 20).
