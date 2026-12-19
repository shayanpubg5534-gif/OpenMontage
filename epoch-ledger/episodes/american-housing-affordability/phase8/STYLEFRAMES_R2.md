# Act 1 refinement R2: styleframes for sequences D and E

Status: static styleframes for approval. No animation renders have been made, and the revised Act 1 has not been assembled. Task #98 (the b1 shadow flicker, affected passages, ACT1 r2 reel, report) waits for this gate.

| Item | Where |
|---|---|
| Sequence D module | `phase8/anim/WIN2.js` (WIN.js is unchanged) |
| Sequence E module | `phase8/anim/LAY2.js` (LAY.js is unchanged) |
| 1440p styleframes, 6 per sequence | renders repo, `ep006-housing/phase8/styleframes_r2/` (SHA256SUMS alongside) |
| Contact sheets of the other beats (960 px tiles) | same folder: `D_beats_sheet.jpg`, `E_beats_sheet.jpg` |

Every frame is a real render of the module at the stated time on the locked Revision 5.2 narration, with the production overlays (badges, credits, cards, captions). Nothing was painted over. Times are seconds from the start of the episode.

D runs 63.2 to 115.7 s and E runs 115.7 to 170.4 s, the same spans as the first Act 1 master. The neighbors are untouched: sequence C (the builder's brochure) hands into D, and E hands into T7 (the archival paycheck sequence). Revision 5.2 is identical to 5.1 across both spans.

## Sequence D: the down-payment clock (WIN2)

### How the first version holds up

| Standard | WIN (first master) | WIN2 |
|---|---|---|
| Visual metaphor | The rule on a window sill, with change happening outside the glass. Clear, but stated once and then repeated for 52 s. | The clock is counted. Each year of saving is one deposit slip peeled off the household-income band and laid on the table, and one leaf of the rule opens with it. 5.4 and 9.5 become two lengths on the same table. |
| Choreography | One axis (inside, facing the window) and slow pushes. | Eleven shots chosen by what each line needs: top down, low macro, a low wide toward the window, a continuous 1970 take, a matched wide for both counts, a low angle at the table's end. |
| Narration-driven change | Stamps landed on figures; the rest was labels on a sill. | "actually saved" shows a real passbook (uneven deposits, a withdrawal). "if nothing else changed" replaces it with a printed MODEL card. Each assumption is written onto that card as it is spoken. |
| Composition and light | Backlit window, the sill in silhouette much of the time. | A lit room with walls, a ceiling and a glued-board oak table; the window is the light source, seen soft and at an angle. Warm late light for 1970, cool daylight for 2025. |
| Data and type | Figures stamped on sill papers; the two counts were hard to compare. | Figures stamped on the listing and the band as spoken, a legend placed by projection so it never covers the rule, both counts filmed from the identical wide so the difference reads without a chart. |
| Transitions | Brochure dissolve in; window "runs back" and "runs forward" between eras. | Brochure becomes a printed sheet on this table (a physical handoff). Era changes are cuts to the same room setup. A match cut carries the rule into E. |
| Retention | The middle third had no new information on screen. | A new object or action every 2 to 4 s, each tied to a word. |

### Alternatives considered

More camera angles on the window: rejected as movement without new meaning. A calendar-flipping montage for time: familiar and it can't express a ratio. A jar or hourglass filling: the cold open already uses a jar, and it would repeat. A bar chart of years: the generic chart the brief asks us to avoid. The slip-and-leaf count won because the viewer watches the time pass at a fixed tempo (0.4 s per year) in both eras, so 2025 visibly takes longer and runs out of table.

### Shot by shot

Quotes are the locked script text (`narration_r52/script.json`); word times come from `narration_r52/data/timing.json`. "Start" is the cut or the first frame of the shot.

| Shot | Start | Narration (word at s) | Picture and motion | Transformation and sound |
|---|---|---|---|---|
| d1 | 63.21 | "Call it the down-payment clock." (clock 64.75) | Top down on the brochure, now a printed sheet on the table; the episode title fades as the camera rises to a three-quarter view and the room's daylight comes up. | The rule's first leaf opens on "clock". Card: "the down-payment clock". |
| d2 | 65.89 | "It doesn't measure how long people actually saved." (doesn't 66.01, actually 67.97) | Low macro, tracking along an open savings passbook. | Real saving: uneven deposits, a withdrawal, interest lines. The card adds "not how long anyone actually saved" on "doesn't". |
| d3 | 69.71 | "It asks how long the saving would take if nothing else changed." (asks 69.84, nothing 72.40, changed 72.98) | The camera rises off the passbook as a printed MODEL card slides over it. | Red pencil underlines "if nothing else changes" from "nothing" to "changed". |
| d4 | 74.28 | "Household income here means everyone in the household combined." (everyone 76.41, combined 77.83) | Top down. | Two pay statements slide together; the HOUSEHOLD INCOME band drops across them on "everyone"; the card's first line is typed on "combined" (key clacks). |
| d5 | 79.10 | "The savings earn no interest," (no 80.22) | Close on the card. | 0.00 is stamped on the interest line on "no". |
| d5b | 81.37 | "and prices and pay hold still while you save." (prices 81.62, still 82.88, save 83.78) | Cut to a low wide toward the window; a slow drift into the room setup. | The seasons turn outside and the window light sweeps across the table; the calendar pages turn; every paper stays where it is. A second stamp lands on the card on "still". |
| d6 | 84.79 | "In 1970, the median new home sold for about twenty-three thousand dollars, and the median household earned under nine thousand a year." (1970 85.03, twenty-three thousand 89.25, nine thousand 93.45) | 1970, one continuous take: the room in warm late light, down to a typed listing, across to the band. | $23,000 is stamped on the listing as the figure is spoken, and "under $9,000" on the band. The street across the way carries a 1970 drugstore awning. |
| d7 | 95.40 | "Save a tenth of that each year, and the clock reads five point four years." (tenth 95.90, reads 98.10, five point four 98.62) | Over the band, then an ease back to the wide from the table's front edge (settled 98.77). | Legend "1 slip = 1 year of saving / a tenth of household income" on "tenth". The count starts 96.41: a slip every 0.4 s, a rule leaf with each, a red pencil mark at 5.4 landing at 98.55 on "five point four". Empty table to the right. |
| d8 | 100.89 | "In 2025, the median new home sold for about four hundred seventeen thousand dollars," (2025 101.09, four hundred seventeen thousand 105.45) | Same room, cool daylight, slow push. | Rack focus from the window to the printed listing (104.35 to 105.05); $417,000 stamped as the figure is spoken. The street now has window AC units. |
| d9 | 109.65 | "against a household income of about eighty-seven thousand. The clock reads nine and" (eighty-seven thousand 110.65, nine 113.50) | Over the band, then the identical wide used for 1970 (settled 113.0). | $87,000 stamped at 110.67; the count starts at 110.70 at the same tempo; the row reaches the end of the table. |
| d9b | 114.20 | "a half years." (half 114.52, years 114.74) | Cut low to the table's end. | The tenth leaf swings out past the edge; the reading lands at 9.5 on "half". |

Transition in: C's brochure is the sheet d1 opens on, at the same position, so the cut from C reads as the camera leaving the page. Transition out: hard cut at 115.71 into E's first frame, which repeats d9b's lens and the rule's position relative to the edge it overhangs.

### D styleframes (2560 × 1440)

| File | Time | State |
|---|---|---|
| `WIN2_0064.00.png` | 64.0 | Incoming transition: the brochure as a sheet on the table, the title fading, the room coming up. |
| `WIN2_0078.50.png` | 78.5 | Top down: the band across the two pay statements, "everyone combined". |
| `WIN2_0084.20.png` | 84.2 | Time passes outside (snow) while the papers hold still; the bridge into 1970. |
| `WIN2_0099.60.png` | 99.6 | 1970 counted: 5.4 on the table, the rest of the table empty. |
| `WIN2_0113.95.png` | 113.95 | 2025 counted from the identical wide: the row reaches the table's end. |
| `WIN2_0115.50.png` | 115.5 | Outgoing state: the rule overhangs the end at 9.5. |

### One decision for you in D

WIN placed two dated archival photographs in the window (a 1973 DOCUMERICA suburb and Springville, Utah, 2022). WIN2 does not use them. In the new design the window is a light source seen soft and at an angle, so the photographs would appear small and out of focus, and putting a dated record behind an illustrated room blurs which part is documentary. The street across the way is drawn and changes by era instead. If you would rather keep the photographs, they can return in the d6 and d8 openings with their date labels.

## Sequence E: the size of the house and what its price reflects (LAY2)

### How the first version holds up

| Standard | LAY (first master) | LAY2 |
|---|---|---|
| Visual metaphor | Mason's lines on an empty pad: correct as a builder's practice, read by most viewers as a diagram. | Two timber frames at the two median floor areas, framed the way a carpenter frames: studs 16 in. on center, doubled top plates, headers, cripples, a concrete stem wall. The viewer walks through each at the same pace and feels the difference in time and space. |
| Choreography | Crane, descend, crane, push. | A match cut, a crane reveal, two eye-height walkthroughs joined by a cut on motion, an overhead comparison, a low glide to a hand tool, three short ground-level shots for the causes, a human-height wide, a slow push. |
| Narration-driven change | Strings slid outward on "to over 2,500". | On "to", the cut lands inside the 2014 frame at the same step, and the 1981 footprint is chalked onto its floor: you stand in the smaller house's outline inside the larger one. One square foot is drawn with a pencil along a framing square on "price per square foot". |
| Causes | Floating labels over a lumber pile that looked like crates, pins and a sign. | Each cause is an action. A real bunk of studs empties as the next house's wall is raised (cost to build). Paint runs down the lot line from a survey pin (land). An interest list fills with names, then the camera pulls back to the sign that lists the lots (competition). |
| Composition, depth, light | Flat dawn light on an empty pad, little in the foreground. | Low morning sun raking through stud bays, long shadows across the subfloor, foreground framing (studs, the bunk, the pin) against a soft background, atmospheric haze toward the tree line. |
| Data and type | Cards over the pad. | Cards tied to objects with leaders; the +38% lives on a paper tag dropped into the drawn square foot; the final years-of-pay figure is a tag on the door. |
| Transitions | Cut in from D; cut out to T7. | Match cut from D on the rule; hard cut to T7 from the door tag, as before. |

### Alternatives considered

Finished house exteriors: they would imply real houses, and at this fidelity finished siding and roofs drift toward the miniature look we want to avoid; floor area is an interior quantity anyway. Furnished interiors: they invite a game-like look and imply specific homes. Floor plans from above: diagrammatic again. People for scale: ruled out by the brief. The open frame won because it shows floor area and volume honestly, carries real scale cues (door openings, stud spacing, steps, a framing square), and its unfinished state supports the qualifier that these are not actual houses.

### Shot by shot

| Shot | Start | Narration (word at s) | Picture and motion | Transformation and sound |
|---|---|---|---|---|
| e1 | 115.71 | "It isn't the same house, or built in the same places." (same 116.39, places 118.61) | Opens matched on d9b: the same rule overhangs the end of a bunk of 2x4 studs. A held beat, a drift on "same", then from 117.6 a crane up and back. | The table becomes a lumber bunk. The reveal: a 2014-size frame, a 1981-size frame beside it, and the edge of a subdivision (lots at different stages, paving that ends at a barricade, open field beyond) on "built in the same places". Site ambience. |
| e2a | 119.87 | "New homes grew from about fifteen hundred and sixty square feet in 1981" (fifteen 121.33, 1981 124.47) | Eye-height dolly (5.25 ft above the floor) through the 1981 frame's front door and on through the house at walking pace, looking slightly down at the floor. | Card "1981 / about 1,560 sq ft"; the qualifier line appears under the credit. |
| e2b | 125.77 | "to over twenty-five hundred by 2014." (to 125.77, twenty-five hundred 127.11, 2014 128.79) | Cut on motion on "to": the same step and speed, inside the 2014 frame. | Three blue chalk lines snap the 1981 footprint onto the 2014 subfloor (126.12, 126.42, 126.72) and "1981" appears in crayon at its back line (127.12). The 2014 room keeps going past it. Card "2014 / over 2,500 sq ft". |
| e3a | 128.79 | "They've been shrinking since," (shrinking 131.42) | High three-quarter view of both frames side by side, slow lateral drift. | Leaders tie each card to its frame. The 2014 card gains "smaller since" on "shrinking"; no figure, because none is narrated. |
| e3b | 133.10 | "yet from 2020 to 2025 the median price per square foot still rose nearly thirty-eight percent." (2020 133.20, median 137.26, price 137.62, rose 139.64, thirty-eight percent 140.42) | Low glide across the 2014 subfloor (rated sheathing, nail lines) to a steel framing square; the camera comes in close and settles (141.0), then rises. | Card "2020 to 2025 / one square foot of new home". From 137.57 a red carpenter's pencil draws the four sides of one square foot along the square. On "rose" a paper tag drops into it (139.39): "median price per sq ft / +38% / 2020 to 2025"; card "+38% / about $112 to $155". |
| e4a | 143.38 | "Beyond size, a new home's price reflects what it costs to build," (a 143.40, build 146.16) | Low at the end of the bunk (mill tag, steel bands, end grain). Focus racks from the bunk to the wall behind (144.86 to 145.56). | The bunk empties layer by layer in a time-lapse (143.88 to 146.36) while the next house's front wall is tilted up (145.26 to 146.41), with a creak and a thud. Card "1 · cost to build / lumber, labor, materials". |
| e4b | 146.94 | "what the land under it costs," (land 147.34) | Ground level at a survey pin (rebar, pink cap), looking down the lot line between the two frames; a slight rise. | Pink marking paint runs away from the pin down the line (147.24 to 148.49) with a spray sound. Card "2 · land / the lot under it". |
| e4c | 148.98 | "and how many buyers are competing for the homes available." (buyers 149.58, competing 150.32, homes 151.18, available 151.58) | Close on a clipboard on a stake by the builder's sign. From 150.07 the camera pulls back and pans as focus racks to the sign, arriving on "available". | The interest list fills with signatures, one line every 0.11 s (sixteen lines by 151.04), pen sounds. The sign: "NEW HOMES / now selling / lots 12 to 30 · from the 400s". Card "3 · competition / buyers for the homes available". |
| e4d | 152.74 | "Any of those can push the price up, and the film comes back to each." (push 153.71, film 155.39) | A wide from across the street at about 10 ft, slow drift. | The bunk, the pin and the sign in one view; three numbered labels arrive in turn from 153.24 with leaders to each. |
| e5 | 157.38 | "In years of pay, the median new home cost about two point seven years of household income in 1970, and four point eight in 2025." (two point seven 161.04, 1970 164.22, four point eight 166.52, 2025 167.98) | Slow push to the 2014 frame's front door. | A paper tag hangs on twine from the door header reading 2.7 years for 1970; on "four point eight" it turns over (166.37 to 166.97) to 4.8 for 2025. A card repeats both figures for small screens. |

Transition in: the match cut from d9b (same lens, same rule, same overhang offsets, from table to bunk). Transition out: hard cut at 170.41 from the door tag into T7, unchanged from the first master.

### E styleframes (2560 × 1440)

| File | Time | State |
|---|---|---|
| `LAY2_0115.90.png` | 115.9 | Incoming transition: the rule on the bunk, matched to D's last frame. |
| `LAY2_0127.60.png` | 127.6 | Inside the 2014 frame: the chalked 1981 back line and "1981" in crayon, the room continuing beyond. |
| `LAY2_0130.00.png` | 130.0 | Both frames from above with their figures and the qualifier. |
| `LAY2_0140.60.png` | 140.6 | One square foot drawn on the subfloor, the +38% tag inside it. |
| `LAY2_0152.40.png` | 152.4 | Competition: the sign and the filled interest list after the pull back. |
| `LAY2_0167.20.png` | 167.2 | Outgoing state: the tag turned to 4.8 years. |

The contact sheet `E_beats_sheet.jpg` adds the crane reveal, the 1981 walkthrough, the low glide, the framing square, the emptying bunk, the paint line, the list close-up, the wide with all three causes, and the last frame before T7.

## Figures and qualifiers on screen

Every figure below matches the claims register, and the narration is unchanged.

| Figure | Source credited on screen |
|---|---|
| 1970: $23,000 home, under $9,000 income, 5.4 years at a tenth of income. 2025: $417,000, $87,000, 9.5 years (exact inputs 5.358 and 9.545). | Census Bureau: New Residential Sales; CPS ASEC H-5 |
| Median floor area of new single-family homes sold: about 1,560 sq ft in 1981, 2,526 in 2014 (shown as "over 2,500") | Census Bureau: Characteristics of New Housing |
| Median price per sq ft, $112.47 in 2020 to $154.79 in 2025, +37.6% (shown as +38%, "about $112 to $155") | Census Bureau: Characteristics of New Housing |
| Median new home price in years of household income: 2.7 in 1970, 4.8 in 2025 | Census Bureau: New Residential Sales; CPS ASEC H-5 |

The frames are 52 × 30 ft (1,560 sq ft) and 63.15 × 40 ft (2,526 sq ft), on one level. While they are on screen the line "illustrative frames at the median floor area, on one level · not actual houses" sits under the credit. The three causes carry "Concept · not to scale". D carries the Model and Illustration badges throughout.

## Found and fixed while making these frames

In D: a camera flip at 63.5 s, the legend covering the rule, the 2025 count starting before its stamp, an unfinished room edge in the low view, a striped table texture and a flat street facade. In E: end grain that read as colored bricks, a dark band across the bunk, a bunk too tall for a real delivery, a miniature look in the wide (now a 10 ft vantage), a sign washed out by sun and bloom (now a dark printed panel), a paint line invisible at ground level, and overlays crowding the 1981 floor.

## Notes for the animation stage

The chalk lines in e2b are thin at that grazing angle; they snap with sound and the crayon year carries the reading, but they can be widened if the motion pass shows they are missed. The e4c pull back (150.07 to 151.58) is the fastest camera move in E and will be checked for comfort in motion. Shadows use a fixed per-shot frustum so they cannot crawl as the camera moves, which also avoids the flicker seen in b1.

## Approval requested

Please review the twelve styleframes and the two contact sheets. Once you approve, I will animate D and E from these modules, render the affected passages at 1440p, and assemble the revised Act 1 reel (task #98).
