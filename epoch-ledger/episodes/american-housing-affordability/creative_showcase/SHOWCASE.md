# Two walls: the creative showcase

One continuous 20-second shot for narration 350.40 to 370.40 seconds, delivered with sound as `two_walls_showcase_1080p.mp4` (the viewing copy, 71 MB) and `two_walls_showcase_1080p_master.mp4` (the master, 157 MB). This is the account the brief asked for: what I made and why, what I checked, what held it back and what would make it better.

## The idea

The narration opens with "Think of two walls." Act 2 and the earlier creative challenge both answered with rendered objects in a rendered place. I started from the sentence instead. It describes a thought experiment, so the picture should be a model that admits it is a model.

A backlit paper theater does that. Everything in it has visibly been cut out and stood up by someone, so no viewer can take the house for a real house or the walls for real walls. The ILLUSTRATION and MODEL tags at the foot of the frame describe what the eye already sees.

Light carries the two years. 1981 is a gold evening with amber lettering, and 2025 is a clear blue morning with teal lettering. Every figure wears its year's color, so the year of a number can be read before its label.

Each wall is built from its own unit. The entry wall is stacked in courses of one year of saving, numbered 1 to 9. The payment wall is stacked in courses of ten percent of income, numbered 10% to 40%. A viewer can count a figure off the wall the way they would count floors on a building. The two scales are chosen so that 9.5 years and 41% reach the same height, and the foot of the frame says "Each wall drawn to its own scale" for the whole shot.

## What happens, against the narration

| Narration | Clip time | Picture | Sound |
|---|---|---|---|
| "Think of two walls every buyer has to get past" | 0.0 to 2.8 s | The lightbox flickers on. A couple walks in from the left and stops as blocks drop in front of them: the entry wall course by course, then the payment wall to its right. The camera pulls back to show both walls and the house beyond them | Lamp hum, footsteps, each block a tuned knock, the entry wall climbing a scale |
| "the money to get in" | 3.3 to 4.3 s | A placard drops on threads over the first wall: THE MONEY TO GET IN, years of saving for the down payment | Thread zip and a tone |
| "and the payment to stay in" | 4.8 to 6.0 s | The second placard: THE PAYMENT TO STAY IN, share of income for the monthly payment | The same, lower |
| "Compared with 2025" | 6.7 to 8.6 s | Measuring staffs rise beside the walls. Two teal lines are pulled across at the 2025 levels: 9.5 years and 28% of income | Each line is plucked at a pitch set by its height |
| "the 1981 buyer" | 9.4 to 11.5 s | A year sign drops beside the couple: 1981. Two amber lines mark where the walls stand: 7.2 years and 41% of income | Plucks |
| "faced a higher payment wall" | 11.5 to 13.5 s | The camera climbs to the top of the payment wall, level with the 41% line and far above the 28% line | A swell on the higher note |
| "and a lower entry wall" | 13.5 to 15.3 s | A whip pan to the entry wall. The man has walked up to it and reaches on tiptoe toward the top, with the 9.5-year line well above him | A swell on the lower note |
| "By 2025" | 15.9 to 18.0 s | The camera pulls back and 44 years pass as three days and nights. The year sign counts up, the entry wall gains courses and the payment wall loses them. The rooftop antenna gives way to a dish and then to solar panels, the tree grows, and four other couples appear in the daylight passes | A rush, one tick for each year, crickets at night, a tuned knock as each wall passes a numbered course |
| "that had reversed" | 18.0 to 19.2 s | Both walls arrive on their teal lines in a blue morning. A 2025 couple stands at the left, where the 1981 couple came in | The notes of the two 2025 lines under one chord |

The order of the lines follows the sentence. The narrator says "compared with 2025" before naming 1981, so the 2025 lines go up first as the reference and the 1981 walls are read against them.

## How it was made

