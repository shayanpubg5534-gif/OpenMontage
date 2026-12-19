# Phase 7D: revised production plan for approval

Episode 006, "Why Buying a House in America Got So Hard". Locked Revision 5.1 narration (967.26 s), unchanged.
This is a plan and a set of tests. Full production has not started.

Files in this folder:

- `plan/shots.py`: the shot list for all 17 sequences, 71 shots, every time anchored to a word of the locked narration.
- `plan/build_plan.py`: turns it into `plan/scene_plan.json` (direction 2) and `plan/shot_table.md`.
- `plan/scene_plan_check.txt` and `plan/pacing_check.txt`: validator output. `plan/pacing/pacing_strip.png` is the load chart.
- `anim/T1o.js`: the photograph-first opening test (the 7C `T1.js` is untouched). `anim/sfx7d.py` builds its sound with the 7C synthesizer.
- `storyboard/sb_t4.py`: drafts frames A, B and C of the revised T4.

Review media (private renders repo, `ep006-housing/phase7d/`):

- `compare/T1_opening_7C_then_7D.mp4`: the first 10 s of 7C, then the same 10 s photograph first, full size, with sound.
- `compare/T1_opening_7C_vs_7D_side_by_side.mp4` and `compare/T1_pair_*.png`: the same comparison side by side and as paired stills.
- `renders/T1o/T1o_7D_opening.mp4`: the 10 s test at 2560×1440.
- `storyboard/T4_7D_storyboard_sheet.png` and the single frames: the restructured T4.

## 1. Your ten points

1. **Approved direction.** The plan keeps the subdivision plat for T4, the hybrid documentary approach and selective archival records. Archival records appear in A, B, D, F, G, I, M, P and Q, each tied to the sentence it supports. None of them is stock footage. Records that are not cleared yet carry a fallback that needs no new asset (section 5).
2. **T1 opening.** I built and rendered it (section 2). I recommend the photograph-first opening.
3. **T4 variety.** T4 becomes eight shots that change perspective and scale: a rise from one lot to the plat, a raking street-level view, a low macro past staked empty lots, an overhead, a boxed detail, a decade comparison, the competition card and the title block. No archival material or mechanisms were added (section 3).
4. **The 16 households.** No dot moves anywhere. Sixteen dots stay unmatched, bracketed "16 per 100 · no new home to match", with the support line "the ratio shows no household's outcome". Competition is a card ("more buyers and renters for each home"), and price pressure is a dashed arrow labeled "possible effect · not measured here". Frame C in the storyboard shows it.
5. **J, K and the investors.** J carries the walls on the brochure and flyer. It uses neither the rule nor the drafting table. K moves to a phone screen in the 2025 kitchen, and the drawing set is dropped. The folding rule appears only in A, B, D and Q. P replaces the 100-home grid with area squares that change their denominator: rentals, then Atlanta's rentals, then six metros, then all single-family homes, where the same block becomes 3% or less.
6. **Reading time.** Every key label now meets the pacing tool's reading minimum except one, where it is short by 0.2 s (section 4). Qualifications live on objects: the rate-series caution is the flyer's asterisked fine print, "inferred" is a dashed line, the Census release figures are cards on the plat, and "no national measure" is a set of dimension strings left empty.
7. **§3H.** Each sequence has its own world and job (section 6). The drafting register now belongs to N alone. The brochure and flyer, the thesis motif, return only where the narration returns to the two walls (C, J, M, Q).
8. **Ambition.** The discoveries are built into the pictures. A window keeps turning seasons while the sill stays still ("if nothing else changed"). A house is laid out at full size in string. The 1981 brochure turns into a 2025 flyer on "reversed". The blank tag on the twin door from C is written in M. In P the squares grow and the same block shrinks to 3%. In Q the red mark slides away as the rule reaches for it ("They didn't."). None of these borrows Episode 005's devices.
9. **Plan and pacing.** The plan is complete and validated, and pacing was rechecked. Six shots are kept as rendered and seven are kept with listed fixes, so satisfactory material is not rendered again.
10. **Preservation.** No earlier file was changed. Phase 7D work is new files in new folders. The narration, thumbnails, pinned engines (three r0.186.1, HyperFrames 0.9.88, Kokoro bm_george 0.95, Whisper small.en), Episode 005 and PR #7 are untouched. Nothing was bought, and no paid service, credit or new host was used.

## 2. T1: photograph first (recommended)

