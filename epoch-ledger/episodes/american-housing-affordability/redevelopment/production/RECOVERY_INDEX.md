# Recovery index, Episode 006 (all chapters)

Where every finished piece of "Why Buying a House in America Got So Hard" is kept, and how to get it back. Updated at
each delivery; the current film is always the last section. Chapter 2 and later add their rows here, whether they go to the renders repository below or to a second
private renders repository.

## Repositories

| What | Where |
|---|---|
| Code, plans, notes, sound scripts | GitHub `shayanpubg5534-gif/OpenMontage`, branch `claude/pensive-darwin-9kc9yq`, folder `epoch-ledger/episodes/american-housing-affordability/` |
| Renders, masters, mixes, backups | GitHub `shayanpubg5534-gif/openmontage-renders` (private), branch `claude/pensive-darwin-9kc9yq`, folder `ep006-housing/` |
| Recovery manifest, native 1440p production | `ep006-housing/redevelopment/finalA/MANIFEST.json` in the renders repository: per file its SHA-256, its parts (path, bytes, git blob SHA-1), the commit and when it was verified |
| Chapter 2 and later | Same renders repository, folders `ep006-housing/redevelopment/finalB/` (below, "Full film"). |

## Section A, 0:00 to 3:41 (native 2560 x 1440, 30 fps)

Paths are in the renders repository under `ep006-housing/redevelopment/finalA/`.

| Item | r2 (Dec 20, for review) | r1 (Dec 20, kept) |
|---|---|---|
| Captioned master | Pending: built with `production/tools/master_a_r2.sh` once the user approves removing the superseded first r2 master (memory cannot hold both). Backup path: `1440p_r2/EP006_sectionA_r2_1440p_master.mkv` | `1440p/EP006_sectionA_1440p_master.mkv`, 2,731,176,584 bytes, SHA-256 15496f4e...8717 |
| Phone review copy (1080p) | `1440p_r2/EP006_sectionA_r2_review_1080p.mp4` (84.5 MB, SHA-256 80c2bd863363e161..., downloaded back and matched byte for byte) | `1440p/EP006_sectionA_review_1080p.mp4` |
| 1440p chunks (56) | 36 re-rendered: 33 in `1440p_r2/chunks/`; chunk 25 (`chunk_3000.mp4`) in `1440p_r2/chunks_fix/`; chunks 38 and 39 (`chunk_4560.mp4`, `chunk_4680.mp4`) in `1440p_r2/chunks_fix2/`, rendered again after the final checks (earlier versions stay in `1440p_r2/chunks/` and `1440p_r2/chunks_fix/`). The other 20 are r1's, byte-identical (list: `production/qc/chunks_r2_plan.json`; `production/tools/chunks_r2.py check` checks all 56) | 56 in `1440p/chunks/` |
| Mix | `sound_r2b/mix/mix.wav`, SHA-256 3a234fba...c8d9 (with its stems, effects, AAC check copy and report; the score is `sound_r2/score/`). The first r2 mix stays in `sound_r2/` | `sound/mix/mix.wav`, SHA-256 f3d1fa29...d98c |
| Picture code | b6a903b. Its changes after the first r2 render touch only frames 3033, 3034 and 4727 (308bfc8: the cuts at 1:41.1 and 2:37.57), frames 4671 to 4674, 4682 to 4685 and 4694 to 4697 (b6a903b: the binder clips), so chunks 25, 38 and 39 were rendered again, and the tags, which are drawn at assembly; the other 33 r2 chunks were rendered at 0b582ac | f23c201 (same picture code as the render commits 63296f3 and 5e2fe2c) |
| Review images and QC reports | `1440p_r2/qc/` | `1440p/qc/` |

