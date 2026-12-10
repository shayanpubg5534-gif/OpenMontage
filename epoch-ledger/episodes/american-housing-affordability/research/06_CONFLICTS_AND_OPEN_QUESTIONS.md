# 06 — Conflicting evidence and unresolved questions

## Conflicts found

1. **The new-home median vs every other price measure, 2020–2025.**
   - The Census new-home median rose 26%. FHFA HPI rose 52% and the NMDB average purchase price rose 35%.
   - Builders shifted to smaller homes, and the median sold size fell from 2,318 to 2,194 sq ft.
   - Using only the new-home median would **understate** the recent run-up. Using only HPI would overstate the cost of the *typical new* house.
   - Resolution: show both, clearly labelled.
2. **The "bigger houses" objection.**
   - Size explains part of the long-run rise: about +41% in median sold floor area from 1981 to 2025.
   - Price per square foot has also surged since 2020 (+37.6%), and lots are smaller than in the 1970s.
   - So size is a real but partial explanation. 1970 price per square foot is not available, because that series starts in 2002.
3. **"Today is the worst ever."**
   - On payment burden, 1979–1991 was worse than 2025: about 52–54% vs about 40% in the illustration.
   - On price-to-income, today is near the record: 2022 holds the 1979–2025 maximum.
   - The two measures tell different stories. The fair framing is that the 1980s problem was the rate, while today's problem is the price **plus** the rate.
4. **First-time buyers.**
   - FHFA NMDB shows first-time buyers at about 54% of purchase mortgages in 2025, which is not a collapse.
   - Industry surveys widely reported elsewhere use different definitions; they were not verified or used here.
5. **Rate sources.** NMDB (all loans) runs 0.3–0.4 points above MIRS (conventional) in overlap years.
6. **The NMDB "average payment" field.** It exceeds the computed P&I by about $475–535 (2021 and 2025). The definition needs confirmation before any use.

## Unresolved questions and data gaps

| # | Gap | Impact | Proposed resolution (needs user decision where marked) |
|---|---|---|---|
| 1 | **Household median income** (Census CPS H-5/H-8, 1967–2024) | Cannot show household price-to-income or single-income vs dual-income households from measured data | **User decision:** allow `www2.census.gov` in the environment network settings |
| 2 | **2026 mortgage rate** | No cleared source after 2025 Q4 | **User decision:** allow `www.freddiemac.com` so the PMMS terms can be read, or accept 2025 Q4 NMDB as "latest" |
| 3 | Property taxes and homeowners insurance (measured) | Ownership-cost rows are assumption-based | **User decision:** a Census API key (secure network secret, like BLS) for ACS B25103/B25141 tables. Or accept the assumption ranges. |
| 4 | Housing shortage estimate | Supply discussion stays qualitative | Candidates: Census decennial household counts plus NRC completions (needs www2), or published agency estimates. Third-party estimates (e.g. Freddie Mac, NAR, Zillow, Up for Growth) are proprietary or unverified, so they are excluded unless their terms are checked. |
| 5 | Institutional vs small investors | Cannot quantify | Candidates: GAO report on institutional single-family rental investors (public), Census AHS and Rental Housing Finance Survey, CFPB HMDA. To fetch in a Phase 2b if approved. |
| 6 | Land and zoning | No measured national series used | Candidate: the FHFA working-paper land-price dataset (fhfa.gov; terms to check). Zoning indices (Wharton WRLURI) are academic-licensed, so they need a check. |
| 7 | Regional earnings | Regional price differences are not yet matched to regional pay | BLS state or area earnings via the existing API |
| 8 | Published homeownership rates by age (to validate the rates computed from counts in Table 15) | Small risk of mismatch | Compare with HVS Table 19 (already archived) quarterly averages in Phase 2b |
| 9 | BLS copyright and API terms page | Licence status unverified (403 to automated access) | **User:** confirm manually (BLS states its data are public domain) |
| 10 | 1970 floor area and price per square foot for sold homes | Size comparison starts 1973 (completed) or 1978 (sold) | Accept and disclose |
| 11 | 2020 HVS pandemic effects; 2025 October gap (CPS, HVS, CPI) | Small | Footnote |
