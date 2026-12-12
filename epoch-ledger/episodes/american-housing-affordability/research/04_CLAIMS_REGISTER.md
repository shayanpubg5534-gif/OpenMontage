# 04 — Claim-by-claim evidence register (Phase 2B revision)

**Status key**
- **V:** verified against the primary source.
- **C:** calculated from verified inputs.
- **I:** illustrative; depends on a disclosed assumption.
- **R:** robust; holds under every available income definition (see `model_2b_outputs.json` → `robustness`).
- **U:** unresolved or unsupported; do not use.
- **X:** withdrawn or corrected.

"Wording constraint" is research guidance, not narration.

## Prices, size and quality

| # | Claim | Evidence | Status | Wording constraint |
|---|---|---|---|---|
| 1 | Median new single-family house sold: $23,400 (1970); $417,400 (2025) | Census NRS | V | "Median new home sold". **Never "the same house".** |
| 2 | In 2025 dollars, 1970's median is $194,162 (CPI-U) or $162,064 (Census income-table deflator). The real rise is about 2.2× to 2.6×. | CPI-U; Census factor | C | Name the deflator and give the range |
| 3 | The new-home median peaked in 2022 ($434,500) and has fallen since; October 2026 (monthly) was $391,300. | NRS | V | Not a "crash". Builders shifted to smaller homes. |
| 14 | Median new home sold grew from 1,560 sq ft (1981) to 2,526 (2014), then shrank to 2,194 (2025). The completed-homes series gives 1,525 sq ft in 1973. | Census CHARS | V | Size explains part of the long-run rise |
| 15 | Median lot: 10,125 sq ft (1976) vs 8,307 (2025). The low was 7,819 (2019). | CHARS | V | |
| 16 | Median price per sq ft of new homes sold: $112.47 (2020) → $154.79 (2025) | CHARS | V | The series starts in 2002, so no 1970 comparison |
| 17 | The FHFA house price index (repeat sales, so quality held roughly constant) rose 52% from 2020 to 2025, vs 26% for the new-home median | FHFA HPI, NRS | C | An index is not a price. Never mix their levels. |

## Prices and income (each income definition kept separate)

| # | Claim | Evidence | Status | Wording constraint |
|---|---|---|---|---|
| 4a | The median new home cost 2.68 years of median **household** income in 1970 and 4.77 in 2025 | NRS ÷ Census H-5 | C, **R** for 1970 vs 2025 | Under every definition available in 1970, the ratio rose by 56–121% (women full-time +56%, household +78%, men full-time +121%) |
| 4b | For men working full-time: 2.61 → 5.77. For women working full-time: 4.40 → 6.87. | NRS ÷ P-38 | C | |
| 4c | **Two-earner households: about 2.9–3.0 in 1987, 2008, 2020 and 2025.** No deterioration since 1987. | NRS ÷ H-12 | C | **Major qualifier.** The squeeze falls on single-income buyers. |
| 4d | One-earner households: 4.84 (1987) → 5.77 (2025) | H-12 | C | |
| 5 | On a household basis, 2025 (4.77) is below 2022's peak (5.83) and was also matched in 2004–07, 2012–18 and 2020–24 | `model_2b_household_series_1967_2025.csv` | C | Not "a record". Being "near the top of its range since 1967" is supportable. |
| — | **Withdrawn:** "1970: 3.3× production-worker pay". It spliced a BLS average into a median comparison. | — | X | Use Census H-5 or P-38 instead |

## Rates and payments

| # | Claim | Evidence | Status | Wording constraint |
|---|---|---|---|---|
| 6 | The average contract rate on conventional purchase loans was 14.13% in 1981 and 14.49% in 1982 (14.70% and 15.14% including fees). In 1982, 41% of loans were adjustable. | FHFA MIRS | V | Annual average of a mix of fixed and adjustable loans; it is not "the 30-year fixed rate" |
| 7 | The average rate on all purchase mortgages was 3.1% in 2021 and 6.3% in 2025 (NMDB, including FHA, VA and ARMs; 86.8% were 30-year fixed in 2025) | NMDB | V | The source changes in 2019 (MIRS before, NMDB after). NMDB runs 0.3–0.4 points higher in overlap years. |
| 8 | The monthly burden was heavier in 1981–82 than in 2025 under every definition: household 41% vs 28%; men full-time 39% vs 34%; women full-time 66% vs 41%; BLS median 54% vs 40% | Model | I, **R** | "In this illustration (20% down, 30-year)" |
| 9 | On household income, the 2025 P&I share (28%) was exceeded in 1978–91, 2005–07 and 2022–24 | Household series | I | "High, not unprecedented" |
| 10 | The 2020 burden (20.5% of household income) was the lowest since 1972; only 1967–68 and 1970–72 were lower in 1967–2025 | Household series | I | The 1971 low was 18.9% |
| 11 | At the 2025 price, the rate rise from 3.3% to 6.3% raises P&I on the same loan by about 41% | Formula | C | |
| 12 | Returning to the 2020 burden would require a rate of about 3.1%, or a price about 31% lower, or about 46% higher pay (BLS median basis) | Sensitivity | I | "What it would take", not a forecast |
| 13 | Years to save a 20% deposit at 10% of income: household 5.4 (1970) → 9.5 (2025); men full-time 5.2 → 11.5; women full-time 8.8 → 13.7. Two-earner households: 5.7 (1987) → 5.9 (2025). | Model | I, **R** for 1970 vs 2025 | The savings assumption must be on screen. The two-earner nuance is required. |
| 13b | Deposit for the median new home: 20% = $83,480; 10% = $41,740; 5% = $20,870 (2025) | Model | C | |
| 13c | Low-deposit costs, 2025: 5% down means $2,454 P&I plus about $132–330 mortgage insurance a month; 10% down means $2,325 plus about $94–250 | Model | I | Mortgage insurance is an assumption range |
| 13d | Monthly PITI (P&I, property tax and homeowners insurance; not every ownership cost) at 20% down was $2,514 in 2025: about 34.5% of median household income, or 42% of a one-earner household's | AHS ratios applied | I | The tax and insurance ratios are measured for 2023; applying them to other years is an assumption |