The 7C opening starts on the folding rule with "9.5 years" written at 1.2 s, then cuts to the Springville photograph at about 2 s. The 7D test opens on the photograph itself: a porch fills the frame, and the camera pulls back to the whole street under the Wasatch range while the narrator says "Nine and a half years. Not to pay off a house." On "Just", the photograph becomes the print on the 2025 counter without a cut. The camera keeps moving, craning back and down to the rule. The last two leaves click open on "save" and "down", and "9.5 years" appears beside the red mark at about 5.9 s. From "That's a model" on, the shot is the 7C build, unchanged.

Why it is stronger: the first image is a real place, the words "pay off a house" fall on houses, and the move from the house to the jar to the rule follows the sentence. The 7C handoff also showed a faint doubled image of the print while the camera moved (pair still at 4.9 s). The 7D version holds the match for a third of a second and has no doubling.

The cost: "9.5 years" is written on screen at 5.9 s instead of 1.2 s. It is heard at 0.1 s in both versions.

Fixes before production:

- In the last 7D framing (pair still at 6.8 s) the jar label is cropped to "WN PAYMENT". The final camera key moves about 0.4 units left so the whole label and the mark read together.
- "9.5 years" is on screen for 1.0 s before the cut. The pacing tool asks for 1.2 s. It is the only reading-time shortfall left in the plan, and the number is spoken twice in the first 7 s, so I would keep the cut on the pause.

## 3. T4: from one drawing to a passage (648.2 to 720.5 s)

The storyboard sheet shows each step.

| shot | narration | picture |
|---|---|---|
| n0 | "Why did prices pull away…" | The full-size layout from E with its three numbered plates. On "thinner evidence" the camera rises until the lot is one lot of the plat. |
| n1 | 2005, 1.7 million | Eye-level raking view along the 2005 street as homes are stamped. Census card "Dec. 2005: 1,714,300" held 2.5 s. |
| n2 | 2011, 430,000 | Low macro on the 2011 street: the last stamped house, then orange stakes on lots never built. The 2011 label stays into n3. |
| n3 | 2025, 45% below | Rise to the overhead (7C render): the three phases make the shape of the bust. |
| n4 | 84 per 100 | Descend into Detail A: 100 households, 84 homes tied one to one, 16 bracketed and left in place. |
| n5 | "the lowest of any decade" | Four more decade rows draw in: 98, 118, 117, 122. Only the 2010s stop short. This replaces the printed schedule table. |
| n6 | "more buyers and renters compete" | The competition card and the dashed price arrow, both labeled as possibility. |
| n7 | "a pointer, not a shortage count" | Title block (7C render with the framing fix); the two "leaves out" notes are merged into one line. |

n1 and n2 are camera tests on the 7C build, sampled at 668.5 s and 676 s, so their captions belong to those moments. n4 to n6 are drafted stills of a drawing that will be built inside the plat sheet.

## 4. Validation and pacing

`kit.scene_plan`: passes, 71 shots, no errors. One warning: four consecutive "diagram" shots in N (n4 to n7). I accept it because they are one boxed detail seen at different depths.

`kit.pacing`: 6 high and 86 medium findings (the first pass had 14 high). All six highs are cognitive-load windows, where captions, labels and new elements together exceed the tool's budget:

| window | cause | decision |
|---|---|---|
| 0 to 37 s | A and B: the required model disclosure, then three compositions in 10 s (1970, Heritage 1982, the 1981 desk) | Kept. The disclosures are required, and this passage was approved in 7C. I already merged the duplicate MODEL label and shortened the photo credits. |
| 39 to 73 s | C: the brochure, the steps and the title | Watch in the render. The title sits in the narration pause, so nothing competes with speech. |
| 687 to 719 s | N: the ratio, the decades and the qualification | Kept by choice, because your note 4 asks for the qualification on screen. Labels are already merged or shortened, and they arrive one at a time on their words. |
| 730 to 750 s | O: break-even line, "on hold", then the zoning lot | Stagger in the build. "illustration" becomes a corner badge, not a label. |
| 935 to 952 s | Q: the mark slides away, then the stubs and tags | Kept. The ending's two compositions are the payoff. |

The pacing tool counts every label as new load, even when it names something already drawn. I will run `kit.pacing film` on each rendered sequence, which measures the actual picture, and fix anything still over budget there.

Of the medium findings, 59 are smaller load windows, 20 are gaps of 6 to 14 s where the plan lists no new development (most are camera moves or drawn builds I have not itemized; each will be checked against the render), 4 are composition counts, 2 concern the hook (one development every 1.8 s in the first 7 s, slightly denser than the target), and 1 is the 9.5 years reading time.

