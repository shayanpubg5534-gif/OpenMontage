#!/usr/bin/env python3
"""Final editorial pass: script_revised.json (approved structure) -> script_final.json.

Focused on chapters 5-7 per the reviewer's notes of 2026-12-03: remove repetition and excess qualification, let
visuals carry supporting detail, and apply the remaining financial-accuracy corrections. script_original.json and
script_revised.json are left untouched; this pass is logged to artifacts/editorial_pass_log.md and the full
narration is written to final_narration.md.

  python epoch-ledger/episodes/is-the-ai-bubble-bigger-than-the-dot-com-bubble/tools/editorial_pass.py
"""
import copy
import hashlib
import json
import re
from pathlib import Path

EP = Path(__file__).resolve().parents[1]
REVISED_SHA256 = "7e337acdf56cbc2c2de1542e95ab23f6f77563b1b010773be060c1561d2b4436"
ORIGINAL_SHA256 = "b6c1fc2f3905dcd6260ae6b8ad12bac5f322f491f4e391baf5d4ce16e9a3770b"

ECB = "ECB FSR Nov 2026, box 'The debt financing of AI'"
IMF = "IMF GFSR Oct 2026, ch. 1"
LU = "Lucent FY2002 annual report (SEC, ex. 13)"
ED = "editorial"
ACC = "accuracy"
VIS = "detail moved to screen"

