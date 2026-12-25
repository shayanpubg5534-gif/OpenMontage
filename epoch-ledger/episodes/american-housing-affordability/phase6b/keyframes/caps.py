#!/usr/bin/env python3
"""Caption pages for the key frames, from the Revision 5.1 narration (phase5/timing.py; only c5_07 differs from Revision 5) with the production
page rule (scripts/narrate.py caption_pages, 6 words). Word times are spread evenly through each sentence until real
narration audio exists, so the highlighted word is approximate. Writes caps.json."""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
EL = HERE.parents[3]
sys.path.insert(0, str(EL / "scripts")); sys.path.insert(0, str(HERE.parents[1] / "phase5"))
from narrate import caption_pages  # noqa: E402
import timing  # noqa: E402

def pages_for(key):
    s = next(x for x in timing.sentences() if x[0] == key)
    ws = s[2].split(); t0, t1 = s[3], s[4]; d = (t1 - t0) / len(ws)
    words = [{"word": w, "start": t0 + i * d, "end": t0 + (i + 1) * d} for i, w in enumerate(ws)]
    return s, caption_pages([{"words": words}], 6)


def page(key, word, nth=1):
    s, P = pages_for(key)
    k = 0
    for p in P:
        for i, w in enumerate(p["words"]):
            if w["word"] == word:
                k += 1
                if k == nth:
                    return {"sentence": key, "t": round(w["start"], 2), "words": [x["word"] for x in p["words"]], "active": i}
    raise KeyError((key, word))


if __name__ == "__main__":
    spec = json.loads((HERE / "frames.json").read_text())
    out = {f["id"]: page(*f["cap"]) for f in spec if f.get("cap")}
    (HERE / "caps.json").write_text(json.dumps(out, indent=1))
    for k, v in out.items():
        print(k, v["t"], " ".join(("[" + w + "]") if i == v["active"] else w for i, w in enumerate(v["words"])))
