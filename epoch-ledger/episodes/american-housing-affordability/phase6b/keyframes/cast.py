#!/usr/bin/env python3
"""Episode 006 Phase 6B key-frame cast (6A cast plus workwear bodies for the mason and crew): Open Peeps (CC0, Pablo Stanley) through the production character layer
(kit/peeps.py).  python3 cast.py OUT_DIR  -> one SVG per (identity, body, face). Original implementation."""
import sys
from pathlib import Path
EL = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(EL))
from kit import peeps  # noqa: E402

BODIES = {"pose/sitting/mid-2": {0: "skin", 1: "shoes", 2: "top"},
          "pose/standing/resting-1": {0: "skin", 1: "shoes", 2: "top"},
          "pose/standing/crossed_arms-1": {0: "skin", 1: "shoes", 2: "top"},
          "pose/standing/easing-1": {0: "skin", 1: "outer", 2: "top", 3: "shoes"},
          "pose/standing/blazer-4": {0: "skin", 1: "shoes", 2: "outer", 3: "top"},
          "pose/standing/walking-2": {0: "skin", 1: "shoes", 2: "bottom"},
          "pose/standing/pointing_finger-1": {0: "skin", 1: "shoes", 2: "top"},
          "pose/standing/shirt-3": {0: "skin", 1: "shoes", 2: "top"}}
NONE = {"FACIAL HAIR": "facial-hair/* None", "ACCESORIES": "accessories/* None"}
I = peeps.INK
IDENTITIES = {
    "buyer81": dict(who="1981 buyer at the loan desk (illustration)", skin="#a8714c", hair=I, head={"HEAD": "head/Flat Top", **NONE},
                    wardrobe={"top": "#b8652e", "shoes": "#3a2a20"}, bodies=["pose/sitting/mid-2"], garments="burnt-orange sweater"),
    "worker_m": dict(who="Payroll worker, man (stand-in)", skin="#6b4430", hair=I, head={"HEAD": "head/Gray Short", **NONE},
                     wardrobe={"top": "#4a6b82", "shoes": "#2a2420"}, bodies=["pose/standing/resting-1"], garments="blue work shirt"),
    "worker_w": dict(who="Payroll worker, woman (stand-in)", skin="#e6b08a", hair=I, head={"HEAD": "head/Long Curly", **NONE},
                     wardrobe={"outer": "#7a3b2e", "top": "#efe4cf", "shoes": "#2b2420"}, bodies=["pose/standing/easing-1"],
                     garments="rust wool coat over a cream blouse"),
    "clerk": dict(who="Payroll clerk (stand-in)", skin="#c68a63", hair=I, head={"HEAD": "head/Gray Medium", **NONE},
                  wardrobe={"outer": "#5b5a3e", "top": "#f3efe4", "shoes": "#2a2a2a"}, bodies=["pose/standing/blazer-4"],
                  garments="olive cardigan"),
    "pair_a": dict(who="Buyer couple, partner A (concept)", skin="#8a5a3c", hair=I, head={"HEAD": "head/Bantu Knots", **NONE},
                   wardrobe={"top": "#2f6f6a", "shoes": "#efe8dc"}, bodies=["pose/standing/resting-1"], garments="teal jumper"),
    "pair_b": dict(who="Buyer couple, partner B (concept)", skin="#e3b08c", hair=I, head={"HEAD": "head/Medium Bangs", **NONE},
                   wardrobe={"top": "#c9873a", "shoes": "#3a2a20"}, bodies=["pose/standing/crossed_arms-1"], garments="mustard top"),
    "mason": dict(who="Mason (concept)", skin="#c68a63", hair=I, head={"HEAD": "head/Twists", **NONE},
                  wardrobe={"bottom": "#3d4a5c", "shoes": "#4a3322", "top": "#7d6a52"}, bodies=["pose/standing/walking-2", "pose/standing/shirt-3"],
                  garments="work trousers, canvas work shirt, boots"),
    "owner21": dict(who="2021 buyer, now owner (illustration)", skin="#e6b08a", hair=I, head={"HEAD": "head/Medium Straight", **NONE},
                    wardrobe={"top": "#5d4e7a", "shoes": "#2a2420"}, bodies=["pose/standing/pointing_finger-1"], garments="plum sweater"),
    "carp": dict(who="Framing carpenter (stand-in)", skin="#a8714c", hair=I, head={"HEAD": "head/Long", **NONE},
                 wardrobe={"top": "#d0d4cf", "bottom": "#46505c", "shoes": "#4a3322"}, bodies=["pose/standing/shirt-3", "pose/standing/walking-2"],
                 garments="grey work tee"),
    "carp2": dict(who="Framing crew (stand-in)", skin="#6b4430", hair=I, head={"HEAD": "head/Gray Short", **NONE},
                  wardrobe={"top": "#8b4a3a", "shoes": "#2a2420"}, bodies=["pose/standing/resting-1"], garments="brick-red tee"),
}
USE = [("buyer81", "pose/sitting/mid-2", "Concerned"),
       ("worker_m", "pose/standing/resting-1", "Serious"), ("worker_w", "pose/standing/easing-1", "Serious"),
       ("clerk", "pose/standing/blazer-4", "Calm"),
       ("pair_a", "pose/standing/resting-1", "Concerned"), ("pair_b", "pose/standing/crossed_arms-1", "Tired"),
       ("mason", "pose/standing/walking-2", "Calm"), ("owner21", "pose/standing/pointing_finger-1", "Calm"),
       ("carp", "pose/standing/shirt-3", "Serious"), ("carp", "pose/standing/walking-2", "Calm"),
       ("carp2", "pose/standing/resting-1", "Calm"),
       ("mason", "pose/standing/shirt-3", "Calm")]

if __name__ == "__main__":
    out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    K = peeps.Cast(BODIES, IDENTITIES)
    for cid, body, face in USE:
        p = out / f"{cid}_{body.split('/')[-1]}.svg"
        p.write_text(K.svg(cid, body, [face], pad=12.0))
        print("wrote", p.name)
