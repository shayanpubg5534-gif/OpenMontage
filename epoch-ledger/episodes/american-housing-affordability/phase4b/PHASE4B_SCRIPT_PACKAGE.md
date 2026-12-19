# Why Buying a House in America Got So Hard: Phase 4B script package (Revision 4)

Episode 006 of The Epoch Ledger. This package is for final script approval.

Packaging is locked and unchanged:
- Title: "Why Buying a House in America Got So Hard".
- Thumbnails: primary C V3; alternatives A V4 and B V4; reserve C V4.

Files in this folder (`phase4b/`):
- `PHASE4B_SCRIPT_PACKAGE.md` is this document.
- `NARRATION_CLEAN.md` is the narration only.
- `SCRIPT_ANNOTATED.md` gives every line with its estimated timecode, claim references and notes.
- `RUNTIME_ESTIMATE.md` and `runtime_estimate.json` give the timing by chapter.
- `CHANGE_REPORT_V3_V4.md` is the concise comparison with Revision 3.
- `EVIDENCE_ADDENDUM_4B.md` holds the new evidence (4B-1 to 4B-6).
- `script_source.py` is the single source; `build_phase4b.py` rebuilds the outputs.

Revision 3 and all earlier files are preserved unchanged in `../phase4/`.

## 1. Narrative architecture

**The question.** Why does buying a first home feel out of reach in 2025, when the monthly payment of the early 1980s was heavier?

**The answer the film earns.** The barrier moved.
- In the early eighties, the hard part was keeping up with the payments. In 2025, it's getting through the door.
- The cost of getting in is the down payment, plus a price that has pulled away from income.
- It's hardest for one-income households and in the most expensive regions.
- For two-income households, the price-to-income ratio has barely changed since 1987.

### Motif 1: the down-payment clock (a model, labeled every time)

Each return to the clock carries new information instead of repeating it.

| Return | Time | What it adds |
|---|---|---|
| Hook | 0:00 | 9.5 years (2025), then disclosure, then 5.4 (1970) |
| How it works | 1:18–2:11 | Four parts; rounded arithmetic, with exact inputs on screen |
| One paycheck | 3:18 | Men 5.2 → 11.5; women 8.8 → nearly 14: the intermediate discovery |
| The rate wall | 6:10 | 7.2 years in 1981: the paradox resolved |
| Two paychecks | 10:00 | 5.7 → 5.9 (two earners) vs 11.5 (one earner) |
| Ending | 15:00–16:25 | Three readings, then the model's own flaw ("prices wait for you. They didn't."), then ×18 vs ×10 |

### Motif 2: the two walls (which one is higher)

| Appearance | Time | Use |
|---|---|---|
| Thesis | 0:55 | "Keeping up with the payments… getting through the door" |
| Named | 6:23 | Both walls always exist; in 1981 the payment wall was higher, in 2025 the entry wall is |
| Tested | 7:05–7:44 | 2020: the payment wall drops to a near-fifty-year low, but the entry wall stays at the 2025 level (4.9 years); then the payment wall comes back |
| Resolved | 15:42 | "The barrier moved" |

### Chapters

| # | Chapter | Starts | Length | Purpose | Forward pull |
|---|---|---|---|---|---|
| 0 | Cold open | 0:00 | 1:15 | Hook, disclosure, 1970, the 1981 paradox, fairness, thesis, open loop | "One kind of household… that door has hardly moved" |
| 1 | The Clock | 1:15 | 2:57 | The model; both clocks; not the same house; years of income; the single-paycheck discovery; the partial payoff | "On price alone, the early eighties look… easier" |
| 2 | The Rate Wall | 4:12 | 2:49 | Rates; *why* (inflation, the Fed in 1979); the illustration (41% vs 28%); parents; 7.2 years; the two walls; the series caution | The two walls, tested at once |
| 3 | The Window That Closed | 7:02 | 2:55 | 2020: one wall down, one up; rates double; 2022–23 the worst; lock-in; what it would take | "How far away 2020 is now" |
| 4 | One Paycheck, Two Paychecks | 9:57 | 1:46 | Full loop payoff; one earner; under-35 householders; regions | "Nearly eight in the Northeast" → why? |
| 5 | Why Prices Ran Ahead | 11:44 | 3:13 | The bust and the completions pointer; materials; land and zoning (unsized); investors, condensed and fully qualified | "The gap was already wide before they appeared" |
| 6 | Resetting the Clock | 14:54 | 1:49 | Three readings; the 2025 monthly estimate; the barrier moved; who it hits; "They didn't." | The ending |

