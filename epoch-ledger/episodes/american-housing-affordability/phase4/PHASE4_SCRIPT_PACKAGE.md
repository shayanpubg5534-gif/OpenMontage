# Why Buying a House in America Got So Hard: Phase 4 script package

Episode 006 of The Epoch Ledger. Phase 4: narrative architecture and documentary script, revision 3, submitted for approval.

Packaging is locked (see `packaging/PACKAGING_LOCK.md`):
- Title: "Why Buying a House in America Got So Hard".
- Thumbnail test order: C V3 (primary), A V4, B V4; C V4 held in reserve.

Files in this folder:
- `PHASE4_SCRIPT_PACKAGE.md` is this document.
- `NARRATION_CLEAN.md` is the narration only, numbers written as spoken.
- `SCRIPT_ANNOTATED.md` gives every line with its estimated timecode, its claim-register reference and an editorial note.
- `RUNTIME_ESTIMATE.md` and `runtime_estimate.json` give the timing by chapter.
- `script_source.py` is the single source for all of the above; `build_phase4.py` rebuilds them.

Claim references point to `research/04_CLAIMS_REGISTER.md`. "02" refers to `research/02_COMPARISON_TABLE.md`, "07" to the narrative discoveries, and "R:" to a research rule.

## 1. Narrative architecture

### The question the film answers

Why does buying a first home feel out of reach in 2025, when the monthly payment of the early 1980s was heavier?

The film's answer: since the early eighties the hardest part of buying has moved from the monthly bill to the cost of getting in.
- The cost of getting in means the down payment and a price that has pulled away from income.
- That shift is hardest on one-income households and in the most expensive regions.
- For two-income households, the price-to-income ratio has barely moved since 1987.

### Through-line: the down-payment clock

The film is built around one **modeled** measure, called "the clock": how many years a household earning the median income would need to save a 20% down payment on the median new home, putting away 10% of income each year.
- The model is said to be a model in the first frame label, in narration at 1:07 and again at the end ("it assumes prices wait for you").
- The clock returns four times, each time carrying new information:

| Return | Time | What it adds |
|---|---|---|
| Cold open | 0:00 | 9.5 years (2025) against 5.5 years (1970) |
| The Clock | 2:17 | The arithmetic shown in full: 5.4 to 9.5 |
| The Rate Wall | 5:21 | A third point: 7.2 years in 1981. The paradox resolved |
| One Paycheck, Two Paychecks | 9:42 to 10:21 | The clock splits: two earners 5.7 to 5.9; one earner 11.5; one full-time paycheck 11.5 (men) and nearly 14 (women) |
| Resetting the Clock | 15:07 | All three points, then the cause in one ratio: price 18 times, income 10 times |

### The two walls

The film's central image appears at 5:30: in 1981 the wall was the monthly payment; in 2025 it is the money needed before you start.
- Chapter 3 uses the image directly. Around 2020 the payment wall almost came down, but the entry wall did not: the price was already 4.9 years of income. Then rates doubled and the payment wall came back.
- The ending returns to it: the down payment only gets you through the door, and the monthly bill in 2025 is still about 35% of income.

### Chapters

| # | Chapter | Starts | Length | Purpose | Ends on (forward pull) |
|---|---|---|---|---|---|
| 0 | Cold open | 0:00 | 1:05 | The discovery (the clock), the paradox (1981 rates), the thesis and an open loop | "For one kind of household, the cost of getting in has barely changed": who? |
| 1 | The Clock | 1:05 | 2:42 | How the model works, both clocks computed, the "different house" caveat, size and price per square foot, years of income | "On price alone, the early eighties look like an easier time to buy": so why weren't they? |
| 2 | The Rate Wall | 3:47 | 2:19 | 14% rates, the payment share of 41% vs 28%, the 1970 double advantage, "it depends on the year they signed", the 7.2-year clock, the two walls, the rate-series footnote | The two walls, used at once in chapter 3 |
| 3 | The Window That Closed | 6:07 | 3:09 | 2020's low payment share while the price was already high; 3.1% rates; prices +52%; rates double; 2022–23 were worse than 2025; lock-in (half of mortgages under 4%); what it would take to return to 2020 | "How far away 2020 now is" |
| 4 | One Paycheck, Two Paychecks | 9:17 | 2:06 | Pays off the cold-open loop: two-earner ratio flat since 1987; one earner 11.5 years; individual pay by sex; under-35 ownership; regions split apart | "Nearly eight in the Northeast" sets up "why?" |
| 5 | Why Prices Ran Ahead | 11:23 | 3:39 | Building collapse and partial recovery; completions per household (a pointer only); materials +42%; land and zoning named but not sized; the GAO investor record in full, with denominators | "The national gap was already wide before they appeared" |
| 6 | Resetting the Clock | 15:02 | 1:49 | Three clocks; the 2025 monthly cost (PITI); who it is hardest for; the model's generosity; price ×18 vs income ×10 | The final equation turns 5.5 into 9.5 |

