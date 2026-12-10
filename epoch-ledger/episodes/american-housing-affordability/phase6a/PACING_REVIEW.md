# Phase 6A pacing review

The Phase 5 plan had 0 high and 58 medium notes from `python -m kit.pacing plan`: 36 for cognitive load, 21 for too many new compositions, and 1 chapter card at exactly its minimum reading time. This review went through all 58.

## Results

| Run | High | Medium | Cognitive load | New compositions | Other |
|---|---|---|---|---|---|
| Phase 5 baseline (118 shots) | 0 | 58 | 36 | 21 | 1 |
| Phase 6A plan (99 shots) | 0 | 34 | 25 | 9 | 0 |
| Phase 6A with word captions forecast | 0 | 88 | 79 | 9 | 0 |

- Report: `../phase5/pacing_report.json` (the Phase 6A plan run).
- Caption forecast: `pacing_caption_forecast.txt`. It adds a six-word caption page for every narration line with evenly spread word times, so it counts captions as text load across the whole film. Real word times come from the narration audio, which is on hold until the key frames are approved, so this run is an upper bound and not a result.
- Builder checks (`../phase5/checks.json`): worlds, order, evidence badges, sources, label length, text lines, reading time and acting are 0 issues each. `kit.scene_plan`: 99 shots, 0 errors, 0 warnings. `kit.treatment`: 0 errors, 0 warnings.

## What changed

**19 cuts became development inside one composition** (118 to 99 shots). Each pair shares a set and a subject, and the former cut is now a camera move, an action or a graphic step inside the shot.

- 16 merges are listed with their reasons in `../phase5/sb_merges.py`, which the builder applies so each decision stays visible and reversible: s01b and s01c into s01a, s05d, s06e, s07c, s10e, s11h, s12c, s13c, s16b, s17b, s17f, s17h, s18d, and s18j and s18l into s18i.
- 3 were folded directly in the scene files: s15c and s15d into s15b (the construction lot is now one locked-off take across 2005, 2011 and 2025) and s16d into s16c.

**Supporting text is staggered.** Shots that carry several text items now give each item its own entry time keyed to the word that introduces it (`tat` in the scene files), with an optional exit (`tend`). This applies to s01a (the model tag stays on from the first frame; the 9.5 figure lands 0.6 s after "years"), s15b, s16c, s17e, s17i and s18h. In merged shots, every text item keeps the time it had in its original shot.

**Nothing essential was removed.** The only text dropped is wording the merged frame already says another way: "returns in chapters 3 and 5" (joined to the overlay label), "six selected metros · 2024 · not national" and "average outstanding: 4.4%" (both joined into the line above them, so they stay on screen), and a duplicate "Estimate" label in s18d (the Estimate badge itself stays). No figure, disclosure, qualifier, evidence badge or source credit was removed.

## The 34 notes that remain

All are medium. They are accepted for now and re-measured on the rendered test scenes with `kit.pacing film`, against real word times.

- **25 cognitive-load windows at 1.0 to 1.2× the budget.** They fall where a figure, its label and its disclosure arrive within a few seconds of each other: the hook (0:00 to 0:10), the model rules (1:14 to 2:00), stretches between 4:28 and 11:27, the GAO metro map (14:39) and the recap and ending (15:25 to 17:15). In each one the remaining items are figures, model disclosures or credits that the user asked to keep. If the render confirms the load, the fix is to delay a supporting label further, not to cut a figure.
- **9 new-composition windows at 1.1 to 1.3× the budget**, mostly at chapter turns (4:49, 5:46, 6:54 to 7:45, 8:22, 13:33, 15:32). A chapter turn needs a new place, so these are the expected cost of the world changes STANDARD §3F asks for.

The chapter-card reading-time note no longer appears.

## What still has to be measured

1. The real narration timing. The current word times are estimates spread evenly across each line.
2. Captions on screen at their real times, together with the staggered labels.
3. Motion load, which the plan run can only estimate from the shot descriptions.

These need the narration audio and the animated test scenes, both on hold until the key frames are approved.
