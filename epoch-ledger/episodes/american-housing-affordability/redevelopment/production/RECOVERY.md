# Recovery system for the native 1440p production (every remaining chapter)

Adopted December 19, 2026, after a container restart wiped /dev/shm and with it 24 finished 1440p chunks, the 1080p render
and the sound mix. The user's rules (Dec 19): back up every finished chunk at once to persistent private storage, verify
each backup by checksum before the chunk counts as complete, back up the mix, code, settings and progress records
independently, prove a restore before large renders, keep a recovery manifest, never leave hours of work only in
temporary storage. Do not recreate the obsolete 1080p master.

## Where things live

- Persistent private storage: the renders repository `shayanpubg5534-gif/openmontage-renders`, branch
  `claude/pensive-darwin-9kc9yq`, under `ep006-housing/redevelopment/finalA/` (section A; later sections get their own
  folders). Write access is `git push` only (the GitHub API refuses writes through this environment's proxy).
- Recovery manifest: `ep006-housing/redevelopment/finalA/MANIFEST.json` in that repository. Each entry has the file's
  SHA-256, its parts (path, bytes, git blob SHA-1), the commit that added it, render metadata and when it was verified.
- Code and records: this branch of OpenMontage (pushed after every change), plus an independent code snapshot and the
  render settings in the vault (`.../finalA/records/`).

## Tools (production/tools)

- `vault.py put LOCAL REMOTE ...` pushes files (90 MiB parts; GitHub refuses files over 100 MiB) on top of the remote
  branch tip with git plumbing (nothing existing is removed or rewritten; fast-forward only), then verifies: the remote
  branch is at the new commit, and the remote tree lists every part with the same blob SHA-1 and size. Only then is the
  entry marked verified in the manifest. The clone is shallow and blob-less; lazy downloads are switched off and a size
  guard stops any git step that would download the repository (a blob-less `write-tree` once started fetching all 14 GB).
- `vault.py restore REMOTE DEST` downloads the parts, checks each part's SHA-1 and the whole file's SHA-256.
- `vault.py status`, `vault.py verify` list and re-check manifest entries.
- `render_dispatch.py` renders chunks one per process, starts a second process only when the memory cgroup has room
  (13.35 GiB here; /dev/shm files count against it), stops the newest process if headroom falls under 0.8 GiB, backs up
  each finished chunk at once, and marks it complete only after verification. On start it restores verified chunks that
  are missing locally instead of re-rendering them. Progress: `/dev/shm/w/progress_A_1440p.json` and its log.

## Proof (Dec 19, 20:12 to 20:21 UTC)

- Small file: pushed, verified, restored byte-identical (18.5 s); the clone stayed at 556 KB.
- Chunks 0000 and 0120 (89.3 and 72.7 MB): pushed and verified in 24 s. Chunk 0000 restored from GitHub in 6.5 s:
  SHA-256 identical, 2560x1440, 30 fps, 120 frames, every decoded frame identical (framemd5).
- Resume: the dispatcher's plan found the 2 verified chunks and 54 to render; on an empty folder (a fresh session) it
  restored chunk 0120 from the vault byte-identical instead of rendering it.

## Resuming in a new session

1. Rebuild the environment (SECTION_A_STATUS.md, "Environment after a container restart").
2. `git clone --filter=blob:none --depth 1 --sparse --branch claude/pensive-darwin-9kc9yq
   https://github.com/shayanpubg5534-gif/openmontage-renders /dev/shm/w/rr` (vault.py does this itself if missing).
3. `python3 tools/vault.py status` to see what is verified; `python3 tools/render_dispatch.py --plan` to see what it will
   restore, back up and render; then run it without `--plan`.
4. The mix: restore `.../finalA/sound/mix.wav` (or regenerate with the sound scripts and compare its SHA-256).

## Local storage

Rendering keeps two local copies of each chunk while it waits (the file and the clone's object used for the push), so
plan /dev/shm per section. Local working copies are removed only with the user's approval and only after their backup
is verified and restorable; remote copies and the manifest are never removed or rewritten.
