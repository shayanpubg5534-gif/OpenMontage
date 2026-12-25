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

## E. Verified after the proposal (for the revised script)

Re-checked 2026-12-03 after `www.sec.gov` and `www.nber.org` were added to the environment.

| Line(s) | Fact | Status | Source and wording |
|---|---|---|---|
| c05_20a–b | Lucent extended customer financing "as a condition of obtaining or bidding on infrastructure projects", to "established companies as well as start up companies"; commitments "increased to $8.1 billion at September 30, 2000"; charges for customer financings "of approximately $1.8 billion and $765 million during fiscal 2001 and 2002"; Winstar filed for Chapter 11 on 18 Apr 2001 | ✅ | Lucent Technologies Annual Report 2002, Exhibit 13 to Form 10-K (SEC EDGAR). Replaces the 🔎 row in §B (the secondary $1.3B/$2.2B/$8.4B figures are not used). Note: the commitments include third-party guarantees as well as loans; narration says "lent money… financing commitments", which covers both |
| c07_07, c07_09 | NBER WP 35865 abstract: ≈3.2% of GDP a year over 2025–2032 is the cost of completing a 188 GW build-out | ✅ (abstract) | nber.org abstract page opened. The PDF still returns 403, so only the abstract is used; the narration's "projection of what a full build-out would require" rests on it |
| c07_11b | US unemployment 3.8% (Apr 2000) → 6.3% (Jun 2003); NBER recession Mar–Nov 2001 | ✅ | FRED UNRATE, USREC |
| c07_11a | Valuation pressure eased as earnings grew | ✅ | IMF GFSR Oct 2026 ch. 1 (valuation measures) |
| c07_18 | Banks broadly resilient under the AI-correction stress scenario, though a significant share would be vulnerable | ✅ | IMF GFSR Oct 2026 ch. 1 stress test. The verdict states only "broadly resilient" |
| c05_17a | Nvidia has taken stakes in AI companies including CoreWeave, OpenAI and Anthropic | ✅ | ECB FSR Nov 2026 box. The film claims nothing further about these companies (e.g. whether they buy Nvidia chips) |
| c07_11c | > $4 trillion of off-balance-sheet commitments (e.g. leases) | ✅ | ECB FSR Nov 2026 box, Chart A |
| — | **S9, Panic of 1873:** excluded from narration. Only secondary sources were reached, and it would pull the argument away from AI vs dot-com. The Northern Pacific's 2.24% appears only as a qualified bar in the ch 7 comparison | — | — |

### Still unresolved (none blocks the script; each affects on-screen material only)
1. ChatGPT's launch date is from secondary sources only, so no date is narrated or shown.
2. Estimates of unused fibre in 2002 conflict, so no percentage is shown.
3. "They may keep working for years" (the chips' physical life) is hedged general knowledge, not a sourced figure.
4. The NBER paper's full text is unread (403); only the abstract is used.
5. The IMF's $650B of debt includes debt raised by the financially weaker firms themselves; the narration says "borrowing", not "lending by the chip makers".
6. Captions: Whisper heard "2003" as "2000 in three" in the archived take; the `tts` field now spells years out, and captions keep `text`.
7. Disclosure: the producing assistant is built by Anthropic. Anthropic appears only because the ECB names it, alongside CoreWeave and OpenAI, under the same evidentiary standard as every other company.

## F. Final editorial pass (accuracy refinements)

| Line | Point | Resolution |
|---|---|---|
| c05_17d | Commitments vs revenue vs cash | Revenue is recognised as performance obligations are satisfied (chips delivered, computing provided), not when cash is received. Narration now keeps commitment, recognised revenue and collected cash separate |
| c05_20a | Lucent's $8.1B | The filing's commitments combine "commitments to extend credit" and "third party financial guarantees". Narration: "eight point one billion dollars in loans and guarantees of their debts" |
| c06_16a | 1–3 years | ECB attributes it to "market intelligence" on "the economic life of AI equipment". Narration attributes it as an estimate and adds that older chips can still earn money on less demanding work (general, hedged) |
| c06_16b–c | Depreciation | ECB: accounting life of servers raised from 3 to 6 years. Narration explains the effect (lower yearly expense, higher reported profit), says it is reasonable if the equipment lasts, and states the risk conditionally |
| c07_11c | ECB > $4T | ECB wording: hyperscalers "contractually commit to use the AI-related infrastructure of data centre developers and advanced chip owners"; "Such cash flow commitments are debt-like in economic terms, but they do not appear as liabilities on the balance sheets of hyperscalers under US accounting standards… more than USD 4 trillion as of the second quarter of 2026… well in excess of their outstanding on-balance-sheet liabilities." "such as long-term leases" removed. **Corrected after the external fact-check:** Chart A's notes split the total into *fixed* commitments ("future lease payments or contractual purchases that are fixed", i.e. leases and purchases not yet on the balance sheet) and *contingent* ones ("backstops and purchase obligations that become payable if pre-specified conditions apply"). Narration c07_11c now says so (see §G) |
| c07_11c, c07_19 | AI vs dot-com debt share | The ECB contrasts dot-com's "large share of equity finance" with "the rapid acceleration of debt financing" now, and a concern the build-out "might become debt-driven". No source gives a comparable debt share for the two booms, so the narration states rising reliance on borrowing, not a higher share than dot-com |
| ch 7 chart | Northern Pacific 2.24% | ECB footnote: capital expenditure "for the development of the Northern Pacific Railway", 1870–1890. One company's project against industry-wide figures: not comparable in scope. Dropped from the chart |

## G. External fact-check safeguards (2026-12-03, post-lock)

| # | Safeguard | Resolution |
|---|---|---|
| 1 | ECB > $4T is Q2 2026 and mixes fixed and contingent commitments | c07_11c amended ("Some are fixed payments, such as future leases and purchases. Others fall due only if certain conditions arise."). On screen: "> $4 trillion · fixed + contingent · Q2 2026 · ECB FSR Nov 2026, Chart A" drawn as two hatched blocks, never coral debt and never one solid bar |
| 2 | Lucent charges ≈ $2.565B | c05_20b amended to "about two point six billion dollars". On screen: "$1.8B (FY2001) + $765M (FY2002)" |
| 3 | IMF $650B is not lending by the equity investors | The IMF says the $300B equity was "led by hyperscalers" and "supplemented by $650 billion in debt"; it does not say who lent. On screen the debt block enters from a neutral "lenders" edge, never from the investor's ledger |
| 4 | Actual / forecast / estimate / illustration | Every chart and figure carries one of four tags: ACTUAL (historical data), FORECAST, ESTIMATE (market or research estimate), ILLUSTRATION (hypothetical numbers or characters). Rule recorded in `treatment.json` and `sources.md` |
| 5 | IMF valuation-pressure passage | Confirmed. GFSR Oct 2026, ch. 1, p. 3: "Firms at the center of the AI value chain have experienced strong equity price appreciation as they have delivered exceptional earnings growth. As a result, valuation pressure measures such as forward price-to-earnings ratios have eased in several equity markets." Also ch. 1, p. 2 (risk table): "While the profitability of core AI firms has been strong and valuation pressure has eased, leverage is rising in the AI ecosystem." c07_11a matches |
| 6 | Source documentation | `sources.md`: URLs, publication dates, pages, chart references, measurement periods, on-screen labels and the YouTube reference list |
