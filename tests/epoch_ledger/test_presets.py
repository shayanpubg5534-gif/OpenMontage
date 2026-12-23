"""Approved presets (Episode 006): one source for the values, and the code that draws them."""
import json
import sys
from pathlib import Path

import pytest

EL = Path(__file__).resolve().parents[2] / "epoch-ledger"
sys.path.insert(0, str(EL))
CAP = json.loads((EL / "presets" / "captions.json").read_text())


def test_config_and_caption_layer_follow_the_preset():
    cfg = json.loads((EL / "config" / "production.json").read_text())["captions"]
    f = [int(CAP["plate"]["fill"][i:i + 2], 16) for i in (1, 3, 5)]
    assert cfg["font_size"] == CAP["font"]["size"] == 52
    assert cfg["background"] == "rgba(%d,%d,%d,%g)" % (*f, CAP["plate"]["opacity"])
    assert cfg["highlight"] == CAP["color"]["current"] and cfg["color"] == CAP["color"]["spoken"]
    from kit.captions import caption_layer
    pages = [{"words": [{"word": "About", "start": 0.0, "end": 0.3}, {"word": "4.8", "start": 0.3, "end": 0.7}]}]
    css, html, js = caption_layer(pages)
    assert "font-size:52px" in css and cfg["background"] in css and html.count('class="u"') == 2
    old, _, _ = caption_layer(pages, style="pilot")
    assert "font-size:46px" in old


def test_pages_keep_numbers_with_units_and_words_with_their_times():
    pytest.importorskip("numpy")
    pytest.importorskip("PIL")
    from kit import plate_captions as pc
    w = lambda i, t: [i * 300, i * 300 + 280, t]
    a = "the median home cost about".split()
    b = "4.8 years of income in 1970, and it rose".split()
    pages = [{"s": 0.0, "d": 1.5, "w": [w(i, t) for i, t in enumerate(a)]},
             {"s": 1.5, "d": 2.7, "w": [w(i + 5, t) for i, t in enumerate(b)]}]
    out = pc.chain(pc.phrase(pages))
    assert [x for p in out for x in p["w"]] == [x for p in pages for x in p["w"]]
    text = [" ".join(x[2] for x in p["w"]) for p in out]
    assert any("about 4.8 years" in t for t in text), text
    assert all(len(t) <= CAP["page"]["max_chars"] for t in text)
    a, b = "in 2021 to 17,".split(), "and a half in 2025.".split()
    out = pc.phrase([{"s": 0.0, "d": 1.2, "w": [w(i, t) for i, t in enumerate(a)]},
                     {"s": 1.2, "d": 1.5, "w": [w(i + 4, t) for i, t in enumerate(b)]}])
    text = [" ".join(x[2] for x in p["w"]) for p in out]
    assert any("17 and a half" in t for t in text), text


def test_soft_bus_holds_the_ceilings():
    np = pytest.importorskip("numpy")
    pytest.importorskip("scipy")
    from kit import soft_sound as ss
    n = np.random.default_rng(1).standard_normal((48000, 2)) * 0.2
    y, rep = ss.soften(n)
    level = 10 * np.log10((y[4800:-4800] ** 2).mean())
    assert level < ss.HOLD["loud"] + 1.5 and rep["loud_held"] > 0.9


def test_encoder_arguments_name_the_matrix():
    from kit.encode import from709, raw, to709
    assert "out_color_matrix=bt709" in to709()[1] and "in_color_matrix=bt709" in from709()[1] and "1920:1080" in to709((1920, 1080))[1]
    assert raw(2560, 1440)[5] == "2560x1440"


def test_startup_documents_lead_to_the_standards():
    root = EL.parent
    for p in ("AGENT_GUIDE.md", "CLAUDE.md", "epoch-ledger/README.md", ".claude/commands/epoch-ledger.md", "skills/creative/epoch-ledger-director.md"):
        s = (root / p).read_text()
        assert "§0A" in s and "§3I" in s, p
    std = (EL / "STANDARD.md").read_text()
    assert "A foundation, not a ceiling" in std and "presets/captions.json" in std and "no background music" not in std
    assert "no background music" not in (EL / "QUALITY.md").read_text()