### Open loops and payoffs

| Loop | Opened | Partial payoff | Full payoff |
|---|---|---|---|
| How is 9.5 computed? | 0:00 | 0:09 (disclosure) | 1:31–2:11 |
| 1981 payment heavier, yet buying was easier? | 0:29 | 0:42 (fairness line) | 5:18–6:23 |
| "One kind of household" | 1:07 | 3:44 ("It has two") | 10:00 |
| "Early eighties look easier" | 3:57 | | 4:15–4:58 (rates, and why) |
| Did our parents have it easier? (from the title) | title | 5:37 | 6:04 |
| What does the clock leave out? | 1:31 ("prices and pay hold still") | | 16:16–16:25 |

### Income definitions, kept apart on purpose

- Household income is defined at 1:31 and drives the clock, the shares and the regions.
- Individual full-time pay is labeled "a single paycheck" at 3:18; in the "what it would take" line it is "a median full-time worker's" share.
- Households by number of earners appear only from 1987, and the narration says so.

## 2. The opening, and why it works now

> Nine and a half years. Not to pay off a house. Just to save the down payment.
> That's a model, not anyone's real savings: a tenth of the median household's income, set aside each year toward twenty percent down on the median new home in 2025.
> For 1970, the same model gives five point four years.
> Yet in 1981, the monthly mortgage payment took a bigger share of household income than in 2025, with rates on home loans averaging more than fourteen percent.

- **The discovery is the first three words.** The number lands before any definition, and the contrast with paying off a mortgage gives it instant human scale.
- **The disclosure comes second, by design.** It is one sentence at about 0:09, with the full label (no interest, prices and pay held constant) on screen from frame 1. The opening never presents the model as observed behavior.
- **The 1970 contrast** arrives at 0:24, and the paradox begins at 0:29 and lands at about 0:33. That is within "approximately 30 seconds" but not under it.
  - The only way to bring the paradox under 0:30 is to cut the disclosure further. I recommend against that, because the disclosure is what makes the hook honest.
- **Fairness.** The 0:42 line ("the house itself cost those buyers less… their down payment came more than two years sooner") keeps faith with earlier generations before the first minute ends.
- **Alternatives** from Phase 4 (paradox-first and the household scene) were rejected again for the same reasons: each pushes the relevant number past 0:20. Their imagery (the passbook and jar, the 1981 rate board) remains in the visual plan.

## 3. Revision 4 narration

The full text follows; the annotated version is in `SCRIPT_ANNOTATED.md`.

### Cold open

Nine and a half years. Not to pay off a house. Just to save the down payment.

That's a model, not anyone's real savings: a tenth of the median household's income, set aside each year toward twenty percent down on the median new home in 2025.

For 1970, the same model gives five point four years.

Yet in 1981, the monthly mortgage payment took a bigger share of household income than in 2025, with rates on home loans averaging more than fourteen percent.

But the house itself cost those buyers less of their income, and in the same model, their down payment came more than two years sooner.

In the early eighties, the hard part of owning a home was keeping up with the payments. In 2025, it's getting through the door.

And for one kind of household, that door has hardly moved in nearly forty years.


### The Clock

Call it the down-payment clock. It doesn't measure how long people actually saved. It asks how long the saving would take if nothing else changed.

It has four parts: the price of the median new single-family home sold that year; twenty percent down; median household income, meaning everyone in the household combined; and a tenth of that income saved every year, earning no interest, while prices and pay hold still.

In 1970, the median new home sold for about twenty-three thousand dollars, and the median household earned under nine thousand a year. Saving a tenth of that, the down payment takes five point four years.

In 2025, the median new home sold for about four hundred seventeen thousand dollars, against a household income of about eighty-seven thousand. The clock reads nine and a half years.

It isn't the same house, and it isn't built in the same places. New homes grew from about fifteen hundred and sixty square feet in 1981 to more than twenty-five hundred by 2014, so part of the long climb bought more house.

Since 2014, new homes have been shrinking, yet from 2020 to 2025 the median price per square foot still rose by nearly thirty-eight percent. Size explains part of the long climb, not the recent one.

