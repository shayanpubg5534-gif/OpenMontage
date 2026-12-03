# Fact check: Is the AI Bubble Bigger Than the Dot-Com Bubble?

Re-verified 2026-12-03 for the production (stage 2, research). Primary sources were opened again for every figure; the
archive's `fact_check.md` was used only as the list of claims to re-check.

Status: ✅ primary source opened and matches · 🔎 secondary sources only (primary blocked or not found) · 🧪 illustrative
(must be labelled on screen) · ⚠️ action needed.

## A. Claims in the current script (1,986 words)

| Line | Claim | Status | Evidence (primary) | On-screen label |
|---|---|---|---|---|
| c01_03 | "Trillions of dollars in market value" disappeared | ✅ | Federal Reserve Financial Accounts (Z.1) via FRED. US nonfinancial corporate equities (NCBEILQ027S): $16.26T (Q1 2000) → $8.67T (Q3 2002), a fall of **$7.6 trillion**. All sectors' corporate equities (BOGZ1LM893064105Q): $20.97T → $12.32T. CSVs in `data/`. Closed (the archive had no source). | none, or "≈ $7.6 trillion, US corporate equities, 2000–02 · Federal Reserve Z.1" if shown |
| c03_02 | Nasdaq +≈86% in 1999 | ✅ | Nasdaq API (COMP), re-pulled 2026-12-03: 2,192.69 (31 Dec 1998) → 4,069.31 (31 Dec 1999) = **+85.59%** | "Nasdaq Composite, 1999: +85.6% · Source: Nasdaq" |
| c03_12 | Peak Mar 2000 → bottom 2002, ≈78% loss | ✅ | 5,048.62 (10 Mar 2000) → 1,114.11 (9 Oct 2002) = **−77.93%**. Archived daily CSV matches the live API on all 1,066 trading days, Dec 1998–Dec 2002 | closes, dates, "Source: Nasdaq" |
| c03_13–14 | $10,000 at the peak → about $2,200 | ✅ 🧪 | 10,000 × 1,114.11 / 5,048.62 = **$2,207** (price index, so "ignoring dividends and fees" is right) | "Illustration: index level only, no dividends or fees" |
| c04_01 | Boom accelerated once generative AI became widely accessible | 🔎 | ChatGPT public launch 30 Nov 2022 (OpenAI blog per secondary reports; openai.com unreachable from this environment). The script states no date | no date on screen, or "late 2022" |
| c04_12 | ECB, Nov 2026: cumulative capex by 7 large US tech firms ≈ $5.5T by 2030 | ✅ | ECB FSR Nov 2026 (published 18 Nov 2026), box "The debt financing of AI and its implications for financial stability": "Cumulative capital expenditure by US big tech firms alone is forecast to reach about USD 5.5 trillion by 2030, although estimates vary widely." Footnote: LSEG broker estimates of 26 Oct 2026 for Alphabet, Amazon, Broadcom, Meta, Microsoft, Nvidia, Oracle | "FORECAST · broker estimates via ECB FSR, Nov 2026" |
| c04_13 | It is a forecast and covers broader capex, not only AI | ✅ | Total company capex figures (footnote), "forecast", "estimates vary widely" | — |
| c06_07 | IMF, Oct 2026: growing use of debt across the AI ecosystem; disappointing returns could pressure financing | ✅ | **Now primary.** IMF GFSR Oct 2026, ch. 1, "Artificial Intelligence-Driven Market Correction": "Weaker or less durable AI investments and profitability could be a shock that triggers a market correction… Leverage could exacerbate this shock"; "free cash flows are rapidly declining as hyperscalers try to sustain large AI investment needs, leaving debt financing increasingly necessary"; a slowdown "could… expose the accumulated leverage by making repayments more difficult". Exec. summary names an AI correction the first of "three salient risks" | "IMF Global Financial Stability Report, Oct 2026" |
| c07_07 | Research cited by ECB: AI investment needs > 3% of US GDP a year, 2025–2032 | ✅ | ECB box: "On an annual basis, overall AI investment needs would amount to more than 3% of US GDP between 2025 and 2032". Research: Van Nieuwerburgh, "Financing the AI Buildout", NBER WP 35865, Oct 2026 | "ESTIMATE · > 3% of US GDP a year, 2025–2032 · ECB FSR Nov 2026" |
| c07_08 | Internet boom 1996–2003 ≈ 1.1% | ✅ | ECB box footnote: "the internet boom between 1996 and 2003 took up 1.10% of US GDP"; same footnote: Northern Pacific Railway ≈ 2.24% a year, 1870–1890 | "1.10% · 1996–2003 · ECB FSR Nov 2026" |
| c08_03 | Largest AI investors are already highly profitable | ✅ | IMF exec. summary: "core firms in the AI ecosystem have been profitable so far"; ECB: "hyperscalers' earnings have broadly kept up with expectations" | — |
| c08_11–12 | Fibre overbuilt in the internet boom; some investments failed as demand grew more slowly than expected | ✅ (qualitative) 🔎 (numbers) | Widely documented telecom bust. Estimates of unused fibre in 2002 conflict (≈2.7%, 3%, 5%, 10% lit, by different measures), so **no percentage on screen**. Odlyzko (Univ. of Minnesota): traffic roughly doubled each year, not "every 100 days" (umn.edu unreachable; secondary) | none |