# (op, target, [(id, text, pause)], reason, tags)  op: replace | after | delete
OPS = [
    # ---------- Chapter 5 ----------
    ("replace", "c05_06a", [("c05_06a", "But only the final customers bring new money into the chain. Every other payment passes that money along.", 0.6)],
     "Drops the preamble ('Each of those sales is real… in this simple picture'); c05_06 already says the money supports revenue at every stage.", [ED]),
    ("replace", "c05_15a", [("c05_15a", "Each of these sales is genuine revenue. But part of the money paying for those chips began as the chip maker's own investment.", 0.45)],
     "Minor tightening.", [ED]),
    ("delete", "c05_16a", [],
     "Its first sentence repeated c05_17 (demand from paying customers vs financing within the industry). The 'lose twice' point moves after c05_17.", [ED]),
    ("after", "c05_17", [("c05_17e", "And if the developer struggles, the chip maker can lose twice: on its investment, and on the orders it expected.", 0.6)],
     "The wrong-way-risk point, kept, now following the original question it answers.", [ED, IMF]),
    ("replace", "c05_17a", [("c05_17a", "In the real AI industry, the European Central Bank notes that the chip maker Nvidia has taken stakes in AI companies including CoreWeave, OpenAI and Anthropic.", 0.45)],
     "Drops 'Investments like these are real'; names unchanged and limited to what the ECB states.", [ECB]),
    ("replace", "c05_17b", [("c05_17b", "And in October 2026, the International Monetary Fund counted fourteen publicly disclosed deals of this kind since 2023: about three hundred billion dollars of investment in shares and six hundred and fifty billion dollars of borrowing, in exchange for one point four trillion dollars of promised future purchases of computing services and chips.", 0.45)],
     "Merges c05_17b and c05_17c; the three IMF figures and their distinct nature are unchanged. The ledger shows them as three separate objects.", [IMF, VIS]),
    ("delete", "c05_17c", [], "Merged into c05_17b.", [ED]),
    ("replace", "c05_17d", [("c05_17d", "Those promises are not revenue yet. Revenue is earned only as the chips are delivered and the computing is provided, and cash arrives only when the buyers pay.", 0.6)],
     "Accuracy: revenue is recognised as performance obligations are satisfied (delivery), not on payment. Keeps commitment, recognised revenue and collected cash distinct.", [ACC]),
    ("replace", "c05_20a", [("c05_20a", "During the internet boom, the equipment maker Lucent financed its own customers, including start-ups, sometimes as a condition of winning their business. By September 2000, it had committed eight point one billion dollars in loans and guarantees of their debts.", 0.45)],
     "Accuracy: the $8.1B were financing commitments made up of loans and third-party guarantees, not all cash loans; the filing says 'a condition of obtaining or bidding on infrastructure projects'.", [LU, ACC]),
    ("replace", "c05_20b", [("c05_20b", "When the telecom market collapsed, customers such as Winstar went bankrupt, and Lucent took about two and a half billion dollars of charges on that financing.", 0.6)],
     "Tightened; the fiscal years (2001–02) and the filing appear on screen.", [LU, VIS]),
    # ---------- Chapter 6 ----------
    ("replace", "c06_07", [("c06_07", "And they are borrowing. According to the IMF, their share of global investment-grade bond issuance, the market for the most creditworthy companies, rose from less than one percent in 2024 to ten percent.", 0.45)],
     "Drops the IMF warning clause: the consequences of debt are taught in the next six lines and stated again in the verdict.", [IMF, ED]),
    ("replace", "c06_10a", [("c06_10a", "Shares work differently. If a company disappoints, its share price falls and its shareholders lose, but nobody can demand repayment.", 0.45)],
     "Tightened.", [ED]),
    ("replace", "c06_10b", [("c06_10b", "Those shareholders include pension funds and ordinary households, who tend to spend less when their savings fall, so the losses still reach the wider economy.", 0.45)],
     "Unchanged meaning.", [ED]),
    ("replace", "c06_10c", [("c06_10c", "With debt, a borrower that cannot pay defaults, and the loss passes to its lenders, who may then cut back lending to everyone else. That is how losses spread.", 0.6)],
     "Shortened: fire sales and chains of non-payment are shown in the two-company sequence rather than listed.", [ED, VIS]),
    ("replace", "c06_16", [("c06_16", "In the AI boom, a data centre's building and power connections can serve for decades.", 0.45)],
     "Drops 'this is more than theory' (a third 'not hypothetical' in two chapters).", [ED]),
    ("replace", "c06_16a", [("c06_16a", "The advanced chips inside are different. Market estimates cited by the European Central Bank put their economic life at only about one to three years, though older chips can still earn money on less demanding work.", 0.45)],
     "Accuracy: the 1–3 years is attributed as an estimate and qualified, not a universal expiry date. Physical life is left to the visual (the chip still running).", [ECB, ACC]),
    ("replace", "c06_16b", [("c06_16b", "In their accounts, most large cloud companies now spread the cost of their servers over six years, up from three in 2020. That lowers the yearly expense and raises reported profit, which is reasonable if the equipment really lasts that long.", 0.45)],
     "Accuracy: explains what a longer useful life does to the accounts without implying it is improper.", [ECB, ACC]),
    ("replace", "c06_16c", [("c06_16c", "But if it loses value sooner, today's profits are overstated, larger write-downs come later, and the debt that paid for it, which often outlasts the chips, still has to be repaid.", 0.45)],
     "Accuracy: the risk is stated conditionally. Debt maturity vs economic life per the ECB.", [ECB, ACC]),
    # ---------- Chapter 7 ----------
    ("replace", "c07_09", [("c07_09", "The AI figure is a projection of a full build-out, so the comparison is not exact.", 0.45)],
     "Tightened; the chart label carries 'projection' and the years.", [ED, VIS]),
    ("replace", "c07_11a", [("c07_11a", "Market values tell a different story. The IMF found that as the leading companies' earnings grew, measures of valuation pressure actually eased.", 0.6)],
     "Removes the profits comparison with dot-com companies, which the verdict (c07_18) and chapter 8 already make.", [IMF, ED]),
    ("replace", "c07_11b", [("c07_11b", "Debt is where the picture changes. The dot-com boom was financed largely with shares, though telecom companies also borrowed. The European Central Bank believes this helped keep the recession that followed shallow. Even so, American unemployment rose from under four percent to over six.", 0.45)],
     "Tightened; dates of the unemployment rise move to the chart (FRED).", [ECB, VIS]),
    ("replace", "c07_11c", [("c07_11c", "Today, the AI build-out is leaning more and more on borrowing. And the European Central Bank estimates that big tech firms have also committed more than four trillion dollars to future payments, for things like data-centre capacity, that work like debt but, under American accounting rules, do not appear as liabilities.", 0.6)],
     "Accuracy: the ECB's >$4T are contractual commitments to use data-centre and chip owners' infrastructure that are not recognised as liabilities under US GAAP; recognised lease liabilities are not part of it, so 'such as long-term leases' is removed. Rising reliance on debt is stated without claiming a higher debt share than the whole dot-com boom.", [ECB, ACC]),
    ("delete", "c07_14", [], "With c07_15, states 'the question is whether returns justify the spending', which the verdict's last line (c07_20) and the closing (c10_07–08) both say. The railway analogy (c07_12–13) now leads straight into the verdict.", [ED]),
    ("delete", "c07_15", [], "See c07_14.", [ED]),
    ("replace", "c07_19", [("c07_19", "As a risk to the financial system, it is different: it leans increasingly on borrowing, some of it hard to see, although the IMF expects banks to remain broadly resilient.", 0.45)],
     "Accuracy: no comparable evidence shows a higher debt share than the entire dot-com boom, so the verdict states the trend, not the comparison.", [ECB, IMF, ACC]),
]

YEARS = {str(y): w for y, w in {
    2020: "twenty twenty", 2023: "twenty twenty-three", 2024: "twenty twenty-four", 2025: "twenty twenty-five",
    2026: "twenty twenty-six", 2032: "twenty thirty-two"}.items()}


def spoken(text):
    s = re.sub(r"\b(20(?:20|23|24|25|26|32))\b", lambda m: YEARS[m.group(1)], text)
    s = re.sub(r"\bIMF\b", "I.M.F.", s)
    return s if s != text else None


def words(ls):
    return sum(len(l["text"].split()) for l in ls)


