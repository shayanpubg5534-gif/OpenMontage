#!/usr/bin/env python3
# DRAFT (not approved): first pass at the Open Peeps cast; garments differ between standing and bust bodies — to be redone under audit item D1.
"""This episode's cast in the approved 2.5D Open Peeps style (CC0, Pablo Stanley): the artist's own parts and line work,
recoloured per identity. No head, facial hair or accessory used by an earlier Open Peeps cast (P8–P13) is reused, and
nothing comes from the custom rigs (Maya, Daniel, Okafor, rig v3/v4).

    python3 production/peeps_cast.py FIG OUT_DIR        # every variant SVG + sheet.html + continuity.json

An identity = head parts + skin + hair + clothing colours by the artist's source colour in each body. Every variant of an
identity is composed from the same identity, so its look cannot drift between shots. Original implementation.
"""
from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EL = HERE.parents[2]
sys.path.insert(0, str(EL / "charlab" / "p8"))
import peeps_compose as PC  # noqa: E402

INK = PC.PAL["ink"]
# parts used by earlier Open Peeps casts (P8–P13): never reused for this episode's people
USED_BEFORE = {"head/Short 1", "head/Short 2", "head/Short 3", "head/Gray Medium", "head/Gray Short", "head/Medium Bangs",
               "head/Long", "head/Hijab", "head/No Hair 2", "facial-hair/Moustache 2", "facial-hair/Moustache 3",
               "facial-hair/Full 2", "facial-hair/Full 3", "accessories/Glasses 2", "accessories/Glasses 3"}

FAIR, MID, DEEP, WARM = "#e6b08a", "#b97c55", "#74462c", "#d49a72"
SANDY, GREY, DARK = "#b08a48", "#cfc9be", INK

# who · when · head parts · skin · hair · {body: {source colour: our colour}} (first body standing, second bust)
CAST = {
    "dale99": dict(who="Dale, 44 · 1999 · fibre-splicing crew chief", skin=FAIR, hair=SANDY,
                   head={"HEAD": "head/Short 4", "FACIAL HAIR": "facial-hair/* None", "ACCESORIES": "accessories/* None"},
                   bodies={"pose/standing/shirt-1": {"#9ddadb": "#9a3a2c", "#efe8dc": "#5f6f86"},
                           "body/Striped Pocket Tee": {"#fdea6b": "#9a3a2c"}}),
    "dale02": dict(who="Dale, 47 · 2002 · at home, the statement", skin=FAIR, hair=SANDY,
                   head={"HEAD": "head/Short 4", "FACIAL HAIR": "facial-hair/* None", "ACCESORIES": "accessories/* None"},
                   bodies={"pose/standing/walking-2": {"#ffcf77": "#6b7480"},
                           "body/Polo and Sweater": {"#fdea6b": "#6b7480"}}),
    "dale26": dict(who="Dale, 71 · 2026 · retired", skin=FAIR, hair=GREY,
                   head={"HEAD": "head/No Hair 3", "FACIAL HAIR": "facial-hair/* None", "ACCESORIES": "accessories/Glasses 4"},
                   bodies={"pose/standing/blazer-1": {"#9ddadb": "#d8cfbd", "#e86bbb": "#4e5e4c"},
                           "body/Shirt and Coat": {"#8fa7df": "#4e5e4c", "#9fd8e5": "#d8cfbd"}}),
    "ines26": dict(who="Ines, 34 · 2026 · high-voltage electrician (his daughter)", skin=MID, hair=DARK,
                   head={"HEAD": "head/Long Curly", "FACIAL HAIR": "facial-hair/* None", "ACCESORIES": "accessories/Glasses 5"},
                   bodies={"pose/standing/easing-2": {"#ffcf77": "#e2702a", "#9fd8e5": "#2e3a52"},
                           "body/jacket": {"#e86bbb": "#e2702a", "#efe8dc": "#2e3a52"}}),
    "ines09": dict(who="Ines, 17 · 2009", skin=MID, hair=DARK,
                   head={"HEAD": "head/Long Curly", "FACIAL HAIR": "facial-hair/* None", "ACCESORIES": "accessories/* None"},
                   bodies={"pose/standing/walking-3": {},
                           "body/Hoodie": {"#9fd8e5": "#2f7a78"}}),
    "pack1": dict(who="Packer · 1999 · the online store's floor", skin=WARM, hair=DARK,
                  head={"HEAD": "head/Flat Top", "FACIAL HAIR": "facial-hair/Goatee 2", "ACCESORIES": "accessories/* None"},
                  bodies={"pose/standing/resting-1": {"#8fa7df": "#2a6a8a"},
                          "body/Striped Pocket Tee": {"#fdea6b": "#2a6a8a"}}),
    "pack2": dict(who="Packer · 1999 · the online store's floor", skin=DEEP, hair=DARK,
                  head={"HEAD": "head/Bantu Knots", "FACIAL HAIR": "facial-hair/* None", "ACCESORIES": "accessories/* None"},
                  bodies={"pose/standing/crossed_arms-2": {"#ba98de": "#2a6a8a"},
                          "body/Hoodie": {"#9fd8e5": "#2a6a8a"}}),
}
FACES = ["Calm", "Concerned", "Tired", "Smile", "Serious", "Awe", "Eyes Closed"]


