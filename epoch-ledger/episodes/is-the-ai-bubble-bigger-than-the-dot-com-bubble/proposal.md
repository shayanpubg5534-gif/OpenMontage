# Proposal: Is the AI Bubble Bigger Than the Dot-Com Bubble?

The Epoch Ledger, first full production. Stage 3 (proposal) of the `animation` pipeline, atelier, HyperFrames.
Written 2026-12-03. Approval needed before treatment and storyboard work begins.

Companion files: `fact_check.md` (every claim and its source), `artifacts/research_brief.json`,
`artifacts/proposed_script_changes.json` (exact proposed wording), `artifacts/decision_log.json`.

## 1. Preflight (stage 1): passed

| Check | Result |
|---|---|
| Cloud environment | **OpenMontage** environment (setup script + allowlist). The handover's blocker is resolved |
| Python venv, registry | `.venv` present; registry: ffmpeg, Remotion and HyperFrames all available |
| Narration | Kokoro `bm_george` at 0.95 synthesised a script line (24 kHz) in 3.6 s |
| Captions | Whisper `small.en` downloaded; transcribed the test line word-perfect |
| Rendering | HyperFrames 0.9.88 (pinned): lint 0 errors; `render.py range` produced 1920×1080, 30 fps, H.264 yuv420p; Fraunces/Inter webfonts render |
| 3D | Three.js r160 with shadow maps renders on software WebGL (`still.mjs`) |
| Research hosts | Nasdaq API, ECB, FRED, World Bank: direct. IMF: its CDN refuses the container, but the GFSR PDFs were read via the fetch service. **Blocked:** nber.org, sec.gov, openai.com, news sites |
| Music | none (no `music_library/`), as the series standard requires |

## 2. Research and verification (stage 2)

**Recovered:** the 10-chapter script, 166 lines, **1,986 words**, intact (with the 78% and $2,200 corrections). It is
copied unchanged into this folder. The archive folder is untouched.

**Every figure in the script is confirmed against a primary source**, and the three items the handover left open are
closed:
- **IMF GFSR, Oct 2026:** now verified in the IMF's own text (it was secondary-only before).
- **"Trillions" lost in the dot-com crash:** the Federal Reserve's Financial Accounts show US nonfinancial corporate
  equities falling **$7.6 trillion**, Q1 2000 → Q3 2002.
- **Nasdaq series:** the archived file matches the live Nasdaq API on all 1,066 trading days (+85.59%; −77.93%;
  $10,000 → $2,207).

Residual items with no on-screen number: the ChatGPT launch date (secondary only; the script states no date) and the
fibre-glut percentages (sources conflict, so no number is shown).

**One regression found:** the recovered `script.json` has lost the `tts` pronunciation overrides ("2026" spoken as
"twenty twenty-six"). They must be restored before narration (change S11).

**The research's main finding.** The same official reports turn the script's hypothetical examples into documented
fact, and they contain the clearest answer to the title question:

| The script says (hypothetically) | The ECB / IMF now document |
|---|---|
| Imagine a company whose investment exceeds its cash flow | Free cash flow **turned negative for most US hyperscalers in 2026** (ECB) |
| Imagine a chip maker funding its own customer | **14 deals since 2023: ≈ $300B equity + $650B debt for $1.4T of promised revenue** (IMF); chipmaker-financed purchases "inflate the expected revenues of both" (ECB) |
| Debt is growing | Hyperscalers' share of global investment-grade bond issuance **< 1% (2024) → 10%** (IMF) |
| Equipment may become outdated before it pays off | AI chips' economic life **1–3 years**; servers depreciated over **6 years** (up from 3 in 2020); much of the debt lasts longer still (ECB) |
| (not in the script) | The dot-com bust caused only a **shallow recession thanks to a large share of equity finance**; AI's turn to debt "invokes historical parallels with the dotcom and subprime bubbles" (ECB) |

