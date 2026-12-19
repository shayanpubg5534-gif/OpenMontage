# Is the AI Bubble Bigger Than the Dot-Com Bubble? — V2 Director's Cut
## YouTube chapters and primary sources

Master: `epoch_ledger_ai_bubble_full_v2_directors_cut_1440p.mp4` (41,842 frames at 30 fps, 23:14.73).

### Chapters (paste into the YouTube description)

```
0:00 History Repeating Itself
1:13 The Birth of a Financial Bubble
3:20 When the Bubble Burst
5:38 The New Technological Gold Rush
7:28 Following the Money
11:34 The Growing Role of Debt
15:11 Is This Bigger Than the Dot-Com Bubble?
18:19 Why This Time Could Be Different
20:13 What Happens If Expectations Collapse?
21:51 The Lesson History Keeps Teaching Us
```

How these were measured (not estimated): each chapter opens on a hard picture cut inside the 1.8 s narration pause
that precedes its first line. The cut frame was found by scene detection on the assembled V2 master itself, and the
timestamp is that time rounded down to the whole second (YouTube's resolution), so a chapter link never starts after
its own first frame.

| # | Chapter (locked script title) | Cut frame | Cut time (s) | First narrated line starts (s) | YouTube |
|---|---|---|---|---|---|
| 1 | History Repeating Itself | 0 | 0.000 | 0.100 (c01_01) | 0:00 |
| 2 | The Birth of a Financial Bubble | 2212 | 73.733 | 73.882 (c02_01) | 1:13 |
| 3 | When the Bubble Burst | 6018 | 200.600 | 200.829 (c03_01) | 3:20 |
| 4 | The New Technological Gold Rush | 10145 | 338.167 | 338.386 (c04_01) | 5:38 |
| 5 | Following the Money | 13441 | 448.033 | 448.272 (c05_01) | 7:28 |
| 6 | The Growing Role of Debt | 20843 | 694.767 | 695.022 (c06_01) | 11:34 |
| 7 | Is This Bigger Than the Dot-Com Bubble? | 27332 | 911.067 | 911.299 (c07_01) | 15:11 |
| 8 | Why This Time Could Be Different | 32975 | 1099.167 | 1099.413 (c08_01) | 18:19 |
| 9 | What Happens If Expectations Collapse? | 36394 | 1213.133 | 1213.381 (c09_01) | 20:13 |
| 10 | The Lesson History Keeps Teaching Us | 39347 | 1311.567 | 1311.816 (c10_01) | 21:51 |

Chapter 5 opens on the first frame of V2 Sequence A (frame 13441) and chapter 6 on the first V1 frame after Sequence
A's platform span (frame 20843), which also confirms those spans sit at their timeline positions. YouTube rules met:
first chapter at 0:00, ten chapters in ascending order, every chapter well over the 10 s minimum (shortest:
chapter 1, 73.7 s; chapter 10 runs 83.2 s to the end).

### Primary sources (exact URLs from `sources.md` / `fact_check.md`, re-opened 2026-12-04)

**European Central Bank**
- Financial Stability Review, November 2026, box "The debt financing of AI and its implications for financial
  stability": https://www.ecb.europa.eu/press/financial-stability-publications/fsr/focus/2026/html/ecb.fsrbox202611_03~4fd1449eaa.en.html
- The full Financial Stability Review, November 2026: https://www.ecb.europa.eu/press/financial-stability-publications/fsr/html/ecb.fsr202611~e03b919d36.en.html

**International Monetary Fund**
- Global Financial Stability Report, October 2026, Chapter 1 ("Beneath the Resilience: Rising Risks, Unresolved
  Vulnerabilities"): https://www.imf.org/-/media/files/publications/gfsr/2026/october/english/ch1.pdf
- Global Financial Stability Report, October 2026, Executive Summary: https://www.imf.org/-/media/files/publications/gfsr/2026/october/english/execsum.pdf

**SEC / Lucent Technologies**
- Lucent Technologies Annual Report 2002 (SEC filing, PDF): https://www.sec.gov/Archives/edgar/vprr/0206/02067986.pdf
- Exhibit 13 to Form 10-K, fiscal year ended 30 September 2002 (HTML; the customer-financing passages quoted in the
  film): https://www.sec.gov/Archives/edgar/data/1006240/000095011702003045/ex13.htm

**FRED / Nasdaq**
- Nasdaq Composite (FRED series NASDAQCOM, daily): https://fred.stlouisfed.org/series/NASDAQCOM
- Nasdaq Composite historical daily closes (Nasdaq data API, the series the film's Nasdaq figures were read from):
  https://api.nasdaq.com/api/quote/COMP/historical?assetclass=index
- (also FRED, used on screen) Nonfinancial corporate business; corporate equities (Z.1): https://fred.stlouisfed.org/series/NCBEILQ027S
- (also FRED, used on screen) US unemployment rate: https://fred.stlouisfed.org/series/UNRATE

Other sources cited on screen: NBER Working Paper 35865, Van Nieuwerburgh, "Financing the AI Buildout":
https://www.nber.org/papers/w35865 · World Bank, Individuals using the Internet (% of population), United States:
https://data.worldbank.org/indicator/IT.NET.USER.ZS?locations=US

Link check, 2026-12-04: the ECB, NBER and Nasdaq API URLs answer HTTP 200 directly. The IMF and SEC hosts refuse
plain automated requests (403), and FRED timed out. All of them loaded (HTTP 200) through the web fetch service.
The two IMF PDFs are the October 2026 GFSR Chapter 1 and Executive Summary (text extracted and checked), the Exhibit
13 page is Lucent's Annual Report 2002, and the FRED page is "NASDAQ Composite (NASDAQCOM)". The Lucent PDF is a
scanned image filing, so its text cannot be checked automatically; the figures quoted in the film come from the
Exhibit 13 HTML (verified verbatim in `fact_check.md` §E).

### Ready-to-paste description block

```
SOURCES
• European Central Bank, Financial Stability Review (Nov 2026), "The debt financing of AI and its implications for financial stability": https://www.ecb.europa.eu/press/financial-stability-publications/fsr/focus/2026/html/ecb.fsrbox202611_03~4fd1449eaa.en.html
• International Monetary Fund, Global Financial Stability Report (Oct 2026), Chapter 1: https://www.imf.org/-/media/files/publications/gfsr/2026/october/english/ch1.pdf
• IMF, Global Financial Stability Report (Oct 2026), Executive Summary: https://www.imf.org/-/media/files/publications/gfsr/2026/october/english/execsum.pdf
• Lucent Technologies, Annual Report 2002 (SEC filing): https://www.sec.gov/Archives/edgar/vprr/0206/02067986.pdf
• Lucent Technologies, Annual Report 2002, Exhibit 13 (SEC EDGAR): https://www.sec.gov/Archives/edgar/data/1006240/000095011702003045/ex13.htm
• Nasdaq Composite (FRED): https://fred.stlouisfed.org/series/NASDAQCOM
• Van Nieuwerburgh, S. (2026), "Financing the AI Buildout", NBER Working Paper 35865: https://www.nber.org/papers/w35865
• Federal Reserve, Financial Accounts of the United States (Z.1), corporate equities: https://fred.stlouisfed.org/series/NCBEILQ027S
• World Bank, Individuals using the Internet (% of population), United States: https://data.worldbank.org/indicator/IT.NET.USER.ZS?locations=US
• U.S. Bureau of Labor Statistics via FRED, unemployment rate: https://fred.stlouisfed.org/series/UNRATE

Forecasts and estimates are labelled as such on screen. Hypothetical examples are illustrative.
```

Note: the description block kept in `sources.md` still ends "…and the father and daughter are illustrative". That
storyline is not in the locked narration, so the sentence is dropped here. The Exhibit 13 link is added because it
holds the passages the film quotes.
