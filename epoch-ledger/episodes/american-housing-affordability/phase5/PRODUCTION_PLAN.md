# Episode 006 production plan (Phase 5, for approval)

"Why Buying a House in America Got So Hard". Planning only: no narration audio, no animation, no renders.

| File | What it holds |
|---|---|
| `../phase4_final/NARRATION_CLEAN.md` | Final narration (Revision 5), 1,994 words, estimate 17:05–17:14 |
| `../treatment.md` (from `../treatment.json`) | Thesis, arc, worlds, motifs, signature, 13 sequences with concepts considered |
| `STORYBOARD.md` | 18 scenes and 99 shots aligned to the narration, each scene with its six §3F choices |
| `scene_plan.json` | The same plan in kit form (`"direction": 2`), with 343 timed events and 192 on-screen text items |
| `checks.json`, `pacing_report.json` | Builder checks and the `kit.pacing` report |
| `build_treatment.py`, `build_storyboard.py`, `sb_*.py`, `timing.py` | Sources; rerun to regenerate everything above |

Shot times are estimates from the narration calibration (125.9 wpm, 0.55 s per sentence, 2.5 s per chapter break). After narration is generated, every shot is re-keyed to its cue word from Whisper.

## 1. Execution plans for the six key sequences

### 1.1 Cold open (0:00–1:14, S01–S04)

Story: 9.5 years in the first three seconds, the model disclosed on the object, 1970 and 1981 in the same frame position, then the thesis as a rack focus to the door.

- **Hook, 0:00–0:10.** The hourglass flips on "years" and 9.5 lands in gold (the only gold in the sequence). On "Not to pay off a house" a hand pushes a mortgage statement off the counter. A pull back on "down payment" reveals the jar.
- **Disclosure, 0:10–0:23.** The hourglass's paper tag prints "Model · not real savings", then "10% of household income a year", then "20% down · median new home · 2025", each on the words that say it. A pay slip is torn into tenths and one strip goes into the jar. The caveat is part of the action, so the film never stops for a caveat card.
- **1970, 0:23.** The counter time-slip (§3 below) turns the kitchen into 1970 with the camera locked: a shorter hourglass and 5.4 years in ink. The light comes from the opposite side, which says "another time" before any label does.
- **1981, 0:28–0:53.** A second slip turns the counter edge into a savings-and-loan desk. A heavy coupon book lands; the buyer leans back from it; the split-flap board clacks to 14%+. "But the house itself…" gets its own insert: a price tag reading 3.6 years of income. Then two glasses (7.2 and a ghost 9.5) show "2+ years sooner".
- **Thesis, 0:53–1:14.** On the slip back to 2025 the coupon book shrinks to a phone bill. A rack focus moves to the front door, and "the money to get in" writes on its panel. The two lanyards are planted, never pointed at, and the title resolves on the door.
- **Build.** One scene3d apartment set rendered as three cached depth plates (`kit/plates.py`, `kit/depth.py`). The 1970 and 1981 dressings are separate plates in the same camera, and the hand acting uses Open Peeps. New component: the **hourglass**: glass, deterministic sand stream, printable paper tag.
- **Guardrails.** The Model badge stays on every glass. The 1970 and 1981 rooms carry the Illustration badge and no brands. The 1981 payment bar is labelled as a share of household income (illustration).

### 1.2 The down-payment clocks (1:14–4:08, S05 and S07; recurring)

- **One instrument, three forms.**
  - The **hourglass** carries feeling: cold open, single-paycheck glasses, two-earner glasses, ending.
  - The **calendar of years** carries the arithmetic: ten columns of year-cells, one cell per year of saving a tenth of income.
  - **Envelope stacks** carry "years of income" (price ÷ income), which is a measured ratio, not a clock.