## Ownership, lock-in and supply

| # | Claim | Evidence | Status | Wording constraint |
|---|---|---|---|---|
| 18 | Under-35 homeownership: 41.2% (1982), 41.0% (2008), 39.1% (2020), 38.2% (2021), 37.0% (2025) | Computed from HVS Table 15; published Table 19 quarterly means agree within 0.1 point (2008 40.95, 2020 39.15, 2021 38.17, 2025 37.1) | **V** (validated) | 2026 quarters: 36.8, 35.2, 36.6 |
| 19 | 49.1% of outstanding mortgages are below 4% (Q2 2026), down from 64.2% (Q4 2021). The average outstanding rate is 4.4%, vs 6.1% on new purchase loans (Q4 2025). | NMDB, release of 30 Sep 2026 | V | Lock-in is an inference from the rate gap |
| 20 | Loans at 6% or more rose from 7.8% to 22.5% of the outstanding stock | NMDB | V | |
| 21 | Single-family starts fell 75% from 2005 to 2011 and remain 45% below 2005 | Census NRC | V | |
| 21b | 2010s: 0.84 completions per added household, the lowest of any decade since the 1970s (CPS HH-1) | NRC ÷ HH-1 | C | Demolitions and manufactured homes are not counted. This is a pointer, not a shortage estimate. |
| 22 | "Shortage of X million homes" | — | U | No cleared estimate |
| 24 | Material input prices for residential construction rose 42% from 2020 to 2025 | BLS PPI | V | Materials only |
| 25 | Regional price ÷ regional household income, 2025: Northeast 7.89, West 5.56, South 4.62, Midwest 4.51. All four regions were between 3.15 and 3.57 in 1975. | NRS Q6 ÷ H-6 | C | The Northeast sample is small |

## Investors and first-time buyers

| # | Claim | Evidence | Status | Wording constraint |
|---|---|---|---|---|
| 23 | Investor activity | NMDB: non-owner-occupied share of **mortgage-financed** purchases, 4.3% (2025). Institutional ownership: see claims 33a–33h (GAO). | **V (narrow)** | Cash purchases are excluded, so the 4.3% **must not** be used to dismiss investor activity. **Investor purchase activity of all sizes, nationally, stays unmeasured here.** |
| 28 | First-time buyers made up 54.5% of purchase mortgages in 2025 | NMDB | V (narrow) | Says nothing about how many people **cannot** buy, and does not show easy affordability. Use only as context, if at all. |
| 29 | Average debt-to-income of purchase borrowers rose from 36.4% (2021) to 39.2% (2025) | NMDB | V | |

## Data-field notes

| # | Claim | Evidence | Status | Wording constraint |
|---|---|---|---|---|
| 31 | The NMDB "average payment" field is not principal and interest | Gap vs computed P&I is 1.2–1.35% of value a year in 2021–25, matching the AHS tax-plus-insurance ratio (1.32%). It varies with product mix in 1998–2007. | C (resolved for use: **do not use**) | FHFA documentation does not define the field's contents |

---

## Final closeout (research phase)

### Approved opening concept: the modelled down-payment clock

| # | Claim | Evidence | Status | Wording constraint |
|---|---|---|---|---|
| 32 | **Approved by the user as the leading opening concept.** Saving for a 20% deposit on the median new home sold takes **5.4 years (1970)** vs **9.5 years (2025)**. | 20% × Census NRS median price ÷ (10% × Census H-5 median household income). 1970: $4,680 ÷ $873.40. 2025: $83,480 ÷ $8,746. Inputs: $417,400 and $87,460, independently re-confirmed by the user's reviewer. | I (modelled) | Must be labelled as a **model**: 20% deposit; saving 10% of gross median household income each year; income and price held constant at that year's values; no interest earned. **Never** present it as how long people actually saved. Do not say "the same house". |

### Editorial constraints that apply to every claim

