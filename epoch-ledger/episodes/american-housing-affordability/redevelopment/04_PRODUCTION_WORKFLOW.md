# Production workflow, rendering estimates and storage strategy

Nothing in this document has started. It describes how I would make the film if you approve the direction, what it would cost in machine time, and how the files would be kept safe on a working disk that is almost full. Numbers marked "measured" were timed on this machine while making the styleframes. Everything else is an estimate and says so.

## The tools

All of them are free, already on this machine or installable from the public Python package index, and none needs a subscription or a paid service.

| Job | Tool | Status |
| --- | --- | --- |
| Paper theater, night town, drawings | My own layered renderer in Python on the Skia graphics library (`lightbox.py`, `frames/dio.py`): paper texture, front light, cut edges, soft shadows, lamps, mist, lens bloom and film grain, all computed in linear light | Built; used for S1, S2, S3 |
| Flat lays and records | Blender 4.2 LTS with the Cycles path tracer on the processor, driven from Python (`table/`) | Built; used for T1 to T4 |
| Compositing, grading, checks | NumPy and Pillow | In use |
| Encoding and assembly | ffmpeg | In use |
| Sound | Synthesized in NumPy, as in the showcase; narration is the locked recording, reused unchanged | Method proven once |
| Type | Fraunces, Inter, Crimson Pro, Big Shoulders Stencil, all under the SIL Open Font License | On disk, registered |
| Archival | Library of Congress and National Archives items already registered with their rights statements | On disk, registered |

Tools I would build during the pilot:

1. A shot runner with layer caching. In a theater shot most sheets do not move, so they would be rendered once per shot and only the moving sheets redrawn each frame.
2. Lamp-pass mixing for path-traced shots. Each lamp is traced once on its own. Any lighting, including the change from one year's color to another, is then a weighted sum of those passes and costs no further tracing.
3. Paper mechanics for the flat lays: hinges, perforation tears and curl, keyframed by hand because a full physical simulation would be too slow here.
4. A figure guard. A script that reads every number a shot prints and fails the build if that number is not in the locked narration or the verified claims register.
5. The existing phone check (every frame viewed at 412 pixels wide) and motion audit, carried over.

## The stages, each ending at a gate you control

1. Direction. This proposal. No production until you approve it.
2. Pilot. Two short pieces, fully animated with sound: the cold open (0 to 60 s), which uses the record and theater registers and has to earn the viewer's first minute, and the sheet of one hundred (275 to 294 s), which is the hardest kind of path-traced paper animation in the plan. The pilot replaces my estimates below with measurements and shows whether the two renderers cut together as one film. Its own rendering is about 8 to 10 machine hours.
3. Animatic. All 34 sequences as timed still frames against the locked narration, so the whole film can be watched in rough form and reordered cheaply before any expensive rendering.
4. Chapters. One chapter at a time: build, low-resolution motion check, full render in chunks, sound, checks, backup, delivery for your review.
5. Assembly. Final mix, captions from the locked timing, full checks, delivery. Nothing is uploaded or published by me at any stage.

## Rendering estimates

### What was measured

| Frame | Renderer | Size | Time for one full frame |
| --- | --- | --- | --- |
| S1 The walk | Skia theater, about 60 sheets | 1920x1080 | 16.8 s |
| S2 Night town | Skia, about 75 sheets | 1920x1080 | 20.7 s |
| S3 Blueprint | Skia drawing | 1920x1080 | 7.4 s |
| Showcase shot (earlier) | Skia theater, 40 layers, every layer redrawn | 1920x1080 | 3.1 s per frame over 600 frames |
| S4 Who they were | Skia, two page scans and eight shadows | 2560x1440 | 8.3 s |
| T1 The sheet of one hundred | Path tracer, 128 samples, two threads | 2560x1440 | 798 s |
| T2 The bust | Path tracer, 160 samples, two threads | 2560x1440 | 598 s |
| T3 The record under glass | Path tracer, 144 samples, two threads | 2560x1440 | 552 s |
| T4 Eighteen against ten | Path tracer, 128 samples, two threads | 2560x1440 | 578 s |
| T2, T3 and T4 at an animation setting | Path tracer, 28 samples with denoising, two threads | 1920x1080 | 97, 103 and 120 s |

The path-traced times were measured while two renders shared the machine, each on two of its four threads. One render on all four threads should take a little more than half as long, and the pilot would measure that directly.

These are costs for drawing every sheet from nothing. The styleframe scenes are richer than the showcase scene, which is why they are slower per frame. Layer caching should bring animated theater shots back toward the showcase figure, and the pilot will measure it.

### What the whole film would take

The film is 966.5 seconds, 28,995 frames at 30 frames a second.