- **Rules (S05).** The definition happens on the two kitchen walls seen square-on, with each half keeping its era's light. Rules arrive as pinned cards: what-if, household income combined, no interest, prices and pay held still.
- **One definition per glass.** Household, a man's full-time pay, a woman's full-time pay, two earners and one earner each get their own glass or stack, never a shared axis. This keeps household income, individual earnings and households by number of earners apart, as the script does.
- **Figures.** Every figure comes from one `kit/finstate.Ledger` per sequence, fed from `research/data/derived/`. Examples: 1970 $23,400 and $8,734; 2025 $417,400 and $87,460; 5.36 shown as 5.4 and 9.54 as 9.5.
- **Payoff.** "It has two" is one continuous move: a lanyard lifted off its hook, the camera following the hand down to two stubs laid side by side.

### 1.3 The two walls (6:20–6:53, S10; returns in S11 and S18)

- **Set.** A real 3D front walk (scene3d) in overcast "diagram light": a low garden wall with a gate (getting in) and a wall across the porch with a mail slot (staying in).
- **Comparison rule.** Each wall carries a chalk line at its own 1981 height. The film only ever compares a wall with its own chalk line, and never lines the two walls up side by side.
- **Corner tag throughout:** "Concept · not to scale · each wall compared only with itself".
- **Action.** A crane over the gate wall reveals both walls. A buyer couple steps over the low 1981 gate wall and stops at the tall porch wall. On "reversed", a locked time-lapse shows a mason (Open Peeps, hard hat, the crouched-worker rig) lifting courses off the porch wall onto the gate wall.
- **Returns.**
  - S11: the porch wall comes down in spring light (2020), then is relaid (2022).
  - S18: at golden hour, the porch wall stands below its chalk line and the gate wall above it.
- **The series-break caution** is a separate standalone chart with a visible 2019 seam, so it never mixes with the metaphor.
- **New component:** brick walls with course-level time-lapse, chalk lines and plaques.

### 1.4 Mortgage lock-in (8:25–9:52, S12)

- **The street as an icon array.** A cul-de-sac of 30 houses at dusk, the film's only low-light exterior, chosen because lit porches make "staying put" readable.
  - Each house stands for about 1/30 of outstanding mortgages, and the legend says so.
  - Mailbox flags carry rate bands in a colour-blind-safe set with patterns: teal solid under 4%, sand striped 4–6%, coral dotted 6% and over.
  - Counts come from FHFA NMDB via the Ledger:
    - end of 2021: 64.2% under 4% (19 houses);
    - mid-2026: 49.1% (15 houses);
    - 6% and over: 7.8% (2 houses) rising to 22.5% (7 houses), rounded to whole houses.
- **Human beat.** An owner lifts a for-sale sign, looks at the teal flag and leans the sign back against the wall. A slip on the railing shows "same balance: 3% vs 6%", labelled Model.
- **Measured vs inferred.** The deadbolt turning names "lock-in". Back in the overview, for-sale signs hover as a translucent layer labelled "Inferred · not measured", while the flags are solid and labelled "measured: the rate gap". The two evidence classes look different, as the narration says.
- **What it would take.** Three separate brass dials say "or", not "and": rate about 3%, prices −31%, pay +46%. The header reads "median full-time worker · 2020 share". A NOT A FORECAST stamp follows.
- **New component:** the rate-flag mailbox icon array (built on `kit/motion.py` iso tools).

### 1.5 The construction time-lapse (11:39–12:57, S15)

- **Locked camera.** One lot, one tripod: the film's only fully locked-off camera, so only time moves. The neighbour houses and street trees are the reference.
- **Three years, three plates.** Cached plates per year, with live foreground for workers, weeds and the sign.
  - 2005: hard summer noon; a framing crew raises a wall.
  - 2011: low overcast; the crew walks off, the frame is gone, weeds rise, a faded "lots available" sign.
  - 2025: clear spring morning; a half-built frame in house wrap; the same carpenter returns.
- **Counters.** A permit board on a post carries the national figures (Census NRC single-family starts): 1.72 million (2005), 431,000 (2011, −75%), 940,000 (2025, still −45%).
- **The opening stakes.** "No single cause" is five survey stakes in the empty lot (building pace, building costs, land and zoning, lock-in, investors), with nothing ranked.
- **The site-trailer whiteboard.**
  - It carries the decade ratio: 84 homes completed per 100 households added in the 2010s.
  - It carries a three-box diagram of the competition mechanism, with no numbers.
  - A stamp reads "a pointer, not a shortage count", with the two exclusions written underneath.
