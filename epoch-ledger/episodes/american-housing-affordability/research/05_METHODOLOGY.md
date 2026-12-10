# 05 — Reproducible calculations and methodology

## Reproduce

```bash
# from the repository root; RAW holds the files listed in 03_DATASETS_AND_LICENSING.md
python3 -I epoch-ledger/episodes/american-housing-affordability/research/scripts/build_evidence.py RAW epoch-ledger/episodes/american-housing-affordability/research/data/derived
```

```bash
python3 -I epoch-ledger/episodes/american-housing-affordability/research/scripts/model.py epoch-ledger/episodes/american-housing-affordability/research/data/derived
```

The scripts need Python 3 with `openpyxl`. The `.xls` files are first converted to `.xlsx` with LibreOffice (`soffice --headless --convert-to xlsx`) into `RAW/conv/`. The NMDB zips are unzipped into `RAW/nmdb/`, `RAW/nmdbnew/` and `RAW/nmdbnew_annual/`. `data/raw/` holds the archived small originals; the large NMDB and HPI files are re-downloaded from the recorded URLs.

**BLS fetch.** POST to `https://api.bls.gov/publicAPI/v2/timeseries/data/` with `{"seriesid":[…],"startyear":…,"endyear":…,"annualaverage":true}`, in windows of 20 years or less. The registration key is added by the environment's network proxy and never written to disk.

## Two layers, kept apart

1. **Measured** (`build_evidence.py`). Published values are copied as published. A missing year stays missing, and partial years carry a count of observed months or quarters. Two values are computed means, and both are labelled:
   - CES annual average: the API gives monthly values only.
   - 2026 year-to-date means.
2. **Calculated and illustrative** (`model.py`). Every formula and assumption is listed below. These rows are never presented as published statistics.

## Formulas

- Monthly principal and interest (P&I) = L·i / (1 − (1+i)^−n), where:
  - L = price × (1 − down payment share);
  - i = annual contract rate / 12;
  - n = term in months.
- Price-to-income = median new-home price ÷ annual earnings.
- Payment burden = P&I ÷ (annual gross earnings / 12).
- Years to save = down payment ÷ (savings rate × annual gross earnings). This has no investment return, no rent offset and no price growth while saving, so it is a simple yardstick, not a forecast.
- Real values = nominal × CPI-U(2025 annual average) ÷ CPI-U(year annual average).

## Assumptions (all disclosed; base case first)

| Assumption | Base | Sensitivity | Why |
|---|---|---|---|
| Loan | 30-year fixed, fully amortising | MIRS average term (1970: 25.1 years) | Common modern product. In 1970–82 terms were shorter, and ARMs grew in the early 1980s. |
| Down payment | 20% | 10%, 3.5% | 20% avoids mortgage insurance. 3.5% is the FHA minimum. |
| Savings rate | 10% of gross pay | 5%, 15%, 20% | Illustrative only |
| Earnings: individual | BLS median usual weekly earnings (full-time) × 52 | — | Measured median of one person, from 1979 |
| Earnings: 1970 bridge | BLS average hourly earnings (production and nonsupervisory) × 2,080 | — | The only BLS earnings series covering 1970. It tracks the median series within ±5% in every comparison year from 1981 to 2025 (see cross-checks). |
| Dual income | 2 × individual median | — | **Illustrative**, not measured household income. Real dual-earner households differ. |
| Property tax | 1.1% of price per year | 0.8%, 1.5% | **Assumption**; no cleared measured source (the Census API needs a key) |
| Insurance | 0.5% of price per year | 0.3%, 0.8% | **Assumption**; no cleared measured source |
| Inflation | CPI-U, U.S. city average, all items, NSA, annual average | — | Standard deflator. CPI-U-RS was not used (it is on a blocked or unverified host). |

## Rate series splice (disclosed method break)

- **1963–2018:** FHFA MIRS contract rate on conventional purchase loans, annual. This is the base for every year up to 2018.
- **2019–2025:** FHFA NMDB average contract rate on all purchase mortgages, including FHA and VA.
- **Overlap check:** 2008 MIRS 5.93% vs NMDB 6.3%; 2018 MIRS 4.53% vs NMDB 4.8%. NMDB runs 0.3–0.4 points higher, so burdens for 2019–2025 are slightly higher than a MIRS-consistent series would give. Using MIRS-consistent rates (about 0.35 points lower) would bring 2025's 39.6% to roughly 38%. Both values are disclosed, and no claim depends on the gap.
- Annual NMDB averages smooth out moves within a year. In 2022, rates rose steeply, but the annual average is 4.9%.

## Independent cross-checks

| Check | Result | Reading |
|---|---|---|
| Production-worker vs median full-time earnings | 1981 $15,461 vs $14,768; 2008 $37,575 vs $37,544; 2025 $65,184 vs $62,608 | Within 5%, so the 1970 bridge is reasonable |
| Price growth 2020→2025 | Census new-home median +26.1%; FHFA HPI (all-transactions) +52.3%; NMDB average purchase price +34.5%; new-home median price per sq ft +37.6% | New-home median **understates** the run-up, because new homes got smaller (median 2,318 → 2,194 sq ft). Repeat-sales prices rose about twice as fast. |
| Growth 2020→2025, income and prices | Median weekly earnings +22.4%; CPI-U +24.4% | Real earnings were roughly flat |
| Long run 1976→2025 | HPI +972%; new-home median +844%; CPI +466% | House prices outpaced inflation on both measures |
| NMDB reported average payment vs computed P&I | 2025: $2,874 vs $2,340; 2021: $1,883 vs $1,409 | Gap of about $475–535. NMDB's payment likely includes escrow or other items, so it is **not used**. Open question. |
| Concept gap, 1970 | Census median new $23,400 vs MIRS average purchase price $35,500 | Shows why concepts must never be mixed |
| Burden series 1979–2025 | 2025 burden (39.6%) ≥ every year except 1979–1991, 2005–2007 and 2022–2024 | 2025 is high but not unprecedented on this measure |
| Price-to-income series 1979–2025 | Peak 7.89 in 2022; 2025 is 6.67 | Ratio still near its record |

