# Act 2 creative audit

Episode 006, "Why Buying a House in America Got So Hard". Act 2 runs from 220.6 s to 550.4 s of the locked narration (5 minutes 30 seconds, 46 shots, 45 cuts).

I directed and built Act 2, so this is an audit of my own work. I reviewed the delivered `ACT2_review.mp4` as a viewer would, sampled it every 5.5 seconds onto contact sheets, stepped through the weakest passage frame by frame, and reread the narration, the treatment and the five scene modules.

## Verdict

Your assessment is right. Act 2 is accurate, in sync and technically clean, and it looks like a careful prototype. The numbers were given objects to sit on, and the objects were never given a world. Most of the act is extruded numerals and slabs in empty rooms, lit by a rasterizer with no bounced light, with a camera that keeps circling because nothing inside the frame is happening.

The checks passed because they measure sync, legibility, loudness and frame-to-frame change. None of them measures whether a frame is worth looking at.

## 1. Weak concepts and execution, sequence by sequence

| Sequence | Time | What is on screen | What is wrong with it |
|---|---|---|---|
| G, mortgage rates | 220.6 to 274.6 s | "14.1%" and "14.5%" as extruded gray numerals on stepped gray blocks, year numbers on a white plinth, a gold strip for inflation, a brass plate reading "October 6, 1979", a label "the lag" | A bar chart built as furniture in an empty beige studio. The blocks carry no material story, the gold strip reads as trim, and for about 45 seconds the camera slides along the same object. The one frame with life in it is the 1980 checkout-line photograph at about 250 s. |
| H, the monthly payment | 274.6 to 328.8 s | A wall calendar with a clip-art red house on wood paneling, red X marks filling in, a flat gray tablet for 2025, a 1970 calendar on patterned wallpaper, then a hallway with three small cards | The idea is sound: days of the month that the payment consumes. The execution is flat cards on flat walls with repeating texture tiles. The X marks are almost the only thing that moves inside the frame in 54 seconds. The final hallway shot holds three cards that are small in the frame, under three label chips. |
| I, the fair housing record | 328.8 to 340.4 s | Scans of the Statutes at Large with a label box, then two document pages with a small bar chip | Honest and correctly sourced. Visually it is a still page with a caption. |
| J and K, the two walls | 340.4 to 471.6 s | A dark yard, a box house with glowing window rectangles, two concrete slabs with gold numerals that are swapped in place (7.2, 9.7, 9.5 on one; 41%, 20.5%, 31%, 28% on the other), a bronze plaque, a cylinder standing for mortgage rates, a mailbox, a statement card, a timeline rail | The weakest stretch. It is 131 seconds, 40% of the act, in one unlit location with two slabs. The metaphor asks the viewer to feel a wall in front of a buyer, and there is no buyer, no approach and no sense of height against a body. The data caveat from about 371 s to 380 s is delivered by pointing the camera at a bronze plaque and asking the viewer to read five lines of extruded type, cropped by the frame edge. The rate "rod" at 383 s and 405 s is a bare cylinder on black ground. |
| L, the locked-in owners | 471.6 to 550.4 s | Thousands of small markers on a dark plane grouped by rate band, a glass pane, two brown boxes labeled "at 3%" and "at 6%", four glass columns | The marker field is the most original data idea in the act, and each mark stands for a stated number of mortgages, which is good practice. It sits in a void with no horizon, and the two brown boxes that explain the cost difference are the crudest objects in the film. The last 20 seconds are four glass columns under seven or more text chips. |

Across all five sequences the frame also carries a permanent layer of interface: tag chips top left, a source box top right, captions at the bottom, and often two or three more labels. At 344 s I count four separate text blocks around a wall that already has three lines of lettering on it. This is the "presentation" feeling you described.

## 2. Repetition

- One location holds 40% of the act (J and K). Twenty-three shots in a row are set there, most of them on the same two slabs.
- One device carries most of the storytelling: an extruded or inlaid number changes value while the camera drifts. It appears in G, J, K and L.
- Four of five sequences sit in a dark or empty space with a glow on the horizon. Only H has a room, and it is a flat one.
- The motion audit already showed this in numbers: a still share of 0.33, and 19 of the 22 held stretches are slow camera moves over an unchanging subject.

