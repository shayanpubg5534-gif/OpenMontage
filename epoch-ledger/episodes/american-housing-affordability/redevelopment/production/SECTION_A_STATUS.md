# Section A: status and how to resume (for a fresh session)

## Finishing pass (Dec 20, 2026, from 11:24 UTC)

- User's brief: `USER_NOTES_2026-12-20_finishing.md` (one focused finishing pass, then the final 1440p master; no
  chapter 2). The container had restarted before it arrived: /dev/shm was cleared, including the superseded first-pass
  r2 master, which was never backed up. Its identity and why nothing unique was lost: `qc/r2_first_pass_master.txt`.
  No removal approval is needed any more (nothing is left to remove).
- Backup audit after the restart: `qc/vault_verify_2026-12-20_fin.txt` (202 entries, 249 parts, 0 bad) and
  `qc/r1_master_restore_check_2026-12-20_fin.txt` (the r1 master downloaded from GitHub, SHA-256 identical).

## Revision 2 after the final check (Dec 20, 2026, from 08:00 UTC)

- The final frame check of the first r2 assembly found two one-frame flashes at table cuts (101.1 and 157.567) and two
  tag collisions (132.8 to 134, 158.5 to 161); fixed in 308bfc8. Chunks 25 and 39 were rendered again and backed up in
  `finalA/1440p_r2/chunks_fix/` (their first versions stay in `1440p_r2/chunks/`); `tools/chunks_r2.py check` checks
  them against the fix copies. The sound got two softer effects (85d4e53): the r2 mix is now `sound_r2b`, vaulted.
- The review copy is built straight from the chunks (`assemble_a.py review-direct`, then `review-audio` for the
  sound_r2b mix), because the first r2 master (assembled before the final check, never backed up, superseded) still
  sits in OUT and memory cannot hold two masters. Its first-pass review copy and QC were moved aside, not deleted:
  `OUT/firstpass_r2/`, `/dev/shm/w/qc_a_r2_firstpass/`, `production/qc/r2_firstpass/`.
- Removing the first r2 master waits for the user's approval (asked Dec 20). After it: `bash tools/master_a_r2.sh`
  (refuses to start while a master is on disk) builds, verifies, audits, backs up and restore-checks the r2 master.
  Then fill the master row of `RECOVERY_INDEX.md` and vault it at `ep006-housing/RECOVERY_INDEX.md`.
- The frame check of that review copy found the three binder clips on "each" (155.70 to 156.57) crossing the index tabs'
  words for two or three frames each; fixed in b6a903b. Chunks 38 and 39 were rendered again into
  `finalA/1440p_r2/chunks_fix2/` (`tools/chunks_r2.py`: FIX2); the copies they replace were moved to
  `/dev/shm/w/parked_r2b/`, and the review copy and sheets made before the fix to `OUT/superseded_r2_clips/` (not
  deleted). The chain that renders, checks and rebuilds the review copy: `/dev/shm/w/st/fix2_chain.sh`.
- The review copy with the clip fix was built 10:55 UTC (84.5 MB), checked (motion audit, loudness, number flips, a
  transient scan, sheets), backed up to `finalA/1440p_r2/` and downloaded back byte for byte; the recovery index was
  updated and vaulted at `ep006-housing/RECOVERY_INDEX.md`. Delivered to the user on Dec 20.
- Review note: `REVIEW_NOTE_A_R2.md`. Stop rule: no chapter 2 until the user has evaluated section A r2.

## Revision 2 in progress (Dec 20, 2026, from 03:51 UTC)

- User's brief: `USER_NOTES_2026-12-20_polish.md`; plan: `SECTION_A_R2_PLAN.md`. Picture, captions, tags and sound
  changes are committed (through 628283f); the r2 mix is verified in the vault (`finalA/sound_r2/`), narration
  sample-identical, I -16.2 LUFS, AAC true peak -4.3 dBTP.
- Changed chunks, measured by hashing every frame of r1's and r2's code (`qc/chunks_r2_plan.json`): 36 changed, 20
  unchanged (0, 1, 5, 15, 16 to 24, 29 to 34, 49). The unchanged ones are restored byte-identical from r1's backups.
- To resume after a restart (environment as below, then from `production/`):

      python3 tools/render_dispatch.py --only 0,1,5,15,16,17,18,19,20,21,22,23,24,29,30,31,32,33,34,49 \
          --progress /dev/shm/w/progress_A_r2_restore.json            # restores r1's unchanged chunks
      python3 tools/render_dispatch.py --only <changed list from qc/chunks_r2_plan.json> --max 2 --label r2 \
          --vault-dir ep006-housing/redevelopment/finalA/1440p_r2/chunks --progress /dev/shm/w/progress_A_r2.json
      bash tools/finish_a_r2.sh                                       # check, r2 master, review copy, QC, images

  The second command restores r2 chunks already verified and renders only the rest. Nothing of r1 is overwritten:
  r2 chunks, master and review copy have their own paths and names. Recovery index: `RECOVERY_INDEX.md`.
