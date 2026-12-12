#!/usr/bin/env python3
"""This episode's people: a fresh cast in the approved Open Peeps 2.5D style (CC0, Pablo Stanley), on the production
character layer (kit/peeps.py: locked identities, wardrobe by garment role, continuity validation).

    python3 production/peeps_cast.py OUT_DIR        # every variant + expressions + lineup → sheet.html, continuity.json

Rules this cast follows (PRODUCTION_AUDIT.md D1):
- no head, facial hair or accessory used by an earlier Open Peeps cast (P8–P13); nothing from the custom rigs;
- each identity wears ONE garment set: only artist bodies that depict the same garment with the same split between
  coloured and ink-drawn pieces (the artist draws some garments in the ink layer, which cannot take a colour), so a
  person's clothes cannot change between a walk, a crouch, a seated shot and a close-up;
- no body with a prosthetic leg unless a character is written that way (none is);
- occupational safety gear (hard hat, hi-vis vest) is part of an identity where its work requires it, drawn by kit/peeps.js;
- close-ups use the identity's bust body where one matches its garment, otherwise a camera crop of its standing body.
Original implementation.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
from kit import peeps  # noqa: E402

INK = peeps.INK
USED_BEFORE = {"head/Short 1", "head/Short 2", "head/Short 3", "head/Gray Medium", "head/Gray Short", "head/Medium Bangs",
               "head/Long", "head/Hijab", "head/No Hair 2", "facial-hair/Moustache 2", "facial-hair/Moustache 3",
               "facial-hair/Full 2", "facial-hair/Full 3", "accessories/Glasses 2", "accessories/Glasses 3"}

# body → {fill index: role} (charlab/p10/wardrobe2.mjs --probe). Garments not listed are drawn in the artist's ink.
BODIES = {
    # coloured crew-neck tee, ink trousers
    "pose/standing/walking-1": {0: "skin", 1: "top", 2: "shoes"},
    "pose/sitting/mid-2": {0: "skin", 1: "shoes", 2: "top"},
    "pose/sitting/one_leg_up-2": {0: "skin", 1: "shoes", 2: "top"},
    "body/Tee 1": {0: "skin", 1: "top"},
    # ink tee, coloured trousers
    "pose/standing/walking-2": {0: "skin", 1: "shoes", 2: "bottom"},
    "pose/sitting/hands_back-1": {0: "skin", 1: "shoes", 2: "bottom"},
    "body/Tee 2": {0: "skin"},
    # coloured collared shirt, ink trousers
    "pose/standing/shirt-3": {0: "skin", 1: "shoes", 2: "top"},
    "body/Button Shirt 2": {0: "skin", 1: "top"},
    # coloured long-sleeve crew top, ink trousers
    "pose/standing/pointing_finger-1": {0: "skin", 1: "shoes", 2: "top"},
    "pose/standing/crossed_arms-1": {0: "skin", 1: "shoes", 2: "top"},
    "pose/standing/resting-1": {0: "skin", 1: "shoes", 2: "top"},
    "pose/standing/robot_dance-1": {0: "skin", 1: "shoes", 2: "top"},
    # open overshirt over a tee, ink trousers
    "pose/standing/easing-1": {0: "skin", 1: "outer", 2: "top", 3: "shoes"},
}

FAIR, MID, DEEP, WARM = "#e6b08a", "#b97c55", "#74462c", "#d49a72"
SANDY, GREY = "#b08a48", "#cfc9be"
NONE = {"FACIAL HAIR": "facial-hair/* None", "ACCESORIES": "accessories/* None"}
DALE_HEAD = {"HEAD": "head/Short 4", **NONE}

IDENTITIES = {
    "dale99": dict(who="Dale, 44 · 1999 · fibre-splicing crew chief", head=DALE_HEAD, skin=FAIR, hair=SANDY,
                   wardrobe={"top": "#cf6a2c", "shoes": "#4a3626"},
                   bodies=["pose/standing/walking-1", "pose/sitting/mid-2", "pose/sitting/one_leg_up-2", "body/Tee 1"],
                   garments="safety-orange crew tee, black work trousers, brown boots; at the roadside trench: yellow hard hat, orange hi-vis vest",
                   gear={"hat": {"fill": "#f2c230", "scale": 1.1, "lift": .1, "cx": .12}, "vest": {"over": "#cf6a2c", "fill": "#ff8a1c", "half": 1.3}}),
    "dale02": dict(who="Dale, 47 · 2002 · at home, the statement", head=DALE_HEAD, skin=FAIR, hair=SANDY,
                   wardrobe={"top": "#7f93a6", "shoes": "#3a2a20"},
                   bodies=["pose/standing/shirt-3", "body/Button Shirt 2"],
                   garments="faded blue collared shirt, black trousers"),
    "dale26": dict(who="Dale, 71 · 2026 · retired", skin=FAIR, hair=GREY,
                   head={"HEAD": "head/No Hair 3", "FACIAL HAIR": "facial-hair/* None", "ACCESORIES": "accessories/Glasses 4"},
                   wardrobe={"top": "#6b7a55", "shoes": "#3a2a20"},
                   bodies=["pose/standing/pointing_finger-1", "pose/standing/crossed_arms-1"],
                   garments="sage long-sleeve sweater, black trousers (close-ups: crop of the standing body)"),
    "ines26": dict(who="Ines, 34 · 2026 · high-voltage electrician (Dale's daughter)", skin=MID, hair=INK,
                   head={"HEAD": "head/Long Curly", "FACIAL HAIR": "facial-hair/* None", "ACCESORIES": "accessories/Glasses 5"},
                   wardrobe={"top": "#2e4a6b", "shoes": "#5a3e2a"},
                   bodies=["pose/standing/walking-1", "pose/sitting/mid-2", "body/Tee 1"],
                   garments="navy work tee, black work trousers, tan boots; on site: white hard hat, safety glasses, lime hi-vis vest",
                   gear={"hat": {"fill": "#f4f1e8"}, "vest": {"over": "#2e4a6b", "fill": "#cfe03a", "half": 1.3}}),
    "ines09": dict(who="Ines, 17 · 2009", skin=MID, hair=INK,
                   head={"HEAD": "head/Long Curly", **NONE},
                   wardrobe={"bottom": "#4f6d8f", "shoes": "#efe8dc"},
                   bodies=["pose/standing/walking-2", "pose/sitting/hands_back-1", "body/Tee 2"],
                   garments="black tee, denim trousers, white trainers"),
    "pack1": dict(who="Packer · 1999 · the online store's warehouse", skin=WARM, hair=INK,
                  head={"HEAD": "head/Flat Top", "FACIAL HAIR": "facial-hair/Goatee 2", "ACCESORIES": "accessories/* None"},
                  wardrobe={"top": "#2a6a8a", "shoes": "#2a2420"},
                  bodies=["pose/standing/resting-1", "pose/standing/robot_dance-1"],
                  garments="company-teal long-sleeve top, black trousers"),
    "pack2": dict(who="Packer · 1999 · the online store's warehouse", skin=DEEP, hair=INK,
                  head={"HEAD": "head/Bantu Knots", **NONE},
                  wardrobe={"outer": "#2a6a8a", "top": "#e9dfc9", "shoes": "#2a2420"},
                  bodies=["pose/standing/easing-1"],
                  garments="company-teal overshirt over a cream tee, black trousers"),
}
FACES = ["Calm", "Smile", "Serious", "Concerned", "Tired", "Awe", "Eyes Closed"]


def cast(C=None) -> peeps.Cast:
    return peeps.Cast(BODIES, IDENTITIES, used_before=USED_BEFORE, C=C)


def main(out: str) -> int:
    o = Path(out)
    o.mkdir(parents=True, exist_ok=True)
    K = cast()
    rows, lineup = [], []
    for cid, p in IDENTITIES.items():
        cells = []
        for body in p["bodies"]:
            f = f"{cid}__{body.split('/')[-1].replace(' ', '_')}.svg"
            (o / f).write_text(K.svg(cid, body))
            h = 330 if peeps.kind(body) == "standing" else 250 if peeps.kind(body) == "sitting" else 190
            cells.append(f'<figure><img src="{f}" style="height:{h}px"><figcaption>{body.split("/")[-1]}</figcaption></figure>')
        face_body = next((b for b in p["bodies"] if peeps.kind(b) == "bust"), p["bodies"][0])
        for face in FACES:          # head close-ups, inline so the page can frame each on the head (see the script below)
            svg = K.svg(cid, face_body, [face]).replace("<svg ", '<svg class="face" ', 1)
            (o / f"{cid}__face_{face.replace(' ', '_')}.svg").write_text(svg)
            cells.append(f'<figure class="f">{svg}<figcaption>{face}</figcaption></figure>')
        rows.append(f'<div class="row"><div class="who"><b>{cid}</b><br>{p["who"]}<br><i>{p["garments"]}</i></div>{"".join(cells)}</div>')
        stand = next(b for b in p["bodies"] if peeps.kind(b) == "standing")
        lineup.append(f'<figure><img src="{cid}__{stand.split("/")[-1].replace(" ", "_")}.svg" style="height:300px"><figcaption>{cid}</figcaption></figure>')
    rep = K.validate()
    (o / "continuity.json").write_text(json.dumps(rep, indent=1))
    (o / "sheet.html").write_text(
        "<!doctype html><html><head><meta charset='utf-8'><style>body{margin:0;background:#efe8dc;width:2400px;font:16px Inter,sans-serif;color:#1e1b19}"
        ".row{display:flex;align-items:flex-end;gap:8px;padding:10px 24px;border-bottom:1px solid #d8ccb0}.who{width:250px;align-self:center;font-size:15px}"
        "i{color:#6a604e;font-size:13px}figure{margin:0;text-align:center;font-size:12px;color:#6a604e}.f{margin-left:2px}svg.face{width:120px;height:115px;display:block}"
        "h1{font:700 26px Inter,sans-serif;padding:16px 24px 0;margin:0}h2{font:600 18px Inter,sans-serif;padding:12px 24px 0;margin:0}"
        ".line{display:flex;align-items:flex-end;gap:34px;padding:8px 40px 18px}</style></head><body>"
        "<script>addEventListener('load',()=>document.querySelectorAll('svg.face').forEach(s=>{const h=s.querySelector('#Head')||s.querySelector('#HEAD');"
        "const b=h.getBBox(),m=h.getCTM(),r=s.getCTM().inverse().multiply(m),p=new DOMPoint(b.x,b.y).matrixTransform(r),q=new DOMPoint(b.x+b.width,b.y+b.height).matrixTransform(r);"
        "const w=q.x-p.x,hh=q.y-p.y;s.setAttribute('viewBox',[p.x-w*.18,p.y-hh*.08,w*1.36,hh*1.3].join(' '));}))</script>"
        "<h1>Is the AI Bubble Bigger Than the Dot-Com Bubble? · cast for approval · Open Peeps 2.5D (CC0, Pablo Stanley)</h1>"
        "<h2>Line-up at true relative scale</h2><div class='line'>" + "".join(lineup) + "</div>"
        "<h2>Every body each person may wear (one garment set per person) and their expressions</h2>" + "".join(rows) + "</body></html>")
    bad = {k: v for k, v in rep.items() if v}
    print(json.dumps({"people": len(IDENTITIES), "variants": len(rep), "problems": bad}))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
