# Section A: how the work is done (for every builder, in this session or a fresh one)

Read first: `SECTION_A_PLAN.md` (beats, rules, craft), `USER_NOTES_2026-12-19_final.md` (the user's notes, binding),
`REVIEW_NOTE.md` (what the approved opening does and its known weaknesses).

## Where things are (this session's container)

- Working copy: `/dev/shm/w/code`, a sparse clone of github.com/shayanpubg5534-gif/OpenMontage on branch
  `claude/pensive-darwin-9kc9yq`. RD = `epoch-ledger/episodes/american-housing-affordability/redevelopment`.
  Production code: `RD/production` (opening modules in `RD/production/opening`, sound in `RD/production/sound`).
- Narration timing: `common.timing()` and `common.word(line_id, n)` (start of the n-th word, 0-based) read
  `EP/phase8/narration_r52/data/timing.json`. Lines and words for 0 to 221 s are listed in `/dev/shm/w/narr_0_221.txt`.
- Python: `python3` with numpy, Pillow, skia. Before running anything that imports skia:
  `export LD_LIBRARY_PATH=/home/user/el_lab/showcase_lib/eglshim PYTHONPATH=/home/user/el_lab/showcase_lib`
- Audio tools (sound work only): `/dev/shm/apt/root/usr/bin/fluidsynth` with
  `LD_LIBRARY_PATH=/dev/shm/apt/root/usr/lib/x86_64-linux-gnu`; soundfont
  `/dev/shm/apt/root/usr/share/sounds/sf2/MuseScore_General_Full.sf2` (MIT; parts PD or CC0).

## Rules

- The disk under / is full (about 49 MB free). Write all outputs (stills, test clips) under `/dev/shm/w/`, never
  under /home/user or /tmp.
- Never use `rm`, not even in /dev/shm: overwrite your own previews instead.
- Do not run git commands that change the repository (commit, push, reset, checkout, stash, clean). The director
  commits and pushes.
- Do not modify locked files: everything in RD outside `production/` and `animatic/` (for example `RD/frames/`,
  `RD/lightbox.py`, `RD/rd.py`, `RD/table/`, `RD/pilot/`, the documents 01 to 05) and anything outside RD. You may
  import them, and subclass or wrap what they provide.
- The machine has 4 cores shared with other builders. Check at 960 x 540 while iterating; render 1920 x 1080 stills
  only for the key moments you report. Do not start long chunk renders.
- Facts: only the figures in the locked narration for your passage and the labels in `SECTION_A_PLAN.md`. No derived
  numbers, no claims the narration does not make. American spelling on screen.
- Captions are added later (52 px, in a band below y = 880 at 1080p, centered); tags and sources sit at the top left
  (about x < 1150, y < 110). Keep everything important out of both. To check a still with them drawn:
  `import captions, tags; captions.LAST, captions._P = 1e9, None; a = tags.draw(a, t); a = captions.draw(a, t, 52)`
  (from `RD/production`).
- Numbers and years flip together (plan, rule 4): never an in-between value next to a year.

## The contract for a scene module

- A class `Scene(W, H)` with `frame(f)` returning a uint8 RGB array (H, W, 3) for film frame f (30 fps), caption-free
  and tag-free, deterministic for a given f (seek-safe: frames are rendered out of order in parallel chunks).
- `EVENTS = [(film seconds, 'what happens')]` for the sound designer: every physical action that should make a sound.
- A command line `python3 module.py still T[,T...] OUT_%.jpg [W H]` that writes stills.
- A short report: what you built, how it meets the plan and the user's notes, the stills you rendered (paths),
  render time per frame at 1080p, and what is still weak.
