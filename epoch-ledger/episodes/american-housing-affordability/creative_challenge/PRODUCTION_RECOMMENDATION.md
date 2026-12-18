# Recommended production approach, with measured costs

## Recommendation in brief

Stop building the film in one technique. Give The Epoch Ledger three registers under one identity, and let each passage of narration choose its register:

1. Place. Path-traced 3D environments for the moments when the viewer needs to stand somewhere and feel a consequence at human scale: a front walk, a kitchen wall, a bank counter, a street at dusk. Direction A is the proof.
2. Plate. Original engraved illustrations in two inks on ledger paper for mechanisms, comparisons and data. Black is the earlier state and vermilion is the later one, so change over time is shown by overprinting. Direction C is the proof, as a still and as a 20-second motion test. This register is the one that can become the channel's signature, because it follows from the series name and costs almost nothing to render.
3. Record. Authentic photographs and documents, shown as what they are, with drafted overlays only when the overlay is labeled as drawn. Direction B is the proof, and the existing Statutes and Federal Reserve inserts already belong here.

One identity ties them together: the same type system (Fraunces for figures, Inter for labels, Big Shoulders for painted and signage lettering), the same two-color code for the two years being compared, and one quiet footer line for tags, qualifier and source in place of floating chips.

Path tracing is used where it earns its cost. On this machine it cannot carry a whole act, as the numbers below show.

## What I measured

All figures are from this container: 4 CPU cores, 15 GB of memory, no GPU. Path-tracing figures were taken while one render had the machine to itself. The plate and photograph figures were taken while a render was using all four cores, so they are upper bounds.

| Item | Measured |
|---|---|
| Direction A styleframe, 2560×1440, 160 samples per pixel, denoised | about 20 minutes |
| Direction A animation frame, 1920×1080, 10 to 12 samples, denoised, no motion blur | 44 to 51 seconds alone, 57 to 61 seconds while previews or other renders shared the machine |
| Scene build before the first frame (3,957 objects) | 18 seconds |
| Peak memory during rendering | 2.8 GB |
| One second of path-traced film (30 frames) | 22 to 25.5 minutes alone; 26 minutes averaged over the whole demonstration |
| The 20-second demonstration (600 frames) | 8.7 hours in six resumable chunks of under two hours, plus 0.8 hours to render 23 frames a second time after a fix: 9.5 hours in all |
| Finishing and encoding the 600 frames (grade, titles, ledger, background steadying) | about 13 minutes |
| Intermediate files per 1080p frame (JPEG, depth map, metadata) | 1.12 MB, so 670 MB for 20 seconds and about 2.0 GB per film minute |
| Direction C plate, 2560×1440, drawn, rasterized at twice size and printed onto paper | about 6 seconds |
| The 20-second plate motion test, 1920×1080, 600 frames (385 distinct drawings), each printed onto paper | about 5 minutes in total, about half a second per frame |
| Direction B frame, 2560×1440 | about 4 seconds |
| Isolated Blender install and downloaded assets | 945 MB and 274 MB, outside both repositories |

Not measured, so treat as estimates: path-traced animation at 2560×1440 has 1.78 times the pixels, which suggests 80 to 90 seconds per frame.

## What this means for the rest of the film

The locked narration is 966.5 seconds. Act 1 (0 to 220.6 s) is approved and locked. Act 2 is 329.8 seconds. The acts after it total 416.1 seconds.

The render times below use 26 minutes per second of film, the average over the whole demonstration with my review previews running beside it. They leave out the time to render a fix twice.

| Scenario | Path-traced footage | Render time at 1080p on this machine | Verdict |
|---|---|---|---|
| Everything after Act 1 path traced (746 s) | 746 s | about 320 hours, 13 days without a pause | Not realistic here. Sessions are reclaimed when idle, background jobs stop at two hours, and free disk is under 0.3 GB. |
| Mixed registers, Act 2 only | about 90 s in four or five hero passages | about 39 hours | Realistic over several sessions. Plates and records for the other 240 s render in minutes. |
| Mixed registers, Act 2 plus the remaining acts | about 190 s | about 82 hours, roughly 45 chunks | Realistic if you accept the calendar time. This is the scenario I recommend planning around. |