- **S16 follows the carpenter** to the lumber yard (materials +42%, measured, BLS PPI) and then to the planning counter (land and zoning, stamped NO NATIONAL MEASURE). The stakes are tagged "measured" or "not sized".

### 1.6 The ending (15:26–17:13, S18)

- **Bookend.** The opening apartment in the evening: warm amber against blue dusk, the complement of the cool morning open, so warm light here has a reason.
- **Recap and monthly cost.**
  - Three glasses (5.4, 7.2, 9.5) stand on the counter.
  - The renter opens the door a hand's width.
  - Four envelopes fan out (principal, interest, property tax, insurance) under "≈ $2,500 a month", labelled Estimate with the AHS 2023 method line.
  - An income bar fills to 35%, "before repairs, utilities, fees".
- **The barrier moved.** One crane on the two walls at golden hour, then a single figure holding one envelope stopped at the tall gate wall.
- **The signature, "the hourglass in the doorway".** A symmetrical hallway with the hourglass in the foreground and the door at the vanishing point.
  - On "prices wait for you" nothing moves but the sand.
  - On "They didn't." the door slides back down a lengthening hallway while the camera stays locked (new component: receding-door set extension).
  - In the same take, two ribbons unroll along the floor: income ×10 stops short; the median new home ×18 runs to the door.
  - The last line lands on "5.4 → 9.5 years" with the door still open a crack.
- **End screen.** 12 s over the warm hallway wall: kit end screen, no logo, with a sources line.

## 2. Retention visual strategy

### First 30 seconds

| Time | Development | Why it holds |
|---|---|---|
| 0:00 | Hourglass flips; 9.5 years | A number and an action in frame 1 |
| 0:03 | Mortgage statement pushed away | A visual "not this" sharpens the question |
| 0:06 | Pull back to the jar | Names the goal in the world |
| 0:10 | Tag prints "Model · not real savings" | Honesty early builds trust; the tag is in motion |
| 0:13 | "10% of household income" prints | One rule per beat |
| 0:16 | Pay slip torn into tenths, one strip in the jar | The arithmetic as a hand action |
| 0:20 | Tag completes: 20% down · median new home · 2025 | All assumptions visible |
| 0:23 | Counter time-slip to 1970; 5.4 | A new world at the same frame position: instant comparison |
| 0:28 | Time-slip to 1981; coupon book lands | Third era, and the surprise starts |

The checker reports one development every 2.0 s across the hook, at the dense edge of the 2–4 s target. That is deliberate for the first 30 s; from 0:30 each beat gets more room.

### 1:15–4:12 (the definition stretch)

This is the stretch most at risk: definitions and numbers, and no conflict yet. The plan keeps it moving with places, actions and open loops rather than faster cuts.

- **Four worlds in under three minutes,** each with a reason:
  - the kitchen walls (rules, 1:14);
  - the drafting room (fairness check, 2:14);
  - the payroll window (one paycheck, 3:01);
  - the 1981 desk (bridge to rates, 3:53).
- **A visible development about every 3–6 s** throughout:
  - a stamp at 1:18;
  - rule cards at 1:28 and 1:33;
  - price tags at 1:40 and 1:59;
  - calendars filling at 1:51 and 2:10;
  - plans drawing at 2:20 and 2:29;
  - overlays at 2:40;
  - envelope stacks at 3:01;
  - glasses filling at 3:18 and 3:29.
- **Open loops:**
  - The overlay tabs at 2:53 promise chapters 3 and 5.
  - The lanyards planted at 1:04 pay off at 3:51 ("It has two").
  - The 1981 price tag at 3:53 flips to reveal 14% at 4:11.
- **One new human action per minute:** the homemaker pins a price; the architect lays acetate; the clerk slides an envelope; the worker reads his stub; the renter lifts a lanyard.
- **No standalone chart until 6:41.** Everything before it is an object in a place, which suits phones and keeps the first charts for when they are needed.

