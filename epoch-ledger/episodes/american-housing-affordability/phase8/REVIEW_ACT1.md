# Phase 8, act 1: review reel and quality report

Episode 006, "Why Buying a House in America Got So Hard". Act 1 runs from 0 to 220.57 s of the locked Revision 5.1
narration (sequences A to G, up to the cut before chapter 2). The narration track is unchanged.

Review media (private renders repo, `ep006-housing/phase8/`):

- `ACT1/ACT1_review.mp4`: the continuous act at 2560×1440, 30 fps, H.264 crf 16, AAC 48 kHz, with sound. Split into
  95 MB parts; rejoin with `cat ACT1_review.mp4.part* > ACT1_review.mp4` and check against `SHA256SUMS`.
- `qc/ACT1/`: motion audit, contact strips per shot, phone-size sheets, loudness, probe.

Code (this folder): `plan/` (the corrected plan), `anim/KD.js` (A, B, F3, G1), `anim/brochure.js` and `anim/BRO.js` (C),
`anim/WIN.js` (D), `anim/LAY.js` (E); T7 (F) is the Phase 7B render, kept and trimmed. `anim/sfx8.py` builds the act's
sound, `anim/finish8.sh` joins it and `anim/qc8.py` audits it.

## 1. What the act does

The act has six worlds, each chosen for what its passage has to explain.

- A, cold open (0 to 19.1 s). Carol M. Highsmith's 2022 photograph of a new street in Springville, Utah fills the frame.
  On "Nine" the figure 9.5 years rises over it with its qualifier ("MODEL · years of saving for a down payment, 2025")
  and stays readable for about seven seconds while the narration finishes the sentence. The photograph then settles into
  a print on a kitchen counter beside a down-payment jar, and the figure travels down to the folding rule's tenth leaf,
  where it becomes the rule's reading. The rule then lays out its assumptions one at a time: a model and not real
  savings, one leaf per year, 10% of median household income, a goal of 20% down on the median new home.
- B, the 1970 and 1981 comparisons (19.1 to 48.6 s). The rule folds back to 5.4 years for 1970 over a 1973 DOCUMERICA
  photograph. John Margolies's 1982 photograph of a lender's sign carries the cut to the 1981 loan desk, where the payment
  card (41% of household income, labeled illustration) sits beside the rate board as it flips to 14%. The 1981 price tag
  reads 3.6 years of income and the rule opens to 7.2 years, more than two years sooner than 2025.
- C, the brochure (48.6 to 63.2 s). The camera pushes down from the desk into a 1981 builder's brochure, an original
  two-ink print illustration with no real lender imitated. The payment ribbon over the roofs thins, the left-hand unit is
  raised one riser at a time until six steps stand between the street and its door ("the money it takes to get in"), and
  the right-hand door's two steps never change. The title is set over the whole sheet. This brochure is the object that
  later becomes the flyer in J, M and Q.
- D, the renter's window (63.2 to 115.7 s). The down-payment clock is defined on a windowsill: the rule, a listing
  sheet, a savings envelope whose interest line reads 0.00, and two pay statements that slide together under one band
  for "everyone combined". Everything the model holds still lies on the sill, and everything it ignores happens outside
  the glass, where the seasons turn. The view runs back to 1970 (the DOCUMERICA photograph, with its real date) and
  forward to 2025 (the Springville photograph) while the Census figures are stamped onto the sheet as they are spoken.
- E, the house at full size (115.7 to 170.4 s). A graded building pad at dawn, with batter boards and mason's lines,
  1 foot of string to 1 foot. Yellow lines enclose the 1981 home's 1,560 square feet on one level and its floor area
  fills in as the narration lands. Pink lines slide out along the same boards to over 2,500 square feet for 2014, and
  the camera comes down to eye height inside the strings so the difference is felt as a room is felt. The pink lines
  ease inward a little for "shrinking since". On "rose" a single square foot is staked in orange at the center and its
  tag drops onto it (+38% price per square foot, 2020 to 2025). A crane up over the lot finds the three causes in place
  (a lumber delivery, the lot pins and boundary line, the street and its sign), and the camera ends on the front stake,
  where the price tag reads 2.7 years of income for 1970 and turns over to 4.8 for 2025.
