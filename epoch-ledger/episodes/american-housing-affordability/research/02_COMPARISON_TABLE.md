# 02 — Verified historical comparison (vertical, mobile-readable)

Phase 2B revision. Data retrieved 2026-12-10. **2025 is the latest complete comparison year.**
Full detail, including every income definition and all three down payments, is in `data/derived/model_2b_vertical.md`, which `scripts/model_2b.py` generates.

**Read this first**
- **The house.** Prices are the median new single-family house sold (Census NRS). That is a different house in every year: size, lot, location mix and quality all change. It is never "the same house".
- **Income.** Each income definition is shown on its own line. None is spliced into another.
- **Payments.** 30-year fixed, 20% down unless stated. P&I = principal and interest.
- **PITI.** P&I plus property tax plus homeowners insurance. This is **not** every cost of owning: it excludes maintenance, repairs, HOA fees, utilities, closing costs and, at 20% down, mortgage insurance. Tax and insurance use the measured 2023 American Housing Survey (AHS) median ratios (0.88% and 0.40% of value per year), applied to other years **as an assumption**.
- **Savings yardstick.** Years to save a 20% deposit at 10% of gross income, with no interest earned and no price change. This is an **assumption** used as a yardstick, not a forecast.
- **Labels.** M = measured. C = calculated. I = illustrative (depends on an assumption).

---

## 1970

- **Median new-home price (M):** $23,400
  - In 2025 dollars (C): $194,162 (CPI-U) or $162,064 (the Census income-table deflator)
- **Mortgage rate (M):** 8.27%
  - FHFA MIRS contract rate; conventional loans only.
  - 8.45% including fees.
- **Floor area (M):** n/a. Completed-homes series starts in 1973 at 1,525 sq ft.
- **Deposit and P&I (C):**
  - 20% down: $4,680 deposit; $141/mo
  - 10% down: $2,340 deposit; $159/mo plus mortgage insurance $5–14 (I)
  - 5% down: $1,170 deposit; $167/mo plus mortgage insurance $7–19 (I)
- **PITI at 20% down (I):** $166
- **Price ÷ income (C):**
  - Median household (Census H-5): 2.68
  - Men, full-time year-round, median earnings (Census P-38): 2.61
  - Women, same measure: 4.40
- **P&I share of gross income (I):**
  - Household: 19%
  - Men full-time: 19%
  - Women full-time: 32%
- **Years to save a 20% deposit (I):**
  - Household: 5.4
  - Men full-time: 5.2
  - Women full-time: 8.8

## 1981

- **Median new-home price (M):** $68,900
  - In 2025 dollars (C): $244,025 (CPI-U) or $219,129 (Census deflator)
- **Mortgage rate (M):** 14.13%
  - MIRS; mix of fixed and adjustable loans.
  - 14.70% including fees.
- **Floor area (M):** 1,560 sq ft sold. Median lot 8,650 sq ft.
- **Deposit and P&I (C):**
  - 20% down: $13,780 deposit; $659/mo
  - 10% down: $741/mo plus mortgage insurance $16–41 (I)
  - 5% down: $782/mo plus mortgage insurance $22–55 (I)
- **Price ÷ income (C):**
  - Household: 3.61
  - Men full-time: 3.40
  - Women full-time: 5.74
  - BLS median full-time weekly earnings × 52: 4.67
- **P&I share (I):**
  - Household: 41%
  - Men full-time: 39%
  - Women full-time: 66%
  - BLS median full-time: 54%
- **Years to save a 20% deposit (I):**
  - Household: 7.2
  - Men full-time: 6.8
  - BLS median full-time: 9.3

## 1982

- **Median new-home price (M):** $69,300
- **Mortgage rate (M):** 14.49%
  - MIRS; 41% of loans adjustable.
  - 15.14% including fees.
- **P&I at 20% down (C):** $678/mo
- **Price ÷ income (C):**
  - Household: 3.44
  - Men full-time: 3.29
  - BLS median full-time: 4.41
- **P&I share (I):**
  - Household: 40%
  - Men full-time: 39%
  - BLS median full-time: 52%
- **Under-35 homeownership (C):** 41.2%, computed from HVS Table 15 counts. The published quarterly table starts in 1994.

## 1987 (first year with household income by number of earners)

- **Median new-home price (M):** $104,500
- **Price ÷ income (C):**
  - Household: 4.01
  - One-earner household: 4.84
  - Two-earner household: 2.86
- **P&I share (I):**
  - Household: 31%
  - One earner: 37%
  - Two earners: 22%

## 2008

- **Median new-home price (M):** $232,100
  - In 2025 dollars (C): $347,060 (CPI-U)
- **Mortgage rate (M):** 5.93% MIRS
  - NMDB, which covers all purchase loans: 6.3%