- Memory: /dev/shm counts against the 13.35 GiB limit. On Dec 20 an `ls-tree -l` in the vault clone fetched about
  2 GB of blobs (kept: git objects are not deleted without approval); 0.43 GB of r2 sound intermediates not needed for
  assembly were moved to `/home/user/el_lab/parked/section_a_sound_r2/` to keep the assembly margin.

## Delivered for review (Dec 20, 2026, about 01:30 UTC)

- Native 1440p production of 0:00 to 3:40.87 is complete: captioned master (2560 x 1440, 30 fps, 6,626 frames, verified
  native), 1080p review copy (84.5 MB), motion and loudness audits, contact sheet, phone strips, native frames, all
  backed up and verified in the renders repository (RECOVERY.md, "Section A completed").
- Review note with the honest assessment: `REVIEW_NOTE_A.md`. The user's stop rule applies: wait for their evaluation
  before any further section. Fix list proposed in the note (empty glass at 2:38, the recap stacks at 3:23, the tag
  crossing at 0:12.6, the 2025 table and house lift at 1:41 to 1:52, TWO EARNERS crop).
- Open question for the user: where later chapters' backups go (the renders repository is about 18.7 GB).

Updated December 19, 2026, 12:20 UTC. Read with `SECTION_A_PLAN.md`, `SECTION_A_WORKFLOW.md` and
`USER_NOTES_2026-12-19_final.md`.

## Where the work stands (12:20 UTC)

- Approved by the director after stills review: the median and street (A, with the price strips ruled in fifths), the
  blueprint (D, after five fixes), the people (B), the light-table craft, stacks and chapter card (C), the first score and
  effects pass (S).
- Open: C's nine light-table fixes (caption band clear of the clock's landing, large 5.4 and 9.5 tabs, one $417,000 vs
  $87,000 comparison, paper buyers, a bigger PRICE tag, the 1970 ghost sector gold over teal, frames 3475 to 3476);
  B's three people fixes (the dollhouse "It has two" held close on the envelopes, the man's lips and hair, the kettle).
- Next: integration stills across every shot boundary, one `EVENTS` list from all modules for S to re-time the score and
  effects, the 1080p render, QC, backup, delivery, then the stop for the user's review.
- Plan, user notes, evidence tags (`tags.py`) and the builders' workflow are committed.
- Five builders were briefed in parallel in the parent session (in-process subagents):
  - A, opening street: the median demonstration (8.83 to 17.0 s), the restored crane (38.6 to 41.9), rule 4 flips in
    the street; files `opening/street.py`, `opening/theater.py`, maybe `opening/median.py`.
  - B, people: upgraded puppets (`opening/people.py`), the couple (`opening/couple.py`, 54.6 to 60.4), one paycheck
    (`ch1/single_pay.py`, 170.61 to 193.34), the dollhouse (`ch1/dollhouse.py`, 193.34 to 203.18).
  - C, light table: craft upgrades (`opening/craft.py`, `opening/table_shots.py`, `opening/clock.py`) and every chapter 1
    low-table beat (`ch1/lowtable.py`: 84.87 to 115.91, 142.26 to 170.61, 203.18 to 220.87).
  - D, blueprint: `ch1/blueprint.py` (115.91 to 142.26).
  - S, sound: score with MuseScore General, an effects engine fed by each module's `EVENTS`, the mix (files in `sound/`).
- Integration: `section_a.py` (which shot holds each frame, parallel chunk renderer), `assemble_a.py` (join, FLAC master,
  captions and tags, phone review copy), `tools/strips_a.py` (contact sheet and 412 px phone strips).
- Not yet done: review of the builders' stills, integration, the 1080p render, QC, backup to the renders repository
  (`ep006-housing/redevelopment/finalA/`), delivery, then the stop for the user's review.

## After the 20:05 UTC container restart (read RECOVERY.md first)

- The restart wiped /dev/shm: the 24 finished 1440p chunks, the superseded 1080p render (never backed up; the user
  had approved deleting it) and the regenerable sound outputs. Everything committed survived.