## 3. Animation

Almost all movement in Act 2 belongs to the camera. Inside the scenes, things appear, swap or fade. Nothing is built, carried, opened, weighed or worn down. There are no people, no vegetation, no wind and no change of light, so nothing has weight or a cause. The walls change height by scaling, which is the motion of a chart bar. Cuts happen on narration beats, but few of them are motivated by an action that starts in one shot and finishes in the next.

## 4. Where stronger sequences are available

These are concept notes for the same narration. Only the J passage has been built (the motion demonstration in this folder).

- G: the rate lives where a 1981 buyer met it, on paper. A newspaper rate table, a bank window sign, a loan officer's worksheet filled in by hand, with the 1979 Federal Reserve statement as the document it is. The engraved plate style (direction C) suits this sequence.
- H: one kitchen wall across three decades in real light, the calendar as a physical object with pencil marks and a paycheck stub pinned beside it, and the room's contents changing with the year.
- I: the statute pages are the right evidence. They need movement that comes from reading: a finger-width highlight tracking the clause the narrator quotes, then the page placed in a ledger of dates.
- J and K: the walls on a real front walk at human scale, built from brick, measured with a mason's story pole, with the buyers present. This is the passage I rebuilt.
- L: the same honest marker field set on a real surface, for example a county plat map or a street grid seen from above at dusk, with the lock-in shown as houses whose lights stay on while "for sale" signs go dark.

## 5. Limits of the current engine and architecture

Demonstrated facts from the Act 2 source and renders:

- The renderer is three.js r0.186.1 drawing WebGL through SwiftShader, a software rasterizer, inside headless Chromium. It has shadow maps, an environment light and a bloom pass. It has no bounced light, no ray-traced reflections, no soft area shadows and no real depth of field. Surfaces that are not directly lit go flat, which is why the yard in J and K had to be dark with glowing windows.
- All geometry is written by hand in JavaScript. Across the five modules and their shared library the source names 30 box, 26 plane, 14 cylinder, 9 sphere and 6 extruded or text geometries, and it loads no models at all. A believable house, a tree or a person is far outside what that approach can reach in sensible time.
- Materials are procedural noise and tiled canvases. There are no scanned textures with normal and roughness maps.
- Each sequence is a single file of dense code driven by a `frame(t)` function. That design is excellent for sync, determinism and resumable rendering, and it makes art direction slow: there is no viewport, no asset library and no way to light a scene by eye.
- The quality checks cover timing, legibility, loudness, flicker and still share. There is no gate that asks whether a paused frame holds up as an image.

The architecture has real strengths that are worth keeping: narration-locked timing, verified figures with on-screen qualifiers, honest labeling of models and illustrations, item-level provenance for archival material, reproducible renders and checksummed backups.

## 6. Would a different approach substantially improve results

Demonstrated in this challenge, in this environment:

- Path tracing with Blender's Cycles renderer, installed as a Python module in an isolated folder, with CC0 scanned plants, props and surface textures from Poly Haven and a house modeled in code. The 2560×1440 styleframe for direction A took about 20 minutes to render on four CPU cores. The 1080p animation frames take 46 to 51 seconds each.
- An original engraved illustration drawn entirely in code as two ink layers and printed onto generated paper (direction C). A full 2560×1440 plate renders in about 6 seconds.
- Drafted, labeled overlays on a registered Library of Congress photograph (direction B), which renders in about 4 seconds.
- Low-sample path-traced animation that stays stable with a fixed noise seed, a denoiser and a three-frame blend limited to the distant background.

Speculative, not tested here:

- GPU rendering. This container has no GPU. Cycles on a current GPU is usually many times faster than four CPU cores, and I have not measured it.
- A real-time engine (Blender's EEVEE, Unreal, Godot). None was tested, and EEVEE needs a GPU context this container does not have.
- Rigged, animated human characters at a quality that would survive a close shot. The demonstration shows the buyers only as cast shadows, by design. Convincing on-screen people would need licensed or commissioned character assets and animation, which were outside this experiment.
- Period vehicles and other era-specific hero props. No suitable CC0 model of a 1981 car was found, so the car in direction A is under a cover.

The recommendation and the cost of applying this to the rest of the film are in `PRODUCTION_RECOMMENDATION.md`.