### Open loops and payoffs

| Loop opened | At | Paid off | At |
|---|---|---|---|
| 9.5 vs 5.5 years: how is that computed? | 0:00 | Full arithmetic | 1:38–2:17 |
| 1981 payment heavier, yet buying was easier? | 0:21 | 41% vs 28%; the 7.2-year clock; two walls | 4:26–5:30 |
| "One kind of household" barely affected | 0:56 | Two-earner households | 9:19–9:42 |
| "On price alone, the early eighties look easier" | 3:40 | The rates | 3:50 |
| "Did our parents have it easier?" (unspoken; it comes from the title) | title | "Depends on the year they signed" | 5:14 |
| 2020: why didn't the window help? | 6:10 | The other wall had not moved; then rates doubled | 6:29–7:10 |
| "Why did prices pull away from pay?" | 11:25 | Supply, costs, land and zoning, investors (scoped) | 11:37–14:37 |
| What the clock leaves out | 1:14 | "It assumes prices wait for you"; ×18 vs ×10 | 16:21–16:42 |

### Income definitions, kept apart on purpose

- **Household income** (everyone in the household combined) drives the clock, the payment shares and the regional ratios. It is defined in narration at 1:14 before any other income figure.
- **Households by number of earners** (one vs two) appear only in chapter 4, and only from 1987, when the Census series begins. Narration says so.
- **Individual earnings** (one person's full-time pay, men and women separately) appear at 10:21 as "a single full-time paycheck", and in the chapter 3 "what it would take" line, which is on a median full-time worker basis (BLS).

## 2. Opening hooks: three alternatives

Each is written for the same first 30 seconds. All three keep the model label on screen from the first frame.

### Hook A: present-first clock (recommended; used in the script)

> In 2025, a median-income household saving a tenth of its income would need about nine and a half years to put twenty percent down on the median new home. In 1970, the same habit got there in about five and a half. Yet in 1981, the monthly mortgage payment took a bigger share of household income than in 2025, with mortgage rates averaging more than fourteen percent.

Evaluation:
- **Discovery:** the 2025 figure is spoken by about 0:07 and the 1970 contrast completes by about 0:17. Both clocks are on screen from the first frame, so a viewer watching without sound (56% of Episode 005 viewing was with subtitles) gets the discovery at 0:00.
- **Relevance:** it opens on the viewer's own year, which is more direct than opening in 1970.
- **Paradox:** stated from 0:21; "bigger share than in 2025" lands by about 0:27, and "fourteen percent" at about 0:31.
- **Fairness:** it complicates the "parents had it easier" story within 30 seconds, as Phase 2B required.
- **Risks:**
  - The opening sentence is long (29 words) and has to carry the model's terms.
  - The first spoken number is a model output; the frame label must be readable at phone size.
  - The paradox's last word lands just after 0:30. Trimming "with mortgage rates averaging more than fourteen percent" would bring it inside 0:30, but would lose the rate, which is what makes the paradox concrete. I recommend keeping it.

### Hook B: paradox-first

> In 1981, the monthly payment on the median new home would have taken about forty-one percent of the median household's income. In 2025, about twenty-eight. The early eighties had the heavier bill. And yet, saving a tenth of income, the down payment took about seven years in 1981 and nine and a half in 2025.

Evaluation:
- **Strengths:** a strong counter-intuitive opener that is fair to older generations, and the 1981 clock appears immediately.
- **Weaknesses:**
  - The first fact a viewer hears argues against the title's premise, so a viewer who clicked on "Got So Hard" may hear "it used to be worse" and leave before the reversal.
  - The relevant figure (9.5 years) arrives at about 0:20, not 0:07.
  - 41% is an illustration that mixes fixed and adjustable average rates, which is weaker ground for a first claim than the clock.
- **Verdict:** better as the chapter 2 turn than as the opener.

### Hook C: modeled household scene

> Picture a household in 1970 earning the median income. Every year it puts a tenth of that income in the bank, for a twenty percent down payment on the median new home. It gets there in about five and a half years. Run the same household, the same habit, in 2025: nine and a half years.

Evaluation:
- **Strengths:** the most emotionally immediate of the three; it invites the viewer to put themselves in the scene, and the visuals (a jar, a passbook) are easy to stage.
- **Weaknesses:**
  - "Picture a household" is a stock opener.
  - The discovery lands later (about 0:20), and the paradox would slip to about 0:40, missing the 30-second target that Episode 005's drop (43% retained at 0:30) makes important.
  - A pictured household invites viewers to read it as a real case, which the model rules forbid unless it is labeled as illustrative.
- **Verdict:** use its imagery (the savings jar, the passbook) inside Hook A's visuals rather than its wording.

**Recommendation:** Hook A, using Hook C's kitchen-table imagery on screen, with Hook B's 41% vs 28% held for 4:26.

## 3. Recommended narration script (revision 3)

The full text follows. The same text, with line IDs, timecodes, claim references and notes, is in `SCRIPT_ANNOTATED.md`.

### Cold open

In 2025, a median-income household saving a tenth of its income would need about nine and a half years to put twenty percent down on the median new home.

In 1970, the same habit got there in about five and a half.

Yet in 1981, the monthly mortgage payment took a bigger share of household income than in 2025, with mortgage rates averaging more than fourteen percent.

But the house itself cost those buyers less of their income, and their down payment came more than two years sooner.

Since then, the hardest part of buying a home in America has moved from the monthly bill to the cost of getting in the door.

For one kind of household, the cost of getting in has barely changed since the late eighties.


### The Clock

The clock is a model. Nobody actually saved on this schedule.

It uses four ingredients: the median price of new single-family homes sold that year; a twenty percent down payment; median household income, meaning everyone in the household combined; and a habit of saving a tenth of that income every year, with no interest earned, while prices and pay stand still.

In 1970, the median new home sold for twenty-three thousand four hundred dollars. Twenty percent of that is four thousand six hundred and eighty.

Median household income was about eight thousand seven hundred dollars. Save a tenth of it each year, and you reach the down payment in five point four years.

In 2025, the median new home sold for four hundred seventeen thousand four hundred dollars. Twenty percent down: eighty-three thousand four hundred and eighty.

Median household income: eighty-seven thousand four hundred and sixty. The clock went from five point four years to nine point five.

The median new home of 2025 is a different house from 1970's, built in a different mix of places, so the gap includes changes in what got built and where.

New homes did grow. In 1981, the median new home sold had about fifteen hundred and sixty square feet. By 2014, it had more than twenty-five hundred. So part of the long climb in prices bought more house.

Since 2014, though, new homes have been getting smaller, on smaller lots than in the seventies, and from 2020 to 2025 the median price per square foot still rose by nearly thirty-eight percent. Size explains part of the long-run rise, but not the recent one.

Measured in years of income, the median new home cost about two point seven years of median household income in 1970, and four point eight in 2025.

On price alone, the early eighties look like an easier time to buy than 2025.


### The Rate Wall

In 1981, the median new home cost about three point six years of household income, well below the four point eight of 2025.

The hard part was the cost of the loan.

In 1981, the average contract rate on conventional mortgages for home purchases was fourteen point one percent. In 1982, fourteen and a half. Those averages mix fixed and adjustable loans. By 1982, four in ten were adjustable.

Put twenty percent down on a thirty-year loan at those rates, and principal and interest alone would have taken about forty-one percent of median household income.

In 2025, the same calculation gives about twenty-eight.

If your parents bought in 1981, they really did face a heavier monthly payment than buyers did in 2025.

If they bought in 1970, they had both advantages.

Prices were low relative to income, and rates, a little over eight percent, were moderate. Principal and interest took about nineteen percent of household income, among the lowest shares in this data.

So whether your parents had it easier depends on the year they signed.

Here's the clock again. Seven point two years in 1981. Nine point five in 2025.

In 1981, the wall was the monthly payment: buyers got in sooner, then paid more every month. In 2025, the wall is the money you need before you can start.

A note on those rates. The figures before and after 2019 come from two different federal data series, and the newer one runs a few tenths of a point higher. Next to the gap between fourteen percent and six, that difference is small.


### The Window That Closed

For a moment around 2020, the first of those walls almost came down. That year, principal and interest on the median new home took about twenty and a half percent of median household income, the lowest share since 1972.

The other wall didn't: the median new home still cost almost four point nine years of household income, about as much as in 2025.

In 2021, the average rate on new purchase mortgages dropped to about three point one percent.

It didn't last. Prices climbed fast. An index that follows the same homes each time they resell rose about fifty-two percent from 2020 to 2025.

Then rates doubled. By 2025, the average was six point three percent.

At 2025 prices, going from the 2020 average of three point three percent to six point three raises the monthly principal and interest on the same loan by about forty-one percent.

The worst years in this data were 2022 and 2023, when the clock briefly passed eleven and a half years. 2025 is a little better, but it's no relief: prices near the top of their range, and rates about double their 2021 low.

The cheap loans of that window are still on the books. At the end of 2021, almost two-thirds of all outstanding mortgages carried a rate below four percent. By mid-2026, about half still did.

The average existing mortgage is at about four point four percent. A new buyer at the end of 2025 was paying about six point one.

If your mortgage is at three percent, selling to buy again at six is expensive, so some owners stay put. Economists call it lock-in. The rate gap is measured directly; how many homes it keeps off the market is inferred.

It's loosening, slowly. The share of mortgages at six percent or more has nearly tripled since 2021, to more than one in five.

For a median full-time worker to get back to the payment share of 2020, one of three things would have to happen: rates near three percent, prices about thirty-one percent lower, or pay about forty-six percent higher.

None of those is a forecast. They measure how far away 2020 now is.


### One Paycheck, Two Paychecks

Now, the households for whom the barrier barely moved.

Census income figures by number of earners begin in 1987. That year, for households with two earners, the median new home cost about two point nine years of income. In 2025, it still did.

Their down-payment clock barely moved: five point seven years in 1987, five point nine in 2025.

That's the one sense in which two incomes kept pace. Their monthly payment still rose with rates, from about fourteen percent of income in 2021 to seventeen and a half in 2025.

One-earner households went the other way: about four point eight years of income in 1987, five point eight in 2025, and a clock of eleven and a half years.

On a single full-time paycheck, the numbers are similar: about eleven and a half years of saving on the median man's full-time earnings, and nearly fourteen on the median woman's.

Among Americans under thirty-five, homeownership was about forty-one percent in 1982 and about thirty-seven percent in 2025.

Where you live multiplies all of this. In 1975, the median new home cost between about three and three and a half years of local household income in every region of the country.

By 2025, the regions had split apart: around four and a half years in the Midwest and the South, five and a half in the West, and nearly eight in the Northeast, where so few new homes are sold that the figure is less precise.


### Why Prices Ran Ahead

Why did prices pull away from pay? There's no single cause, and some popular answers have thinner evidence than you might expect.

Start with what got built. In 2005, builders started about one point seven million single-family homes. By 2011, after the housing crash, starts had fallen by three-quarters, to around four hundred thirty thousand.

In 2025, they were about nine hundred forty thousand: still forty-five percent below that peak.

Across the 2010s, the country finished about point eight four new homes for every household it added. That's the lowest ratio of any decade since the 1970s.

That ratio is only a pointer: it leaves out demolitions and manufactured homes. None of the published estimates of the national shortfall cleared our checks, so we won't use one.

Building also got more expensive. Prices for residential construction materials rose about forty-two percent from 2020 to 2025.

Researchers and officials also point to the cost of land and to local zoning rules. Neither has a national measure we can rely on, so we won't put a size on either.

Then there are the investors. Large companies that own thousands of rental houses are a recent arrival. According to the Government Accountability Office, as of late 2011, no single investor owned more than a thousand homes.

They grew out of the foreclosure crisis, buying distressed homes in bulk, often for cash. By June 2022, thirty-two investors with more than a thousand homes each owned nearly four hundred fifty thousand homes between them.

Nationally, that's about three percent of single-family rentals: rentals only, not all homes.

But they cluster. In Atlanta, they held about a quarter of single-family rentals in 2022, by GAO's account, a figure GAO cautions may be overstated.

In six metro areas GAO examined in 2024, the largest investors owned between four and twenty-two percent of single-family rentals, but less than one to three percent of all single-family homes. In all six, their holdings fell that year.

The research GAO reviewed found that institutional investors may have contributed to higher prices and rents after the crisis, mostly where they were concentrated, while also helping stabilize some struggling neighborhoods.

What that research doesn't do is measure their effect on affordability in the 2020s.

Where they concentrated, mostly in parts of the Sunbelt, large investors are a real part of the local story. But the national gap was already wide before they appeared: by 2008, the median new home already cost about four point six years of household income, against two point seven in 1970.


### Resetting the Clock

Back to the clock.

Five point four years in 1970. Seven point two in 1981. Nine point five in 2025.

And the down payment only gets you through the door. In 2025, with twenty percent down, principal, interest, property tax and insurance on the median new home came to about twenty-five hundred dollars a month. That's about thirty-five percent of median household income, before repairs, utilities or fees.

Buying a house in America didn't get harder in every way at once.

In the early eighties, the hardest part was the monthly bill. In 2025, it's getting in: a price that has pulled away from income, most of all from a single income, with rates about double their 2021 low stacked on top.

It's hardest on one-income households and in the most expensive regions. For two-income households, the price-to-income ratio has barely moved in nearly forty years.

And the clock is generous in one way. It assumes that while you save, prices wait for you.

Between 1970 and 2025, median household income rose about tenfold. The price of the median new home rose almost eighteen times over.

That gap, eighteen against ten, is what turned five and a half years into nine and a half.

## 4. Runtime (Kokoro bm_george, speed 0.95)

Calibrated on Episode 005's measured narration in the same voice and speed:
- 2,713 words over 1,394.75 s;
- 125.9 words per minute of speech;
- a mean pause of 0.55 s between lines;
- plus 2.5 s of breathing room at each chapter change.

The cross-check uses Episode 005's overall rate, including pauses (116.7 wpm).

| Chapter | Words | Lines | Starts | Est. length |
|---|---|---|---|---|
| Cold open | 130 | 6 | 0:00 | 1:05 |
| The Clock | 313 | 20 | 1:05 | 2:42 |
| The Rate Wall | 264 | 21 | 3:47 | 2:19 |
| The Window That Closed | 363 | 25 | 6:07 | 3:09 |
| One Paycheck, Two Paychecks | 245 | 13 | 9:17 | 2:06 |
| Why Prices Ran Ahead | 422 | 28 | 11:23 | 3:39 |
| Resetting the Clock | 204 | 17 | 15:02 | 1:49 |
| **Total** | **1941** | **130** | | **16:51** |

- Cross-check at 116.7 wpm overall: **16:37**.
- Expected narration runtime: **16:37–16:51**, before visual holds the edit may add (typically 30–60 s across a film this length).

With 30–60 s of visual holds (title card, chapter cards, end screen), the finished film should run about **17:10–17:50**, inside the 14–18 minute target. If the edit needs a shorter cut, these are the candidates in order. None removes a required qualifier.
1. c2_14, the rate-series footnote (about 15 s). Move it to an on-screen note.
2. c1_08 to c1_10, size and price per square foot (about 55 s). Compress to two lines, keeping "a different house" and the 38% per square foot.
3. c5_13, the six metros (about 19 s). Keep it on screen and shorten the narration.

## 5. Retention-focused editorial review

Episode 005 benchmarks: 43% retained at 0:30, 27% at 3:17, 17.9% average percentage viewed. These come from a small sample; they show where viewers left, not a law.

**First 30 seconds.**
- The discovery is on screen at 0:00 and spoken by 0:07.
- The contrast completes by 0:17, and the paradox lands between 0:27 and 0:31.
- There is no channel intro, no "in this video" and no question-led opening.
- The title's promise ("got so hard") is answered from the first line, and complicated right away, which earns trust.

**0:30 to 1:05.** The thesis and the open loop ("one kind of household") give the viewer a reason to stay that is not answered until 9:19. It is the film's longest loop, and it is placed deliberately.

**1:05 to 3:47: the highest-risk stretch.** This is the most number-dense section, and it falls where Episode 005 lost the most viewers (27% by 3:17).

Mitigations in the script:
- The model is explained once and plainly at 1:14, then computed live.
- The clock arithmetic pays off at 2:17, ahead of the 3:17 benchmark.
- The size discussion answers a likely objection ("houses got bigger") before viewers raise it in comments.
- At 3:40 the chapter ends on a setup line ("On price alone, the early eighties look like an easier time to buy than 2025") whose payoff is 10 seconds later.

Mitigations needed in the visuals:
- Every number lands on screen.
- No two consecutive lines use the same layout.
- Price, deposit and income should build as physical objects (see section 6), not as a table.

**3:47 to 6:07.** The Rate Wall is the film's turn: the 14% rates, the parents' question and the two walls. It makes the strongest mid-film payoff, placed where Episode 005's curve had flattened. The rate footnote (c2_14) is the one dry moment; it is short and can move on screen if needed.

**6:07 to 9:17.** Recent memory (2020–2023) gives the viewer the most personal connection.
- New information arrives about every 15–20 seconds: 3.1%, +52%, doubled rates, +41%, the worst years, half under 4%, lock-in, the one-in-five share and what it would take.
- The "what it would take" line gives the chapter a concrete close without a forecast.

**9:17 to 11:23.** Pays off the cold-open loop and splits the clock: 5.9 years with two earners, 11.5 with one, nearly 14 on a woman's full-time pay. It is the most emotional data in the film. The regional split closes it with a fresh visual world (a map).

**11:23 to 15:02.** The longest chapter.
- It opens with the film's one rhetorical question, which the viewer has been waiting to hear asked.
- Supply, costs, land and zoning take about 1:35, then investors about 2:00. The investor section is long because accuracy requires both denominators and the GAO caveats. It is also a topic viewers argue about in comments, which helps engagement.
- The longest gap between payoffs in the film is about 1:20 (11:37 to 12:57); the visuals should carry it with distinct worlds (a building site, then an archive).

**15:02 to end.** Short and conclusive. The three clocks return, the 2025 monthly cost answers "and then what?", and the film ends on its cause in one ratio (×18 vs ×10). There is no forecast, call to action or sermon. An end screen can follow.

**Language checks.**
- One rhetorical question in total.
- No em or en dashes in the narration.
- Humanizer review applied in revision 2, with the rewrites in revision 3 rechecked against the same patterns.
- No political actors named or blamed.
- "You" is used sparingly, and only where the viewer is the natural subject: "your parents" and "your mortgage".

## 6. Preliminary visual storytelling opportunities (STANDARD §3F)

These are not a storyboard; that comes in the next phase. Each chapter gets its own world, palette, light, camera language and transition, with continuity carried by the clock and the walls rather than by a shared background. Navy, black and gold are not the default; the C V3 thumbnail's darker hourglass world appears only where the narration is about waiting.

| Chapter | World and period | Palette and light | Camera and depth | Key devices | Transition out |
|---|---|---|---|---|---|
| Cold open | Two kitchen tables in one frame: a 1970 Formica table with a passbook and a jar, and a 2025 table with a phone banking app. A cut to a 1981 savings-and-loan counter for the 14% | 1970: warm afternoon window light, avocado and mustard. 2025: cool evening, LED white. 1981: brown wood paneling, fluorescent | Locked-off symmetrical split. A slow push into the 1981 rate board | Two hourglasses filling at different speeds (the thumbnail motif, introduced by name only in chapter 1). MODEL label on frame 1 | The hourglass sand becomes the chapter 1 ledger column |
| 1. The Clock | An accountant's drafting desk, then an architect's blueprint table | Cream drafting paper, blue pencil, graphite; even daylight from above | Top-down orthographic macro; rack focus between the four "ingredient" objects (price tag, 20% cut, household pay stubs stacked together, coin bank) | Floor plans growing from 1,560 to 2,526 sq ft and then shrinking; lot lines narrowing; a $/sq ft tag rising | The blueprint folds into a 1981 loan coupon book |
| 2. The Rate Wall | A 1981 savings-and-loan office: rate board, amortization tables, coupon books | Tobacco brown, orange vinyl, fluorescent flicker | Low angle as the payment stack rises into a literal wall; the 1970 counterpoint in clean early-seventies daylight | 41% vs 28% as stacked coupon books; three clock faces (1970, 1981, 2025); the two walls drawn as two physical barriers, one at the mailbox (the monthly bill) and one at the front door (getting in) | A typed archive card for the rate-series footnote; a door closes |
| 3. The Window That Closed | A 2021 closing table in spring sun; then a suburban street at golden hour | High-key spring light that cools and dims as rates rise; window blinds tilting | A slow dolly along a street where mailboxes carry rate tags (3%, 3%, 4%, 6%); a vertical aerial for "half of all mortgages" | The payment wall drops, then the entry wall stays standing (4.9 years); a blind closes as the rate goes 3.1 to 6.3; three "what it would take" dials marked "not a forecast" | Street lights come on; cut to a census office |
| 4. One Paycheck, Two Paychecks | A late-1980s Census office (punch cards, green-bar printouts), then two present-day pay envelopes side by side | Institutional green-grey, office fluorescent; then a warm domestic lamp | Split-screen households; a relief map of the U.S. on a table with the four regions as blocks rising to their ratios | Clocks splitting: 5.9, 11.5, nearly 14 (a woman's full-time pay). The Northeast block in a lighter, hatched texture marked "small sample" | The map pulls back to a construction site |
| 5. Why Prices Ran Ahead | A building site at dawn (2005), the same lot overgrown (2011), partly framed (2025); then an archive reading room for the GAO reports | Dusty ochre and raw lumber, then document whites and reading-lamp amber | Time-lapse locked-off site plate; macro on lumber price tags; overhead on annotated report pages | Starts as stacks of framing; "pointer, not a shortage estimate" stamped on the ratio; land and zoning as a blank survey plat stamped "not measured"; investors drawn with two denominators (rentals vs all homes) side by side; Atlanta with the "may be overstated" note | The report page turns into the opening kitchen |
| 6. Resetting the Clock | The opening kitchens revisited at night; a front porch with a monthly bill stack | The cold open's palette at night; warm windows on a dark street | Three hourglasses in one frame; a slow pull-back from one door to a street of lit windows | PITI as a stack of four bills; "prices wait for you" shown as a price tag drifting while the hourglass runs; the final ×18 vs ×10 as two columns | End screen |

Continuity without monotony:
- The hourglass and clock-face motif and the "two walls" carry meaning across the chapters.
- Each world changes era, material and light with the narration's subject.
- Camera language varies with purpose: symmetrical split, top-down, low angle, dolly, aerial, macro, pull-back.
- No two adjacent chapters share a background or a move.

## 7. Remaining factual and narrative limitations

**About the model (disclosed in narration and on screen):**
- The clock is a model: median new-home price, 20% down, 10% of median household income saved each year, no interest, prices and income held constant. It is not a record of what anyone saved.
- It uses new homes sold, not existing homes. A different mix of houses and places is in the comparison (narrated).

**Comparability:**
- Mortgage rates before and after 2019 come from different federal series (MIRS, then NMDB). The newer series runs about 0.3–0.4 points higher in overlap years (narrated).
- The 1981–82 averages mix fixed and adjustable loans (narrated).
- The 41% (1981) and 28% (2025) payment shares are illustrations (20% down, 30-year term, average contract rate); they are not observed household payments.
- Floor area for homes sold starts in 1981, so the 1970 comparison has no matching size figure. The completed-homes series gives 1,525 sq ft for 1973; it is not used in narration.
- 2025 is the comparison year throughout. It is not the worst year: 2022–23 were worse (narrated).
- "Among the lowest shares in this data" (1970, 19%): the series low is 18.9%, in 1971.

**Coverage:**
- Households by number of earners start in 1987 (narrated). Regional ratios start in 1975.
- The Northeast's 2025 ratio rests on few new-home sales and is less precise (narrated).
- Lock-in figures for mid-2026 come from a partial year. No 2026 annual rate or price is used.
- The repeat-sales index (+52%) follows existing homes; it is not compared with the new-home median's level.
- The "what it would take" line uses BLS median full-time earnings. Everywhere else the payment share uses household income. The annotated script flags this for the on-screen label.
- Monthly PITI excludes repairs, utilities, HOA fees and mortgage insurance (narrated).

**Causes:**
- Land costs and zoning are named but not quantified, because there is no reliable national measure.
- No housing-shortage figure is used: no published estimate cleared the research checks.
- Completions per added household is a pointer only; it leaves out demolitions and manufactured homes.
- On investors, GAO's figures use different size definitions (1,000+ homes nationally, 5,000+ in the six metros). The six metros are not a national sample. Atlanta's 25% may be overstated.
- The research GAO reviewed says investors "may have contributed" after the crisis. Their effect on 2020s affordability has not been measured; the film claims neither that they caused it nor that they had no effect.
- Lock-in's effect on how many homes come up for sale is inferred, not counted (narrated).
- Under-35 homeownership is shown descriptively; the film does not attribute the four-point decline to any cause.

**Narrative limitations:**
- There are no real people or testimony. The emotional weight rests on the modeled household, the viewer's own situation and the visual worlds. Interviews or licensed archival footage would add human texture but are out of scope; any future addition would need its own licensing review.
- By design, the film makes no forecast and offers no buying advice. Some viewers will want "what should I do?"; that could be a follow-up episode.
- Chapter 1 is number-dense and depends on the visuals to hold attention through Episode 005's 3:17 drop zone.
- Interest rates are described, not explained (no Federal Reserve history), to avoid unregistered claims. That is the right call for accuracy, but it leaves "why were rates 14%?" unanswered.

## 8. Revision log

| Version | Words | Runtime estimate | Changes |
|---|---|---|---|
| Draft 1 | 2,037 | 17:27–17:58 | First complete script |
| Revision 2 | 1,970 | 16:52–17:09 | Humanizer review. Rewrote not-X-but-Y contrasts (c1_01, c4_08, c3_14), staged openers (c0_07, c1_08, c1_12, c1_13, c3_08, c5_08, c5_16), restating closers (c1_11, c1_14, c4_07, c6_09) and fragment rows (c0_03, c0_06, c2_13). Removed one rhetorical question. Numbers and qualifiers unchanged |
| Revision 3 | 1,941 | 16:37–16:51 | Accuracy and pacing pass (below) |

Revision 3 changes:
- **Cold open:**
  - It now opens on 2025 (the viewer's year) and moves the paradox earlier (0:21).
  - "Today" became "2025" wherever a comparison is made.
  - "Years sooner" became "more than two years sooner" (7.2 vs 9.5).
  - "Far less of their income" became "less" (3.6 vs 4.8).
  - The thesis now reads "since then" (the early eighties) instead of "over five decades", because in 1970 neither barrier was high.
  - The open loop now says exactly what barely changed (the cost of getting in, since the late eighties).
- **Chapter 1:** the individual-earnings ratio line was cut; individual pay is now covered once, in chapter 4, as a clock.
- **Chapter 2:**
  - Fixed a misused idiom ("had it both ways" became "had both advantages").
  - "On record" became "in this data" (the low is 1971).
  - The parents line now addresses the viewer instead of using quotation marks.
  - Merged the "door" and "wall" lines, which repeated the same point.
- **Chapter 3:**
  - Corrected "both walls nearly fell": in 2020 the price was already 4.9 years of household income, about the 2025 level (02). A new line, c3_02b, says so.
  - The 3.3% rate is now labeled as the 2020 average.
  - The lock-in line now says plainly what is measured and what is inferred.
- **Chapter 4:** corrected "further away still" for men (11.5 years equals the one-earner household figure).
- **Chapter 5:**
  - "Newer than most people think" (an unsupported claim about beliefs) became "a recent arrival".
  - "Before they existed" became "before they appeared".
  - "Sunbelt" is now tied to where investors concentrated (GAO literature, G11).
  - The shortage line now states the research rule: no estimate cleared the checks.
- **Chapter 6:** "a price that has pulled away from a single income" became "from income, most of all from a single income", because the household ratio also rose (2.7 to 4.8).

## 9. Approval gate

This package stops at the Phase 4 script approval gate. Nothing has been generated beyond text and documents: no narration audio, storyboard, animation or render.
