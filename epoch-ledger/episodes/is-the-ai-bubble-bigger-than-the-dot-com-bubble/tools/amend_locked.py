#!/usr/bin/env python3
"""Post-lock source safeguards (external fact-check, 2026-12-03): two narration amendments to the locked script.

script_locked_v1.json keeps the script as locked before these amendments; the change is appended to
artifacts/script_lock_log.md. Not an editorial revision: figures and scope only.
"""
import hashlib, json
from pathlib import Path

EP = Path(__file__).resolve().parents[1]
LOCKED_V1 = "4e8a8f65f662d34ba7951a4110bb9bca83803bf5b7084d815d21163dfc76ae66"
AMEND = {
    "c05_20b": ("When the telecom market collapsed, customers such as Winstar went bankrupt, and Lucent took about two point six billion dollars of charges on that financing.",
                "Lucent's filing: ≈ $1.8B (FY2001) + $765M (FY2002) = ≈ $2.565B; 'about two point six billion' is the closer rounding."),
    "c07_11c": ("Today, the AI build-out is leaning more and more on borrowing. And the European Central Bank estimates that big tech firms also have more than four trillion dollars of future commitments that do not appear as liabilities under American accounting rules. Some are fixed payments, such as future leases and purchases. Others fall due only if certain conditions arise.",
                "ECB Chart A notes: the > $4T (Q2 2026) combines fixed commitments ('future lease payments or contractual purchases that are fixed') and contingent ones ('backstops and purchase obligations that become payable if pre-specified conditions apply'). The total is no longer presented as debt-like or unconditional."),
}


def main():
    p = EP / "script.json"
    raw = p.read_bytes()
    if hashlib.sha256(raw).hexdigest() != LOCKED_V1:
        raise SystemExit("script.json is not the locked v1 script")
    s = json.loads(raw)
    log = ["", "# Post-lock source safeguards (external fact-check, 2026-12-03)", ""]
    for l in s["lines"]:
        if l["id"] in AMEND:
            new, why = AMEND[l["id"]]
            log += [f"## `{l['id']}`", f"- **Was:** {l['text']}", f"- **Now:** {new}", f"- **Why:** {why}", ""]
            l["text"] = new
            l.pop("tts", None)
    s["revision"]["status"] = "locked — approved 2026-12-03; post-lock source safeguards applied"
    s["revision"]["locked_v1"] = {"file": "script_locked_v1.json", "sha256": LOCKED_V1}
    p.write_text(json.dumps(s, indent=1, ensure_ascii=False) + "\n")
    with open(EP / "artifacts" / "script_lock_log.md", "a") as f:
        f.write("\n".join(log))
    w = sum(len(l["text"].split()) for l in s["lines"])
    print(f"{len(s['lines'])} lines, {w} words, ~{w * 1099.52 / 1986 / 60:.1f} min")


if __name__ == "__main__":
    main()