1. "Two-earner households kept pace" refers **only** to the price-to-income ratio (claim 4c). Their P&I share still rose: 13.6% (2021) → 17.5% (2025).
2. PITI (P&I, property tax, homeowners insurance) is **not** every cost of homeownership. It excludes maintenance and repairs, HOA fees, utilities, closing costs and, where applicable, mortgage insurance.
3. Rate comparisons across eras must keep the measurement qualifier:
   - MIRS (1963–2018): conventional purchase loans only; a mix of fixed and adjustable rates.
   - NMDB (2019–2025): all purchase loans.
   - NMDB runs about 0.3–0.4 points higher where both exist.
4. The literal same-house comparison is **withdrawn** everywhere (claims 1 and 2; hooks; visuals).
5. **2025 remains the latest complete comparison year.** 2026 observations are labelled partial.
6. Land, zoning and the size of any supply shortage are **unquantified** (claims 21b and 22). The film may name them as factors that researchers and officials discuss, but may not state their size or a causal share.
7. **Title flag for final editorial review:** "Why Your Parents Could Afford a House and You Can't" generalises across generations, households and regions. The evidence varies by income type (two-earner households' ratio is flat since 1987), by region (Midwest 4.51 vs Northeast 7.89) and by era (1981–82 payments heavier than 2025). It needs final review before packaging.

### GAO reports (investor ownership): reviewed 2026-12-10

Full extraction, with pages, figures, definitions, dates and limitations: `10_GAO_INVESTOR_EVIDENCE.md`.

Rules for every claim below:
- Each figure must carry its own definition on screen (≥1,000 homes, or ≥5,000 homes in at least five MSAs).
- Each figure must name its denominator (single-family **rentals** or **all** single-family homes) and its date.
- Credit: "Source: U.S. Government Accountability Office, GAO-xx-xxxxxx (date)". No implied endorsement.

| # | Claim | Source (printed page / figure) | Status | Wording constraint |
|---|---|---|---|---|
| 33a | Large institutional single-family landlords emerged after the 2007–2009 crisis by bulk-buying foreclosed homes, often for cash. As of late 2011, no single investor owned more than 1,000 homes. | GAO-24-106643, Highlights; pp. 9–11 | V | History only |
| 33b | By 2015 they owned an estimated 170,000–300,000 homes, about 1–2% of single-family rentals. | GAO-24, pp. 10–11, fn. 19 | V (range) | Show the range. Definitions vary across studies. |
| 33c | June 2022: 32 investors with more than 1,000 homes each owned nearly 450,000 homes in total, **about 3% of single-family rental homes nationally**. End of 2022: the five largest owned about 300,000 (nearly 2%). | GAO-24, p. 13, fn. 31 (Urban Institute data); GAO's own filings analysis | V | The denominator is **rentals**, not all homes. Credit "Urban Institute data, as reported by GAO" for the 450,000. |
| 33d | Concentrated in Sunbelt metros. As of June 2022 they held about 25% (Atlanta), 21% (Jacksonville) and 18% (Charlotte) of the single-family **rental** market. | GAO-24, pp. 14–15, Fig. 6 (p. 16) | V (upper bound) | GAO says these shares **may be overstated**. Regional, not national. |
| 33e | Six selected metros, 2024 (≥5,000-home definition): 4–22% of single-family **rentals**, but under 1% to 3% of **all** single-family homes. Jacksonville rose from 7% to 22% of rentals between 2018 and 2024. | GAO-26-108675, Fig. 2 (p. 4); Fig. 5 (pp. 12–13) | V | The sample is **nongeneralizable**. Never present it as national. Not comparable with 33d. |
| 33f | In those six metros, holdings grew fastest in 2021–2023, then declined in all six in 2024. Dallas and Phoenix held about 30,000 each in 2024. Growth includes new construction (for example, nearly 15% of Nashville holdings were newly built). | GAO-26, pp. 4, 11–13, 16; Figs. 1, 4, 8 | V | Stock change, not purchases |
| 33g | Between 17% and 35% of institutional acquisitions in 2018–2024 (six metros) were bought from owner-occupants. Annual sales were small; the average annual share sold to owner-occupants ranged from 38% (Seattle) to 64% (Nashville). | GAO-26, pp. 15–18; Figs. 8–9 | V | Flows in six metros only |
| 33h | Effects on affordability: studies GAO reviewed found institutional investors **may have contributed** to higher prices and rents after the crisis, especially where they were concentrated. They also helped stabilise distressed neighbourhoods. Effects on homeownership were associations. | GAO-24, pp. 17–21 | **V as a literature summary; causal effect not established for today** | The price studies cover the crisis and post-crisis years only (p. 18, fn. 44). Several use definitions that include small investors. "Few of the effects... can be attributed directly to institutional investors versus investors more generally" (p. 17). **Do not say investors caused the 2020s affordability decline. Do not say they had no effect.** |
| 33i | National institutional share of **all** single-family homes | — | **U** | Neither report gives one. GAO-26 (p. 1) says public data are lacking. |