- Recovery system in place and proven (RECOVERY.md): every chunk is pushed to the renders repository and verified by
  blob checksum before it counts as complete; the manifest is `ep006-housing/redevelopment/finalA/MANIFEST.json`;
  `tools/render_dispatch.py` restores verified chunks instead of re-rendering them. Records in the vault: a full
  redevelopment code snapshot, the render settings and RECOVERY.md (`.../finalA/records/`).
- 20:22 UTC: the 1440p render restarted with up to 2 processes (chunks 0000 and 0120 already verified). The sound
  chain (score_a, fx_a with events_a.py, mix_a) is being regenerated; its mix.wav must match SHA-256
  f3d1fa293bc8e4fb07b64fe4b3710f15c4f9d5a6ad1106138bb33af3dca9d98c (the approved mix) or be compared by measurement.

## Native 1440p and the memory ceiling (17:45 UTC)

- The user's correction (`USER_NOTES_2026-12-19_1440p.md`): final masters are native 2560 x 1440, 30 fps. The 1080p render
  of section A (6.9 GB in `section_a/work/1920x1080`, `work/master_clean.mp4`, `work/captioned_picture.mp4.part.mp4`,
  `EP006_sectionA_master.mkv`) is superseded; deleting it is waiting for the user's approval.
- The shell's memory cgroup (v1, `/sys/fs/cgroup/memory/process_api/<id>/claude-code-bash`) is limited to 13.35 GiB, and
  files written to /dev/shm from the shell count against it as shmem. A 1440p render process holds 1.4 to 2.4 GB; 1440p
  chunks are about 90 MB each (4.5 GB for section A); the captioned master will be about 3.5 to 4 GB. Guard renders on
  `memory.usage_in_bytes` against `memory.limit_in_bytes` there, not on /proc/meminfo (that guard missed two OOM kills).
- 1440p chunks done: 0, 120, 240, 360 and 3360 to 5759 (24 of 56). To do: chunks 4 to 27 and 48 to 55.
- Next section: plan the work area per section (render, assemble, back up, then clear that section's intermediates).

## Commands

    cd <clone>/epoch-ledger/episodes/american-housing-affordability/redevelopment/production
    export LD_LIBRARY_PATH=/home/user/el_lab/showcase_lib/eglshim PYTHONPATH=/home/user/el_lab/showcase_lib
    python3 section_a.py still 12.6,105 /dev/shm/w/st/a_%.jpg 960 540
    python3 section_a.py chunks 960 540 --step 3 --jobs 4        # quick whole-section preview
    python3 section_a.py chunks --jobs 4                         # the 1080p master chunks (CRF 12)
    python3 assemble_a.py master && python3 assemble_a.py captioned && python3 assemble_a.py review 2850
    python3 tools/strips_a.py <OUT>/EP006_sectionA_review.mp4 <OUT>/qc

The review copy at 2,850 kbps (two-pass H.264, AAC 192k) is about 84 MB for 220.87 s; a test on the approved opening
measured 40.9 dB PSNR against its master.

## Environment after a container restart (/dev/shm is wiped)

- Work only in /dev/shm (the disk under / is full, 0 MB free, and nothing there may be deleted without the user's
  approval). With / full, the harness loses every Bash command's printed output: redirect output to a file under
  /dev/shm/w and read that file. Git's commit signing writes to /tmp, so `export TMPDIR=/dev/shm/w/tmp` before
  `git commit`. Re-clone sparsely: the code branch `claude/pensive-darwin-9kc9yq`
  (sparse paths: the redevelopment folder and `phase8/narration_r52/`), and the renders repository (sparse path
  `ep006-housing/redevelopment/finalA/`). In the code clone, link
  `projects/american-housing-affordability/phase7/hyperframes_r52/narration.wav` and `.../phase7b/work/use` to the
  copies under /home/user/OpenMontage/projects.
- fluidsynth and the soundfont (Ubuntu packages, unpacked, not installed): with apt lists kept in /dev/shm
  (`-o Dir::State::Lists=/dev/shm/apt/lists -o Dir::Cache=/dev/shm/apt/cache -o Debug::NoLocking=1`), `apt-get download`
  fluidsynth, libfluidsynth3, libinstpatch-1.0-2, libpipewire-0.3-0t64, libspa-0.2-modules and
  musescore-general-soundfont-lossless into /dev/shm/apt/debs, then `dpkg -x` each into /dev/shm/apt/root. Run with
  `LD_LIBRARY_PATH=/dev/shm/apt/root/usr/lib/x86_64-linux-gnu /dev/shm/apt/root/usr/bin/fluidsynth`.
- Python extras for sound: `pip install --target /dev/shm/pylib mido pyloudnorm scipy` and add /dev/shm/pylib to
  PYTHONPATH.