Render time is the smaller part of the cost. Each new environment has to be designed, modeled, dressed and lit before it renders. The front walk took most of this challenge. It is reusable for the whole walk sequence (131 seconds of narration is set there), and a kitchen, a bank interior and a dusk street would each be a build of similar size. That is an estimate from one data point.

The series masters at 2560×1440. For path-traced shots I would render at 1080p and scale up, and keep plates and records at native 1440p. The softness of scaled path-traced footage next to native plates is a real trade-off that I have not tested side by side.

## How it fits the existing pipeline

Nothing in the production pipeline was changed for this experiment, and nothing needs to be thrown away.

- Kept as they are: the locked narration and word timings, the caption system, the figures ledger and qualifiers, the asset registers, the sound approach, the assembly, the QC and motion audit, and the checksummed backups.
- Plates fit the current engine. They are SVG drawn by code and rasterized by the same Chromium that records the existing scenes. The plate motion test (`motion_c.py`) seeks the page to a narration time and takes a screenshot, which is how the existing recorder works. I have not run it through that recorder.
- Path-traced shots would be a new, separate stage: a Python script per scene that renders numbered frames and a small metadata file per frame, then a finishing script that grades, adds titles from that metadata and hands a clip to the existing assembly. Both scripts exist for the demonstration (`blender/anim_a.py`, `finish_a.py`).
- Blender is not one of the pinned production engines. Adopting it is a pipeline decision for you. Until then it stays in its isolated folder.
- One new quality gate is needed, because the current ones did not catch the problem you saw: before a passage is accepted, sampled frames are judged paused at full size and at phone width, as images.

## Limits you should know about

- People. This is the largest creative gap. I can show presence convincingly (shadows, hands, figures from behind in the plate style, objects in use). I cannot show a face or a performance in the path-traced register without character assets and animation that I do not have. The 2D Open Peeps cast used elsewhere in the series does not belong in a photoreal world.
- Period objects. Free CC0 libraries hold few dated American objects. Simple things can be modeled in code, as the mailbox, sale sign, antenna and meter were. A correct 1981 car or appliance is days of modeling, so shots must be designed around what can be shown honestly. The plants are real scans and are not regional.
- Image quality at this sample count. Ten to twelve samples per pixel with a denoiser gives clean architecture and slightly soft foliage. There is no motion blur. More samples cost time in proportion.
- Disk. Free space is under 0.3 GB now that the demonstration's frames are on disk. Twenty seconds of frames needs 670 MB. To fit the comparison files and the backup I removed one 115 MB intermediate encode of my own, which the frames can reproduce in 13 minutes. The 600 frames and the superseded frames from both fixes are still on disk. Working at scale means clearing intermediate frames after each passage is assembled and backed up, or clearing about 11 GB of my own older scratch files. Either needs your approval, because the standing rule is that I delete nothing.
- Session limits. Long renders must run as resumable chunks under two hours, and the lab folder disappears when the container is reclaimed. The container restarted once during the demonstration render. The files survived, the running chunk stopped and one frame in progress was lost, and I relaunched from that frame. Rendered frames exist only in the container until a passage is assembled and backed up, so a reclaimed container would cost the whole passage. Reinstalling takes minutes, since PyPI and Poly Haven are already on the allowlist. The scenes are code, so they are in the repository.
- Reproducibility. Renders use a fixed seed and repeat on this build. I have not tested whether another machine gives identical pixels.

## Ways to cut the cost that I have not tested

- Locked-off shots. Render the still environment once at high quality, then render only the moving objects and their shadows per frame and composite. This is standard practice and should cut such shots severalfold.
- A GPU. Cycles is usually many times faster on a current GPU. This container has none, and paid cloud rendering is not authorized. If you have a desktop with a recent GPU, the scene scripts would run there unchanged.
- Fewer samples with stronger temporal filtering. Cheaper, with a risk of smeared detail.

## Suggested next step

If you want to continue, the lowest-risk move is a pilot of one complete sequence in the mixed approach before anything is decided for the whole act: the walk sequence (340.4 to 471.6 s), reusing the front walk that now exists, with about 45 seconds of new path-traced shots (about 18 hours of rendering) and plates for the passages that are really about data, such as the rate series and the monthly statement. I have not started it, and I will not start it without your instruction.
