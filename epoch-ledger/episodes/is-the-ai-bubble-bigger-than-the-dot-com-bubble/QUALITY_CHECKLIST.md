# Production quality checklist — every act, before the preview reaches the user

Standing requirement (user, Act 1 review, 2026-12-03). It applies to every remaining act and every future session on
this episode. The creative and motion standard it enforces is in `art-direction.md` ("Documentary-wide creative and
motion standard"). Planning checks (`plan.py`, `kit.pacing`, `visual_map.py check`) and static screenshots are
necessary but **not sufficient**: motion quality is judged on the rendered footage.

## A. Before building a shot

1. Read the narration line with its word timings (`common.W`). List every meaningful spoken idea and the visual
   response it gets, at its word.
2. Decide the medium per idea: environment, physical object, document/screen, chart (real data, or a mechanism a
   chart explains best), 3D (only where it explains better). Check the neighbouring shots for repetition: no run
   of tile/slide-like compositions.
3. Chart design: editorial headline that states the point, annotation on the data, leading marker with live
   value, source line; consider archival imagery only with verified commercial-reuse licence (else a labelled
   recreation).
4. Every change of value is a process: line draws along its data, bar grows/shrinks, arrow extends with its head,
   counter counts in sync, flow tokens travel origin → destination.
5. **Craftsmanship (art-direction items 16–22):** list every physical object in the shot; each one uses its
   detailed illustration / Three.js plate (no cubes, blocks, generic buildings, stick figures), and the entity's
   established design if it has one. Geometry only for abstract diagrams. Units checked (MW power, MWh energy);
   illustrative values rounded and labelled.

## B. Before delivering an act (on the delivered MP4)

1. Mandatory preflight build (no exceptions): visual map 0 errors, pacing 0 HIGH.
2. Render with `render.py range … --quality delivery --isolate`; isolate notes must be empty. Never re-render
   approved footage: render the new act's range and join it to approved files by stream copy, then confirm the
   approved frames are identical (framemd5).
3. **Motion audit:** `python3 production/motion_audit.py RENDER.mp4 --t0 T --module <act module>`.
   - DEAD lines: every stretch of ≥ 1 s with no visual change while new information is spoken must be fixed, or be
     an intentional hold (reading time after a figure lands, a narration pause, an act ending) noted in the
     delivery notes.
   - POP lines: an element appearing complete in one frame must be fixed unless it is deliberate (a typed
     character, a stamp, a hard cut inside a shot).
3b. **Engagement:** watch every shot's strip as a viewer: is there something new to look at with every idea, is the
   composition editorial rather than a slide (tiles, bare axes, fade-in labels), does each chart carry annotation
   and a moving marker or counter? Rework the passages that fail.
4. **Intermediate states:** generate strips (`--strips DIR --step 0.5`) and look at every shot's strip against its
   narration: arrows, lines, bars and flows are seen part-way through their motion, numbers part-way through
   counting, and each change starts on its word.
4b. **Craft:** diagrams are dimensional and lit (art-direction items 12–14); pipes/connectors joined; state labels
   legible in every state, including empty/zero; moving tags never overlap labels (item 15).
4c. **Craftsmanship on the footage:** at full size, every physical object reads as a recognizable, professionally
   drawn thing and meets the opening's level of detail (items 16–17); foreground objects are separated from the
   navy ground by highlights, edges and shadows (item 19); `grep` the act modules for the retired primitives of any
   redesigned entity so no weaker version remains anywhere in the documentary (item 18).
5. Frames from the MP4 at the start, middle and end of every shot: layout, legibility, title-safe (nothing within
   ~96 px of the 1920×1080 design edge), caption band clear (content above y ≈ 850), labels and sources present.
6. Facts: every figure on screen matches `fact_check.md` / `sources.md`; historical facts, forecasts and
   illustrations are labelled (DATA, SOURCE, RECREATION, EXPLAINER, FORECAST).
7. Join check: the act opens cleanly from the previous one; narration muxed once over the whole preview; full
   decode with no errors.
8. Fix every identifiable problem, re-render only the affected chunks, and run B3–B7 again on the new MP4.
9. Back up to the private renders repo (MP4, chunks with their cache keys, built page, NOTES.md, SHA256SUMS
   verified), commit and push both repos, then deliver.

## Known tool limits

- `snap_times.mjs` stills of the full page can show a camouflage-like texture and missing tiles once the page holds
  many shots (each with its own full-screen grain filter). This is a snapshot artefact; the isolated production
  render is not affected (verified on the Act 1 MP4). Review rendered frames, not snapshots, for final sign-off.