## 3. Explanation design (STANDARD §3D), preview

The full `explanation` block goes into `treatment.json` after approval. Its core:

**Thesis.** *Understand:* a bubble is not measured by how much is spent but by how far expectations run ahead of the
cash an investment will earn, and by who is forced to absorb the difference when they meet. *Feel:* respect for the
technology, unease about the money, and the vertigo of being right about the future and still losing.

**The misconception to overturn:** "If the technology is real, it can't be a bubble." The film proves the opposite with
two real lines: US internet use rose from 43% to 59% while the Nasdaq lost 78%.

| Core idea | Mechanism (what causes what) | Approaches considered → chosen |
|---|---|---|
| Right technology, wrong price | prices discount future profits; when expected profits are cut, prices fall even while use grows | (a) Nasdaq chart alone; (b) a family's statement; (c) **the statement becomes two diverging real lines: money falling, adoption rising** |
| Growth that loses money | each order loses $X; growth multiplies losses, yet it raised the valuation | (a) narration over a logo; (b) **one fictional store's order ticket: the loss counter and the valuation tag climb together** |
| Circular financing | a supplier's investment returns as its own revenue, so reported demand overstates outside demand | (a) arrows between four boxes; (b) a water-loop analogy (rejected: it implies money is conserved and hides the counting); (c) **follow one marked dollar through four companies' ledgers: it is booked as revenue again and again while outside money stays fixed; then the IMF's real totals** |
| Debt vs equity: who pays | equity holders absorb losses with no forced repayment; lenders must be repaid, so losses transmit to lenders, funds and credit | (a) definitions on cards; (b) **one loss, two financings side by side: in one the share price absorbs it, in the other the fixed repayment passes the loss outward; 1873 as the real case** |
| The loan that outlives the chip | the asset's economic life is shorter than both its accounting life and its debt | (a) depreciation formula; (b) a phone-loan analogy (kept as on-screen aside only); (c) **three timelines from one installation date: chip useful 1–3 y, books 6 y, debt longer** |
| Technological vs investment success | overbuilt infrastructure can serve society after ruining its first financiers | **dark fibre laid in 1999 lit years later; the Northern Pacific finished after its banker's collapse** |

**Payoffs planned:** the $10,000 statement (planted in ch3) returns in ch9 as the next generation's pension
statement; the dark strand (cold open) is lit in ch8; the ECB's railway bar (ch7) becomes the 1873 panic; the
10/6/14 example (ch6) is answered by "by 2026, this was no longer hypothetical".

## 4. Proposed script changes (approval needed)

The script is not changed until you approve. Exact wording and sources: `artifacts/proposed_script_changes.json`.

**Core (recommended).**

| | Where | Change | Words |
|---|---|---|---|
| S2 | c03_17 | Replace the generic "online shopping expanded…" with the data: "In 2000, about four in ten Americans used the internet. By 2002, as the Nasdaq reached its lowest point, nearly six in ten did." | +4 |
| S3 | after c05_15 | "In other words, part of the chip maker's sales would be paid for with its own money." | +17 |
| S4 | after c05_17 | "This is not just a thought experiment": IMF, 14 deals, $300B + $650B for $1.4T | +50 |
| S5 | after c06_06 | "By 2026, this was no longer hypothetical": ECB, free cash flow turned negative | +25 |
| S6 | c06_07 | Same IMF claim with its measurable core: bond share < 1% → 10% | +12 |
| S7 | c06_16 | Replace the abstract "fundamental tension" with the real mismatch: chips useful 1–3 years, costed over 6, debt longer | +20 |
| S8 | end of ch7 | **The decisive difference:** the dot-com boom was paid for largely with shareholders' money and ended in a shallow recession; debt must be repaid, so losses spread beyond the borrowers | +63 |
| S11 | 4 lines | Restore "twenty twenty-six" pronunciations; recheck "2003" | 0 |
| S1, T1–T6 | ch2, 4, 5, 8, 10 | Condense general lines that carry little information (none of the teaching steps) | −90 |

