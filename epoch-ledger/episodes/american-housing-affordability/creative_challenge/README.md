# Creative quality challenge (experimental, separate from production)

A limited experiment requested by the series producer after the Act 2 review: an honest audit of Act 2, one passage reimagined three ways as finished 2560×1440 styleframes, and one direction taken to a 20-second motion demonstration with the original narration. A second, shorter-to-make motion test of the engraved plate supports the recommendation.

Nothing here is part of the production pipeline. Act 1 R2, the delivered Act 2 render, the Act 2 source in `phase9/`, the locked narration and every other locked file are untouched. Rendered images and video are not in this repository. They are backed up in the private renders repository under `ep006-housing/creative_challenge/`.

## Documents

| File | Contents |
|---|---|
| `CREATIVE_AUDIT.md` | Phase 1: the audit of Act 2, six points, demonstrated versus speculative |
| `CREATIVE_CHALLENGE.md` | Phases 2 and 3: the passage, the three directions with a critique of each, the motion demonstration shot by shot, how to reproduce every frame |
| `PRODUCTION_RECOMMENDATION.md` | The recommended approach, measured render times and storage, limits, next step |
| `ASSETS.md` | Asset, font and software register with licences and checksums |

## Code

| File | Purpose |
|---|---|
| `blender/ellib.py` | Scene helpers for the isolated Blender module: materials, meshes, lights, render settings |
| `blender/textures.py` | Generated textures and painted lettering |
| `blender/house.py`, `yard.py`, `walls.py`, `people.py` | The 1981 house, the yard and street, the brick walls with story poles, the unseen couple who cast the shadows |
| `blender/scene_a.py` | Assembles the direction A scene |
| `blender/anim_a.py` | Direction A camera, events and renderer (stills and resumable frame ranges) |
| `finish_a.py` | Grade, titles, footer, ledger and video assembly for direction A |
| `sound_a.py` | Synthesized effects and the mix for the demonstration |
| `direction_b.py` | Direction B: drafted walls on the registered Library of Congress photograph |
| `direction_c.py`, `snap_c.js` | Direction C: the two-ink engraved plate |
| `motion_c.py`, `sound_c.py` | A 20-second motion test of the plate and its sound, in support of the recommendation |
| `compare.py` | Original versus redesign: the stills sheet and the side-by-side video |
| `build_report.py` | Assembles the four documents and the frames into one PDF |
| `backup_cc.py` | Copies the deliverables to the private renders repository with checksums, and verifies them from the commit |
| `fonts/` | The open-licence fonts these scripts use, with licence texts |

Direction A needs Blender's Python module, which is installed outside the repositories in `/home/user/el_lab/venv` together with the CC0 assets in `/home/user/el_lab/assets` (see `ASSETS.md`). Directions B and C need only Python with Pillow and NumPy, and Chromium for C.