In years of pay, the median new home cost about two point seven years of household income in 1970, and four point eight in 2025.

On a single paycheck, the clock looks harsher. For a man earning the median full-time pay, it more than doubled, from five point two years to eleven and a half. For a woman on her own full-time pay, it was already eight point eight years in 1970, and nearly fourteen by 2025.

So the number of paychecks under one roof changes the answer, and that is where the household from the opening comes in. It has two.

On price alone, the early eighties look like an easier time to buy than 2025. In 1981, the median new home cost about three point six years of household income.


### The Rate Wall

The expensive part was the money.

In 1981, the average contract rate on conventional purchase mortgages was fourteen point one percent. In 1982, fourteen and a half. Those averages mix fixed and adjustable loans; by 1982, four in ten were adjustable.

Behind those rates was inflation. Consumer prices rose more than ten percent a year from 1979 through 1981. In October 1979, the Federal Reserve, chaired by Paul Volcker, changed how it ran monetary policy, with bringing inflation down as the aim.

Mortgage rates had risen from about ten and a half percent in 1979 to that fourteen-plus peak. Once inflation fell, to about three percent by 1983, they came down slowly: about twelve percent that year, and under ten by 1986.

Now an illustration. With twenty percent down on a thirty-year loan at those early-eighties rates, principal and interest would have taken about forty-one percent of median household income. The same illustration for 2025 gives about twenty-eight.

So if your parents bought in 1981, their monthly payment really was heavier than a 2025 buyer's. If they bought in 1970, they had both advantages: a price under three years of income, rates a little over eight percent, and a payment of about nineteen percent of income, among the lowest in this data.

Whether your parents had it easier depends on the year they signed.

The clock fills in the rest. In 1981, saving the down payment took seven point two years. In 2025, nine and a half.

Think of it as two walls. In 1981, the higher one was the monthly payment: buyers got in sooner, then paid more every month. In 2025, the higher one is the money you need before you can start.

One caution about those rates: figures before and after 2019 come from two different federal series, and the newer one runs a few tenths of a point higher. Next to the gap between fourteen percent and six, that's small.


### The Window That Closed

Around 2020, the payment wall dropped lower than it had been in almost fifty years. In the same illustration, principal and interest took about twenty and a half percent of household income, the lowest share since 1972. In 2021, the average purchase rate fell to about three point one percent.

The other wall stayed where it was. Even then, the median new home cost almost four point nine years of household income, about as much as in 2025.

Then the payment wall came back. Home prices kept climbing: an index that follows the same homes each time they resell rose about fifty-two percent from 2020 to 2025. And rates doubled, to six point three percent.

On the same loan at 2025 prices, going from the 2020 average of three point three percent to six point three raises the monthly principal and interest by about forty-one percent.

In this data, the worst years were 2022 and 2023, when the clock briefly passed eleven and a half years. 2025 was a little better, but no relief.

The cheap loans of that window are still out there. At the end of 2021, almost two-thirds of outstanding mortgages carried a rate under four percent. By mid-2026, about half still did. The average existing mortgage sits near four point four percent; a new buyer at the end of 2025 paid about six point one.

Trade a three percent loan for a six percent one, and the same balance costs far more each month, so some owners stay put. Economists call it lock-in. The rate gap is measured; how many homes it keeps off the market is inferred.

It's loosening. The share of mortgages at six percent or more has nearly tripled since 2021, to more than one in five.

To get back to a median full-time worker's 2020 payment share would take rates near three percent, prices about thirty-one percent lower, or pay about forty-six percent higher. None of those is a forecast. They measure how far away 2020 is now.


### One Paycheck, Two Paychecks

Now, the household with two paychecks. Census figures by number of earners begin in 1987. That year, for households with two earners, the median new home cost about two point nine years of income. In 2025, it still did. Their clock moved from five point seven years to five point nine.

In that one sense, two incomes kept pace. Their monthly payment still rose with rates, from about fourteen percent of income in 2021 to seventeen and a half in 2025.

Households with one earner went the other way: from about four point eight years of income in 1987 to five point eight in 2025, with a clock of eleven and a half years.

Among households headed by someone under thirty-five, the homeownership rate was about forty-one percent in 1982, and about thirty-seven percent in 2025.

