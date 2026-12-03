# Sources: Is the AI Bubble Bigger Than the Dot-Com Bubble?

Every figure in narration or on screen, with its primary source, location, measurement period and the on-screen label.
Retrieved 2026-12-03 unless stated. Verification detail: `fact_check.md` (§A–G).

## Evidence tags (used on every chart, figure and animation)

| Tag | Meaning | Example |
|---|---|---|
| **ACTUAL** | Historical recorded data | Nasdaq closes 2000–02; Lucent charges FY2001–02 |
| **FORECAST** | Projection of future spending | $5.5T capex by 2030 |
| **ESTIMATE** | Market or research estimate, not a measured fact | Chip economic life 1–3 years; AI needs > 3% of GDP |
| **ILLUSTRATION** | Hypothetical numbers or characters made up to explain | The $20 order; the $1B investment; the 10/6/14 company; the father and daughter |

Labels are short: `TAG · what · period · source`. Example: `ESTIMATE · AI investment needs, 2025–32 · ECB FSR Nov 2026`.

## Primary sources

### 1. European Central Bank, Financial Stability Review, November 2026: Box "The debt financing of AI and its implications for financial stability"
- URL: https://www.ecb.europa.eu/press/financial-stability-publications/fsr/focus/2026/html/ecb.fsrbox202611_03~4fd1449eaa.en.html
- Published 18 November 2026 (FSR: https://www.ecb.europa.eu/press/financial-stability-publications/fsr/html/ecb.fsr202611~e03b919d36.en.html). Authors: F. Bosio, L. Coulier, D. Dieckelmann, T. Emambakhsh, M. Grodzicki, M. L. Puga.

| Used for (line) | Passage / location | Period |
|---|---|---|
| $5.5T cumulative capex (c04_12–13) | Box text and footnote: LSEG broker estimates of 26 Oct 2026 for Alphabet, Amazon, Broadcom, Meta, Microsoft, Nvidia, Oracle | to 2030 · FORECAST |
| > 3% of US GDP a year (c07_07) | Box text; totals from NBER WP 35865 | 2025–2032 · ESTIMATE |
| Internet boom 1.10% of GDP (c07_08) | Footnote | 1996–2003 · ACTUAL (historical estimate) |
| Free cash flow negative for most US hyperscalers (c06_06a) | Box text | 2026 · ACTUAL |
| > $4T off-balance-sheet commitments, fixed + contingent (c07_11c) | Box text; Chart A, panel a and notes | Q2 2026 · ACTUAL (ECB calculation from SEC filings) |
| Nvidia stakes incl. CoreWeave, OpenAI, Anthropic (c05_17a) | Box text and Chart A, panel b (stylised example) | 2025–26 |
| Chip economic life 1–3 years; servers' accounting life 3 → 6 years; debt maturity exceeds economic life (c06_16a–c) | Chart B, panel b and notes; box text | 2020–2026 · ESTIMATE (life) / ACTUAL (accounting lives) |
| Dot-com: "only a shallow recession thanks to a large share of equity finance" (c07_11b) | Box text | 2000s |

### 2. International Monetary Fund, Global Financial Stability Report, October 2026
- Chapter 1, "Beneath the Resilience: Rising Risks, Unresolved Vulnerabilities": https://www.imf.org/-/media/files/publications/gfsr/2026/october/english/ch1.pdf
- Executive Summary: https://www.imf.org/-/media/files/publications/gfsr/2026/october/english/execsum.pdf
- Published October 2026.

| Used for (line) | Passage / location | Period |
|---|---|---|
| Hyperscalers' share of global IG bond issuance < 1% → 10% (c06_07) | Ch. 1, p. 3 | 2024 → 2026 (data to July 2026) · ACTUAL |
| 14 deals: ≈ $300B equity, $650B debt, $1.4T future revenue commitments (c05_17b) | Ch. 1, p. 4; Figure 1.2, panel 2 ("…supplemented by $650 billion in debt…"; the lenders are not specified) | since 2023 · ACTUAL (disclosed transactions) |
| Valuation pressure eased (c07_11a) | Ch. 1, p. 3: "…valuation pressure measures such as forward price-to-earnings ratios have eased in several equity markets"; ch. 1, p. 2 | 2026 |
| Banks broadly resilient under an AI-led correction, a significant share vulnerable (c07_19) | Executive Summary, p. 1; ch. 1, Background Analysis 1.2 ("2026 IMF Global Banking Stress Test") | stress scenario |
| AI correction one of three salient risks; leverage could exacerbate (context) | Executive Summary, p. 1; ch. 1, pp. 2–3 | — |

### 3. Lucent Technologies, Annual Report 2002 (Exhibit 13 to Form 10-K, fiscal year ended 30 September 2002), SEC EDGAR
- Filing: https://www.sec.gov/Archives/edgar/vprr/0206/02067986.pdf
- Exhibit 13 (HTML): https://www.sec.gov/Archives/edgar/data/1006240/000095011702003045/ex13.htm

| Used for (line) | Passage / location | Period |
|---|---|---|
| Financing as a condition of obtaining or bidding on projects; established companies and start-ups; commitments $8.1B (c05_20a) | MD&A, "Customer financing commitments" | at 30 Sep 2000 · ACTUAL |
| Charges for customer financings ≈ $1.8B and $765M (c05_20b) | MD&A, customer financing | FY2001, FY2002 · ACTUAL |
| Winstar Chapter 11, 18 Apr 2001 (c05_20b) | MD&A, provision for bad debts and customer financings | 2001 · ACTUAL |

### 4. NBER Working Paper 35865: Stijn Van Nieuwerburgh, "Financing the AI Buildout", October 2026
- https://www.nber.org/papers/w35865 (abstract; ≈ 3.2% of GDP a year for a 188 GW build-out, 2025–2032). Basis of the ECB's "> 3%". ESTIMATE.

### 5. Nasdaq Composite (COMP) daily closes
- https://api.nasdaq.com/api/quote/COMP/historical?assetclass=index (also FRED NASDAQCOM: https://fred.stlouisfed.org/series/NASDAQCOM). Saved: `data/`.
- 1999: 2,192.69 → 4,069.31 (+85.6%); peak 5,048.62 (10 Mar 2000); low 1,114.11 (9 Oct 2002), −77.9%; $10,000 → ≈ $2,207 (price index only). ACTUAL; the $10,000 is an ILLUSTRATION.

### 6. Federal Reserve, Financial Accounts of the United States (Z.1), via FRED
- Nonfinancial corporate business; corporate equities; liability, level: https://fred.stlouisfed.org/series/NCBEILQ027S — $16.26T (2000 Q1) → $8.67T (2002 Q3), ≈ −$7.6T. ACTUAL. (c01_03, "trillions of dollars")
- All sectors' corporate equities: https://fred.stlouisfed.org/series/BOGZ1LM893064105Q

### 7. World Bank, World Development Indicators: Individuals using the Internet (% of population), United States (IT.NET.USER.ZS, source ITU)
- https://api.worldbank.org/v2/country/USA/indicator/IT.NET.USER.ZS (last updated 11 Nov 2026) — 43.1% (2000) → 58.8% (2002). ACTUAL. (c03_16a)

### 8. FRED: US unemployment rate (UNRATE) and NBER recession indicator (USREC)
- https://fred.stlouisfed.org/series/UNRATE — 3.8% (Apr 2000) → 6.3% (Jun 2003). ACTUAL. (c07_11b)
- https://fred.stlouisfed.org/series/USREC — recession Mar–Nov 2001.

### 9. US Census Bureau, Quarterly Retail E-Commerce Sales (not seasonally adjusted), via FRED
- https://fred.stlouisfed.org/series/ECOMNSA — $ millions; saved `data/census_ecommerce_retail_sales_quarterly_ECOMNSA.csv`
  (retrieved 2026-12-03). Calendar-year sums: $27.2B (2000) → $43.5B (2002) → $70.3B (2004). ACTUAL, current dollars. (c03_17)

## YouTube description: references

```
SOURCES
• European Central Bank, Financial Stability Review (Nov 2026), "The debt financing of AI and its implications for financial stability": https://www.ecb.europa.eu/press/financial-stability-publications/fsr/focus/2026/html/ecb.fsrbox202611_03~4fd1449eaa.en.html
• International Monetary Fund, Global Financial Stability Report (Oct 2026), Chapter 1: https://www.imf.org/-/media/files/publications/gfsr/2026/october/english/ch1.pdf
• IMF, Global Financial Stability Report (Oct 2026), Executive Summary: https://www.imf.org/-/media/files/publications/gfsr/2026/october/english/execsum.pdf
• Van Nieuwerburgh, S. (2026), "Financing the AI Buildout", NBER Working Paper 35865: https://www.nber.org/papers/w35865
• Lucent Technologies, Annual Report 2002 (SEC filing): https://www.sec.gov/Archives/edgar/vprr/0206/02067986.pdf
• Nasdaq Composite historical data: https://fred.stlouisfed.org/series/NASDAQCOM
• Federal Reserve, Financial Accounts of the United States (Z.1), corporate equities: https://fred.stlouisfed.org/series/NCBEILQ027S
• World Bank, Individuals using the Internet (% of population), United States: https://data.worldbank.org/indicator/IT.NET.USER.ZS?locations=US
• U.S. Bureau of Labor Statistics via FRED, unemployment rate: https://fred.stlouisfed.org/series/UNRATE

Forecasts and estimates are labelled as such on screen. Hypothetical examples and the father and daughter are illustrative.
```
