# 04 — Claim-by-claim evidence register

**Status key**
- **V**: verified against the primary source, with the figure taken directly from it.
- **C**: calculated from verified inputs using the methodology in 05.
- **I**: illustrative, because it depends on a disclosed assumption.
- **U**: unresolved or not supported; must not be used on screen yet.

"Safe wording" is a research constraint for later phases. It is not narration.

| # | Claim | Evidence | Status | Safe wording constraint |
|---|---|---|---|---|
| 1 | The median price of a new single-family house sold was $23,400 in 1970 and $417,400 in 2025. | Census NRS annual | V | Say "new houses sold", not "homes" in general |
| 2 | After inflation, that is $194,162 vs $417,400 (2025 dollars): about 2.15×. | CPI-U annual averages | C | Name the CPI-U adjustment |
| 3 | The new-home median peaked in 2022 at $434,500 and fell in 2023, 2024 and 2025. Oct 2026 (monthly) was $391,300. | Census NRS annual and monthly | V | Do not call it a "crash". The monthly figure is volatile and NSA. |
| 4 | In 1970 a production worker's annual pay covered about 30% of a median new home's price (price ≈ 3.3× pay); in 2025 it covered about 16% (≈ 6.4×). | NRS ÷ (CES average hourly earnings × 2,080) | I | "Roughly twice as many years of pay". State the full-time assumption. |
| 5 | Measured from 1979, price-to-income on one median full-time earner peaked at 7.89 in 2022 (2025: 6.67). | NRS ÷ (CPS median weekly × 52) | C | "Highest in this series since 1979" |
| 6 | Mortgage rates averaged 14.13% in 1981 and 14.49% in 1982 (conventional purchase loans). | FHFA MIRS Table 10 | V | Annual average, not peak month |
| 7 | Purchase-mortgage rates averaged 3.1% in 2021 and 6.3% in 2025. | FHFA NMDB | V | All purchase mortgages, including FHA and VA. Averages. |
| 8 | The early-1980s payment burden was heavier than today's: P&I on a median new home took about 52–54% of one median full-time earner's pay in 1981–82, vs about 40% in 2025. | Model (20% down, 30-year) | I | Must be framed as an illustration with stated assumptions |
| 9 | 2025's burden (about 40%) is higher than in 1992–2004, 2008–2021 and 1970, and was last exceeded in 2022–2024 and 2005–2007. | `model_burden_series_1979_2025.csv` | I | Avoid "worst ever"; "highest outside the early-80s and housing-bubble years" is closer |
| 10 | Real monthly P&I for the median new home: $1,169 (1970), $2,333 (1981), $1,442 (2020), $2,067 (2025), in 2025 dollars. | Model | I | Stating assumptions on screen is required |
| 11 | Between 2020 and 2025, at the same median price, the move from 3.3% to 6.3% accounts for most of the jump in P&I. At 2025 prices, a 3% rate would give a 27% burden vs 39.6%. | Sensitivity | I | |
| 12 | To return to 2020's burden at today's rate, the median new home would need to cost about $286,000 (−31%), or median earnings would need to rise to about $91,000 (+46%). | Sensitivity | I | Not a prediction; "what it would take" |
| 13 | The 20% down payment grew from $4,680 (1970) to $83,480 (2025). At 10% saving, that is about 6.6 years of a production worker's pay in 1970 and about 13.3 years of a median full-time earner's pay in 2025. | Model | I | The savings assumption must be visible |
| 14 | New homes got bigger: median new home sold 1,560 sq ft (1981) vs 2,194 sq ft (2025); peak 2,526 sq ft (2014). | Census CHARS (sold) | V | 1970 not available for sold homes. The completed series gives 1,525 sq ft for 1973. |
| 15 | New homes have been shrinking since about 2015, while lots stay near record lows (median 8,307 sq ft in 2025; low of 7,819 in 2019; 10,125 in 1976). | Census CHARS | V | |
| 16 | Median price per square foot of new homes sold rose from $112.47 (2020) to $154.79 (2025), +37.6%. | Census CHARS | V | Covers part of the "bigger house" objection from 2002 on |
| 17 | Quality-adjusted (repeat-sales) prices rose 52% from 2020 to 2025, vs 26% for the new-home median. | FHFA HPI (annual mean of quarters) vs NRS | C | Index growth, not a price |
| 18 | Homeownership among householders under 35 was 41.2% (1982), 41.0% (2008), 38.2% (2021) and 37.0% (2025, 11 months). | Computed from HVS Table 15 counts | C | Cross-check against published rates (Table 19 or 17) before use, see 06 |
| 19 | About half of all outstanding mortgages carry a rate below 4% (49.1%, 2026 Q2), down from 64.2% (2021 Q4). The average outstanding rate is 4.4%, vs 6.1% on new purchase loans (2025 Q4). | FHFA NMDB | V | "Lock-in" is an inference. The data show the rate gap, not behaviour. |
| 20 | Loans at 6% or more grew from 7.8% (2021 Q4) to 22.5% (2026 Q2) of outstanding mortgages. Lock-in is easing slowly. | FHFA NMDB | V | |
| 21 | Single-family starts peaked at 1.716 million (2005), fell to 0.431 million (2011), and were 0.940 million in 2025. | Census NRC | V | |
| 22 | "America has a housing shortage of X million homes." | — | **U** | No primary estimate was cleared in Phase 2. The crude completions-per-household ratio is unreliable because of HVS series breaks. |
| 23 | "Institutional investors are buying up homes." | Only the NMDB non-owner-occupied share of **mortgage-financed** purchases: 14.2% (2005), 4.3% (2025) | **U** for the general claim | Cash purchases and institutional buyers are not captured. Needs GAO, AHS, HMDA or other primary sources. |
| 24 | Construction material input prices rose 42% from 2020 to 2025. | BLS PPI WPUIP2311001 | V | Materials only, not labour or land |
| 25 | Median new-home price in the Northeast was twice the South's in 2025 ($750,800 vs $372,800); the ratio was 1.49 in 1970. | Census NRS Q6 | V | The Northeast sample is small |
| 26 | Household income doubled / halved relative to prices. | — | **U** | Household income is blocked (www2.census.gov). Do not state it. |
| 27 | Property taxes and insurance have risen faster than X. | — | **U** | No cleared measured source. Only the assumption-range illustration exists. |
| 28 | The share of first-time buyers among purchase mortgages is at a record low. | NMDB says 54.5% in 2025 (52.7% in 2020) | **U / contradicted** | Mortgage-based data **do not** support a collapse. Survey-based claims elsewhere use other definitions. |
| 29 | Purchase borrowers' average debt-to-income rose from 36.4% (2021) to 39.2% (2025). | NMDB | V | Average; back-end DTI |
| 30 | The average age of purchase-mortgage borrowers has been about 41–42 since 2019. | NMDB (rounded) | V | Not the "first-time buyer age" |