### Later chapters

- Every chapter opens through a **chapter door** in its own world.
- Most chapters open on a human action: the mason at 7:00, the porch light at 8:25, a printout torn at 9:55. Chapter 5 opens on the empty lot and its five stakes, with the framing crew at 11:51.
- Each ends on a stamp or a reveal (NOT A FORECAST, less precise, NO NATIONAL MEASURE, not measured).

## 3. Original transitions (none reused from Episode 005)

| Transition | Where | How it works |
|---|---|---|
| Counter time-slip | 0:23, 0:28, 0:53, 3:53 | A line of light runs along the counter edge; behind it materials, props and light change era; the camera never moves |
| Grain-to-grid | 1:14 | Sand from the hourglass settles into calendar cells |
| Paper-to-plan | 2:14 | The 2025 calendar page tears off and lands as vellum on the light table |
| Paper-to-envelope | 3:01 | An acetate overlay slides off and becomes a pay envelope's window |
| Chapter doors | 4:08, 6:57, 9:52, 11:36, 15:23 | Each chapter title is lettered on a door or glass in the next world; the door swings and we enter |
| Split-flap roll | 4:14, 4:49 | Rate digits roll through the years to carry time |
| The mason's time-lapse | 6:38, 7:00, 7:36 | Bricks moving between walls carry the change of era |
| Light drain | 7:51 | Spring sun drains to flat overcast on a locked frame: the window closes |
| Through the window | 8:25 | The closing room's window becomes the dusk street |
| Porch light to lamp | 9:52 | A porch light's glow becomes a 1987 desk lamp |
| Map-to-ground dive | 11:36 | From the relief table into one lot |
| Follow the carpenter, follow the sign | 12:57, 13:42 | A character or an object carries us to the next place |
| The receding door | 16:52 | The ending's signature: the goal moves while you save |

Episode 005 devices avoided: the dark strand that lights, the ledger book on a lamp-lit desk, the pen writing verdicts, the railway junction, the freeze-to-engraving match cut, the page over a dawn valley, the night industrial valley, the night map of contagion, the forecast tower, the falling sky line and the marked billion. Also avoided: the kitchen table, the flood and the pool-then-building from earlier tests.

## 4. Telling the evidence apart on screen

Every element that carries a number or a claim shows a small badge (Inter 600, at least 30 px at 1080p, on a solid chip that contrasts with its background).

| On screen | Class | Used for |
|---|---|---|
| Data | Measured data | Published statistics and ratios of two published statistics (price ÷ income) |
| Model | Modeled calculation | Every clock, every payment-share illustration, the "what it would take" dials |
| Estimate | Modeled estimate | PITI with AHS 2023 ratios |
| Illustration | Historical illustration | 1970 and 1981 rooms, the supermarket, the 1987 office, stand-in people |
| Concept · not to scale | Conceptual metaphor | The hourglass as an image, the two walls, overlays on a price, the receding door, the stakes |
| Document | Primary document | FOMC transcript (6 Oct 1979), GAO reports |
| Inferred · not measured | Inferred | Lock-in's effect on listings |
| Research review · GAO | Research review | GAO's summary of studies on investors' effects |

Builder checks (`checks.json`) confirm that every shot with a figure on screen has a data-class badge and a source credit (0 exceptions).

## 5. Mobile readability, captions, credits, qualifiers

- **Captions (STANDARD §2).**
  - Inter 700 at 46 px, navy box, gold highlight on the spoken word.
  - Caption band at y ≥ 880 at 1080p.
  - Nothing else is placed in the band.
- **Key figures.**
  - Fraunces at 64 px or larger; the hero figures (9.5, 5.4, ×18) at 140–180 px.
  - One key figure per beat; gold only for the key figure.
- **Labels.**
  - At least 40 px; 7 words or fewer (builder check: 0 over).
  - At most 4 text items per shot besides captions (0 over).
  - Reading time of 0.5 s + words ÷ 3 within the shot (0 short).
