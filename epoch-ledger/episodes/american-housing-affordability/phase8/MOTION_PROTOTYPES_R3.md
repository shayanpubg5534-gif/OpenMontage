# Act 1 refinement R3: motion prototypes for sequences D and E

Status: the focused cinematic pass asked for after the ChatGPT and Fable 5.2 reviews of the R2 prototypes. The three passages are re-rendered as lightweight prototypes for the motion approval gate. Task #98 (full render and the revised Act 1 assembly) is still pending. The narration (Revision 5.2), duration, figures, qualifiers, source credits, the two archival inserts, WIN.js, LAY.js, the shared `phase7c/anim/rule.js`, the Act 1 master and every backup are unchanged. The review delivery pipeline is unchanged and no review release was created.

| Item | Where |
|---|---|
| Sequence D module | `phase8/anim/WIN2.js` |
| Sequence E module | `phase8/anim/LAY2.js` |
| R3 prototypes | renders repo, `ep006-housing/phase8/prototypes_r3/` (SHA256SUMS alongside) |
| R2 prototypes, for side-by-side comparison | renders repo, `ep006-housing/phase8/prototypes_r2/` |

Format as in R2: 1920 × 1080, 30 fps, H.264 (crf 22), AAC, narration time burned into the lower right. P1 again skips 100.9 to 109.6 s with half a second of black.

| File | Narration time | Size |
|---|---|---|
| `P1_D_counts_and_match_cut.mp4` | 95.4 to 100.9 s, 0.5 s black, 109.6 to 118.0 s | 7.6 MB |
| `P2_E_walkthrough_and_footprint.mp4` | 119.4 to 133.6 s | 9.2 MB |
| `P3_E_square_foot_and_build_cost.mp4` | 133.13 to 146.93 s | 7.5 MB |

## One change behind most of the camera notes

The R2 cameras ran on keyframe splines that stop dead at every key, so each shot was a chain of short moves that braked and restarted, and two of them overshot and crept back. R3 replaces them in the reviewed passages with single moves: the speed rises on a half cosine, cruises, and settles on a half cosine, and the aim turns with the move. A shot now has one or two intentional moves, and a move that runs into a cut keeps its speed through it. Ease lengths were set per move (12 to 18 frames for most starts and landings) and checked against a frame-by-frame dump of every camera: speed, turn rate and the frame-to-frame change of each.

## P1 · Savings clock and match cut (14.4 s)

| Note | R2 | R3 |
|---|---|---|
| Focal point before the count | The count began on a loose view of the table | Each era opens on the household-income band and holds there; the first slip peels off the band, so the eye is on it when the count starts |
| Ledger card at 95.4 | Sat over the band until well into the count | The band framing leaves the card clear of the band at upper left. The card fades during the crane to the rule (from 0.7 s into the 1970 count, 1.25 s into 2025, where the income is spoken later) and is gone before the camera settles. The slip legend is fixed low left, above the captions |
| Tempo and scale | 0.4 s a year in both eras | Unchanged: 0.4 s a year, same rule, same leaf length, same final framing in both eras |
| Camera timing | The move began 0.3 s after the count passed 5.4 and was still moving through the 1970 mark (112.7 to 113.1) | One crane leaves the band with the first leaf and is settled 1.7 s later: 98.1 s in 1970 and 112.40 s in 2025, 0.44 s (13 frames) before the rule crosses the 1970 mark at 112.84 s. The crane keeps just ahead of the opening rule, so the tip stays in frame throughout |
| 5.4 mark on a phone | A thin pencil tick | A longer, heavier red crow's foot with a larger "5.4", plus the chip "1970 · 5.4 years" from 112.3 s, framed a little left of center in the final view |
| 9.5 reveal | Overlays cleared at 115.3, leaving about 0.8 s of reading | Nothing clears before the cut. The 9.5 card arrives at 114.5 and stays across the match cut until the crane starts, about 1.7 s of reading |
| Weight of slips and rule | Leaves eased open; slips slid in | Each leaf is flicked open, accelerates, hits its hinge stop (the click lands on the stop) and rebounds slightly. Each slip peels off the band, arcs and lands with a small flutter and slide |
| Match cut | Cut, then a crane started at once from a spline hold | The cut lands on the identical composition, holds 14 frames (0.45 s), then one continuous crane rises and backs away over the site |
| Stutter at 116.10 | The spline left its hold with a jerk | Gone. The crane now accelerates from rest over 1 s, and its aim turns at most 15° a second (58° a second before the fix; the aim point used to race away from a lens a foot off the rule) |
| 98.4 to 98.9 and 100.15 | Braking at a key during the 1970 move, then a second move | One move, settled at 98.1; the camera is still from there to 100.9 |
| Hidden jump at 95.4 and 110.55 | A small handheld drift stopped dead when the count shot took over the same framing (a 5 px jump) | The drift fades out over 0.9 s first |
| Blur and fly-through feel | Focus racked from the 1970 mark to the 9.5 tip during the reading | Focus travels with the crane and the aperture closes as it settles, so the mark and the tip are both sharp for the comparison and nothing racks while the figures are read. The crane is one 1.7 s move of about 3 ft |