| Register | Screen time | How it is rendered | Assumed cost | Machine hours |
| --- | --- | --- | --- | --- |
| Paper theater | about 360 s | 10,800 frames with layer caching | 4 to 8 s a frame | 12 to 24 |
| Night town | about 55 s | 1,650 frames; only windows and figures change | 3 to 5 s a frame | 1.5 to 2.5 |
| Drawings | about 75 s | 2,250 frames | 3 to 5 s a frame | 2 to 3 |
| Flat lays, paper deforming | about 80 s | Path-traced on twos: 1,200 pictures | 60 to 90 s a picture on four threads | 20 to 30 |
| Flat lays, holds and slides | about 250 s | About 60 path-traced plates with lamp passes; pieces moved in compositing | 3 to 5 min a plate, then about 1 s a frame | 5 to 7 |
| Records | about 95 s | About 10 plates and a moving magnifier | as above, then 1 s a frame | 2 to 3 |
| Titles, transitions | about 50 s | Skia | 3 s a frame | 1.5 |

That comes to roughly 45 to 70 machine hours for one pass of the film at 1920x1080. Path-traced paper in motion is the largest single item, at 80 seconds of screen time out of 966.

I would plan for twice that, because shots get revised. That is the size of the job on four processor cores without a graphics card. If it has to shrink, the first lever is to cut on the action in the flat lays, so that less paper is traced while it bends.

Jobs are cut to fit the machine. A 20-second theater shot is 600 frames, under an hour at the assumed cost, and runs as one background job. No single job would run longer than two hours, so an interruption costs at most one shot.

### Resolution

I recommend a 1920x1080 master at 30 frames a second, with a 2560x1440 copy scaled from it for upload if you want the higher bitrate video platforms give to 1440p files. The picture is deliberately soft, with grain and shallow focus, and its quality lives in material and light more than in pixel count. Rendering the whole film natively at 2560x1440 would multiply every figure above by about 1.8. The styleframes are at 2560x1440 so you can judge them at the size of the earlier acts.

## Storage strategy

### The situation, measured today

| Item | Size |
| --- | --- |
| Free space on this session's working disk | about 0.7 GB |
| This proposal's own working files (frames, previews, render intermediates) | 0.4 GB |
| Housing project working files (`projects/american-housing-affordability`) | 22.5 GB |
| Local history of the private renders repository | 13.8 GB |
| Rendering tools (Blender, Skia, assets) | 1.3 GB |

A finished 1080p master with its per-shot source files would need roughly 2 to 4 GB. It does not fit, and your instruction is that nothing more is deleted without approval. So the plan must work without deleting anything.

### The plan

1. Nothing existing is deleted, moved or overwritten. Act 1 R2, the Act 2 render, both experiments, the 600 original source frames, the superseded frames and all repository history stay exactly where they are.
2. No frame sequences are written to disk. Frames go from the renderer straight into the encoder, so a finished shot exists as one video file of roughly 25 to 60 MB instead of hundreds of images.
3. Production runs in fresh sessions, one chapter per session. A new session starts on a new machine with its own empty working disk. It would fetch the code, install the pinned tools, render one chapter, push the finished shots to the private renders repository with checksums, read them back from GitHub to confirm they match, and end. This session and its files are left alone.
4. Every pushed file gets a SHA-256 entry in a `SHA256SUMS` file beside it, and each backup is verified by downloading from GitHub and comparing, as I did for the showcase and for the deletion record.
5. Files over 95 MB are split before they are pushed, as now.
6. The final assembly runs in its own fresh session, which fetches only the finished shots.

Starting sessions with the tools already installed needs a short setup script saved on the cloud environment. Saving it shows you an approval prompt, and I would only request it once you approve production.

### Two things you should know

The private renders repository is already about 13.8 GB, well beyond the size GitHub recommends for a repository. It has accepted every push so far. Before the final master is added I recommend you also download the finished film to a device you control, so the only complete copy is not in one place.

If you would rather keep production in this session, I can prepare a list of working files that are byte-for-byte identical to verified backups and ask for your approval to clear specific items, as we did before. I would not delete anything on my own judgment.

## Checks on every delivery

- Figures: the figure guard, plus a line-by-line read of every printed number against the narration.
- Legibility: every sequence's main figure and year readable at 412 pixels wide.
- Motion: an audit of the rendered video file, frame differences and contact sheets, before anything is sent to you.
- Records: every photograph and document shown with its credit, and registered with its rights statement in `ASSETS.md`.
- Sound: integrated loudness and true peak measured against the levels you accepted for Act 2 (about -16 LUFS, peaks near -4 dBTP). Your ears remain the final judge of the mix.
- Protection: the lock file for Act 1 R2 (220 files) and the hashes of the narration and Act 2 are re-checked before every commit.
