# Episode 006: Phase 2 research

**Status:** Phase 2 provisionally approved; Phase 2B complete, awaiting the Phase 2B approval gate.

## Contents

| File | Contents |
|---|---|
| `01_EXECUTIVE_SUMMARY.md` | Findings, licensing and blockers |
| `02_COMPARISON_TABLE.md` | Verified historical comparison (1970, 1981–82, 2008, 2020–21, 2025, latest partial), plus sensitivity, lock-in, regional and supply tables |
| `03_DATASETS_AND_LICENSING.md` | Dataset and licensing register |
| `04_CLAIMS_REGISTER.md` | Claim-by-claim evidence register |
| `05_METHODOLOGY.md` | Reproducible calculations, assumptions and cross-checks |
| `06_CONFLICTS_AND_OPEN_QUESTIONS.md` | Conflicting evidence and gaps |
| `07_NARRATIVE_DISCOVERIES.md` | Narrative discoveries (not narration) |
| `08_HOOK_CANDIDATES.md` | Opening hook candidates |
| `09_VISUAL_OPPORTUNITIES.md` | Visual storytelling opportunities |
| `10_GAO_INVESTOR_EVIDENCE.md` | GAO-24-106643 and GAO-26-108675: institutional-investor findings with pages, figures, definitions, dates and limitations (PDFs in `data/raw/gao/`) |
| `scripts/build_evidence.py` | Measured-series extraction |
| `scripts/model.py` | Illustrative model (Phase 2) |
| `scripts/build_phase2b.py`, `scripts/model_2b.py` | Phase 2B: income tables, AHS ownership costs, robustness model, validations |
| `data/derived/model_2b_vertical.md` | Full vertical year-by-year comparison (generated) |
| `data/raw/phase2b/` | Census CPS income and household tables (archived) |
| `data/raw/` | Archived small primary-source originals (BLS JSON responses contain no credentials) |
| `data/derived/` | Tidy CSVs, `measured.json`, `model_outputs.json` |

## Data handling

- FRED: not used.
- Freddie Mac: not used.
- Proprietary datasets: not used.
- Large NMDB and HPI originals are not committed because of their size; their URLs are in 03.
