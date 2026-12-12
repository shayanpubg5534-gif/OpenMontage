# Hero storyboards: review notes

*Is the AI Bubble Bigger Than the Dot-Com Bubble?* There are 20 key frames across the 5 hero sequences, built for the STANDARD §3A storyboard gate.
Every frame is authored with the episode's own sets, cast and overlays (`sb.py`, `frames_h1.py` … `frames_h5.py`). None reuses earlier
pilot or archived AI-bubble work. Rebuild any frame with `python3 sb.py <frame>`; this writes `frames/<frame>.jpg`.

Contact sheets: `contact_h1_opening.jpg`, `contact_h2_dotcom_collapse.jpg`, `contact_h3_circular_financing.jpg`,
`contact_h4_debt_chip_life.jpg`, `contact_h5_comparison_payoff.jpg`.

Captions on the frames show the locked narration line each frame lands on. A `…` marks a line shortened for the still; the
production captions are the native HyperFrames gold-highlight captions, chunked from the full line.

## Frames

| Hero | Frame | Line | What it proves / does | Evidence tag(s) |
|---|---|---|---|---|
| H1 Opening | h1_a_trench_dawn | c01_01 | Cold open with no logo: Dale holds the glass strand to the dawn sun, and the trench runs to the horizon | ILLUSTRATION (characters, 1999) |
| | h1_b_falling_sky | c01_03 | The real fall in market value draws across the sky while the trench keeps going | ACTUAL (Fed Z.1, $16.3T → $8.7T, 2000 Q1–2002 Q3) |
| | h1_c_her_trench | c01_05 | Match cut in the same framing: 2026, night, Ines, her trench with orange ducts | ILLUSTRATION (characters, 2026) |
| | h1_d_campus_question | c01_09 | Wide shot: the campus at night, and she is small against the build | (none: no figure on screen) |
| H2 Dot-com collapse | h2_a_statement_fridge | c03_02 | The $10,000 statement on the fridge; its line climbs off the paper as the real 1999 Nasdaq (+86%) | ILLUSTRATION ($10,000, family) · ACTUAL (Nasdaq daily) |
| | h2_b_floor_dark | c03_11 | Packing floor: near bays already dark, the van left at the dock | ILLUSTRATION (hypothetical store) |
| | h2_c_statement_2207 | c03_14 | Same kitchen, 2002: the same paper shows $2,207 over the real fall from 5,049 to 1,114 (−78%); his daughter watches | ILLUSTRATION (price only, no dividends or fees) · ACTUAL |
| | h2_d_two_lines | c03_16a | Two real lines on two labelled axes: internet use 43% → 59% while the Nasdaq falls | ACTUAL × 2 (Nasdaq; World Bank/ITU) |
| H3 Circular financing | h3_a_chain_wide | c05_06a | The Chain: four places and one road. Only the town brings outside revenue; investors and lenders = funding, not sales | ILLUSTRATION |
| | h3_b_marked_billion | c05_13 | $1B for shares, booked as an asset ("stake in AI developer"); revenue line stays "—" | ILLUSTRATION |
| | h3_c_loop_booked | c05_15a | Every sale is genuine (green) revenue; the chip maker's carries a brass "origin" tag; never shown as fake or doubled | ILLUSTRATION |
| | h3_d_imf_three | c05_17b–d | Three objects, area ∝ value, never merged: $300B shares (brass), $650B borrowing (coral, enters from "lenders", not from the investors), $1.4T as an unfilled outline. The three states are shown: commitment / revenue on delivery / cash on payment | ACTUAL (IMF GFSR Oct 2026, ch. 1, Fig. 1.2) |
| | h3_e_lucent | c05_20a–b | Evidence desk: the filing's quoted phrases (retyped, marked as excerpts); loans and guarantees shown as two categories; $8.1B; ≈ $2.6B = $1.8B + $765M | ACTUAL (Lucent AR 2002, SEC) |
| H4 Debt and chip life | h4_a_cash_ledger | c06_05 | 10 / 6 → +4, then 10 / 14 → −4; the "cover the gap" drawer with borrowing highlighted | ILLUSTRATION |
| | h4_b_twin_streets | c06_10a–c | One loss, two identical companies: shares → owners (pension fund, household spends less); debt → default → lender → other borrowers | ILLUSTRATION |
| | h4_c_install_day | c06_16 | Insert: a gloved hand slides the tray in; the "installed" tape starts four clocks | ILLUSTRATION |
| | h4_d_four_lives | c06_16a–c | Four lives, never blurred: building decades; economic life 1–3 yrs as an estimate band, with the chip dimming but still running; accounts 6 yrs (3 in 2020); debt often outlasting the chips; write-down only "if" | ESTIMATE (economic life) · ACTUAL (accounting lives) |
| H5 Comparison and payoff | h5_a_four_columns | c07_07–11c | Four questions: > 3% (projection) vs 1.1% (historical estimate), marked "not perfectly comparable"; valuation pressure eased; borrowing rising + > $4T as two hatched blocks (fixed, contingent), labelled "not liabilities · not debt"; the gap | ESTIMATE · ACTUAL (ECB calculation, Q2 2026) |
| | h5_b_three_answers | c07_17–20 | Three scales carrying the locked verdict wording; the returns pan is empty | ILLUSTRATION (schematic) |
| | h5_c_strand_lit | c08_13 | The strand from the cold open, lit: light runs along the 1999 route to her campus on the horizon | ILLUSTRATION |