- F and G, one paycheck and two (170.4 to 220.6 s). The Phase 7B paycheck sequence, trimmed and unchanged: a 1971
  photograph and time card (5.2 to 11.5 years), a 1974 photograph and card (8.8 to nearly 14). The act returns to the
  2025 kitchen for "It has two", then to the 1981 loan desk, where the 2025 tag is laid beside the 1981 one and the card
  carries both years (3.6 and 4.8) before the cut to chapter 2.

## 2. Your twelve points

1. Photograph-first opening. Done as described in A: 9.5 years appears large over the Springville photograph on the
   word "Nine", with "MODEL" and a plain description of the measure beneath it, and is on screen from 0.4 s to 7.5 s.
   The transition into the folding rule is kept: the figure moves down onto the rule rather than cutting away. The jar
   label reads whole ("DOWN PAYMENT"), and the 1970 card arrives on "same" so it is no longer read together with 5.4.
2. Decades statement. The plan now says the 2010s had the lowest ratio of the five decades shown (84) and that the
   1970s were also slightly below 100 (98). The on-screen label for that shot is "2010s: 84, lowest of five decades ·
   1970s: 98", and the animation draws the 1970s row stopping just short of 100. This passage is in chapter 5, so it is
   corrected in the plan and will be built with that act. The narration line is discussed in section 5.
3. "16 fewer completions per 100 households added" is the label in the plan, and the shot's picture note says the
   marks are a count and stand for no particular household. Measured data, the arithmetic comparison and possible
   consequences stay on separate labels. Also chapter 5, so planned here and built later.
4. J, K and the investor denominator comparison are in later acts and are unchanged from the approved plan. In this act
   the folding rule appears only where the narration is about the saving model (A, B, D), and no drafting graphics are
   used.
5. Of the four sequences you named, two are in this act. The string layout (E) is built at full scale as described
   above. The brochure (C) is established here as a physical print with its own logic, so that its change into the
   flyer later reads as the same object changing. The mortgage lock-in explanation and the final payoff come in later
   acts.
6. Five authentic photographs, each tied to a line of narration: Highsmith 2022 (the street the 9.5 years is about),
   DOCUMERICA 1973 (1970 in the model), Margolies 1982 (the lender in 1981), and the 1971 and 1974 photographs in F
   (working lives on one paycheck, tagged illustrative). There is no stock footage, and no archival image stands in for
   a year it was not taken in.
7. Pacing. Two of the six high findings fall in this act: 0 to 37 s (the opening disclosures, then 1970, the 1982
   photograph and the 1981 desk) and 39 to 73 s (the 1981 comparison, the brochure and the title). I staged both so
   that each label arrives on the word it names and leaves before the next one needs the space: the 1970 card now comes
   in on "same", ahead of the 5.4 reading; the brochure's labels print one at a time and clear while the camera moves;
   and the title sits in the narration pause. No qualifier was removed. Measured on the rendered film, neither window is high any more (section 3). The other four highs are in
   later acts and will be handled there.
8. Development within long shots. Every long shot has a change in the picture tied to the narration (see A to E).
   The motion audit's dead-time passages are listed in section 3.
9. The act is one continuous 220.6 s reel at 2560×1440, 30 fps, on the locked Revision 5.1 narration. No narration
   was changed.
10. The rendered act was reviewed twice and fixed between renders. Section 3 lists what was found and fixed.
11. Earlier versions, approved thumbnails, Episode 005, the pinned engines and PR #7 are untouched. Rendering was
   chunked and resumable, the reel is backed up with checksums to the private renders repo, and no paid service was used.