## P2 · Architectural walkthrough (14.2 s)

| Note | R2 | R3 |
|---|---|---|
| Screen time | Crane to 119.9; 1981 walk 5.9 s; 2014 walk 3.0 s; aerial 4.3 s | Crane to 121.28 ("fifteen"); 1981 walk 4.5 s; 2014 walk 5.2 s, to 131.0 ("They've"); aerial 2.1 s |
| Change of house | Both frames on the same subfloor | The 1981 frame stands on plywood (pale veneer, long grain, patches, grade stamp), the 2014 frame on OSB. The cut on "to" lands at the same step in a visibly different, deeper house |
| Old boundary ahead of the camera | The footprint was snapped around and behind the lens | The back line of the 1981 footprint is snapped first, ahead of the walk; the hatch is drawn from that line forward. The camera walks over the old back line at about 129.2 s and on into the extra depth, then eases to a stop |
| Chalk clear of captions | The crayon "1981" passed under the captions | The crayon is written right of the walk line, clear of the caption block |
| 2025 footprint | Three orange lines only | The band between the 1981 line and the 2025 line is rubbed with orange chalk, so from the air the floor reads as nested tones: blue for 1981, orange for the rest of 2025, bare OSB for what 2014 had beyond it. The outline is still drawn to the Census figure, with no number on screen |
| Stray orange line 125.8 to 126.9 | An orange extension cord across the deck | The cord is black; orange appears only with the 2025 line |
| Head bob | A spline dolly with small speed surges | A constant 5.2 ft a second at eye height with no bob, easing to a stop over its last 2.2 s |

## P3 · Square-foot price and construction (13.8 s)

| Note | R2 | R3 |
|---|---|---|
| Approach 133.1 to 137.9 | A 4 s low glide from across the deck under heavy shallow focus | The cut lands above the framing square and settles onto it, in focus, by 134.5. From there the camera only creeps in a few inches until "38%" |
| Order of events | Square drawn at 137.6, tag at 138.8 | Square foot drawn at 134.65 to 135.9; the $112 tag lands at 136.8, 2.8 s before the strike |
| Strike and reveal | On "rose"; $155 and +38% on "nearly 38%" | Unchanged timing: strike on "rose" (139.62), $155 written by 140.44, the +38% card on "38%" |
| Pencil | Hovered over the square before drawing and lay down on its own afterward | Holds one natural writing angle and enters from out of frame each time it is used, as if from a hand just off screen: it draws, leaves, comes back to strike and write, and leaves low to the right clear of the card. It is never left hanging in the air |
| Wall raise | A small, blurred event in the background, 1.2 s | One continuous move from the bunk (time-lapse, 1 s) up and across to the next lot, now nearer and framed large. The 40 ft wall is walked up over 2.2 s, accelerating, and lands on "build," against two braces whose feet drag across the deck to their cleats. It flexes about 1 degree past plumb and settles, and a little sawdust lifts at the plate and the brace feet. In focus throughout |
| End grain and atmosphere | Uniform stud ends | Stud ends vary: boxed heart with drying checks, saw arcs, sap stain, green and red end paint; a looser bunk |
| Human traces | None | A white and a yellow hard hat, a coffee cup on the bunk, a used 5-gallon bucket (grey plastic, rolled lip, slurry stain), a framing nailer with its hose, dusty boot prints and sawdust. No figures |
| 133.0 and 137.9 | Aerial braked before the cut; slow blurred glide | The aerial is still moving at the cut; the camera at 137.9 is settled on the square. The file now opens on the square-foot shot; R2's began with a single frame of the aerial |

