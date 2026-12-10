# 02 — Verified historical comparison table

Episode 006, "Why Your Parents Could Afford a House and You Can't". Phase 2. Retrieved 2026-12-10.
All values come from `data/derived/measured.json` and `data/derived/model_outputs.json`, which `scripts/` regenerates.

**How to read this table**
- **Measured (M)** rows are published by the source.
- **Calculated (C)** rows apply the formulas in `05_METHODOLOGY.md` to measured inputs.
- **Illustrative (I)** rows also rely on a disclosed assumption.
- "n/a" means the source has no observation for that year. Nothing has been estimated or filled in.

## A. Core comparison (annual, complete years)

| Row | Type | 1970 | 1981 | 1982 | 2008 | 2020 | 2021 | 2025 |
|---|---|---|---|---|---|---|---|---|
| Median sales price, new single-family houses sold (Census NRS) | M | $23,400 | $68,900 | $69,300 | $232,100 | $330,900 | $383,500 | $417,400 |
| Same, in 2025 dollars (CPI-U annual average) | C | $194,162 | $244,025 | $231,198 | $347,060 | $411,617 | $455,641 | $417,400 |
| Mortgage contract rate (source) | M | 8.27% (MIRS) | 14.13% (MIRS) | 14.49% (MIRS) | 5.93% (MIRS); 6.3% (NMDB) | 3.3% (NMDB) | 3.1% (NMDB) | 6.3% (NMDB) |
| Median usual weekly earnings, full-time wage and salary workers × 52 (BLS CPS, one person) | C on M | n/a (series starts 1979) | $14,768 | $15,704 | $37,544 | $51,168 | $51,896 | $62,608 |
| Average hourly earnings, production and nonsupervisory workers × 2,080 h (BLS CES, one person) | I on M | $7,081 | $15,461 | $16,359 | $37,575 | $51,343 | $53,893 | $65,184 |
| Price ÷ individual median full-time earnings | C | n/a | 4.67 | 4.41 | 6.18 | 6.47 | 7.39 | 6.67 |
| Price ÷ production-worker earnings | I | 3.30 | 4.46 | 4.24 | 6.18 | 6.44 | 7.12 | 6.40 |
| Monthly principal and interest (P&I): 20% down, 30-year fixed, nominal | I | $141 | $659 | $678 | $1,105 | $1,159 | $1,310 | $2,067 |
| Same P&I in 2025 dollars | I | $1,169 | $2,333 | $2,263 | $1,652 | $1,442 | $1,557 | $2,067 |
| P&I as % of one median full-time earner's gross pay | I | n/a | 53.5% | 51.8% | 35.3% | 27.2% | 30.3% | 39.6% |
| P&I as % of one production worker's gross pay | I | 23.9% | 51.1% | 49.8% | 35.3% | 27.1% | 29.2% | 38.1% |
| P&I as % of two median earners' gross pay (illustrative dual income) | I | n/a | 26.8% | 25.9% | 17.7% | 13.6% | 15.1% | 19.8% |
| 20% down payment | C | $4,680 | $13,780 | $13,860 | $46,420 | $66,180 | $76,700 | $83,480 |
| Years to save it at 10% of one earner's gross pay (no interest, no price change) | I | 6.6* | 9.3 | 8.8 | 12.4 | 12.9 | 14.8 | 13.3 |
| Median floor area, new single-family houses **sold** (sq ft) | M | n/a (series starts 1978) | 1,560 | 1,530 | 2,234 | 2,318 | 2,315 | 2,194 |
| Median floor area, new single-family houses **completed** (sq ft) | M | n/a (series starts 1973: 1,525) | 1,550 | 1,520 | 2,215 | 2,261 | 2,273 | 2,142 |
| Median lot size, new single-family houses sold (sq ft) | M | n/a (series starts 1976: 10,125) | 8,650 | 8,265 | 8,854 | 7,906 | 8,010 | 8,307 |
| Homeownership rate, all households (computed from HVS Table 15 counts) | C on M | n/a (table starts 1982) | n/a | 64.8% | 67.8% | 66.6%† | 65.5% | 65.2%‡ |
| Homeownership rate, householders under 35 | C on M | n/a | n/a | 41.2% | 41.0% | 39.1%† | 38.2% | 37.0%‡ |

\* For 1970 this uses production-worker earnings, because the median weekly earnings series starts in 1979.
† 2020: HVS data collection was disrupted by the pandemic, so the Census Bureau advises caution.
‡ 2025: October 2025 was not collected because of the lapse in federal funding, so the annual figure is based on 11 months (Census footnote).

## B. Latest partial-year observations (not annual; do not compare directly with column 2025)