Where you live widens the split. In 1975, the median new home cost between about three and three and a half years of local household income in every region. By 2025, it was around four and a half in the Midwest and the South, five and a half in the West, and nearly eight in the Northeast, where so few new homes sell that the figure is less precise.


### Why Prices Ran Ahead

Why did prices pull away from pay? There's no single cause, and some popular answers rest on thinner evidence than you might expect.

Start with the bust. In 2005, builders started about one point seven million single-family homes. By 2011, after the housing crash, starts were down three-quarters, to about four hundred thirty thousand. In 2025, at about nine hundred forty thousand, they were still forty-five percent below that peak.

Those slow years show up in a simple ratio. Across the 2010s, the country completed about eighty-four new homes for every hundred households it added, the lowest of any decade since the 1970s.

It's a pointer, not a shortage count. It leaves out demolitions and manufactured homes, and none of the published shortage estimates cleared our checks.

Building also got more expensive: prices for residential construction materials rose about forty-two percent from 2020 to 2025. Researchers and officials also point to land costs and local zoning rules, but neither has a national measure we can rely on, so we won't put a size on them.

Then there are the large investors that own thousands of rental houses. According to the Government Accountability Office, none owned more than a thousand homes in late 2011. They grew out of the foreclosure crisis, buying distressed homes in bulk. By June 2022, the thirty-two with more than a thousand homes each held nearly four hundred fifty thousand homes: about three percent of single-family rentals nationally.

But they cluster. In Atlanta, they held about a quarter of single-family rentals in 2022, a figure GAO cautions may be overstated. In six metro areas GAO examined in 2024, investors with five thousand homes or more owned four to twenty-two percent of single-family rentals, but no more than about three percent of all single-family homes, and their holdings fell that year.

The research GAO reviewed found they may have contributed to higher prices and rents after the crisis, mostly where they concentrated, while also helping stabilize some struggling neighborhoods. It doesn't measure their effect on affordability in the 2020s.

Where they concentrate, they're part of the local story. Nationally, the gap was already wide before they appeared: by 2008, the median new home cost about four point six years of household income.


### Resetting the Clock

Back to the clock: five point four years in 1970, seven point two in 1981, nine and a half in 2025.

And the down payment only gets you through the door. We estimate the monthly cost of the median new home in 2025, with twenty percent down, at about twenty-five hundred dollars for principal, interest, property tax and insurance, using 2023 tax and insurance ratios from the American Housing Survey. That's about thirty-five percent of median household income, before repairs, utilities or fees.

The barrier moved. In the early eighties, it was the monthly bill. In 2025, it's getting in, against a price that has pulled away from income, most of all from a single income, with rates about double their 2021 low on top.

It's highest for one-income households and in the most expensive regions. For two-income households, the price-to-income ratio has barely changed in nearly forty years.

And the clock is generous in one way: it assumes that while you save, prices wait for you.

They didn't. Between 1970 and 2025, median household income rose about tenfold. The price of the median new home rose almost eighteen times over. That gap, eighteen against ten, is what turned five point four years into nine and a half.

## 4. Runtime (Kokoro bm_george, speed 0.95)

Calibrated on Episode 005's measured narration (125.9 wpm of speech, 0.55 s between lines, 2.5 s at chapter changes); the cross-check is at 116.7 wpm overall.

| Chapter | Words | Lines | Starts | Est. length |
|---|---|---|---|---|
| Cold open | 147 | 10 | 0:00 | 1:15 |
| The Clock | 344 | 20 | 1:15 | 2:57 |
| The Rate Wall | 324 | 23 | 4:12 | 2:49 |
| The Window That Closed | 336 | 23 | 7:02 | 2:55 |
| One Paycheck, Two Paychecks | 205 | 12 | 9:57 | 1:46 |
| Why Prices Ran Ahead | 374 | 23 | 11:44 | 3:13 |
| Resetting the Clock | 208 | 14 | 14:58 | 1:49 |
| **Total** | **1938** | **125** | | **16:47** |

- Cross-check at 116.7 wpm overall: **16:36**.
- Expected narration runtime: **16:36–16:47**, before visual holds the edit may add (typically 30–60 s across a film this length).