The 1080p Section A master of Dec 19 is obsolete and was not recreated (user's instruction).

## Earlier work in the renders repository (`ep006-housing/`)

Every folder carries a `SHA256SUMS` (several also a `README.md`); check a download with `sha256sum -c SHA256SUMS`.

| Folder | Files | Holds |
|---|---|---|
| `phase8/` | 217 | Act 1 R2 (locked, `ACT1_r2/`), the narration recordings (Rev 5.1 and 5.2), the opening A+ r1 and r2, prototypes r2 and r3, styleframes r2 |
| `phase9_act2/` | 130 | The Act 2 render (`ACT2/`) and its documents |
| `redevelopment/` | 276 | The light table proposal and styleframes, `pilot/`, `opening_r1/`, `animatic_r1/`, `handover/`, `finalA/` (section A, above) |
| `creative_challenge/`, `creative_showcase/` | 15, 20 | The creative challenge and showcase pieces |
| `packaging/` | 70 | Thumbnail and packaging rounds, the packaging lock |
| `phase4/` to `phase7d/` | 8 to 122 each | Phase deliverables from the proposal to the test scenes |

## How to restore

- Section A files: `python3 production/tools/vault.py restore REMOTE_PATH DEST` downloads the parts, checks each part's
  blob SHA-1 and the whole file's SHA-256 against the manifest. `vault.py status` lists what is verified.
- Anything else: a blob-less sparse clone of the renders repository, `git sparse-checkout set <folder>`, then
  `sha256sum -c SHA256SUMS` in that folder.
- Caution: in a blob-less clone, any git command that needs file sizes or contents (`ls-tree -l`, `log -p`, `show`)
  downloads them. List with `GIT_NO_LAZY_FETCH=1 git ls-tree -r --name-only`. On Dec 20 an `ls-tree -l` in the local
  vault clone fetched about 2 GB before it was stopped; nothing remote changed, and automatic `git gc` is now off in
  the local clones.

## Full film, 0:00 to 16:06.5 (final, Dec 21, 2026)

All in `ep006-housing/redevelopment/`. Nothing of an earlier pass was overwritten; superseded folders are kept.

| What | Where | State |
|---|---|---|
| Section A chunks | `finalA/1440p_r3/chunks` (37 to 42, 50 to 55), then `1440p_fin`, `1440p_r2/chunks_fix`, `1440p_r2/chunks`, `1440p/chunks` | mapping in `tools/assemble_film.py` |
| Chapters 2 to 6 chunks | `finalB/1440p_r5/chunks` (25), `1440p_r3/chunks` (37), `1440p_r2/chunks` (band lifts), `1440p/chunks` (r1) | `1440p_r4` superseded |
| Master segments (final) | `finalB/master_1440p_r3/` (17) and `finalB/master_1440p_r5/` (c2_01) | list and SHA-256: `finalB/delivery/MASTER_SEGMENTS.json`; join: `finalB/delivery/join_master.sh` |
| Phone parts (final) | `finalB/review_1080p_r3/` (a, c3 to c6), `finalB/review_1080p_r5/` (c2) | `_r2` and `_r4` superseded |
| Upload edition | `finalB/upload_1440p/EP006_film_1440p_upload.mp4` (SHA-256 `fc1ccf106adc56dc...`) | parts list: `finalB/delivery/UPLOAD_EDITION.json` |
| Film mix | `finalB/sound/mix/film_mix.flac`; phone copy `finalB/delivery/EP006_film_mix_aac256.m4a` | |
| Captions | `finalB/delivery/EP006_captions.srt`, `.vtt` | |
| Reports | `finalB/delivery/` (FILM_QC_REPORT.md, ANDROID_ACCESS.md, FILM_STATUS.md) | |
| Superseded film passes | `master_1440p` and `review_1080p` (r1), `_r2`, `_r4` | kept, not used |

## Improvement pass, December 22, 2026 (demonstrations)

In `ep006-housing/redevelopment/improve_r1/`. The film files above are unchanged and still hold the four faulty cuts
(4:00, 4:35, 5:30, 15:03) that are now fixed in the scene code.

| What | Where | Rebuild with |
|---|---|---|
| Lock-in pilot, film 493.70 to 505.10 s | `improve_r1/EP006_lockin_pilot_master_1440p.mp4`; review copy `EP006_lockin_pilot_1440p.mp4` | `improve/lockin.py`, `improve/pilot_sound.py` |
| Corrected Chapter 2 passage, film 235.0 to 250.5 s | `improve_r1/c2_after_1440p.mp4` (picture only) | `improve/c2_pass.py` |
| Chapter 2 before and after | `improve_r1/EP006_chapter2_before_after_1440p.mp4` | `improve/compare_c2.py` |
| Assessment | `improve/ASSESSMENT_2026-12-22.md` in the code repository | |
| Check for wrong frames at cuts | `tools/dcut.py FILE FIRST_FRAME` | run on every finished render |

## Coordinated revision, December 22, 2026 (preview r1, waiting for the user's evaluation)

In `ep006-housing/redevelopment/coord_r1/`. The film files above are unchanged. The new scenes exist as code and as this
1080p preview; the 1440p render of them has not been made.

| What | Where | Rebuild with |
|---|---|---|
| Part 1, Chapters 3 and 4, film frames 11618 to 19445 | `coord_r1/EP006_preview_1_chapters_3_and_4.mp4` | `street/render.py`, then `street/preview.py` |
| Part 2, Chapter 5, 19446 to 25788 | `coord_r1/EP006_preview_2_chapter_5.mp4` | the same |
| Part 3, Chapter 6, sign-off and end screen, 25789 to 29687 | `coord_r1/EP006_preview_3_chapter_6_and_ending_b.mp4` (the file without `_b` is an earlier version with a weaker sign-off title) | the same |
| Sound from 387.27 s: mix, narration with sign-off, effects, music, closing music, action times | `coord_r1/sound/` | `street/sound/events.py`, `coda.py`, `mix.py` |
| Checks | `street/check_export.py`, `tools/check_flash.py`, `tools/cut_edges.py` | |

## Refinement pass, December 22, 2026, evening (preview r2, waiting for the user's evaluation)

In `ep006-housing/redevelopment/coord_r2/`. Nothing above is replaced: r1 and the film files stay as they are. No 1440p
render of the new scenes exists yet. Record and assessment: `REFINEMENT_2026-12-22.md`.

| What | Where | Rebuild with |
|---|---|---|
| Revised sound: Chapters 1 and 2 (from 0 s); mix, narration, effects, music, closing music from 387.27 s; action times | `coord_r2/sound/` | `street/sound/calm.py`, `mix_r2.py`, `calm.py --cap`, `mix_r2.py`, `air.py`; Chapters 1 and 2 with `ride.py` |
| Listening comparison | `coord_r2/EP006_r2_listening_comparison.mp4` | `street/compare_sound.py` |
| Couple, existing and enhanced | `coord_r2/EP006_r2_couple_existing_and_enhanced.mp4`, `EP006_r2_figures_side_by_side.mp4` | `street/compare_ending.py`, `street/compare_couple.py` |
| New ending, sign-off and end screen | `coord_r2/EP006_r2_new_ending.mp4` | `street/render.py --only finale`, `street/reel.py` |
| Changed passages: walls, box, investors, 35% and 28% | `coord_r2/EP006_r2_changed_passages.mp4` | `street/render.py`, `street/reel.py` |
| Chapter 2 cut at 4:00, before and after | `coord_r2/EP006_r2_chapter_2_cut_before_and_after.mp4` | `improve/c2_pass.py` (239.0 to 242.4), `street/compare_cut.py` |

## Final film, December 24, 2026 (0:00 to 16:27.7, 29,631 frames)

In `ep006-housing/redevelopment/finalC/`. Superseded by the film of December 25 (below), kept whole. Nothing above was replaced.

| What | Where | Rebuild with |
|---|---|---|
| Captioned master, 18 segments, 6.85 GB | `master_1440p_c/`; the first segment, the first and third of Chapter 2 and the last in `master_1440p_e/`; the first of Chapter 6 in `master_1440p_d/`; one that did not change in `master_1440p/`; `delivery/MASTER_SEGMENTS.json` names each | `tools/assemble_final.py run`; join list in `delivery/` |
| One complete MP4, 410.0 MB as delivered and 489.5 MB, and the upload edition, 1.90 GB | `upload_1440p_b/` (`upload_1440p/` holds an edition from before the last four corrections) | `tools/single_edition.py`, `tools/upload_edition.py` |
| Phone parts | `review_1080p_c/`; the first, second and last in `review_1080p_e/` | with the master |
| Film mix (FLAC) and its stems | `sound/` | `street/sound/`, `soft_final.py` |
| 1440p pieces, opening and Chapter 1 | `1440p/section_a/`; drawn again: `1440p/section_a_b/` (13, 14), `1440p/section_a_c/` (14, 15), and last `1440p/section_a_d/`, with pieces 2 and 3 from `1440p/section_a_e/` and 5 and 6 from `1440p/section_a_f/` | `section_a.py chunks` |
| 1440p pieces, Chapter 2 | `1440p/chapter_2/`; drawn again last: `1440p/chapter_2_b/`, with pieces 39 to 41 from `1440p/chapter_2_c/` and 8 to 10 and 40 from `1440p/chapter_2_d/` | `section_b.py chunks` |
| 1440p pieces, Chapters 3 to 6 and the ending | `1440p/street/`; payment pieces 4 and 5 drawn again: `1440p/street_b/`; the last redraw: `1440p/street_c/`, one piece of Chapter 6 (`end_08_14`) in `1440p/street_d/` and two more (`end_09_14`, `end_10_14`) in `1440p/street_e/` | `street/render.py` |
| Pieces kept from the Dec 21 film | `finalA/`, `finalB/` as listed above; `tools/assemble_final.py plan` names each | |
| Captions (the ones to use: `delivery/captions_final/`), join list, checks, contact sheets, native frames, cleanup records | `delivery/` | `tools/assemble_final.py srt`, `tools/qc_film.py` |
| Lessons, history and reference frames for later episodes | `standards/` at the top of the renders repository | |

Local temporary copies removed under the standing authorization, each after its backup was verified by SHA-256 and size:
106 files (8126.3 MB) and 47 restored copies (2827.7 MB), listed in `delivery/cleanup_local_copies.json` and
`delivery/cleanup_restored_copies.json`. One older local copy (the first Section A phone file, 84.5 MB) went the same way when the container's disk
allowance ran out: `delivery/cleanup_disk_dec24.json`. Nothing remote was removed.

## Final refinement, December 25, 2026 (0:00 to 16:27.7, 29,631 frames): the film

In `ep006-housing/redevelopment/finalD/`. It replaces nothing: `finalB/` and `finalC/` stay whole. What changed: `IMPROVEMENTS_2026-12-25.md`.

| What | Where | Rebuild with |
|---|---|---|
| Captioned master, 18 segments, 6.84 GB | 14 in `finalD/master_1440p/`; the first of Chapter 3 and the third of Chapter 5 in `finalD/master_1440p_b/` (corrected at 6:43 and 12:58; their first takes stay in `master_1440p/`); the first and third of Chapter 2 did not change and are read from `finalC/master_1440p_e/`. `finalD/delivery/MASTER_SEGMENTS.json` names each with its SHA-256 | `FILM_REVIEW=0 tools/assemble_final.py run --only PART`; join: `finalD/delivery/join_master.sh` |
| The delivered MP4 (410.0 MB) and the upload edition (1.90 GB) | `finalD/upload_1440p/` | `tools/upload_edition.py`, then `tools/single_edition.py 410` |
| 1440p pieces drawn for this pass | `finalD/1440p/section_a/` (15), `chapter_2/` (8), `street/` (49) | `tools/redraw.py run DIR --key dec25` |
| Later takes, which count before the first | `finalD/1440p/chapter_2_b/` (2), `street_b/` (6, of which `town_00_15` is superseded), `street_c/` (`town_00_15`), `street_d/` (`walls_02_10`, `walls_03_10`, `town_03_15`, `town_04_15`) | `tools/redraw.py run DIR --key dec25_b`, `--key dec25_c`, `--key dec25_d` |
| Every other piece | as listed above under finalA, finalB and finalC; `tools/assemble_final.py plan` names the source of each | |
| Film mix, narration | `finalC/sound/`, unchanged | |
| Captions, reports, evidence, checks | `finalD/delivery/` | `tools/assemble_final.py srt`, `tools/audit_captions.py`, `tools/qc_export.py`, `tools/evidence.py` |
| The before-and-after preview of December 24 | `finalD/preview/` | `tools/preview/` |

Since December 25 GitHub answers each push to the renders repository with "Repository is approaching its size quota" (about 101 GB). Nothing was removed.
Settle where the next production is backed up before it renders.

## Narration correction, December 25, 2026, evening (0:00 to 16:27.7, 29,631 frames): the film

In `ep006-housing/redevelopment/finalE/`. It replaces nothing: `finalD/` stays whole. What changed: `narration_r53/CHANGE.md`. This section is
the current film; the one above is the film before it.

| What | Where | Rebuild with |
|---|---|---|
| Captioned master, 18 segments, 6.84 GB | the third segment of Chapter 5 in `finalE/master_1440p/`; the other 17 as in the section above. `finalE/delivery/MASTER_SEGMENTS.json` names each with its SHA-256 | join: `finalE/delivery/join_master.sh` |
| The Android film (410.0 MB) and the upload edition (1.90 GB) | `finalE/upload_1440p/` | `epoch-ledger/scripts/replace_span.py` on the files of `finalD/upload_1440p/` (commands below) |
| The two pieces drawn again | `finalE/1440p/street/town_03_15.mp4`, `town_04_15.mp4` | `tools/redraw.py run DIR --key dec25_e` |
| Film mix, narration Revision 5.3, score held under the new line, effects and effect times of Chapters 3 to 6 | `finalE/sound/` | below |
| The new line as voiced | `finalE/sound/c5_06.4_r53_raw_24k.wav`, with its pauses cut `c5_06.4_r53_24k.wav` | `narration_r53/build_r53.py voice` |
| Captions, reports, checks | `finalE/delivery/` | `tools/assemble_final.py srt`, `tools/audit_captions.py`, `tools/qc_export.py` |

The sound: `narration_r53/build_r53.py track` puts the line into the 5.2 track. `street/sound/mix_r2.py` with `NARRATION` set to the new track, the moved
effect times and `music_ch2_6.flac`, then `street/sound/air.py`, gives Chapters 3 to 6. The score is the approved stem plus the difference between the
score made again under the new and under the old voice, because a score made again is not bit-identical everywhere. The film mix is the approved
mix with only 776.35 to 790.25 s taken from the new one. With the old narration the same steps give the approved mix bit for bit.

The exports (frames 23367 to 23678 changed; the lossless master segment starts at frame 22618):

    replace_span.py OLD_c5_02.mkv SPAN.mkv 749 1060 EP006_film_mix.flac NEW_c5_02.mkv --as master --sound-from 36188800 --encoded
    replace_span.py OLD_upload.mp4 NEW_c5_02.mkv 23367 23678 EP006_film_mix.flac EP006_film_1440p_upload.mp4 --as upload --start 22618
    replace_span.py OLD_single.mp4 EP006_film_1440p_upload.mp4 23367 23678 EP006_film_mix.flac EP006_film_1440p_android.mp4 --as single

SPAN.mkv is film frames 23295 to 23750, joined from four pieces (`town_02_15` to `town_05_15`) and encoded with the master's settings.
All files of this section were downloaded from the backup again and matched by SHA-256 (`qc/RESTORE_CHECK.json`). The repository holds about
103 GB and GitHub still warns about its quota: `epoch-ledger/STORAGE.md`.