## External fact-check safeguards: where each is honoured on screen
1. **ECB > $4T:** Q2 2026, fixed + contingent, hatched and never coral. Labelled "not liabilities under US accounting · not debt". The split is marked schematic because the ECB box gives no proportions (h5_a).
2. **Lucent ≈ $2.6B:** shown as $1.8B (FY2001) + $765M (FY2002) (h3_e).
3. **IMF $650B:** coral, entering from a separate "from lenders" edge, apart from the $300B share investment. The note says the IMF names neither the deals nor the lenders (h3_d).
4. **Evidence class:** every frame carries ACTUAL / FORECAST / ESTIMATE / ILLUSTRATION. Projections and historical estimates are also labelled at the bar.
5. **IMF valuation passage:** confirmed (fact_check.md §G). h5_a states only "valuation pressure has eased".
6. **Sources:** the short on-screen labels follow `TAG · what · period · source`. URLs, dates, pages and periods are in `../sources.md`, which also holds the YouTube reference block.

## Known storyboard-stage limitations (to be raised in scene production, not new design)
- Character hands and props are simplified (h4_c gloves, h2 kitchen). Production uses full rig v4 acting with keyed motion.
- The Chain and campus halls are blocked as massing. Production adds roof plant, signage, cable trays and lighting passes.
- Charts are drawn at final positions. In production they grow out of the ledger rule lines (motif) and animate on the narration word.

## Early-production checks (first work after approval, on real scenes)
- **1440p render benchmark:** render the H1 opening (q01) and the H3 lead (q11) at native 2560×1440 30 fps with the production
  renderer. Record seconds per frame and peak memory, then project the full 24.9-minute render. The estimate from the 1080p benchmark
  (0.47 s/frame) is about 10–11 h; that figure will be replaced with a measured one.
- **Persistent scene recovery:** render scene by scene. After each scene, write a manifest entry (scene id, hash of its sources
  and narration timing, frame count, clip checksum) to the episode folder in git, and copy the finished clip to storage that
  outlives the session. A resumed session re-renders only scenes whose hash or clip is missing. This will be tested by deliberately
  restarting after the first two scenes. The storage choice for the clips (≈1–2 GB at final quality) needs the user's decision:
  GitHub release assets on the fork, or Git LFS on the working branch.