- **Charts (7 chart compositions: 3 standalone, 4 drawn on objects in the scene: a whiteboard, a printout, the trailer board, a table card).**
  - One line or one set of bars per chart; no more than three labels.
  - Direct labels instead of legends; tabular figures.
  - Axis text at least 32 px.
  - Series breaks are drawn as a visible seam (2019, MIRS to NMDB).
  - Indexes are never mixed with price levels (FHFA HPI stays on its own whiteboard).
- **Colour.**
  - Rate bands use a colour-blind-safe set plus patterns.
  - Region tints are muted and labelled directly.
  - Text colour follows the background (§3F.5): dark ink on bright sets, light text on the dusk street.
- **Source credits.**
  - Inter 500 at 26 px, top-right inside the safe area or on the object (a board, a whiteboard), never in the caption band.
  - Shown for the whole time a figure is on screen.
  - Full list in the description and on the end screen line.
- **Qualifiers on screen, where the narration states them:**
  - "fixed + adjustable mixed"; "4 in 10 adjustable (1982)";
  - "2019: source changes"; "Inferred · not measured"; "not a forecast";
  - "a pointer, not a shortage count"; "less precise: small sample";
  - "GAO: may be overstated"; "rentals" vs "all single-family homes";
  - ">1,000 homes" vs "≥5,000 homes"; "Estimate"; "before repairs, utilities, fees".

## 6. Environment variety (STANDARD §3F)

- **Worlds.** 17 worlds, all new to the series. The scene index at the top of `STORYBOARD.md` lists each scene's palette and light.
- **Light across the film:**
  - cool morning;
  - warm afternoon sun;
  - 1980s fluorescent;
  - north skylight;
  - brass-lit payroll window;
  - supermarket white;
  - skylit attic;
  - overcast "diagram light";
  - spring sun;
  - dusk practicals;
  - grey 1980s office;
  - bone-white map studio;
  - three seasons on one lot;
  - hard yard sun;
  - municipal daylight;
  - library skylight;
  - evening amber.
- **No adjacent pair of scenes shares both palette and light.**
- **Dark and black frames.** One dark exterior (the dusk cul-de-sac, for the reason in 1.4) and no black backgrounds. Navy appears only in the caption box. Gold is used for key figures only.
- **Bright scenes** are built as worlds with real materials, not light gradients.
- **Returns are deliberate,** for story reasons: the apartment (open, two-paycheck reveal, ending), the 1981 desk (paradox, then the rate chapter), the two walls (concept, window, ending). Each return changes framing or light.

## 7. Test scenes for early animation (proposed, after approval)

Chosen because each exercises something new or risky, so problems show up before full production.

| Test | Clip | What it proves | Pass criteria |
|---|---|---|---|
| T1 Cold open | 0:00–0:53 (through the 1981 paradox and the rate revelation, s01a to s03e) | Hourglass component; deterministic sand; the complete model tag legible from the first frame; counter time-slip to 1970; the 1981 loan desk, split-flap rate board and the 1981 glass against the 2025 ghost; hook pacing | Sand identical across renders (qc.mjs determinism); the full tag readable at frame 1 on a phone; labels within 0.15 s of their words; the 1970 slip reads as the same place; '14%+' and 'more than 2 years sooner' land on their words |
| T2 The two walls | 6:20–6:41 | scene3d walls; Open Peeps mason holding bricks (contact_check); course-level time-lapse; crane | No detached or popping props; chalk lines never move; corner tag always visible |
| T3 Lock-in street | 8:25–9:19 | 30-lot iso array driven by the Ledger; dusk lighting with practicals; the translucent inferred layer; porch acting | Flag counts equal the Ledger at every frame (figure_check); colour-blind check of the three bands; readable at 540p |
| T4 Construction time-lapse | 11:51–12:16 | Locked camera across three cached year plates; weeds growth; crew entering and leaving; permit counters | No camera drift between plates; counters match NRC values; each year identifiable without its label |
| T5 Ending | 16:43–17:13 | Receding-door set extension with a locked camera; ribbons; final hold | The door move reads on a phone; ribbons proportional (×10 vs ×18); no layout collisions (layout_check) |
| T7 One paycheck, then two | about 3:13–3:53 (c1_08.1 to c1_09.2; s07b to s07e) | The payroll window from inside the booth; Open Peeps worker acting at the grille; each glass filling 5.2 → 11.5 and 8.8 → 13.7; the follow-the-envelope cut back to the 2025 apartment for "It has two." | Glass levels match the model at every frame (figure_check); grille never reads as bars of a cell; worker keeps contact with the ledge; the reveal lands on "two" |
| T6 Mobile check | stills at 0:23, 4:20, 6:42, 11:20, 14:20 | Split-flap board, a standalone chart, the relief table, the metro rings | Every label legible on a 6-inch phone at 540p; caption band clear |

