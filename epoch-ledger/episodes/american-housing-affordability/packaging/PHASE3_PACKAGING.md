# Episode 006, Phase 3: titles and thumbnails (for review; nothing locked)

> **V1 (preserved).** Superseded for review by Phase 3B (`PHASE3B_PACKAGING.md`, V2 renders).

Status: **at the Phase 3 approval gate.**
- No title is locked.
- No vidIQ credits were used. Title C is unscored.
- No scriptwriting, narration, storyboards or animation have been done.

## Files

**In this folder (committed):**
- `build_thumbs_v1.py`: the three thumbnails.
- `build_mobile_v1.py`: the mobile comparison sheets.
- `peeps_thumb.py`: the people.
- `fonts/`: font files.

**Rendered previews** are in `previews/v1/`, which is not committed: media goes only to the private renders repository. The backup is in `openmontage-renders/ep006-housing/packaging/phase3/`.

| File | What |
|---|---|
| `thumb_{A,B,C}_*_1920x1080.png` | Masters (lossless; over YouTube's 2 MB limit, so use the JPG for upload) |
| `thumb_{A,B,C}_*_1280x720.jpg` | Upload-size previews (about 110 KB each) |
| `mobile_feed_android360.png`, `mobile_feed_iphone390.png` | Each thumbnail with its paired title in a generic phone feed, at 360 pt (small Android) and 390 pt (iPhone) widths, 2× density |
| `small_sizes_actual_pixels.png` | 246×138, 168×94 and 120×68 at actual pixels (search, up next, sidebar) |

**Rebuild:**
```bash
python3 peeps_thumb.py work/peeps
```
```bash
python3 build_thumbs_v1.py
```
```bash
python3 build_mobile_v1.py
```

## Asset licensing

| Element | Source | Licence |
|---|---|---|
| People | Open Peeps (Pablo Stanley), through the production character layer (`kit/peeps.py`) | CC0 |
| Houses, cash bundles, ladder, hourglass, coins, signs, skies | Original vector art drawn in `build_thumbs_v1.py` | Ours |
| Type | Inter Display Black and ExtraBold; Fraunces 800 | SIL OFL |

- No stock imagery, no AI-generated images and no third-party photos were used.
- The cash bundles are stylised green blocks with a paper band. They carry no portraits, seals, serials or denominations, so they do not reproduce U.S. currency.
- No platform branding appears in the mobile mock-ups.

## 1. Titles (not locked)

| | A. Why Your Parents Could Afford a House and You Can't | B. How the American Dream Became Unaffordable | C. Why Buying a House on One Income Got So Hard |
|---|---|---|---|
| vidIQ | 99 (existing) | 86 (existing) | Not scored (no credits authorised) |
| Length | 51 characters; fits two mobile lines | 41 characters | 44 characters |
| Emotional appeal | Highest: personal, generational, a little provocative | Medium: national and abstract; "American Dream" is a familiar phrase | Medium-high: concrete, relatable household pain |
| Curiosity | High (the "why", plus the implied unfairness) | Medium (the "how" promises a history) | High (a specific mechanism the viewer can test against their own life) |
| U.S. relevance | High | Highest (explicitly American) | High |
| Factual accuracy | **Weakest.** See below. | Defensible as framing: every affordability measure we hold for the median household is worse in 2025 than in 1970. "Unaffordable" is absolute, but it is rhetoric about a dream, not a statistic. | **Most precise.** Price ÷ income rose for one-earner households (4.84 → 5.77, 1987–2025) and for full-time single earners (men 2.61 → 5.77, women 4.40 → 6.87, 1970–2025). Two-earner households stayed flat (2.86 → 2.94). This is our sharpest verified finding. |
| Mobile readability | Good | Best (shortest) | Good |
| Fit with The Epoch Ledger | Medium. It leans toward the YouTube "you vs them" register more than our documentary voice. | High. It reads like a documentary. | High. It is specific, explanatory and evidence-led. |

**Factual risks:**
- **Title A:**
  - "Your parents": most viewers aged about 25–35 have parents who bought in the 1980s–90s, not 1970. Payments in 1981–82 took a larger share of income than in 2025 (P&I 41.5% vs 28.4%).
  - "You can't" is absolute, yet first-time buyers made up 54.5% of purchase mortgages in 2025.
  - It is already flagged for final editorial review. It is defensible only if the film confronts the 1981 exception head-on, which the approved interest-rate paradox does.
- **Title B:** low risk. "American Dream" is a cliché and may read as generic among many housing videos.
- **Title C:**
  - Some viewers may read it as nostalgia for a single-breadwinner era, or as political or gendered framing.
  - It narrows the promise to one-income households, so the film must make that comparison central.
  - The down-payment clock (household income) would need its own on-screen label so the two measures are not conflated.

**My reading, before your independent review:**
- A has the strongest click pull, but it carries the most accuracy debt.
- C is the most truthful hook and is unusually specific for this topic. It is worth one paid score if you approve the credits.
- B is the safest, but it is also the least distinctive.

## 2. Thumbnails

### Concept A: OUT OF REACH
A warm-lit house sits on top of a tower of cash bundles at dusk. A young buyer stands at the base, and a ladder leans on the tower but ends well short of the house. Text: **OUT OF / REACH** (white over gold).
- **Recommended title:** A (Why Your Parents Could Afford a House and You Can't). Alternative: C.
- **Why it works:** one idea that reads in under a second, even at 120 px. The short ladder adds a second beat (effort that falls short) without adding clutter. The warm house against a cold sky follows the series' colour grammar (warm = home and hope).
- **Strengths:**
  - Best small-size legibility of the three.
  - The highest-contrast headline.
  - The emotional stake is immediately clear.
- **Weaknesses (honest):**
  - "House on a pile of money" and "OUT OF REACH" are familiar housing-video tropes, so it is less ownable.
  - Open Peeps figures face the camera, so the buyer does not look *up* at the house. The "longing" beat relies on the ladder.
  - Little of the Epoch Ledger "ink on warm paper" identity survives. It reads more like general YouTube explainer art.
- **Factual and perception risks:**
  - Money as the barrier is consistent with our evidence (deposit years and price ÷ income).
  - Some viewers will read it as "prices only", which hides the rate story. The film covers rates, so this is acceptable.
  - No numbers, no claims.

### Concept B: SAME DREAM. NEW PRICE.
A torn-paper split. On the left, a warm 1970-toned print: a modest ranch house with a SOLD sign and a young person walking home. On the right, cold 2025 dusk: a larger modern house with a FOR SALE sign and a young person with arms crossed.
- **Recommended title:** A (the parents ↔ 1970 contrast completes it). Avoid pairing with title B: "dream" would repeat.
- **Why it works:**
  - "Then vs now" is instantly understood.
  - The two houses are **deliberately different**: the 2025 one is visibly larger. That is accurate: the median new home sold was about 41% larger in 2025 (2,194 sq ft) than in 1981 (1,560 sq ft), the first year of that series (claim 14). It also avoids the withdrawn "same house" claim.
  - The years 1970 and 2025 are context labels, not claims.
- **Strengths:**
  - Carries the generational story with no title needed.
  - The warm/cool split follows the series' colour meanings.
- **Weaknesses (honest):**
  - The busiest of the three: two houses, two signs, two people and two years. Detail turns to noise at 168 px and below, though the headline still reads.
  - Split-screen then/now is the most common composition in this genre.
  - The flat vector houses read closer to clip art than to "premium documentary".
  - The modern house is the weakest drawing in the set.
- **Factual and perception risks:**
  - "SOLD" in 1970 may suggest buying was easy then. Our data say it was easier on price ÷ income and deposit, but not universally.
  - "SAME DREAM" is fine, but it nudges toward the 1970-vs-today framing that the title flag warns about.

### Concept C: HOW MANY YEARS?
A tall hourglass: gold coins drain from the top bulb and pile into a half-built golden house below, its roof still a dashed outline. A tired young saver sits by the base. Text: **HOW / MANY / YEARS?**
- **Recommended title:** C (Why Buying a House on One Income Got So Hard) or A. It is the natural pair for the approved down-payment-clock opening.
- **Why it works:**
  - It is the only concept that states the documentary's actual hook (time to save a deposit).
  - It does so with a question rather than a number, so it cannot be read as a measured saving time.
  - The unfinished house reads as "not yet". The question invites the click without overclaiming.
- **Strengths:**
  - The most original and ownable metaphor.
  - The strongest link to the opening, so the thumbnail promise matches the first 30 seconds.
  - A calm, premium palette closest to the series' identity.
- **Weaknesses (honest):**
  - The headline takes three lines, using more of the frame for text.
  - The lower bulb is mostly empty dark glass.
  - The house inside the glass is small, so the "housing" subject depends on a 30–60 px shape on phones. At 120 px it could read as "a video about time or money" in general.
  - The seated figure is secondary and nearly disappears at small sizes.
- **Factual and perception risks:**
  - Very low. No figure appears.
  - If the title is C, the clock in the film uses household income, not one income, so the film must label which income each comparison uses.

## 3. Comparison and recommendation (not a lock)

| | A | B | C |
|---|---|---|---|
| Instant comprehension at 168 px | **Best** | Fair | Good |
| Click curiosity | Medium (states the problem) | Medium | **Highest** (an open question) |
| Distinctiveness | Low | Low | **High** |
| Documentary identity | Medium | Medium | **Highest** |
| Factual safety | High | Medium-high | **Highest** |
| Fit with the approved opening | Indirect | Indirect | **Direct** |

**Recommendation for testing:** **C + title C** as the lead pairing, with **A + title A** as the A/B-test alternative.
- C is the most distinctive and the most honest to the evidence, and it matches the opening.
- A is the most immediately legible, which is what a 2.1% CTR baseline argues for.
- I would not lead with B.

**Improvements I would make before final** (not done; awaiting your direction):
- C: enlarge the house in the lower bulb by about 40%, warm the lower bulb, and try a two-line headline ("HOW MANY / YEARS?").
- A: add warm paper grain and a ledger-rule horizon to bring the series identity back.

**Not checked:** I have no copy of Episode 005's thumbnail in either repository, so I could not verify against it directly. None of these uses a chart, a ticker or a split-number layout. Please confirm during review.