I wrote a small renderer for this shot (`lightbox.py`) and used none of the episode's engines. A panel of light stands at the back. Nine sheets of paper stand in front of it, from clouds 27 meters behind the action to a branch 3 meters in front of it. Each sheet multiplies the light behind it by what the paper lets through, and lamps such as windows and lit lettering add light of their own. The camera has a real position, so the sheets slide against each other as it moves, and each sheet goes soft according to its distance from the plane of focus. Light stays in linear floating point until the lens, where bloom, shafts of sunlight, a vignette, a film curve and grain are applied. All drawing is vector and is redrawn for every frame at that frame's scale, so a close-up is as sharp as a wide shot.

The shutter is modeled too. Camera movement is blurred separately on each sheet, by the distance that sheet travels across the frame while the shutter is open, which keeps the parallax correct inside the blur. Where things move by themselves (falling blocks, the years running) each frame gathers six or eight moments.

The people are jointed card puppets in profile (`puppet.py`). Their legs are placed by where the feet stand, so a planted foot stays planted while the body travels over it. The walk is procedural, and the heads turn toward each event as it happens. Clothes are colored tissue laid over the card.

Every sound except the narrator is synthesized in `sound.py`. There are no recordings and no samples. Each cue reads its time from the same constants the picture uses, so sound and picture cannot drift apart. Pitch follows height: the two lines that sit level (9.5 years and 41%) pluck the same note. The narration is the locked Revision 5.2 recording at its original level, and the effects duck by up to 5.5 dB under speech.

The tools are Python, skia-python, NumPy, Pillow, soundfile and FFmpeg, all free and all running on the CPU. The two fonts are under the SIL Open Font License. No stock material, photographs, generative media or paid services were used. `ASSETS.md` has the register. The folder holds about 2,800 lines of Python written for this shot.

## What I checked

`qc.py` measures the finished file. These are its results for the master:

| Check | Result |
|---|---|
| Container | 1920x1080, 30 fps, 600 frames, 20.000 s, H.264 (yuv420p, BT.709) with AAC stereo at 48 kHz |
| Black frames after the switch-on | 0. The darkest frame is a night at 17.93 s, mean level 32 of 255 |
| Frozen frames | 0 |
| Sudden changes (a frame that differs from its neighbors far more than they differ from each other) | 2, both in the lightbox switch-on at 0.13 and 0.27 s, which is intended |
| Loudness of the audio track | -16.0 LUFS integrated, loudness range 1.4 LU, true peak -4.1 dBFS |
| Narration alone and effects alone | -16.1 LUFS and -31.0 LUFS |
| Soundtrack file | No clicks found, silent at both ends, and folding to mono changes the level by 0.07 dB |

The sudden-change check earned its place. The first complete render flipped between full day and full night inside a single frame, five times in under two seconds, which would have strobed. I spread each dusk and dawn over about five frames and rendered frames 327 to 599 again. The largest frame-to-frame change in the time-lapse fell from 60 to 27 on a scale of 255. The first 327 frames of the master are the first render's own encoded frames, joined without re-encoding, and they decode bit for bit the same.

By eye, on frames taken from the finished file: twelve key frames, one frame for every second, strips of consecutive frames through the walk-in, the whip pan and the time-lapse, and five frames at 412 px, the width of a phone held upright. At that width the placard titles, the four figures, the wall numerals and the year sign read. The placard subtitles read only in the close-ups, and the disclosure lines at the foot need full screen, as the source credits in Act 2 do.

The viewing copy is the master encoded again at a lower bitrate (28 Mbit/s against 62), because the film grain makes the master large. It measures 41.4 dB PSNR against the master and has the same audio stream.

## What I think works

Each phrase of the narration causes something the viewer can see, in the order the narrator says it. The reversal is an event: the walls reach their 2025 lines at 18.7 seconds, as the narrator says "reversed."

The figures can be counted off the walls, and the same four verified values are the only data labels in the film.

It is one shot, and each camera move goes to the thing the narrator is naming.

It does not look like the rest of the episode, or like the low-poly and plastic looks you asked me to avoid.

## What held it back

I cannot hear. The soundtrack was balanced with loudness measurements and a spectrogram, and I have never listened to it. Tuned knocks and plucks that look right on a meter may sound thin or harsh. About 38% of the effects' energy sits below 200 Hz, which a phone speaker barely reproduces, so on a phone the lamp hum and the weight of the blocks will mostly drop away and the knocks, plucks and ticks will carry the track. Final audio approval was always yours, and it matters more than usual here.

