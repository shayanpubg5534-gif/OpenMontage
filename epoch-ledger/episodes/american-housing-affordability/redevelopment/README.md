# American Housing Affordability: redevelopment proposal

Working title of the direction: The light table.

Status: proposal only. No production has started, and none starts until the direction is approved. Everything here is separate from the existing productions. Act 1 R2, the Act 2 render, the locked narration (Rev 5.2), the creative challenge and the creative showcase are untouched.

## What to read

| File | What it holds |
|---|---|
| `01_CREATIVE_VISION.md` | The idea, the visual grammar, light, motion, people, sound and type |
| `02_SEQUENCE_PLAN.md` | A verdict on each existing sequence, then all 34 new sequences against the locked narration |
| `03_STYLEFRAMES.md` | The eight styleframes: what each shows, how it was made and what is weak |
| `04_PRODUCTION_WORKFLOW.md` | Tools, gated stages, measured render times, whole-film estimates and the storage plan |
| `05_HONEST_ASSESSMENT.md` | What I can and cannot achieve here, the risks and my recommendation |
| `DESIGN_SYSTEM.md` | The working rules and constants behind the frames |
| `ASSETS.md` | Archival items, typefaces, software and the figures on screen, with licenses and checksums |

The same content, with the frames in place, is in `The_Light_Table_Proposal.pdf`.

## Where things are

- Code for the frames I drew: `lightbox.py`, `rd.py`, `frames/`.
- Code for the path-traced frames: `table/`.
- Typefaces and their licenses: `fonts/`.
- The frames themselves (2560x1440 PNG) and the PDF are media, so they are kept out of this repository. They are in `projects/american-housing-affordability/redevelopment/` on the working machine and backed up with checksums in the private renders repository under `ep006-housing/redevelopment/`.

## Rebuilding

Each frame is one script and writes one PNG.

```bash
LD_LIBRARY_PATH=/home/user/el_lab/showcase_lib/eglshim PYTHONPATH=/home/user/el_lab/showcase_lib python3 frames/s1_the_walk.py out.png
```

The path-traced frames run in the isolated Blender install. Their scripts write intermediate textures to a scratch folder named at the top of each file, and that path belongs to the session that made them, so set it before running them anywhere else. `build_proposal.py` assembles the PDF, and `backup_rd.py` copies the deliverables to the renders repository and checks them back.
