"""Skip marker for tests that replay a charlab pilot's narration timings.

The pilots' narration artefacts (projects/charlab_<pilot>/story/artifacts/words.json) are development files that were
never committed, so a fresh clone does not have them. A test that needs them skips with this explicit reason only when
the exact file is absent; when the file exists the test runs in full. Production code paths never depend on these files
(PRODUCTION_AUDIT.md, "Pilot-only artefacts not recovered"; action C3).
"""
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]


def pilot_words(pilot: str) -> Path:
    return ROOT / "projects" / f"charlab_{pilot}" / "story" / "artifacts" / "words.json"


def needs_pilot_narration(pilot: str):
    p = pilot_words(pilot)
    return pytest.mark.skipif(not p.exists(), reason=f"pilot-only artefact absent (never committed, not used in production): "
                                                     f"{p.relative_to(ROOT)}")