def main():
    raw = (EP / "script_revised.json").read_bytes()
    if hashlib.sha256(raw).hexdigest() != REVISED_SHA256:
        raise SystemExit("script_revised.json changed since the reviewed version")
    if hashlib.sha256((EP / "script_original.json").read_bytes()).hexdigest() != ORIGINAL_SHA256:
        raise SystemExit("script_original.json changed")
    rev = json.loads(raw)
    orig = {l["id"]: l["text"] for l in json.loads((EP / "script_original.json").read_text())["lines"]}
    lines = copy.deepcopy(rev["lines"])
    ids = [l["id"] for l in lines]
    log = []
    for op, target, new, reason, tags in OPS:
        i = ids.index(target)
        ch = lines[i]["chapter"]
        made = []
        for a, t, p in new:
            d = {"id": a, "chapter": ch, "text": t, "pause_after": p}
            if spoken(t):
                d["tts"] = spoken(t)
            made.append(d)
        before = lines[i]["text"] if op != "after" else None
        if op == "after":
            lines[i + 1:i + 1] = made
        else:
            lines[i:i + 1] = made
        ids = [l["id"] for l in lines]
        log.append((op, target, before, made, reason, tags))
    assert len(ids) == len(set(ids))
    for l in lines:  # every spoken year / IMF has a tts form
        if spoken(l["text"]) and "tts" not in l:
            raise SystemExit(f"missing tts: {l['id']}")
    out = dict(rev, lines=lines)
    out["revision"] = {"from": "script_revised.json", "from_sha256": REVISED_SHA256,
                       "original": "script_original.json", "original_sha256": ORIGINAL_SHA256,
                       "status": "final candidate — awaiting final script approval",
                       "logs": ["artifacts/script_revision_log.md", "artifacts/editorial_pass_log.md"]}
    (EP / "script_final.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")

    rate = 1099.52 / 1986
    o_lines = json.loads((EP / "script_original.json").read_text())["lines"]
    w0, w1, w2 = words(o_lines), words(rev["lines"]), words(lines)
    md = ["# Editorial pass log (final pass)", "",
          "From `script_revised.json` (the reviewed revision) to `script_final.json`. Generated by "
          "`tools/editorial_pass.py`; lines not listed are unchanged from the reviewed revision.", "",
          f"Words: original {w0:,} → reviewed revision {w1:,} → final {w2:,}. "
          f"Estimated length: {w0 * rate / 60:.1f} → {w1 * rate / 60:.1f} → {w2 * rate / 60:.1f} min.", ""]
    for n, (op, target, before, made, reason, tags) in enumerate(log, 1):
        md.append(f"## {n}. {dict(replace='Revise', after='Insert after', delete='Delete')[op]} `{target}` · {', '.join(tags)}")
        if before:
            md.append(f"- **Was:** {before}")
        for m in made:
            md.append(f"- **`{m['id']}`:** {m['text']}")
        md.append(f"- **Why:** {reason}")
        md.append("")
    (EP / "artifacts" / "editorial_pass_log.md").write_text("\n".join(md) + "\n")

    changed = {m["id"] for _, _, _, made, _, _ in log for m in made}
    titles = {c["n"]: c["title"] for c in rev["chapters"]}
    nm = ["# Final narration (candidate, awaiting final script approval)", "",
          f"*{rev['title']}* · `script_final.json`. Markers: **[new]** not in the original script · "
          "**[revised]** reworded original line · **·** changed in this final pass. Unmarked lines are the original, verbatim.", "",
          f"**{w2:,} words · about {w2 * rate / 60:.0f} minutes** at the measured narration rate "
          f"(original {w0:,} words, 18:20; reviewed revision {w1:,} words, {w1 * rate / 60:.1f} min).", "",
          "| Chapter | Original | Reviewed revision | Final | Est. length |", "|---|---|---|---|---|"]
    for n in titles:
        a = words([l for l in o_lines if l["chapter"] == n])
        b = words([l for l in rev["lines"] if l["chapter"] == n])
        c = words([l for l in lines if l["chapter"] == n])
        sec = c * rate
        nm.append(f"| {n}. {titles[n]} | {a} | {b} | {c} | {int(sec // 60)}:{int(sec % 60):02d} |")
    for n in titles:
        nm += ["", f"## {n}. {titles[n]}", ""]
        for l in lines:
            if l["chapter"] != n:
                continue
            tag = "" if orig.get(l["id"]) == l["text"] else (" **[revised]**" if l["id"] in orig else " **[new]**")
            dot = " ·" if l["id"] in changed else ""
            nm.append(f"- `{l['id']}`{tag}{dot} {l['text']}")
    gone = [i for i in orig if i not in ids]
    nm += ["", "## Original lines removed", ""] + [f"- `{i}` {orig[i]}" for i in gone]
    (EP / "final_narration.md").write_text("\n".join(nm) + "\n")
    print(f"{w0} -> {w1} -> {w2} words; {len(o_lines)} -> {len(rev['lines'])} -> {len(lines)} lines; "
          f"{w2 * rate / 60:.2f} min")


if __name__ == "__main__":
    main()
