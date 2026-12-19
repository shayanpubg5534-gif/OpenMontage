#!/usr/bin/env python3
"""Lock the approved script: script_final.json + three approved wording safeguards -> script.json.

script.json is what scripts/narrate.py reads. The recovered original stays in script_original.json (and the archive),
the reviewed revision in script_revised.json and the editorial pass in script_final.json; none is modified.
"""
import hashlib, json, re
from pathlib import Path

EP = Path(__file__).resolve().parents[1]
FINAL_SHA256 = "afdde9193106ebd3dc28dd1bda6c44097cd2a280696a9b9d5881c682d0abea1d"
SAFEGUARDS = {
    "c05_06a": ("In this simplified chain, only the final customers bring in new revenue from outside. Investors and lenders can also put money in, but that is funding, not sales.",
                "Final customers are the ultimate source of customer-generated revenue; outside investors and lenders can also inject funding."),
    "c06_10a": ("Shares work differently. If a company disappoints, its share price falls and its shareholders lose, but ordinary shareholders cannot demand their money back.",
                "Ordinary shareholders cannot demand repayment of their equity investment."),
    "c06_16c": ("But if the equipment becomes obsolete faster than expected, today's profits may prove overstated and write-downs may follow, while the debt that paid for it, which often outlasts the chips, still has to be repaid.",
                "Overstated profits and write-downs are a possible outcome of faster-than-expected obsolescence, not an inevitable one."),
}
YEARS = {"2020": "twenty twenty", "2023": "twenty twenty-three", "2024": "twenty twenty-four",
         "2025": "twenty twenty-five", "2026": "twenty twenty-six", "2032": "twenty thirty-two"}


def spoken(t):
    s = re.sub(r"\b(20(?:20|23|24|25|26|32))\b", lambda m: YEARS[m.group(1)], t)
    s = re.sub(r"\bIMF\b", "I.M.F.", s)
    return s if s != t else None


def main():
    raw = (EP / "script_final.json").read_bytes()
    if hashlib.sha256(raw).hexdigest() != FINAL_SHA256:
        raise SystemExit("script_final.json changed since approval")
    s = json.loads(raw)
    md = ["# Script lock log", "", "Approved 2026-12-03 with three wording safeguards; `script.json` is now the locked script.", ""]
    for l in s["lines"]:
        if l["id"] in SAFEGUARDS:
            new, why = SAFEGUARDS[l["id"]]
            md += [f"## `{l['id']}`", f"- **Was:** {l['text']}", f"- **Locked:** {new}", f"- **Why:** {why}", ""]
            l["text"] = new
            l.pop("tts", None)
            if spoken(new):
                l["tts"] = spoken(new)
    s["revision"] = {"status": "locked — approved by the user 2026-12-03",
                     "from": "script_final.json", "from_sha256": FINAL_SHA256,
                     "history": ["script_original.json", "script_revised.json", "script_final.json"],
                     "logs": ["artifacts/script_revision_log.md", "artifacts/editorial_pass_log.md", "artifacts/script_lock_log.md"]}
    (EP / "script.json").write_text(json.dumps(s, indent=1, ensure_ascii=False) + "\n")
    (EP / "artifacts" / "script_lock_log.md").write_text("\n".join(md))
    w = sum(len(l["text"].split()) for l in s["lines"])
    print(f"locked: {len(s['lines'])} lines, {w} words, ~{w * 1099.52 / 1986 / 60:.1f} min")


if __name__ == "__main__":
    main()
