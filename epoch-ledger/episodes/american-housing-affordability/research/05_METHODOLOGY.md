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
