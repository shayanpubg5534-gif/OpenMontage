#!/usr/bin/env python3
"""Episode 006 thumbnail people: Open Peeps (CC0, Pablo Stanley) via the production character layer (kit/peeps.py).
    python3 peeps_thumb.py OUT_DIR   -> one SVG per (identity, body, face) used by build_thumbs.py
Original implementation."""
import sys
from pathlib import Path
EL = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(EL))
from kit import peeps  # noqa: E402

BODIES = {"pose/standing/resting-1": {0: "skin", 1: "shoes", 2: "top"},
          "pose/standing/crossed_arms-1": {0: "skin", 1: "shoes", 2: "top"},
          "pose/standing/walking-1": {0: "skin", 1: "top", 2: "shoes"},
          "pose/sitting/mid-2": {0: "skin", 1: "shoes", 2: "top"}}
NONE = {"FACIAL HAIR": "facial-hair/* None", "ACCESORIES": "accessories/* None"}
IDENTITIES = {
    "buyer": dict(who="Prospective first-time buyer, about 30 (thumbnail A, C)", skin="#b97c55", hair=peeps.INK,
                  head={"HEAD": "head/Twists", **NONE}, wardrobe={"top": "#c9873a", "shoes": "#3a2a20"},
                  bodies=["pose/standing/resting-1", "pose/standing/crossed_arms-1"], garments="mustard long-sleeve top, black trousers"),
    "saver": dict(who="Young saver (thumbnail C)", skin="#e6b08a", hair=peeps.INK,
                  head={"HEAD": "head/Medium Straight", **NONE}, wardrobe={"top": "#2e5b73", "shoes": "#efe8dc"},
                  bodies=["pose/standing/walking-1", "pose/sitting/mid-2"], garments="petrol-blue tee, black trousers"),
}
USE = [("buyer", "pose/standing/resting-1", "Concerned"), ("buyer", "pose/standing/crossed_arms-1", "Concerned"),
       ("saver", "pose/sitting/mid-2", "Tired"), ("saver", "pose/sitting/mid-2", "Concerned"),
       ("saver", "pose/standing/walking-1", "Calm")]

if __name__ == "__main__":
    out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    K = peeps.Cast(BODIES, IDENTITIES)
    for cid, body, face in USE:
        p = out / f"{cid}_{body.split('/')[-1]}_{face}.svg"
        p.write_text(K.svg(cid, body, [face], pad=12.0))
        print("wrote", p.name)