| Series | Latest observation | Value | Note |
|---|---|---|---|
| Census NRS median new-home price (monthly, NSA) | Oct 2026 | $391,300 | Monthly medians are volatile; 2026 has no annual figure yet |
| BLS CPI-U | Oct 2026 | 337.511 | 2026 Jan–Oct mean 332.769 (computed) |
| BLS median usual weekly earnings, FT | 2026 Q3 | $1,232 | Q1–Q3 mean $1,239 (computed) |
| BLS average hourly earnings, production/nonsupervisory | Nov 2026 | $32.86 | |
| FHFA NMDB average rate, new purchase mortgages | 2025 Q4 | 6.1% | No cleared 2026 rate source; Freddie Mac PMMS is pending a terms check |
| FHFA NMDB outstanding mortgages | 2026 Q2 | average rate 4.4% | See section D |
| FHFA HPI purchase-only, US (SA) | Sep 2026 | 444.44 (Jan 1991 = 100) | Repeat-sales index, not a price |

## C. Sensitivity (2025, one median full-time earner, median new home $417,400)

| Change | P&I share of gross pay |
|---|---|
| Rate 3% / 4% / 5% / 6% / 7% / 8% | 27.0% / 30.6% / 34.4% / 38.4% / 42.6% / 47.0% |
| Price −10% / −20% / −30% (at 6.3%) | 35.7% / 31.7% / 27.7% |
| Down payment 3.5% / 10% / 20% (monthly P&I) | $2,493 / $2,325 / $2,067 |
| Savings rate 5% / 10% / 15% / 20% (years to save 20%) | 26.7 / 13.3 / 8.9 / 6.7 |
| **To return to the 2020 burden (27.2%), one of these alone:** | rate ≈ 3.06%, **or** price ≈ $286,000 (−31%), **or** earnings ≈ $91,200 (+46%) |
| Add taxes and insurance (assumed 0.8–1.5% tax plus 0.3–0.8% insurance of price per year) | 2025: 47–55% of gross pay; 2020: 34–42% |

1970 sensitivity: MIRS gives an average 1970 loan term of 25.1 years, not 30, which raises the 1970 P&I from $141 to $148.

## D. Lock-in (FHFA NMDB, all outstanding first-lien mortgages, quarterly)

| Quarter | Average outstanding rate | Share below 3% | Share below 4% | Share 6% or higher |
|---|---|---|---|---|
| 2013 Q1 | 5.4% | 2.4% | 19.9% | 32.3% |
| 2019 Q4 | 4.5% | 3.5% | 37.4% | 11.1% |
| 2021 Q4 | 3.9% | 24.3% | 64.2% | 7.8% |
| 2023 Q4 | 4.1% | 22.0% | 57.7% | 13.5% |
| 2025 Q4 | 4.4% | 19.5% | 50.1% | 21.9% |
| 2026 Q2 (latest) | 4.4% | 19.2% | 49.1% | 22.5% |

For comparison, the average rate on new purchase mortgages in 2025 Q4 was 6.1% (NMDB).

## E. Regional: median new-home price by Census region (Census NRS, annual)

| Year | US | Northeast | Midwest | South | West | Northeast ÷ South |
|---|---|---|---|---|---|---|
| 1970 | $23,400 | $30,300 | $24,400 | $20,300 | $24,000 | 1.49 |
| 1981 | $68,900 | $76,000 | $65,900 | $64,400 | $77,800 | 1.18 |
| 2008 | $232,100 | $343,600 | $198,900 | $203,700 | $294,800 | 1.69 |
| 2020 | $330,900 | $505,900 | $297,200 | $293,600 | $414,400 | 1.72 |
| 2025 | $417,400 | $750,800 | $387,400 | $372,800 | $541,900 | 2.01 |

Northeast new-home sales are a small sample, so its median is volatile. Regional earnings are not yet matched (see `06_CONFLICTS_AND_OPEN_QUESTIONS.md`).

## F. Supply and construction (Census NRC, annual, thousands of units)

| Year | Starts, total | Starts, single-family |
|---|---|---|
| 1972 | 2,356.6 | 1,309.2 |
| 2005 | 2,068.3 | 1,715.8 (single-family peak) |
| 2009 | 554.0 | 445.1 |
| 2011 | 608.8 | 430.6 (single-family low) |
| 2021 | 1,601.0 | 1,127.2 |
| 2025 | 1,355.8 | 939.7 |

BLS PPI, inputs to residential construction (goods), annual average: 2005 162.6; 2020 226.3; 2021 266.4; 2022 312.4; 2025 322.1; Oct 2026 355.0. That is +42% from 2020 to 2025.