With 30–60 s of title, chapter and end-screen holds, the finished film should run about **17:05–17:45**. The runtime came from the content, not a target: Revision 4 adds about 80 s of new material (the 1979–81 history and the single-paycheck discovery) and removes a similar amount of repetition, spoken arithmetic and investor detail.

Optional cuts, none of which removes a qualifier:
1. c2_10, the series caution (about 20 s): it can move to an on-screen note.
2. c2_04, rates coming back down after 1983 (about 20 s).
3. c4_05: the regional ratios can go on screen with one spoken sentence (saves about 20 s).

## 5. Retention-focused editorial review

The Episode 005 benchmarks (43% retained at 0:30, 27% at 3:17, 17.9% average percentage viewed) come from a small sample. They show where viewers left, not why, so they are treated as diagnostics only.

**0:00–0:30.**
- The discovery comes in the first second, followed by a plain disclosure, the 1970 contrast and the start of the paradox.
- There is no channel intro, no question opener and no definition before the number.

**0:30–1:15.**
- The paradox is resolved fairly, the thesis is stated in a line the film returns to, and the open loop is planted.

**1:15–4:12 (the risk zone in Episode 005).**
- The spoken arithmetic is cut to rounded figures; the exact inputs live on screen.
- New information arrives about every 15–20 s:
  - the model;
  - 1970;
  - 2025;
  - not the same house;
  - price per square foot;
  - years of income;
  - the single-paycheck jump at 3:18;
  - the loop's partial payoff at 3:44;
  - a hard turn into the rates at 3:57.
- The section no longer depends on visuals to hold attention. The 3:18 discovery and the 3:44 reveal are payoffs in their own right, placed just before Episode 005's 3:17 drop point and just after it.

**4:12–7:02.**
- This is the turn: why rates were 14%, told as history (inflation and the Fed in 1979).
- Then the illustration, the parents' question ("depends on the year they signed"), the 1981 clock and the two walls.
- The series caution at 6:42 is the one dry moment and can move on screen if needed.

**7:02–9:57.**
- Recent memory: one wall down, one wall up, then rates double.
- The worst years are 2022–23, not 2025.
- Lock-in, and what it would take.

**9:57–11:44.**
- The full payoff: two paychecks versus one.
- The regional split is the visual change of scene.

**11:44–14:54.**
- The film's one question opens the chapter.
- The bust is linked to the completions pointer without claiming a cause.
- Investors take 1:43, down from about 2:00, with every qualifier kept. The longest stretch without a new headline number is about 20 s (c5_08, the research findings).

**14:54–end.** The three clocks, the 2025 monthly estimate, "the barrier moved", and the ending turn: "it assumes… prices wait for you. They didn't."

**Language.**
- One rhetorical question in total.
- No em or en dashes in the narration.
- No people, testimony or events are invented; the only named person is Paul Volcker, from the Board's own transcript.
- No political blame, no forecast and no advice.

## 6. Visual storytelling opportunities (STANDARD §3F, preliminary)

This is not a storyboard. Each chapter gets its own world, chosen for what the narration is doing.
- Continuity comes from the clock, the walls and purposeful transitions, not from a shared background.
- Dark, navy and gold are not defaults. The C V3 hourglass darkness appears only where the narration is about waiting.
- Episode 005's transitions set the quality bar; Episode 006's devices (clocks, walls, doors, blueprints, coupon books, mailboxes) are its own.

