# Creative showcase: two walls in a paper lightbox

A separate experiment on one passage of Episode 006, narration 350.40 to 370.40 seconds ("Think of two walls every buyer has to get past..."). It is a single continuous 20-second shot of a backlit paper-cut theater, drawn and lit by the code in this folder, with a synthesized soundtrack under the locked narration.

Nothing here is part of the production pipeline. The folder imports nothing from the kit, the phase modules or the earlier creative challenge, and changes none of them. `SHOWCASE.md` is the account of what was made, what held it back and what would improve it. `ASSETS.md` is the licence and figures register.

## Files

| File | What it does |
|---|---|
| `lightbox.py` | The renderer: a light panel, paper sheets at different depths, a camera with depth of field and a shutter, then bloom, light shafts, vignette, a film curve and grain |
| `world.py` | The paper world: skies for 1981, 2025 and night, hills, town, trees, the house, the walls, measuring staffs, flags, placards, the year sign |
| `puppet.py` | Jointed paper figures in profile with a procedural walk, and the cast of this shot |
| `film.py` | The shot itself: the verified figures, the camera path, every cue against the narration, the disclosure lines |
| `render.py` | Draws frames on all cores and pipes them to the encoder |
| `sound.py` | Synthesizes every sound except the narrator, takes each cue time from `film.py` and `puppet.py`, and mixes under the narration |
| `qc.py` | Checks the finished file and writes contact sheets |
| `backup_showcase.py` | Copies the deliverables to the private renders repository with checksums |
| `fonts/` | Big Shoulders Stencil and Inter, both under the SIL Open Font License |

## How to run it

skia-python is installed outside the repositories, so the commands need two environment variables:

```bash
export LD_LIBRARY_PATH=/home/user/el_lab/showcase_lib/eglshim PYTHONPATH=/home/user/el_lab/showcase_lib
```

Build the sound from the locked narration (read only):

```bash
python3 sound.py /home/user/OpenMontage/projects/american-housing-affordability/phase7/hyperframes_r52/narration.wav OUT/sound
```

Render the film with motion blur and the mix:

```bash
python3 render.py OUT/two_walls_showcase_1080p.mp4 --w 1920 --crf 16 --preset slow --blur --audio OUT/sound/mix.wav
```

Check it:

```bash
python3 qc.py OUT/two_walls_showcase_1080p.mp4 OUT/qc
```

A 1080p render takes about 31 minutes on four CPU cores. `--w 960` without `--blur` gives a preview in a few minutes. `--start` and `--end` render a range of frames.

The delivered master was assembled from two renders: frames 0 to 326 from the first complete pass, and frames 327 to 599 rendered again after the dusk and dawn of the time-lapse were softened. They were joined without re-encoding. The viewing copy is the master encoded once more with `libx264 -preset slow -crf 21 -tune grain`. A single run of `render.py` with the code as committed draws the same film.

## Where the output lives

Renders are written under `projects/american-housing-affordability/creative_showcase/`, which Git ignores. The delivered film (`two_walls_showcase_1080p.mp4` for viewing, `two_walls_showcase_1080p_master.mp4` as the master), the soundtrack, the QC sheets and these documents are backed up in the private renders repository under `ep006-housing/creative_showcase/`, with `SHA256SUMS`.