I cannot watch it play. I review still frames, contact sheets and frame-to-frame difference numbers. The walk, the whip pan and the flicker of the time-lapse were judged from stills and arithmetic. A person may see a problem in motion within seconds that I had no way to see.

The machine has four CPU cores and no GPU. A 1080p pass takes about 31 minutes, so the film had one complete full-quality pass, a second pass of its last nine seconds, two half-resolution previews and a few hundred stills. Most decisions were made from single frames. There is no 2560x1440 master. It would take about an hour to render and would not change what I could judge.

The paper is flat. Real cut paper has thickness, an edge that catches light, curl, fibers and a shadow where one sheet stands near another. Mine has depth of field and parallax but none of those, and its grain is generated.

The puppets act in profile only. They walk, stop, look, reach and hold a phone. They have no faces and no hands that grip, which limits how much feeling the two buyers can carry.

The time-lapse is a metaphor. Three days stand for 44 years, and the walls slide between two verified values with nothing measured in between. The second disclosure line says so on screen, but a viewer could still take the movement for a trend.

The two walls share a height by my choice of scale. That is disclosed, and it makes "reversed" read cleanly, yet the picture still invites comparing one wall with the other, which the numbers do not support.

Warm 1981 against cool 2025 risks reading as nostalgia. I made 2025 a bright clear morning to keep the film neutral. You should judge whether that worked.

Smaller things I know about: the whip pan is too fast to read anything during it, the 2025 couple is small in the final wide frame, the numeral 3 dims for about half a second around 16 seconds as it passes behind the disclosure line, and there is no composed music, only a drone and tuned hits.

## What would unlock better results

A person's ears would help most. One listening pass with notes would let me fix the mix. A sound designer with licensed foley and a composer would replace synthesis with real material.

A way to review playback comes second. Even one viewing by you with timestamps of anything that feels wrong would do more than another hundred stills.

A GPU or more cores would turn a 31-minute pass into a few minutes. That buys iteration first. It would also allow real paper geometry with thickness and sheet-to-sheet shadows in a path tracer, a 4K master and finer motion blur.

Real materials would lift the look: scanned paper stock, or pieces cut by hand and photographed on an actual lightbox, either commissioned or CC0.

A character animator, or licensed motion reference for the walk and the reach, would give the buyers more life than a procedural cycle can.

Two or three more review cycles of the kind above would matter more than any single tool.

## Files

In `projects/american-housing-affordability/creative_showcase/`, and backed up with checksums in the private renders repository under `ep006-housing/creative_showcase/`:

| File | What it is |
|---|---|
| `two_walls_showcase_1080p.mp4` | The film with sound, viewing copy, 71 MB |
| `two_walls_showcase_1080p_master.mp4` | The same film at the render's own quality, 157 MB |
| `sound/mix.wav`, `sound/effects.wav` | The soundtrack as mixed, and the synthesized effects alone, 24-bit at 48 kHz |
| `sound/cues.json` | Every sound cue with its time and what in the picture set it |
| `qc/` | The QC report and the contact sheets described above |

## Protection

Checked after the final render:

- Act 1 R2: all 220 files in `phase8/ACT1_R2_LOCK.sha256` verify.
- The locked narration WAV has the same SHA-256 as before (`4422df67...706028e`). The film uses a 20-second copy of it, cut in memory.
- The Act 2 review files (2560x1440, 1080p and the mix) match the checksums recorded with their backup.
- Git shows no change under `phase8/`, `phase9/` or `creative_challenge/`. This folder is the only addition to the code repository.
- The 600 source frames of the earlier direction A and the 159 MB of superseded frames are still in place, as you asked.
- The one deletion you approved (200 redundant scratch files, 1,686 MB, each byte-identical to a pushed backup) was done before this work and logged. Nothing else was deleted.
- No money was spent, no paid or generative service was called, nothing was uploaded or published, and no review release was created. The only downloads were skia-python from PyPI and one font from cdn.jsdelivr.net, both hosts already allowed.