**Note on the NBER paper.** Neither this container nor the fetch service can reach nber.org. Secondary summaries of the
abstract give "nearly $9 trillion… 3.2 percent of GDP annually over 2025–2032" for a 188 GW buildout; a Brookings
summary gives $10.3 trillion / 3.63%. Both are consistent with the script's "more than three percent", which is
attributed to the ECB, whose wording is primary and explicit. No NBER figure is used on screen unless nber.org is
allowed and the paper is opened.

## B. New material verified for the proposed script changes

| Fact | Status | Source and wording |
|---|---|---|
| Free cash flow turned negative for most US hyperscalers in 2026 | ✅ | ECB box: "free cash flows turned negative for most US hyperscalers in 2026, as capital expenditure on AI infrastructure exceeded operating cash flows" |
| Hyperscalers' share of global investment-grade bond issuance: < 1% (2024) → 10% | ✅ | IMF GFSR Oct 2026 ch. 1: "since 2024, hyperscalers' share of global investment-grade bond issuance has increased to 10 percent from less than 1 percent" (2026 data as of July) |
| 14 circular deals since 2023: ≈ $300B equity + $650B debt for $1.4T in future revenue commitments | ✅ | IMF GFSR Oct 2026 ch. 1: "Fourteen publicly disclosed transactions since 2023 account for approximately $300 billion of aggregate equity investments led by hyperscalers in financially weaker AI firms, supplemented by $650 billion in debt, in exchange for $1.4 trillion in future revenue commitments through services or chip orders" |
| Chipmaker-financed purchases inflate both sides' expected revenue | ✅ | ECB box: "These purchases are often financed by the chipmakers. Such mutual finance commitments inflate the expected revenues of both the chipmaker and the service provider, because the reported demand of an involved firm is partly driven by that firm's own financing decisions" |
| Economic life of AI chips 1–3 years; servers' accounting life raised from 3 years (2020) to 6 (2026); debt maturity exceeds chips' economic life | ✅ | ECB box, Chart B notes: "Market intelligence suggests that the economic life of AI equipment is between one and three years"; "most hyperscalers have increased this from three years in 2020 to six years in 2026"; "the maturity of hyperscalers' outstanding debt exceeds the economic lifetimes of a substantial share of the physical capital funded by this debt". Caveat in the same box: "data centre facilities have longer economic lives… a significant mismatch likely remains". IMF (Apr 2026 GFSR, cited by ECB): implied GPU life ≈ 2 years vs 7 for standard assets |
| Off-balance-sheet commitments of big tech > $4 trillion (Q2 2026) | ✅ | ECB box, Chart A |
| Dot-com: overinvestment, but only a shallow recession thanks to equity finance | ✅ | ECB box: "the dotcom bubble of the early 2000s… was characterised by overinvestment in infrastructure but only a shallow recession thanks to a large share of equity finance"; the shift to debt "invokes historical parallels with the dotcom and subprime bubbles" |
| US internet users: 43.1% (2000) → 58.8% (2002) | ✅ | World Bank WDI `IT.NET.USER.ZS` (ITU), last updated 2026-11-11, re-pulled → `data/worldbank_internet_users_pct_usa.json` |
| Jay Cooke & Co. (Northern Pacific's financier) failed 18 Sep 1873, unable to sell the railway's bonds; triggered the Panic of 1873; NYSE closed ten days | 🔎 | NY Fed *Liberty Street Economics* ("Crisis Chronicles: The Long Depression and the Panic of 1873"), Harvard Business School Library, Smithsonian (search summaries; pages not reachable). To verify in primary newspapers via loc.gov (allowed) before narration |
| Telecom vendor financing in 2000: equipment makers lent to customers who bought their gear; large bad-debt provisions after defaults | 🔎 | Lucent SEC exhibit (FY2002 annual report) quoted in search results: provisions for bad debts and customer financings of $1.3B (FY2002) and $2.2B (FY2001); commitments ≈ $8.4B (Feb 2000). sec.gov not reachable; needs the filing opened before use |

## C. Pronunciation (carry forward from the archive's audio review)

The recovered `script.json` has **lost the `tts` overrides**. Before narration, re-add `tts` text for every line
containing "2026" (spoken "twenty twenty-six"; captions keep "2026"), check "2003" in c07_08 (Whisper heard
"2000 in three"), and leave "processors" (a known Whisper limitation, not a voice error).

## D. Environment limits on verification

Reached directly: Nasdaq API, ECB, FRED (CSV), World Bank, jsDelivr, Hugging Face. IMF pages are refused by IMF's CDN,
but the GFSR PDFs were read through the fetch service and their text extracted locally. Not reachable: nber.org,
sec.gov, openai.com, wikipedia, news sites, umn.edu. Adding `www.nber.org` and `www.sec.gov` to the environment would
close the two 🔎 items that matter (NBER totals, Lucent filing).