| Chapter | World | Palette and light | Camera and depth | Key devices | Transition out |
|---|---|---|---|---|---|
| Cold open | A 2025 apartment kitchen at night, a phone banking app; a match cut to a 1970 Formica table with a passbook; then a 1981 savings-and-loan rate board | 2025 cool LED; 1970 warm afternoon, avocado and mustard; 1981 wood paneling under fluorescent light | Locked-off close-up on the hourglass, opening to a symmetrical split; a push into the rate board | "Nine and a half years" against a mortgage stamped PAID that dissolves: not to pay it off; model label from frame 1 | A door, seen from outside, for "getting through the door" |
| 1. The Clock | An accountant's desk, then an architect's blueprint table, then a pay-envelope desk | Cream paper, blue pencil, graphite; even overhead daylight | Top-down macro; four objects for the model's four parts; floor plans growing and shrinking | Exact inputs as ledger entries while the narration rounds; one-paycheck clocks for a man and a woman; "It has two": two envelopes slide together | A blueprint folds into a 1981 coupon book |
| 2. The Rate Wall | 1979–81: price stickers being re-marked on a grocery shelf (inflation, illustrative); the FOMC transcript pages on an archive desk (public domain, cited to the Board); then a 1981 loan office | Sodium-orange and brown, period film grain; archive reading-lamp amber | Macro on re-marked prices; slow tilt down the typescript; low angle as coupon books stack into the payment wall | CPI bars above 10%; three clock faces; the two walls as physical barriers, one at the mailbox (the monthly bill) and one at the front door (getting in), each changing height | A typed card for the series caution; the mailbox wall lowers |
| 3. The Window That Closed | A 2021 closing table in spring sun; then a suburban street at golden hour | High-key spring light cooling toward dusk; tilting blinds | Dolly along mailboxes tagged 3%, 3%, 4%, 6%; a vertical aerial for "about half still did" | The payment wall drops while the door wall stays; a blind closes as rates go from 3.1% to 6.3%; three "what it would take" dials stamped "not a forecast" | Street lights come on; cut to a census office |
| 4. One Paycheck, Two Paychecks | A late-1980s Census office (green-bar printouts), then two present-day households side by side | Institutional green-grey, then warm domestic lamps | Split screen; a relief map of the U.S. on a table with the regions rising as blocks | Two earners' flat line from 1987; the Northeast block hatched "small sample" | The map pulls back into a building site |
| 5. Why Prices Ran Ahead | One lot over time: 2005 framing at dawn, 2011 overgrown, 2025 half-built; then a GAO report reading room | Raw lumber and dusty ochre; then document whites | Locked-off time-lapse plate; overhead on annotated report pages | 84 houses for 100 households, stamped "pointer, not a shortage count"; land and zoning on a blank survey plat stamped "not measured"; investors drawn with two denominators side by side | A report page turns into the opening kitchen |
| 6. Resetting the Clock | The 2025 kitchen at night; a porch with a monthly bill stack; a street of lit windows | The cold open's palette at night; warm windows | Three hourglasses; a slow pull-back from one door | PITI as four bills, labeled "estimate, 2023 AHS ratios"; a price tag drifting away while the hourglass runs ("They didn't."); ×18 vs ×10 | End screen |

## 7. Remaining factual and narrative limitations

**The model.**
- The clock is a model: no interest, prices and pay held constant, new homes sold only. It is disclosed at 0:09 and 1:18 and labeled on screen throughout.
- The payment shares (41%, 28%, 20.5%, 19%) are illustrations (20% down, 30-year term, average contract rate), labeled as such.

**Comparability.**
- MIRS and NMDB rates differ by about 0.3–0.4 points; this is narrated.
- The 1981–82 averages mix fixed and adjustable loans; this is narrated.
- The sold-homes size series starts in 1981.
- The 1970 payment low quoted is 19%; the series low is 18.9% (1971).

**The 1979–81 history.**
- It is context, not attribution. The film does not quantify how much of the mortgage-rate rise came from the Fed's policy change. No policy-rate level is narrated, because no federal funds series was retrieved.

**Coverage.**
- Earner-type data start in 1987; regions start in 1975.
- The Northeast figure rests on a small sample; this is narrated.
- The lock-in figures for mid-2026 are partial-year.
- The repeat-sales index is not compared in level with the new-home median.
- The "what it would take" line uses BLS full-time earnings, not household income; this is labeled.
- The 2025 PITI is an estimate using 2023 AHS ratios and excludes repairs, utilities and fees; this is narrated.

**Causes.**
- There is no shortage figure, and the completions ratio is a pointer.
- Land and zoning are not sized.
- On investors: definitions differ (1,000+ homes nationally vs 5,000+ in the six metros); the six metros are not a national sample; the Atlanta share may be overstated; "may have contributed"; their effect on 2020s affordability is unmeasured.
- Lock-in's effect on supply is inferred.
- Under-35 ownership is descriptive only.

**Narrative.**
- There is no real testimony, so the human weight comes from the viewer's own situation, the parents' question and the single-paycheck clocks.
- The film offers no forecast and no advice.
- The 0:29 start of the paradox is a deliberate trade for an honest disclosure.

## 8. Approval gate

This is the Phase 4B final script approval gate. Nothing beyond text has been produced: no narration audio, storyboard, animation or render.