Each test would be a short `render.py range` preview at 1080p, checked with `layout_check.mjs`, `figure_check.mjs`, `contact_check.mjs`, `qc.mjs` and a frame review, before the hero stills batch is presented for the storyboard gate (`kit.treatment --gate motion`).

## 8. Engines and limits

- **Existing pipeline at pinned versions:**
  - HyperFrames 0.9.88;
  - Kokoro TTS bm_george at 0.95 (narration later, after approval);
  - Whisper small.en for word times;
  - 30 fps;
  - the vendored kit (scene3d, Open Peeps, motion.js, three_kit).
- No version changes.
- **Not used:** no paid services, subscriptions, extra connectors or vidIQ credits; no VideoDB uploads; FRED suspended; the HyperFrames cloud connector inactive; nothing connected to the YouTube account.
- **New components (6).** Hourglass, split-flap board, calendar of years, brick walls, rate-flag array, receding-door hallway. Each is built from the existing kit and indexed in `COMPONENTS.md` when built.
- **Archival.** The only third-party pictures are public-domain government documents: the FOMC transcript (already stored in the private renders repo) and GAO report pages. Everything else is drawn. External assets would go through `scripts/source_assets.py`.

## 9. Checks run on this plan

| Check | Result |
|---|---|
| `python -m kit.treatment …/treatment.json` | 13 sequences, 0 errors, 0 warnings |
| `python -m kit.treatment … --gate motion` | Blocks animation, as intended, until the 5 hero storyboards (q0, q2c, q3b, q5, q6) have approved key frames |
| `python -m kit.scene_plan …/phase5/scene_plan.json` | 99 shots, 0 errors, 0 warnings (Phase 6A; 118 in Phase 5) |
| `python -m kit.pacing plan …/phase5/scene_plan.json` | 0 high, 34 medium in Phase 6A (58 in Phase 5; see `../phase6a/PACING_REVIEW.md`) |
| Builder checks (`checks.json`) | worlds, order, evidence badges, sources, label length, text lines, reading time, acting: 0 issues each |

Phase 6A review: 19 cuts became development inside one composition (118 to 99 shots; `sb_merges.py` and three folds in the scene files), and supporting text is staggered on its own words. The remaining 34 medium notes (25 cognitive load at 1.0 to 1.2×, 9 new compositions at chapter turns) are re-measured on the rendered test scenes with `kit.pacing film`. No figure, disclosure, badge or credit was removed. Details: `../phase6a/PACING_REVIEW.md`.

Two highs found on the first pass were fixed in the plan, not waived. "It has two" became part of one continuous move. The wall reversal was merged into the 1981 walls shot, instead of a 2.9 s composition.

## 10. Decisions for you

1. **Approve the Phase 5 plan.** After approval, the next steps are the hero key-frame stills (storyboard gate) and the test scenes in §7. Narration audio, animation and full rendering stay on hold until you approve.
2. **Unequal-access line.** The final narration uses a general acknowledgment (F-2). A dated version (Fair Housing Act 1968; Equal Credit Opportunity Act 1974) needs its primary source host, justice.gov, which is blocked in this session. If you allow that host (or name another you prefer), I can verify and propose the dated wording.