## 5. Remaining production risks

- **E, the house at full size.** This is the most ambitious new world: string lines, batter boards and a graded pad in daylight, with a camera at human height. If the first test frames look like a toy, the fallback is a drafted floor plan at true scale, which keeps the same story beats.
- **Archival records not yet cleared**, each with a fallback that needs no new asset:
  - an inflation-era photograph for G (fallback: the shading alone);
  - a 1979 photograph of Paul Volcker (fallback: the Federal Reserve's October 6, 1979 announcement, a public federal document);
  - a 1970 federal film shot for D's window (fallback: the animated window);
  - a 1970s Census regions map for M (fallback: a clean period-style map, labeled as an illustration);
  - a foreclosure-era photograph or film for P (fallback: the GAO text);
  - the Statutes at Large pages for I, and the GAO report cover.

  Some of these may need new hosts (for example the Federal Reserve's site or govinfo.gov). I will ask before using any new host. The NARA API key is still pending on your side.
- **K's phone screen.** It must read as a neutral editorial chart, with no brand or app styling. The risk is that it looks like a real product UI.
- **The brochure and flyer.** They are original illustrations in a period print style, labeled as illustrations. They must never be mistaken for real lender documents. Each carries an "illustration" badge, and no real lender's name or logo appears.
- **Render time.** Production uses this container only, with no paid services. About 27,000 of the film's 29,000 frames are new. At the 7C rates of 0.5 to 7.8 s per frame with 4 renders at once, that is roughly 6 to 15 hours of rendering, plus the motion audit.
- **What must be rendered again after approval:**
  - T1 a1 and a2, the 7.15 s photograph-first opening, with the jar-label framing fix;
  - B's two small fixes (card timing and the bracket hold);
  - T4's n0 to n2 and n4 to n6.

  The rest of the 7C T1 and T4 renders and T7 (F) are kept as they are.

## 6. Sequence direction and repetition

| seq | time (s) | world | job | devices it owns |
|---|---|---|---|---|
| A | 0 to 19 | Springville photograph → 2025 kitchen | the number, then what the model assumes | the folding rule; disclosures printed on it |
| B | 19 to 48 | 1970 kitchen, Heritage 1982, 1981 desk | same model for 1970 and 1981 | time front, rate board, price tag |
| C | 48 to 63.5 | a 1981 lender brochure | the barrier moved from payment to entry | the duplex, its steps and payment band; a blank tag on the twin door |
| D | 63.5 to 116 | a renter's window | what the clock is and is not | seasons outside, still objects on the sill |
| E | 116 to 170.6 | a house laid out at full size | not the same house; three causes | string lines, stake tag, three plates |
| F | 170.6 to 203 | T7 photographs and time cards (built) | one paycheck or two | time cards |
| G | 203 to 275 | a printed 1970 to 1990 timeline | the money was the expensive part | record pins, lag bracket |
| H | 275 to 329 | wall and phone calendars | payment share by year | shaded months |
| I | 329 to 340.6 | Statutes at Large | who could buy was not equal | documents only |
| J | 340.6 to 387 | brochure → flyer | two walls; the reversal | the print changes era on "reversed"; fine print |
| K | 387 to 472 | the phone in the 2025 kitchen | the 2020s swing | screen charts, calculator |
| L | 472 to 551 | mortgage distribution chart | lock-in, measured and inferred | solid and dashed lines; distances to 2020 |
| M | 551 to 648 | time cards, the brochure door, a Census map | earners, age, region | the twin door's tag answered |
| N | 648 to 720.5 | the subdivision plat | building and the household ratio | drafting register (only here) |
| O | 720.5 to 759 | the lot at full size | costs, land, zoning | slack strings, empty dimensions |
| P | 759 to 862 | GAO documents and area squares | investors in proportion | the changing denominator |
| Q | 862 to 970 | the 2025 counter, prints, two photographs | the barrier moved; prices did not wait | three rules; the mark slides away |

Reused devices and why they come back:

| device | appears in | why |
|---|---|---|
| folding rule | A, B, D, Q | the clock itself, only when the narration reads the clock |
| price tag | B, E, G, K, M, P | its one job: price in years of household income |
| calendars | H, K (screen), M, Q | payment share |
| time cards | F, M | pay per earner |
| brochure and flyer | C, J, M, Q | the two-walls thesis |
| full-size layout | E, N (start), O | the three causes and the plates |
| plat drawing | N | the national scale, once |
