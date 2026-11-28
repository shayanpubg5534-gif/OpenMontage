"""STANDARD §3D (explanatory intelligence): the standard and its routing through research, script, treatment, guide and
review; the treatment's optional explanation block (reminders only, for new episodes). Whether an explanation is
insightful is judged by the director and the viewer, not by these checks.
"""
import copy
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(REPO / "epoch-ledger")]
from kit import treatment as TR  # noqa: E402

EL = REPO / "epoch-ledger"


def _warns(t):
    return [w for w in TR.review(t, EL)["warnings"] if "explanation" in w]


def test_standard_states_the_principles_without_quotas():
    std = (EL / "STANDARD.md").read_text()
    for k in ("## 3D. Explanatory intelligence", "Understand it before explaining it", "Consider several explanations",
              "share the mechanism, not the surface", "cause and effect", "Set up and pay off", "No quotas",
              "Research and explanation design"):
        assert k in std, k
    assert std.index("## 3D.") < std.index("## 4. Capabilities")


def test_routing_research_script_guide_review():
    assert "## Explanation (STANDARD §3D" in (EL / "QUALITY.md").read_text()
    g = (REPO / "skills/creative/epoch-ledger-director.md").read_text()
    assert "6C. Explanatory intelligence" in g and "Design the explanation before the narration" in g
    w = (REPO / "skills/creative/epoch-ledger.md").read_text()
    assert "1a. **Explanation design**" in w and "explanation design" in w.lower()
    assert "design the explanation" in (REPO / ".claude/commands/epoch-ledger.md").read_text()
    assert "Why a failure matters" in (EL / "direction/CONCEPT_NOTES.md").read_text()


def test_template_carries_an_explanation_and_passes():
    t = json.loads((EL / "templates/episode/treatment.json").read_text())
    assert t["explanation"]["core_ideas"] and t["explanation"]["payoffs"]
    r = TR.review(t, EL)
    assert not r["errors"] and not _warns(t)
    assert "## Explanation" in TR.to_markdown(t)


def test_reminders_only_never_errors():
    t = json.loads((EL / "templates/episode/treatment.json").read_text())
    bare = copy.deepcopy(t); bare.pop("explanation")
    r = TR.review(bare, EL)
    assert not r["errors"] and any("core ideas" in w for w in _warns(bare))
    thin = copy.deepcopy(t); i = thin["explanation"]["core_ideas"][0]
    i.update(approaches=["one only"], kind="analogy", breaks=""); thin["explanation"]["payoffs"] = []
    ws = _warns(thin)
    assert any("two explanatory approaches" in w for w in ws) and any("breaks" in w for w in ws) and any("payoffs" in w for w in ws)
    assert not TR.review(thin, EL)["errors"]


def test_earlier_treatments_unaffected():
    for p in ("p13", "p13r", "p13r2"):
        t = json.loads((EL / f"charlab/{p}/treatment.json").read_text())
        if not t.get("storytelling"):
            assert not _warns(t), p
        assert not TR.review(t, EL)["errors"], p