12. Delivered with this report. Production stops here until you approve the act.

## 3. Measured on the rendered act

Final reel, joined from stream-copied chunks and checked after the last re-render:

| check | result |
|---|---|
| picture | 6,617 frames, 220.57 s, 2560×1440, 30 fps, H.264 crf 16 |
| sound | AAC 48 kHz; −16.2 LUFS integrated, loudness range 1.6 LU, true peak −4.2 dBFS |
| still share (motion audit) | 0.21, down from 0.27 on the first render |
| dead time over 1 s | 2 passages (1.67 s and 1.07 s, both in E2), down from 6 |
| pop-ins over 1% of frame | 2, both at 23.9 to 24.3 s (see section 4); the other 212 are small ambient changes such as leaves, snow and flags |
| pacing measured on the film | no high findings; 5 medium. 32 picture changes, 1.5 per 10 s, median hold 4.1 s |
| phone-size reading | 39 frames at the key texts, read at phone size: all legible |

The longest hold the film tool reports (55.3 s) is the string layout, which runs as one continuous world from the
first board to the price tag. Inside it the picture changes on every figure: lines run, the area fills, the lines move
out and back, the square foot is staked, the camera cranes to the three causes and the tag turns.

What the reviews of the rendered act and its frames found, fixed before delivery:

- The 2014 lines appeared all at once at 127.1 s. They now fade in as they slide outward.
- The 1981 rectangle sat still for about three seconds after the lines were run. Its floor area now fills across the
  pad while the figure is spoken.
- The square-foot tag appeared without motion at 140.1 s. It now drops onto the stakes on "rose", with its sound.
- The brochure held for 2.4 s with nothing happening (58.2 to 60.6 s). The camera now pushes in to the right-hand
  door while the narration names it.
- The brochure's "money to get in" label was cut off by the frame during that push. It now fades out during the push
  and comes back under the title.
- At 170.2 s the price tag was cut off at the right edge. The final framing was moved.
- "labour" on the first cause card is now "labor".
- In the closing desk shot the 2025 figure was hard to read on the tag at phone size. The card now carries
  "2025 · 4.8 years" as well.

## 4. Remaining weaknesses

- Two short holds remain inside sequence E (131.8 to 133.5 s and 138.5 to 139.6 s). The camera is moving and the lines are drawn, but nothing new
  arrives in those moments.
- The lumber delivery in E3 reads as a stack of crates at phone size more than as framing lumber.
- In the window sequence the archival credit wraps onto two lines ("Library of / Congress") at one moment.
- At 23.9 and 24.3 s a shadow refreshes on the rule (a subpixel change; the audit counts 2.4% and 1.1% of the frame).
  It is visible only if you look for it.
- The pacing tool's plan-based estimate still flags 0 to 37 s and 39 to 73 s as dense. These are the opening and the
  1981 comparison, where every figure has its qualifier and the narration is fast. Measured on the film itself, the
  densest stretch is 1.8 times the comfortable rate of picture changes (46 to 68 s, the brochure), which the tool rates
  medium. I kept the qualifiers rather than cut information to meet the number.
- The tool's medium note that "9.5 years" is readable for only 1.0 s refers to its second appearance on the rule; the
  first, over the photograph, is on screen for about 7 s.

## 5. Narration note (no change made)

Chapter 5 (c5_03.2, 687.8 s, outside this act) says the 2010s were "the lowest of any decade since the 1970s". With the
1970s at 98 and the 2010s at 84, this is accurate if "since the 1970s" includes the 1970s, which is how the plan's label
now reads ("2010s: 84, lowest of five decades · 1970s: 98"). A listener could also hear "since the 1970s" as "the 1970s
were lower", which they were not. The label settles it on screen. If you want the spoken line to carry it alone, one
option is "the lowest of the five decades since 1970". I have not changed the locked track and will not without your
approval.