def kind(body: str) -> str:
    return "standing" if body.startswith("pose/standing") else "sitting" if body.startswith("pose/sitting") else "bust"


def compose(C, cid: str, body: str, face: str = "Calm") -> str:
    p = CAST[cid]
    pal = {**PC.PAL, "skin": p["skin"], "hair": p["hair"], **{k.lower(): v for k, v in p["bodies"][body].items()}}
    return C.svg(kind(body), {**p["head"], "BODY": body, "FACE": "face/" + face}, pal)


def check(C) -> dict:
    """reuse and continuity: no part from an earlier cast; every variant carries its identity's head parts and skin"""
    rep = {}
    for cid, p in CAST.items():
        errs = [f"reuses {v}" for v in p["head"].values() if v in USED_BEFORE]
        for body in p["bodies"]:
            svg = compose(C, cid, body)
            errs += [f"{body}: missing {v}" for v in p["head"].values() if not v.endswith("* None") and f'data-symbol="{v}"' not in svg]
            if p["skin"].lower() not in svg.lower():
                errs.append(f"{body}: skin colour absent")
        rep[cid] = errs
    return rep


def main(fig: str, out: str) -> int:
    o = Path(out)
    o.mkdir(parents=True, exist_ok=True)
    C = PC.Composer(fig)
    rows = []
    for cid, p in CAST.items():
        cells = []
        for body in p["bodies"]:
            f = f"{cid}__{body.split('/')[-1].replace(' ', '_')}.svg"
            (o / f).write_text(compose(C, cid, body))
            cells.append(f'<img src="{f}" style="height:{300 if kind(body) == "standing" else 170}px">')
        bust = list(p["bodies"])[1]
        for face in FACES:
            f = f"{cid}__face_{face.replace(' ', '_')}.svg"
            (o / f).write_text(compose(C, cid, bust, face))
            cells.append(f'<figure><img src="{f}" style="height:110px"><figcaption>{face}</figcaption></figure>')
        rows.append(f'<div class="row"><div class="who"><b>{cid}</b><br>{p["who"]}</div>{"".join(cells)}</div>')
    rep = check(C)
    (o / "continuity.json").write_text(json.dumps(rep, indent=1))
    (o / "sheet.html").write_text(
        "<!doctype html><html><head><meta charset='utf-8'><style>body{margin:0;background:#efe8dc;width:1920px;font:16px Inter,sans-serif;color:#1e1b19}"
        ".row{display:flex;align-items:flex-end;gap:10px;padding:8px 24px;border-bottom:1px solid #d8ccb0}.who{width:230px;align-self:center}"
        "figure{margin:0;text-align:center;font-size:12px;color:#6a604e}h1{font:700 26px Inter,sans-serif;padding:16px 24px 0;margin:0}</style></head><body>"
        "<h1>The AI-bubble episode · cast in the approved Open Peeps 2.5D style (CC0, Pablo Stanley)</h1>" + "".join(rows) + "</body></html>")
    bad = {k: v for k, v in rep.items() if v}
    print(json.dumps({"characters": len(CAST), "problems": bad}))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
