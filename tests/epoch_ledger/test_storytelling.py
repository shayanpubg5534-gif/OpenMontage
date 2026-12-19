"""STANDARD §3C (storytelling through action and meaning): the standard and its routing, the treatment's beats and
carry-forward, the narration-to-visual reminder for narrated actions, and the P13R2 refinement. The checks assist the
director's judgement; whether a beat works is decided on the watched film.
"""
import copy
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(REPO / "epoch-ledger"), str(REPO / "epoch-ledger/charlab/p11")]
from kit import treatment as TR  # noqa: E402
import visual_map as VM  # noqa: E402
from tests.epoch_ledger.pilot import needs_pilot_narration

R2 = REPO / "epoch-ledger/charlab/p13r2"
ACTIONS = ("k_sign", "k_sell", "k_flow", "k_issue", "k_pension", "k_stop", "k_bankrupt")


def test_standard_guide_and_review_carry_the_principles():
    std = (REPO / "epoch-ledger/STANDARD.md").read_text()
    for k in ("## 3C. Storytelling through action and meaning", "Communicate the beat; choose the method", "Not every narrated verb needs its own",
              "Look for the stronger idea", "Reducing load never removes storytelling value", "Slow is not static", "Revisions preserve what worked",
              "Checks assist judgement"):
        assert k in std, k
    assert "## Storytelling (STANDARD §3C" in (REPO / "epoch-ledger/QUALITY.md").read_text()
    assert "6B. Storytelling through action and meaning" in (REPO / "skills/creative/epoch-ledger-director.md").read_text()
    t = json.loads((REPO / "epoch-ledger/templates/episode/treatment.json").read_text())
    assert t.get("storytelling") == 1 and all(s.get("beats") for s in t["sequences"])      # new episodes get it automatically


def test_carry_forward_protects_what_worked():
    t = json.loads((R2 / "treatment.json").read_text())
    assert TR.review(t, R2, gate="motion")["errors"] == []
    signing = next(d for d in t["carry_forward"] if "signing" in d["decision"])
    assert signing["status"] in ("keep", "improve")
    bad = copy.deepcopy(t); bad["carry_forward"][-1] = {"decision": "something that worked", "status": "drop"}
    assert any("needs a reason" in e for e in TR.review(bad)["errors"])                  # no silent drops
    none = copy.deepcopy(t); none["carry_forward"] = []
    assert any("carry_forward" in e for e in TR.review(none)["errors"])


def test_beats_are_creative_choices_not_quotas():
    t = json.loads((R2 / "treatment.json").read_text())
    for s in t["sequences"]:
        assert s["beats"] and all(b.get("method") and b.get("alternatives") for b in s["beats"])
    nb = copy.deepcopy(t); nb["sequences"][0].pop("beats")
    assert any("list its beats" in w for w in TR.review(nb)["warnings"])                 # a reminder (warning), not a rule
    for f in ("charlab/p13/treatment.json", "charlab/p13r/treatment.json"):              # earlier treatments: unchanged
        old = json.loads((REPO / "epoch-ledger" / f).read_text())
        assert not any("beats" in w or "carry_forward" in e for w in TR.review(old)["warnings"] for e in TR.review(old)["errors"] or [""])


@needs_pilot_narration("p13r")
def test_regression_p13r_signing_is_flagged_and_p13r2_is_not():
    m = json.loads((REPO / "epoch-ledger/charlab/p13r/map_p13r.json").read_text())
    for k in m["concepts"]:
        if k["id"] in ACTIONS: k["action"] = True
    w = VM.check(m, VM.load_words(REPO / m["words"]))["warnings"]
    assert any(x.startswith('k_sign "they sign a mortgage": a narrated action') for x in w)   # the lean did not show the signing
    m2 = json.loads((R2 / "map_p13r2.json").read_text())
    r = VM.check(m2, VM.load_words(REPO / m2["words"]))
    assert r["errors"] == [] and not any("narrated action" in x for x in r["warnings"])
    ev = {e["id"]: e for e in m2["events"]}
    assert ev["e_pen"]["shows_action"] and ev["e_pen"]["medium"] == "insert" and ev["e_insert"]["anchor"]["word"] == "signs"


def test_p13r2_changes_are_targeted_and_earlier_pilots_untouched():
    seq = (REPO / "epoch-ledger/charlab/sequences/p13r2_pilot.py").read_text()
    assert "signing_insert" in seq and "pool_map_r2" in seq and "R2 if k in ('K1', 'KT', 'B1')" in seq   # only the affected shots are new
    assert "famdrop" in (R2 / "scenes/building.js").read_text()
    assert "famdrop" not in (REPO / "epoch-ledger/charlab/p13/scenes/building.js").read_text()          # P13's scene unchanged
    a = json.loads((REPO / "epoch-ledger/charlab/p13r/map_p13r.json").read_text())
    b = json.loads((R2 / "map_p13r2.json").read_text())
    assert a["words"] == b["words"] and a["duration"] == b["duration"] == 78.0                          # same narration and length
    assert [s["t0"] for s in a["shots"]][2:] == [s["t0"] for s in b["shots"]][2:]                       # same structure after the opening