## Files produced

- **`data/derived/*.csv`:** one tidy file per measured series (national subsets).
- **`data/derived/measured.json`:** all measured values keyed by series and year.
- **`data/derived/model_outputs.json`:**
  - period rows;
  - sensitivity;
  - cross-checks;
  - supply;
  - lock-in;
  - latest partial-year values.
- **`data/derived/model_burden_series_1979_2025.csv`:** the annual burden and ratio series (with method-break column `rate_source`).

---

# Phase 2B additions

## Reproduce

Run these after the two Phase 2 scripts.

```bash
python3 -I epoch-ledger/episodes/american-housing-affordability/research/scripts/build_phase2b.py RAW2B RAW2 AHS_HOUSEHOLD_CSV epoch-ledger/episodes/american-housing-affordability/research/data/derived
```

```bash
python3 -I epoch-ledger/episodes/american-housing-affordability/research/scripts/model_2b.py epoch-ledger/episodes/american-housing-affordability/research/data/derived
```

Inputs:
- **RAW2B:** the Census CPS tables, archived in `data/raw/phase2b/`. `hh1.xls` is converted to xlsx with LibreOffice.
- **RAW2:** the Phase 2 raw folder.
- **AHS_HOUSEHOLD_CSV:** `household.csv` from the AHS 2023 National PUF v1.1 CSV zip. Re-download it from the URL in 03.

## Income definitions (never spliced; each runs over its own years)

| Code | Measure | Source | Years | Unit |
|---|---|---|---|---|
| A | Median household money income, all households | Census H-5 | 1967–2025 | Household |
| B | Median income, one-earner households | Census H-12 | 1987–2025 | Household |
| C | Median income, two-earner households | Census H-12 | 1987–2025 | Household |
| D | Median earnings, men, full-time year-round | Census P-38 | 1960–2025 | Person |
| E | Median earnings, women, full-time year-round | Census P-38 | 1960–2025 | Person |
| F | Median usual weekly earnings, full-time × 52 | BLS CPS | 1979–2025 | Person |
| G | Average hourly earnings, production and nonsupervisory × 2,080 | BLS CES | 1964–2025 | Person; **illustrative** (an average, plus an hours assumption) |

**Robustness tests,** run for each definition:
1. 2025 price-to-income above every year before 2020?
2. 1981 P&I share above 2025?
3. 2025 P&I share above 2020?
4. 2025 deposit-years above 1981?

All tests pass for A, D, E, F and G. For B and C there are no data before 1987; for C, test 1 **fails**, because 2025 (2.94) is below 2008 (2.96) and 2020 (3.01).

## Mortgage rates: definitions and comparability

- **MIRS (1963–2018):** average contract rate on conventional single-family **purchase** loans.
  - Includes both fixed and adjustable loans: the adjustable share was 41% in 1982 and 59% in 1984.
  - Excludes FHA and VA loans.
  - The "effective rate" adds fees amortised over an assumed 10-year life.
- **NMDB (1998–2025):** average contract rate at origination on **all** first-lien purchase mortgages, including FHA, VA and ARMs.
  - Uses a 1-in-20 sample of credit-bureau records.
  - Latest release: 30 Sep 2026. New-loan data run to Q4 2025, outstanding-loan data to Q2 2026.
- **Comparability.** Both measure the contract rate at origination, but they cover different universes. NMDB runs 0.3–0.4 points higher in the overlap years (2008, 2018).

## Payment verification

- The closed-form P&I formula reproduces the textbook figure ($100,000 at 6% over 30 years = $599.55).
- A month-by-month amortisation simulation ends at a zero balance for every year modelled.

## Deposit and mortgage-insurance scenarios

- Deposits tested: 5%, 10% and 20% of the price.
- Conventional private mortgage insurance is an **assumption**: low, base and high annual premiums as a % of the loan.

| Down payment | Low | Base | High |
|---|---|---|---|
| 5% | 0.4% | 0.6% | 1.0% |
| 10% | 0.3% | 0.45% | 0.8% |
| 20% | 0 | 0 | 0 |

- No cleared official source exists. hud.gov (FHA premiums) is blocked, and FHA's 3.5% product is not modelled.

## Three cost layers, always reported separately

1. Gross income (as defined above).
2. Principal and interest (P&I).
3. PITI (not total ownership cost): P&I, plus property tax and insurance (AHS 2023 measured median ratios: 0.88% and 0.40% of value), plus mortgage insurance where the deposit is below 20%. HOA fees are excluded (the AHS owner median is $0).

## Savings assumptions (labelled everywhere)

- Base: 10% of gross income. Sensitivities: 5% and 15%.
- No interest earned, no price change while saving, no gifts or other help.
- This is a yardstick for comparing years, not an estimate of how long real buyers take.

## Inflation

- CPI-U annual average (BLS) is the base deflator.
- Census's income tables use their own deflator, which gives a smaller 1970→2025 multiplier: 6.93 vs CPI-U's 8.30.
- Real prices are shown under both; ratios are unaffected.

## Supply pointer

- Census NRC completions (total units, years a to b−1) ÷ the change in CPS HH-1 households (March a to March b).
- The ratio counts neither demolitions nor manufactured homes.