**Optional (each needs one more primary check before narration).**
- **S9:** the 1873 collapse of Jay Cooke & Co., the Northern Pacific's banker, as the real debt-financed precedent
  (+28 words; verify in 1873 newspapers on loc.gov, which is allowed).
- **S10:** the telecom vendor-financing precedent of 2000, in which equipment makers lent to their own customers
  (+38 words; needs sec.gov to open Lucent's filings).

**Effect on length (measured rate: Kokoro took 1,099.5 s for 1,986 words including pauses):**

| Version | Words | Length |
|---|---|---|
| Current script | 1,986 | ≈ 18:20 |
| **Recommended (core + trims)** | **2,087** | **≈ 19:15** |
| With S9 and S10 | 2,153 | ≈ 19:50 |

**Why about 19 minutes is justified:** the extra minute buys the documented answers to the questions the script only
poses (it happened; this is how large; this is who pays). §3B also requires room for the mechanism sequences (ch5,
ch6, end of ch7) to be read on a first viewing. Nothing added is recap or filler. If you prefer to stay at about
18:20, the lean option keeps S3, S5, S7, S8 and S11 with the trims (2,021 words, ≈ 18:40).

## 5. Creative direction: three concepts

All three use only new characters, places and devices. Nothing from the pilots or the archived AI-bubble drafts is
reused (no trading floor, CRT desk, railway station set, cash furnace, tanks or pipes, data hall or rack, chip die,
Maya or the vault).

**A. "The Strand" (recommended).** A human and physical through-line across two generations, which is how the script
itself ends ("the dot-com generation… the artificial intelligence generation").
- **The people** (fictional, labelled): a fibre-splicing crew chief who buries fibre beside a prairie highway in 1999
  and puts $10,000 of savings into a tech fund at the peak. His daughter, in 2026, is a high-voltage electrician
  wiring a data-centre campus under construction, with a pension invested in the same giants.
- **The through-line object:** one fibre bundle. It is dark when built ahead of demand and lit years later, the
  literal measure of capacity built against capacity used. This is the episode's **signature device**, used in the
  cold open and the ch8 payoff only.
- **Colour grammar, held for the whole film:** brass = expected or promised money, ledger green = cash actually
  earned, coral = debt and obligations.
- **Worlds, all new:**
  - the 1999 highway trench at dawn (2.5D plate plus a 3D trench section);
  - the family kitchen, 2000–02 (statements by mail; no CRT);
  - a fictional online store's packing floor;
  - a 2026 data-centre construction site at night, seen from outside at eye level (substation, cranes, transformer
    delivery);
  - an analyst's desk where one marked dollar is traced through four ledgers;
  - an 1873 Philadelphia street with period newspapers and Northern Pacific maps (public-domain Library of Congress
    sources, labelled reconstruction).
- **Media by idea:** 2.5D rig-v3 characters for people; 3D for physical scale (trench, construction site); honest charts
  from the Nasdaq, World Bank and ECB data; mechanism diagrams for the loop, debt vs equity and the three timelines;
  documents for evidence.

**B. "The Gap"** is a data essay. The film is told through two lines throughout: expectation (brass) and earnings
(green). It is precise and cheaper to make, but a mostly abstract space with little human consequence risks becoming
"cards as the main visual" (§3A.11).

**C. "Two Ledgers"** is evidence-led. It is built from documents (a 1999 IPO prospectus, a 2026 bond prospectus, an 1873
railway bond, all reconstructed and labelled) with archival texture. It has great authority but is weaker on
mechanisms and has no people to follow.

**Recommendation: A**, borrowing B's colour grammar for every chart and C's documents for evidence beats.

**Hero sequences (storyboarded as stills for one batch approval):**
1. **Cold open, the strand:** the trench at dawn in 1999; a dark bundle; years later, light runs through it toward a
   lit construction site ("They were right").
2. **The crash that wasn't the internet's:** his statement goes from $10,000 to $2,207; the statement's line becomes
   the real Nasdaq line, and a second real line (internet users) keeps rising beside it.
3. **The marked dollar:** the loop, counted. Reported revenue grows at every station while outside money stays the
   same; then the IMF totals at real scale.
4. **The loan that outlives the chip:** at her site, a server tray goes in; three timelines start from that day.
5. **Who pays:** one loss, two financings; then 1873 (if S9 is approved) and the hand-off to ch8.

Ch7's three-bar comparison (Northern Pacific 2.24%, internet 1.10%, AI > 3% of GDP a year, all from the ECB) is a
directed sequence, not a hero.

**Company names:** as in the script, no AI companies are named. One disclosure: I am built by Anthropic, which appears
in the ECB's and IMF's data among the AI firms involved. Keeping companies unnamed also avoids any appearance of a
conflict of interest.

## 6. Runtime and captions (both runtimes presented, per AGENT_GUIDE's hard rule)

| Runtime | Best at for this film | Trade-off |
|---|---|---|
| **HyperFrames + Three.js** (recommended; pre-approved series runtime) | hand-authored scenes, 3D worlds, and the scene-cached `render.py`, so a one-scene fix re-renders only that scene | HTML/GSAP authoring; no React chart library |
| **Remotion** | React data-chart components and the approved word-highlight caption burn | the series kit, rig and 3D worlds are built for HyperFrames; no scene cache for a 19-minute film |

**Caption engine (your decision; I am not changing it without approval).**
- **`remotion`** (current default, the approved pilot path): a separate burn pass of about 70 min plus a re-encode of
  about 21 min. It has to be repeated after any later scene fix.
- **`hyperframes`** (`kit/captions.py`): the same look, rendered with the scenes, with no extra pass and no
  re-encode, so a scene revision costs minutes instead of about 1.5 h.

I recommend switching to `hyperframes` for this long film, after confirming the look matches on a preview.

## 7. Production plan, time and cost

| Stage | Output | ✋ |
|---|---|---|
| 4. Explanation design + script changes | approved script (`script.json`) | ✋ (this proposal) |
| 5–6. Treatment | `treatment.json` (+ `python -m kit.treatment`): pace, steps and beats per sequence | |
| 7. Hero storyboards | 3–6 stills per hero, made with the production tools, in one batch | ✋ |
| 8. Scene plan | `storyboard/scene_plan.json` (`"direction": 2`), `kit.scene_plan`, `kit.pacing plan` | ✋ |
| 9. Narration | `scripts/narrate.py` on the final script (new word timings) | |
| 10. Build and review | scenes, lint, layout/QC/figure checks, 540p motion samples, director's review | ✋ |
| 11. Final | 1080p30 render, verification, YouTube metadata | ✋ |

- **Render time:** at the measured 0.47 s per frame, about **4.5 h** for the first 1080p render of about 19 minutes
  (3D-heavy scenes may be slower). Previews use draft 24 fps renders of single scenes.
- **Cost:** **$0.** Everything is free and local: Kokoro, Whisper, HyperFrames, Three.js, CC0 and public-domain
  assets. No generated imagery.

## 8. Decisions requested

1. **Script changes:** approve the core package (≈ 19:15), the lean option (≈ 18:40), or none; and say whether to
   pursue S9 (1873) and S10 (vendor financing).
2. **Concept:** A "The Strand" (recommended), B or C.
3. **Runtime:** HyperFrames (recommended) or Remotion.
4. **Caption engine:** keep `remotion` or switch to `hyperframes` (recommended).
5. **Optional environment change:** allow `www.nber.org` and `www.sec.gov` so the NBER paper and the Lucent filings can
   be read in their original form.
6. Please confirm your copy of the script matches the recovered one: 1,986 words, with the 78% and $2,200
   corrections.