## Light, materials and overlays

- OSB redrawn as real strand board: pale straw strands two to seven inches long with a few dark bark strands (it read as orange streaks up close). Up close the orange chalk rub is a light dusting. The framing square is brushed steel; it was mirror-like enough to take on the deck's color from above.
- The 2025 kitchen sun was raised, so its window patch no longer washes out the slips.
- The 2025 ledger card is wider. In R2 its right edge clipped the last letter of "about $87,000 a year".
- Overlays: the slip legend has one fixed place; the ledger card is gone before the camera settles on the rule; at the match cut the 9.5 card, its badges and its credit carry across unchanged and leave together as the crane starts; the "1970 · 5.4 years" label fades over the cut, since the lumber carries no 1970 mark. Every qualifier and credit is kept.

## Checks on the rendered prototypes

- Camera paths dumped frame by frame from the modules: no move stops and restarts inside a shot, the match-cut crane turns at most 15° a second, and the camera is completely still from 98.13 s to the end of the 1970 count (100.9 s) and from 112.43 s to the match cut.
- Frame-to-frame change measured over every frame of the three files: the large changes are the intended cuts, and the smaller flags are caption page changes, the rule's leaves snapping open and the 9.5 card arriving. There is no camera stutter, including at 116.1 s.
- The match cut is still for 14 frames after 115.73 s; the frame-to-frame change then rises steadily as the crane accelerates.
- The encoded files measure -16.1 LUFS integrated with a true peak of -4.3 to -4.4 dBFS.

## Sound

Only the per-event levels in the two modules changed. The narration, the synthesizer and the mix code are the same, and the three cues the reviews named are the only ones raised by more than a couple of dB.

- Rule clicks: event level +6.4 dB, slip landings +1.6 dB. They are short, high transients that fall between syllables of the count.
- Chalk snaps: the knock is 5.0 dB louder and now has a low body under it.
- Wall landing: the low thud is 8.3 dB heavier, with a woody knock on top and a second, smaller thud 70 ms later for the second brace.

Measured on the prototype mixes (integrated loudness by EBU R128; effects measured on the mix minus the narration):

| Passage | Narration alone | Mix R2 | Mix R3 | True peak R3 |
|---|---|---|---|---|
| P1, 1970 count | -15.8 LUFS | -15.8 LUFS | -15.8 LUFS | -4.4 dBFS |
| P1, 2025 count and cut | -16.1 LUFS | -16.2 LUFS | -16.2 LUFS | -4.5 dBFS |
| P2 | -16.0 LUFS | -16.1 LUFS | -16.1 LUFS | -4.4 dBFS |
| P3 | -16.0 LUFS | -16.0 LUFS | -16.0 LUFS | -4.4 dBFS |

| Cue | Effect peak R2 | Effect peak R3 |
|---|---|---|
| Rule clicks, 1970 count | -33.1 dBFS | -28.5 dBFS |
| Rule clicks, 2025 count | -32.2 dBFS | -28.6 dBFS |
| Chalk snaps | -32.0 dBFS | -27.7 dBFS |
| Wall landing | -29.0 dBFS | -22.3 dBFS |

The effects do not move the integrated loudness, nothing clips, and the true peak is still set by the voice. The loudest effect, the wall landing, is about 18 dB under the voice measured over 50 ms windows (-31.7 against -14.0 dBFS), so it is felt as weight without covering "build,".

## Outside the prototypes

A naming clash in LAY2 made the land shot's paint marks appear complete on the first frame of that shot instead of being sprayed on "land" as designed. It is fixed; it affects only 147.3 s onward, which is not in these prototypes.

## Not done at this gate

No full sequence renders, no Act 1 assembly (task #98 pending), no change to the delivery pipeline, no review pre-release. WIN.js, LAY.js, rule.js, masters and backups are untouched.
