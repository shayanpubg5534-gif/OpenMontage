# Refinement pass, December 22, 2026 (evening)

Answers the review saved in `USER_NOTES_2026-12-22_refinement.md`. Everything here is a 1080p preview and code. The
approved master, its parts and every backup are untouched. No 1440p render has started.

## What changed

| Area | Before | Now | Code |
|---|---|---|---|
| Footsteps, Chapters 3 to 6 | 290, up to -21 dBFS | 6 (the owner with the box, the last strides to the door), none above -37 dBFS | `street/sound/calm.py` |
| All effects, Chapters 3 to 6 | 776 | 418, softer, none after the house has gone | `street/sound/calm.py`, `mix_r2.py` |
| Chapters 1 and 2 | 22 steps and 80 sharp effects over the bed | steps 10 to 14 dB down, sharp effects brought to -30 dBFS (key moments -27) | `street/sound/ride.py` |
| Pauses in Chapters 3 to 6 | 77 fell to between -45 and -59 dBFS, so each effect started out of silence | the quiet outdoor air Chapters 1 and 2 already had, at -45 dBFS, half that under the voice | `street/sound/air.py` |
| Last word to sign-off | 1 s of digital silence, then cloth and impact sounds | closing music starts under the last sentence and never stops; no effects | `street/sound/coda_r2.py` |
| Final couple | puppets from the front-side; hands short of each other | seen from behind, a glance in close-up, hands joined, first steps along the numbered path | `street/folk.py`, `street/s_finale.py` |
| Payment walls | one framing for most of a minute; pointing held 4 s; sign cropped | starts on the payment wall sinking in front of the house, five framings; a touch of about 1.5 s; figures in the sky, clear of the house and door | `street/s_walls.py` |
| Far trees in the payment walls | a round tree stood behind the man's head for several seconds, like a halo | none on that stretch of the ridge; the other street scenes were tested for the same and show none | `World.hills(clear=)` in `street/world.py` |
| Price and rate boards (+52%, 3.1% to 6.3%) | over the porch lamp and the roof | above the porch, and in the open sky on the left | `street/s_walls.py` |
| Box in the lock-in | carried easily | he stops at the line, looks, re-grips, sinks into his knees as each payment sheet lands | `street/s_lock.py` |
| Investors | one street for every figure | four places: all rental houses in the country, Atlanta, six metros, all houses in those metros | `street/s_town.py` |
| 35% and 28% | two shares with no visible difference | the 35% bill is split to scale into loan and tax and insurance; the 28% board says "loan payment" and states what it leaves out | `street/s_end.py` |
| Years on the two walls | for 3 s the board read 2025 over the 1981 savings figure, 7.2 years; the falling share stood under 1981 | the savings board carries its own year, and the year board reads TO 2025 while the share counts down | `street/s_end.py` |
| One-earner clock | could be read as the same household | the payment lamp goes dark before she arrives; boards say "median household", then "one-earner household" from the moment the wall starts to rise for her | `street/s_end.py` |
| Stencil lettering | narrow | heaviest cut, up to a tenth wider, more open, limited by the sign | `World.letters` in `street/world.py` |
| Captions | "17 and / a half" split across pages | a number stays with its unit on one page from 3:40 on; size and footprint as approved | `captions.hold_numbers` |

## Checked

- Narration: sample for sample the delivered stem to the last word. Music: the same to 962 s, where the new closing
  music begins. Mix -16.2 LUFS, sample peak -4.5 dBFS.
- 35% and 28%: 80% of $417,400 at 6.3% over 30 years is $2,067 a month, 28.4% of $87,443. With property tax and
  insurance (American Housing Survey ratios) $2,514, 34.5%. Same median household, two definitions. The one-earner
  household's own share with tax and insurance would be 42%; the film does not state it.
- GAO: every qualification in the narration is on screen as well: the Atlanta figure may be overstated, the six metros
  are the ones GAO chose, 4% to 22% are shares of rentals, about 3% is a share of all houses, holdings fell in 2024.
- Boards against the source label and the captions, every half second of Chapters 3 to 6 (`street/check_overlap.py`): one
  fault, the label over a corner of the NOT MEASURED board at 837 to 842 s, now moved clear. That scene is outside the
  previews.
- Chapter 2: the approved master and its 1080p copy still contain the faulty cuts. The scene code is corrected; the
  results of drawing each cut again are at the end of this file. They come into the film only with the final render.
- Changed passages (167.4 s): sound offset 0 samples at 12 places (match 0.9999 or better), -16.2 LUFS, peak -4.4 dBFS,
  0 flash faults; sudden changes are two scene cuts and boards or lamps coming on.

## The couple: findings

The jointed figures have a skeleton in depth, two-bone arms and legs with fixed lengths, planted feet, eyes that lead the
head, blinks on turns, eyebrows and lids that move apart from the mouth, sleeves and skirt that follow, and hands with
fingers that close around another hand. The film's puppets can turn to face each other and can meet hands when staged
from the front; they cannot walk away from the camera, and their arms stay flat.

Weak points of the new figures: they lose the brass pins and some of the toy-like charm; in long shots the difference is
small; the man's face is still less individual than the woman's; walking was judged from stills and measurements, not by
watching.

Recommendation: use them for the couple only, and in every scene the couple appears in, or not at all. Using them in the
last scene alone would change the couple's look in the shot that is meant to answer the opening. Builders, buyers,
owners and crowds should stay as they are: they are small, seen briefly, and work.

## The whole film, looked at again

- Strongest: the opening clock, the walls, the lock-in, "They didn't", the path of stones.
- Pacing risk: Chapter 4 from the two-paycheck household to the regions (550 to 645 s) is four comparisons of the same
  form, a house on a stack of years. The figures are different and the narration needs them, so nothing was cut; a
  different staging for the regions already breaks the pattern.
- The investor passage is still the densest minute. The narration is locked, so the relief is visual only.
- Chapter 2 is the quietest visually after Chapter 1. It was approved and is left alone except for its cuts.
- Emotion: the owner sitting down on the box and the glance before the last steps carry more than any added figure.

## Where the review was not followed to the letter

- Pause before the sign-off: 2.6 s, not 1 to 1.5 s. At 1.5 s the voice would begin over the glance and the 9.5 would have
  under a second to itself. The gap is filled by music and by the couple's action, so it does not read as a stop.
- Footsteps were removed far beyond 12 dB. Most were on background people; lowering them left a patter.
- The arrangement of the investor figures was changed; the wording and order of the narration's qualifications were not.

## Not verified

- Nobody has listened to the new mix or watched the new movement at normal speed. Judgments come from measured levels,
  joint positions frame by frame, and still frames. The user decides both.
- Phone reading was judged from stills at 824 pixels wide.

## Chapter 2 cuts, drawn again from the corrected code

Each now changes in a single frame: 4:00 (film 240.77 s), 4:35 (275.50), 5:30 (330.10), 5:50 (350.40), 6:15 (375.37).
The neighbors of each cut change by less than 3.6 of 255 on average, against 74 to 89 at the cut. The sweep into
Chapter 3 at 383.9 s is a camera move and is meant.

## Closed, December 24

All six previews were approved on December 23 (`USER_NOTES_2026-12-23_final_production.md`). The film was then drawn at 1440p and
checked: `FILM_QC_REPORT.md`. One line of the table above was wrong until that day: "17 and / a half" was still split at 9:45,
because of a comma in the transcript. It is on one page in the finished film.