- **Floor area (M):** 2,234 sq ft sold. Median lot 8,854 sq ft.
- **P&I at 20% down (C):** $1,105/mo
- **Price ÷ income (C):**
  - Household: 4.61
  - One earner: 5.69
  - Two earners: 2.96
  - Men full-time: 5.01
  - Women full-time: 6.49
- **P&I share (I):**
  - Household: 26%
  - One earner: 33%
  - Two earners: 17%
- **Under-35 homeownership:**
  - Computed: 41.0%
  - Published quarterly mean: 40.95%

## 2020

- **Median new-home price (M):** $330,900
- **Mortgage rate (M):** 3.3% (NMDB average, all purchase loans)
- **Floor area (M):** 2,318 sq ft sold. Median lot 7,906 sq ft.
- **P&I at 20% down (C):** $1,159/mo
- **Price ÷ income (C):**
  - Household: 4.87
  - One earner: 5.89
  - Two earners: 3.01
- **P&I share (I):**
  - Household: 20.5%
  - One earner: 25%
  - Two earners: 13%
- **Under-35 homeownership:**
  - Computed: 39.1%
  - Published: 39.15% (the second quarter was distorted by pandemic collection problems)

## 2021

- **Median new-home price (M):** $383,500
- **Mortgage rate (M):** 3.1%
- **P&I at 20% down (C):** $1,310/mo
- **Price ÷ income (C):**
  - Household: 5.42
  - One earner: 6.50
  - Two earners: 3.31
- **P&I share (I):**
  - Household: 22%
  - One earner: 27%
  - Two earners: 14%
- **Under-35 homeownership:**
  - Computed: 38.2%
  - Published: 38.17%

## 2025 (latest complete year)

- **Median new-home price (M):** $417,400. The peak was $434,500 in 2022.
- **Mortgage rate (M):** 6.3%. NMDB average across all purchase loans; 86.8% of them were 30-year fixed.
- **Floor area (M):** 2,194 sq ft sold, down from a peak of 2,526 in 2014. Median lot 8,307 sq ft.
- **Deposit and P&I (C):**
  - 20% down: $83,480 deposit; $2,067/mo
  - 10% down: $41,740 deposit; $2,325/mo plus mortgage insurance $94–250 (I)
  - 5% down: $20,870 deposit; $2,454/mo plus mortgage insurance $132–330 (I)
- **Tax and insurance (I; measured 2023 ratios applied):**
  - Tax: about $306/mo
  - Insurance: about $141/mo
  - PITI at 20% down: $2,514/mo
- **Price ÷ income (C):**
  - Household: 4.77
  - One earner: 5.77
  - Two earners: 2.94
  - Men full-time: 5.77
  - Women full-time: 6.87
  - BLS median full-time: 6.67
- **P&I share (I):**
  - Household: 28%
  - One earner: 34%
  - Two earners: 17.5%
  - BLS median full-time: 40%
- **PITI share, 20% down (I):**
  - Household: 34%
  - One earner: 42%
- **Years to save a 20% deposit (I):**
  - Household: 9.5
  - One earner: 11.5
  - Two earners: 5.9
  - BLS median full-time: 13.3
- **Under-35 homeownership:**
  - Computed: 37.0%
  - Published quarterly mean: 37.1%
  - Both are based on 11 months, because October 2025 was not collected.

## Latest partial-year observations (2026; not comparable with annual figures)

- **New-home median, monthly (NSA):** October 2026, $391,300
- **Under-35 homeownership (published, quarterly):**
  - Q1 2026: 36.8%
  - Q2 2026: 35.2%
  - Q3 2026: 36.6%
- **Mortgage rates:**
  - Outstanding mortgages, Q2 2026 (NMDB release of 30 Sep 2026): 4.4% average
  - New purchase loans, latest available Q4 2025: 6.1%
  - No cleared rate source exists for 2026.

## Lock-in (FHFA NMDB, all outstanding first-lien mortgages)

| Quarter | Below 4% | 6% or higher | Average rate |
|---|---|---|---|
| Q4 2021 | 64.2% | 7.8% | 3.9% |
| Q4 2025 | 50.1% | 21.9% | 4.4% |
| Q2 2026 | 49.1% | 22.5% | 4.4% |

## Regional: new-home price ÷ regional median household income (C)

| Region | 1975 | 2025 |
|---|---|---|
| Northeast | 3.57 | 7.89 |
| West | 3.33 | 5.56 |
| South | 3.54 | 4.62 |
| Midwest | 3.15 | 4.51 |

The Northeast new-home sample is small.

## Construction (M)

- **Single-family starts:**
  - 2005 peak: 1.716 million
  - 2011 low: 0.431 million (−75%)
  - 2025: 0.940 million
- **Completions per added household (C; CPS HH-1 households, March to March):**

| Period | Ratio |
|---|---|
| 1970s | 0.98 |
| 1980s | 1.18 |
| 1990s | 1.17 |
| 2000s | 1.22 |
| **2010s** | **0.84** (lowest decade) |
| 2020–25 | 1.12 |
