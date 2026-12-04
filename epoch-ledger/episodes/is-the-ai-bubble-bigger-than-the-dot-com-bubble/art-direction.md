# Art Direction — Is the AI Bubble Bigger Than the Dot-Com Bubble?

> **Binding for every remaining sequence and every future session on this episode:** read
> "Documentary-wide creative and motion standard" at the end of this file and `QUALITY_CHECKLIST.md` before planning,
> building or delivering any shot. They are the user's standing requirements (Act 1 review, 2026-12-03) and must not
> need repeating at later approval stages.

Series look is fixed by `epoch-ledger/README.md` (palette, type, characters, caption style).
Fill in what is specific to this episode:

**Design read:** one sentence on the episode's mood inside the series look.
**Signature device (1–2 beats only):** the one visual metaphor unique to this episode.

## Scenes (primary subject each — no two the same)

| # | Line id | Primary subject | Beat / word sync points |
|---|---------|-----------------|-------------------------|
| 1 | hook | | |
| 2 | customer | | |
| 3 | reveal | | |

Captions: bottom band (y ≥ 880 stays clear of key visuals); on-screen text never repeats narration verbatim.

## Motion standard for the remaining sequences (user review of the opening, 2026-12-03)

Approved: the editorial documentary aesthetic. Motion must move from "animated presentation" to "animated documentary":

- Tell the story through action, transformation and cause and effect (a pulse that makes something happen, a part
  lifted to show what is inside, a crane setting a roof). Typography, charts and documents when they are the most
  effective explanation.
- Do not lean on text boxes, highlighted rectangles, fades or camera zooms. Give every composition internal animation
  that means something; keep variety, avoid movement for its own sake.
- Detailed 3D only where it improves understanding (kept as references: the data-hall camera move, the exploded
  accelerator with progressive callouts, the drawn financial charts).
- A planned visual beat is a visible event in the finished render, checked in frames taken from the delivered MP4,
  not only an entry that satisfies the pacing check.

## Documentary-wide creative and motion standard (binding; user's Act 1 review, 2026-12-03)

Applies to every remaining sequence of this documentary. The approved opening (q01–q02) is the motion-quality
reference, in particular its market-value column (s01c): the value counts while the column rises and drains, so the
viewer watches the change happen.

**Mandatory**

1. **Narration and visual action in step.** Every meaningful spoken idea gets a visible response at its word
   (within about −0.35 s / +0.25 s): a progressive reveal, moving data, a highlighted value, a changing relationship,
   an annotation or a transformation. Measured on the rendered footage, not the plan.
2. **No dead time while new information is spoken.** The screen must not sit unchanged for more than about 1 s while
   the narrator introduces something new. Intentional reading time and dramatic holds are allowed where they serve
   the story (after a key figure lands, at a pause in the narration, at the end of an act) and are named as such.
3. **Change is animated as a process, never spawned complete.** Arrows grow in their direction of travel with the
   head moving; their counters count in sync. Lines draw along their actual data paths. Bars grow and shrink.
   Money and other flows visibly travel from origin to destination. Values change by counting, not by replacement.
   No arrow, line, bar, bracket or financial outcome appears in its finished state while the narration describes
   a process of change.
4. **Demonstrate economic processes,** not just their outcomes: show the mechanism that produces the number.
5. **Visual variety.** Alternate animated environments, physical objects, editorial graphics (documents, screens),
   charts and 3D where 3D explains better. A chart is used where it is genuinely the best explanatory medium (real
   data: keep it). Avoid presentation-like compositions: rows of tiles, text boxes and labels that only fade in.
6. **No decorative motion.** Every movement means something; background loops only where they show a running
   process (a flow, a machine at work).
7. **Reading time.** Figures and labels stay up long enough to read; dramatic pauses are kept on purpose.
8. **Polish.** The opening's motion quality, explanatory intelligence and finish hold for the whole film.
9. **Premium editorial charts.** A chart that stays must look designed, not default: an editorial composition
   (a headline that states the point, annotation on the data itself, a leading marker riding the line's tip with
   its value, real dates, source line), richer storytelling around it (what the number means for a company, a
   person, a portfolio) and progressive build. No bare axes with a line that simply appears.
10. **Archival imagery is optional.** Licensed archival photos or footage may be used selectively where they add
    authenticity, and only with verified permission for commercial reuse (licence recorded in `sources.md`).
    High-quality original recreations, clearly labelled RECREATION, are an accepted alternative.
11. **Scope.** All of the above applies to the whole documentary (every act, every later revision), in this and any
    future session, without the user restating it.
12. **Crafted, dimensional objects** (user's final Act 1 review, 2026-12-04). Diagrams of financial machinery are
    designed objects, not flat boxes: depth (gradients, a lit glass or metal body, a floor shadow), every pipe or
    connector visibly joined to what it feeds (flanges, joints), direction shown (chevrons plus travelling tokens),
    the level or state driven smoothly by those flows, and labels that stay legible in every state (a tag that rides
    a level must remain readable when it is empty). Reference: the ClickWave.com reservoir (`act1.reservoir`), where
    one clock drives level, tag, contrast charts and counters together.
13. **Primary visual language:** custom motion graphics, illustrations and 3D (where 3D explains better). Contrasts
    the narration draws (price up, cash down) are staged as a visible contrast: paired charts or counters moving in
    opposite directions at the same time.
14. **Local illumination, same palette.** Keep the established dark editorial palette, but light each scene locally
    (a soft pool of light behind the subject, glow from the key object, floor shadow) so the subject reads clearly
    and the frame never looks like a flat presentation slide. Check contrast and legibility on the rendered frames.
15. **Labels never collide with moving markers.** Legends and series labels sit clear of the path a tip, marker or
    price tag will travel (check the strips where lines cross); a floating value tag must not cover another label.

**Motion guidelines (how)**

- Reveal with *direction*: a line draws along its path (pathLength + dash offset), a bar grows from its baseline,
  an arrow's shaft extends with its head riding the tip, a highlight sweeps across the words it marks, handwriting
  writes on left to right.
- Pair every changing number with the object that changes (counter + bar/arrow/stack, same start and duration).
- A flow is tokens (coins, notes, packets, parcels) travelling a visible path from the giver to the receiver;
  the receiver's level changes as they arrive.
- When a shot has a pause in the narration, let the last change finish and hold; do not fill pauses with motion.
- Draw paths with `production/explain.py` (`draw`, `trace`, `arrow_grow`, `flow`, `ride`, `type_on`). With pathLength 1,
  tween the `stroke-dashoffset` **attribute** (`attr`), never the CSS property: GSAP rounds CSS pixel values, so a
  0–1 offset jumps in one frame (found in the Act 1 audit). Hide a round-capped path until its draw starts.
- Never animate `clip-path` strings with GSAP here (they jump); tween width/height inside an overflow-hidden box or
  use stroke dash offsets. A second reveal of the same element must be a plain `tl.to` (`act1.mv`), never another
  `rev`, whose start-state `tl.set` would override the first reveal.
- Fictional companies, recreations and illustrations stay labelled; real data stays real (daily values never shown
  as monthly).

**Before any act is delivered:** run the checklist in `QUALITY_CHECKLIST.md` on the rendered MP4, including the
motion audit (`production/motion_audit.py`) and a review of intermediate animation states with the narration.
Correct every identifiable problem before the preview reaches the user.
