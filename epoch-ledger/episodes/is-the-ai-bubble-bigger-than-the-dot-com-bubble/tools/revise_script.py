#!/usr/bin/env python3
"""Build script_revised.json from the frozen script_original.json by explicit, logged operations.

Every line not named here is carried over verbatim. Each operation records why it was made and its source,
and the build writes artifacts/script_revision_log.md. Run from anywhere:

  python epoch-ledger/episodes/is-the-ai-bubble-bigger-than-the-dot-com-bubble/tools/revise_script.py
"""
import copy
import hashlib
import json
from pathlib import Path

EP = Path(__file__).resolve().parents[1]
ORIGINAL_SHA256 = "b6c1fc2f3905dcd6260ae6b8ad12bac5f322f491f4e391baf5d4ce16e9a3770b"

ECB = "ECB FSR Nov 2026, box 'The debt financing of AI'"
IMF = "IMF GFSR Oct 2026, ch. 1"
IMFX = "IMF GFSR Oct 2026, executive summary"
LU = "Lucent Technologies FY2002 annual report (SEC, ex. 13)"
NBER = "NBER WP 35865 abstract (Van Nieuwerburgh, Oct 2026)"

# (op, target, new lines, reason, sources)
# op: replace (target replaced by the new lines) | after (inserted after target) | delete (target removed)
# a new line is (id, text, tts or None, pause_after)
OPS = [
    # ---------- Chapter 2 ----------
    ("replace", "c02_02",
     [("c02_02", "For the first time, a business could reach customers around the world without opening a single store, and information could travel almost instantly.", None, 0.45)],
     "Merges c02_02 and c02_03 (same idea, two lines).", ["editorial"]),
    ("delete", "c02_03", [], "Merged into c02_02.", ["editorial"]),
    ("replace", "c02_14",
     [("c02_14", "Imagine launching an online store that loses money on every order: each twenty-dollar sale costs twenty-five dollars to deliver.", None, 0.45)],
     "Concrete numbers make 'loses money on every order' something a viewer can see and repeat (labelled hypothetical on screen).",
     ["illustrative"]),
    ("after", "c02_16",
     [("c02_16a", "More orders meant bigger losses, and yet a higher price for the company.", None, 0.45)],
     "States the counter-intuitive crux of the boom before the line that explains why investors accepted it.",
     ["illustrative"]),

    # ---------- Chapter 3 (S2) ----------
    ("after", "c03_16",
     [("c03_16a", "In 2000, about four in ten Americans used the internet. By 2002, as the Nasdaq reached its lowest point, nearly six in ten did.", None, 0.45)],
     "S2: proves 'the internet was not the illusion' with two real series moving in opposite directions.",
     ["World Bank WDI IT.NET.USER.ZS: 43.1% (2000), 58.8% (2002)", "Nasdaq: closing low 9 Oct 2002"]),
    ("replace", "c03_17",
     [("c03_17", "Online shopping and digital advertising kept growing, and businesses built successful models around technologies that had once attracted excessive speculation.", None, 0.45)],
     "Same content, one sentence, now that c03_16a carries the evidence.", ["editorial"]),

    # ---------- Chapter 4 ----------
    ("replace", "c04_02",
     [("c04_02", "Suddenly, ordinary people could ask a machine to write, code, draw or help with complex tasks, and businesses began exploring how it could cut costs and create new services.", None, 0.45)],
     "Merges three general lines (c04_02 to c04_04) into one without losing their content.", ["editorial"]),
    ("delete", "c04_03", [], "Merged into c04_02.", ["editorial"]),
    ("delete", "c04_04", [], "Merged into c04_02.", ["editorial"]),
    ("replace", "c04_12",
     [("c04_12", "In November 2026, the European Central Bank highlighted estimates suggesting that cumulative capital expenditure by seven major American technology companies, Alphabet, Amazon, Broadcom, Meta, Microsoft, Nvidia and Oracle, could reach approximately five point five trillion dollars by 2030.",
       "In November twenty twenty-six, the European Central Bank highlighted estimates suggesting that cumulative capital expenditure by seven major American technology companies, Alphabet, Amazon, Broadcom, Meta, Microsoft, Nvidia and Oracle, could reach approximately five point five trillion dollars by twenty thirty.", 0.45)],
     "Names the seven companies the ECB estimate covers (its footnote); viewers know them, which makes the figure concrete. Restores the pronunciation fix.",
     ["ECB FSR Nov 2026 box, footnote: LSEG broker estimates, 26 Oct 2026, for these seven firms"]),
    ("replace", "c04_13",
     [("c04_13", "That is a forecast based on analysts' estimates, not money already spent. Estimates vary widely, and they include all of these companies' capital spending, not only spending on AI.", None, 0.45)],
     "Completes the caveat: broker estimates, 'estimates vary widely', total capex.", ["ECB FSR Nov 2026 box"]),

    # ---------- Chapter 5: circular financing with exact accounting ----------
    ("after", "c05_06",
     [("c05_06a", "Each of those sales is real. But in this simple picture, only the final customers bring new money into the chain. Every other payment passes that money along.", None, 0.6)],
     "The one distinction the chapter needs: revenue at every stage is genuine, but only final customers are independent outside demand.",
     ["explanatory (intermediate vs final demand)"]),
    ("replace", "c05_13",
     [("c05_13", "Imagine a chip manufacturer investing one billion dollars in an AI developer, in exchange for shares. That is an investment, not a sale.", None, 0.45)],
     "Separates investment (equity) from revenue.", ["accounting definition"]),
    ("after", "c05_15",
     [("c05_15a", "Every one of these sales is genuine revenue. But part of the money paying for those chips began as the chip maker's own investment.", None, 0.45)],
     "S3, refined: the revenue is real on every company's books; the point is where the money came from.",
     ["ECB FSR Nov 2026 box: 'the reported demand of an involved firm is partly driven by that firm's own financing decisions'"]),
    ("after", "c05_16",
     [("c05_16a", "But the chip maker's sales now overstate what outside customers are really paying for. And if the developer struggles, the chip maker can lose twice: on its investment, and on the orders it expected.", None, 0.45)],
     "The real risk in the IMF's terms ('wrong-way risk'), with no suggestion of fraud.",
     ["IMF GFSR Oct 2026 ch.1: investments 'depreciate in value precisely when future revenue streams tied to them are impaired'"]),
    ("after", "c05_17",
     [("c05_17a", "Investments like these are real. The European Central Bank notes, for example, that the chip maker Nvidia has taken stakes in AI companies including CoreWeave, OpenAI and Anthropic.", None, 0.45),
      ("c05_17b", "And in October 2026, the International Monetary Fund examined fourteen publicly disclosed deals of this kind made since 2023.",
       "And in October twenty twenty-six, the International Monetary Fund examined fourteen publicly disclosed deals of this kind made since twenty twenty-three.", 0.45),
      ("c05_17c", "Together, they involved about three hundred billion dollars of investment in shares and six hundred and fifty billion dollars of borrowing, in exchange for one point four trillion dollars of promised future purchases of computing services and chips.", None, 0.45),
      ("c05_17d", "Those promises are not revenue yet. They become revenue only if the buyers keep paying.", None, 0.6)],
     "S4, refined: a real named example in the ECB's words, then the IMF totals with equity, debt and future commitments kept separate; promised revenue is not cash earned. The IMF does not name the 14 deals.",
     ["ECB FSR Nov 2026 box: 'Nvidia has acquired equity stakes in companies like CoreWeave, OpenAI and Anthropic'",
      "IMF GFSR Oct 2026 ch.1: '$300 billion of aggregate equity investments led by hyperscalers in financially weaker AI firms, supplemented by $650 billion in debt, in exchange for $1.4 trillion in future revenue commitments through services or chip orders'"]),
    ("replace", "c05_20",
     [("c05_20", "But a supplier financing its own customers has gone badly wrong before.", None, 0.45),
      ("c05_20a", "During the internet boom, the equipment maker Lucent lent money to its own customers, including start-ups, sometimes as a condition of winning their orders. By September 2000, its financing commitments had reached eight point one billion dollars.", None, 0.45),
      ("c05_20b", "When the telecom market collapsed and customers such as Winstar went bankrupt, Lucent took about two and a half billion dollars of charges on that financing in just two years.", None, 0.6)],
     "S10, verified in Lucent's annual report. Replaces c05_20 ('make it especially important to examine the underlying sources of revenue'), which repeated c05_17.",
     ["Lucent FY2002 annual report (SEC ex. 13): financing 'as a condition of obtaining or bidding on infrastructure projects', including 'start up companies'; commitments '$8.1 billion at September 30, 2000'; charges '$1.8 billion and $765 million during fiscal 2001 and 2002'; Winstar Chapter 11, 18 Apr 2001"]),

    # ---------- Chapter 6 ----------
    ("after", "c06_06",
     [("c06_06a", "By 2026, this was no longer hypothetical. The European Central Bank reported that free cash flow had turned negative for most large American cloud companies.",
       "By twenty twenty-six, this was no longer hypothetical. The European Central Bank reported that free cash flow had turned negative for most large American cloud companies.", 0.45)],
     "S5: the hypothetical's payoff, documented.",
     ["ECB FSR Nov 2026 box: 'free cash flows turned negative for most US hyperscalers in 2026'"]),
    ("replace", "c06_07",
     [("c06_07", "And they are borrowing. The IMF reported that their share of the world's high-quality, or investment-grade, corporate bond issuance had risen from less than one percent in 2024 to ten percent, and warned that disappointing AI returns could make repayments harder and deepen a market fall.",
       "And they are borrowing. The I.M.F. reported that their share of the world's high-quality, or investment-grade, corporate bond issuance had risen from less than one percent in twenty twenty-four to ten percent, and warned that disappointing AI returns could make repayments harder and deepen a market fall.", 0.45)],
     "S6: the IMF claim with its measurable core, and 'investment-grade' explained.",
     ["IMF GFSR Oct 2026 ch.1: share 'increased to 10 percent from less than 1 percent'; 'Leverage could exacerbate this shock'; 'making repayments more difficult'"]),
    ("after", "c06_10",
     [("c06_10a", "Shares work differently. If a company funded by shareholders disappoints, its share price falls and its owners lose, but nobody can demand repayment.", None, 0.45),
      ("c06_10b", "Those owners include pension funds and ordinary households, who tend to spend less when their savings fall, so share losses still reach the wider economy.", None, 0.45),
      ("c06_10c", "With debt, a borrower that cannot pay defaults, and the loss passes to its lenders, who may then cut lending, sell assets in a hurry, or fail to pay their own creditors. That is how losses spread.", None, 0.6)],
     "Loss allocation, repayment, default and contagion, and the fact that shareholders include pensions and households whose losses affect the economy.",
     ["IMF GFSR Oct 2026 exec. summary: equity correction 'could curb household consumption'", "ECB FSR Nov 2026 box: households exposed as direct and indirect equity investors; spillovers", "IMF GFSR Oct 2026 ch.1: forced selling"]),
    ("replace", "c06_16",
     [("c06_16", "In the AI boom, this is more than theory. A data centre's building and power connections can serve for decades.", None, 0.45),
      ("c06_16a", "The advanced chips inside are different. They may keep working for years, but market estimates cited by the European Central Bank suggest they stay economically useful for only about one to three years.", None, 0.45),
      ("c06_16b", "Yet most large cloud companies now spread the cost of their servers over six years, up from three in 2020, and much of the debt behind them lasts far longer than the chips stay useful.",
       "Yet most large cloud companies now spread the cost of their servers over six years, up from three in twenty twenty, and much of the debt behind them lasts far longer than the chips stay useful.", 0.45),
      ("c06_16c", "If the chips lose value faster than the accounts assume, part of today's profit is really a cost postponed, and the debt remains.", None, 0.45),
      ("c06_16d", "This creates a fundamental tension between the rapid evolution of artificial intelligence and the financial commitments required to build its infrastructure.", None, 1.8)],
     "S7, refined: physical working life, economic usefulness, accounting depreciation and debt maturity kept distinct; buildings and power last far longer; why longer depreciation raises reported profit. The original summary stays as the chapter's last line.",
     ["ECB FSR Nov 2026 box: economic life 'between one and three years'; servers' accounting life 'from three years in 2020 to six years in 2026'; debt maturity 'exceeds the economic lifetimes of a substantial share of the physical capital'; 'data centre facilities have longer economic lives'"]),

    # ---------- Chapter 7: answer each measure, then the title ----------
    ("after", "c07_06",
     [("c07_06a", "Start with the infrastructure.", None, 0.45)],
     "Signposts answers to the four measures the chapter poses.", ["structure"]),
    ("replace", "c07_09",
     [("c07_09", "These are not perfectly equivalent measurements: the AI figure is a projection of what a full build-out would require.", None, 0.45)],
     "Same caveat, specific: the NBER figure is conditional on the build-out being completed.",
     ["NBER WP 35865 abstract: 'A 188 GW U.S. buildout completed by 2032 would require … 3.2 percent of GDP over 2025–2032'"]),
    ("after", "c07_11",
     [("c07_11a", "Market values tell a different story. Unlike many dot-com companies, today's leaders earn large profits, and the IMF noted in October 2026 that as those earnings grew, measures of valuation pressure had actually eased.",
       "Market values tell a different story. Unlike many dot-com companies, today's leaders earn large profits, and the I.M.F. noted in October twenty twenty-six that as those earnings grew, measures of valuation pressure had actually eased.", 0.6),
      ("c07_11b", "Debt is where the comparison turns. The dot-com boom was financed largely with shares, though telecom companies also borrowed. The European Central Bank argues this helped keep the recession that followed shallow, although American unemployment still rose from under four percent to over six by 2003.", None, 0.45),
      ("c07_11c", "Today, borrowing is rising, and on top of it the European Central Bank counts more than four trillion dollars of commitments, such as long-term leases, that work like debt but do not appear as debt on the companies' balance sheets.", None, 0.6),
      ("c07_11d", "The last measure, the gap between price and real value, depends on profits not yet earned.", None, 0.45)],
     "Answers the market-value and debt measures with evidence; does not attribute the shallow 2001 recession solely to equity finance; acknowledges telecom borrowing and that it still hurt; leads into the original railway analogy, which now answers the fourth measure.",
     ["IMF GFSR Oct 2026 ch.1: 'valuation pressure measures such as forward price-to-earnings ratios have eased'", "ECB FSR Nov 2026 box: 'only a shallow recession thanks to a large share of equity finance'; off-balance-sheet commitments 'more than USD 4 trillion'", "Lucent FY2002 annual report (telecom customers financed by suppliers)", "FRED UNRATE: 3.8% (Apr 2000), 6.3% (Jun 2003)", "IMF GFSR Oct 2026 exec. summary: stress test, banks 'broadly resilient' (used in c07_19)"]),
    ("replace", "c07_15",
     [("c07_15", "It is whether the economic returns will justify that spending.", None, 0.6),
      ("c07_16", "So, is the AI bubble bigger than the dot-com bubble?", None, 0.6),
      ("c07_17", "As an investment boom, measured against the economy, it is probably bigger, if current plans go ahead.", None, 0.45),
      ("c07_18", "As a bubble in share prices, the evidence is weaker, because today's leaders earn real profits.", None, 0.45),
      ("c07_19", "As a risk to the financial system, it differs in one important way: more of it is financed with debt, although the IMF expects banks to remain broadly resilient.", "As a risk to the financial system, it differs in one important way: more of it is financed with debt, although the I.M.F. expects banks to remain broadly resilient.", 0.45),
      ("c07_20", "And whether it is a bubble at all depends on the returns.", None, 1.8)],
     "The film answers its title directly, separating infrastructure scale, valuation risk and financial-system vulnerability.",
     ["synthesis of the sources above"]),

    # ---------- Chapters 8 and 10: merge general lines ----------
    ("replace", "c08_06",
     [("c08_06", "Artificial intelligence also has practical applications today: businesses already use it for software development, customer support, research and administrative work, creating genuine economic benefits.", None, 0.45)],
     "Merges c08_06 to c08_08 (one point, three lines).", ["editorial"]),
    ("delete", "c08_07", [], "Merged into c08_06.", ["editorial"]),
    ("delete", "c08_08", [], "Merged into c08_06.", ["editorial"]),
    ("delete", "c10_05", [], "General list that repeats c10_04 ('may also transform the global economy').", ["editorial"]),
]

# Pronunciation fixes for lines kept verbatim (captions keep `text`; the narrator reads `tts`).
TTS = {
    "c07_07": "Research cited by the European Central Bank in November twenty twenty-six estimated that AI investment needs could exceed three percent of American economic output each year from twenty twenty-five to twenty thirty-two.",
}


def main():
    src = EP / "script_original.json"
    raw = src.read_bytes()
    if hashlib.sha256(raw).hexdigest() != ORIGINAL_SHA256:
        raise SystemExit("script_original.json does not match the recovered script")
    script = json.loads(raw)
    lines = copy.deepcopy(script["lines"])
    ids = [l["id"] for l in lines]
    log = []
    for op, target, new, reason, sources in OPS:
        i = ids.index(target)
        ch = lines[i]["chapter"]
        made = [{"id": a, "chapter": ch, "text": t, **({"tts": s} if s else {}), "pause_after": p} for a, t, s, p in new]
        before = lines[i]["text"] if op in ("replace", "delete") else None
        if op in ("replace", "delete"):
            lines[i:i + 1] = made
        else:
            lines[i + 1:i + 1] = made
        ids = [l["id"] for l in lines]
        log.append((op, target, before, made, reason, sources))
    for k, v in TTS.items():
        lines[ids.index(k)]["tts"] = v
    assert len(ids) == len(set(ids)), "duplicate line ids"
    out = dict(script, lines=lines)
    out["revision"] = {"from": "script_original.json", "from_sha256": ORIGINAL_SHA256,
                       "status": "proposed — awaiting approval", "log": "artifacts/script_revision_log.md"}
    (EP / "script_revised.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")

    def words(ls):
        return sum(len(l["text"].split()) for l in ls)
    w0, w1 = words(script["lines"]), words(lines)
    rate = 1099.52 / 1986  # measured on the archived Kokoro take: seconds per word incl. pauses
    md = ["# Script revision log", "",
          f"From `script_original.json` (sha256 `{ORIGINAL_SHA256[:16]}…`, identical to the archived recovered script) "
          f"to `script_revised.json`. Generated by `tools/revise_script.py`; every line not listed is unchanged.", "",
          f"Words: {w0:,} → {w1:,} ({w1 - w0:+,}). Lines: {len(script['lines'])} → {len(lines)}. "
          f"Estimated length at the measured narration rate: {w0 * rate / 60:.1f} → {w1 * rate / 60:.1f} min.", ""]
    for n, (op, target, before, made, reason, sources) in enumerate(log, 1):
        md.append(f"## {n}. {dict(replace='Replace', after='Insert after', delete='Delete')[op]} `{target}`")
        if before:
            md.append(f"- **Was:** {before}")
        for m in made:
            md.append(f"- **`{m['id']}`:** {m['text']}")
        md.append(f"- **Why:** {reason}")
        md.append(f"- **Source:** {'; '.join(sources)}")
        md.append("")
    md.append("## Pronunciation (`tts`)")
    md.append("All lines containing 2023–2030 now carry spoken forms ('twenty twenty-six'); captions keep the written text.")
    (EP / "artifacts" / "script_revision_log.md").write_text("\n".join(md) + "\n")
    print(f"{w0} -> {w1} words; {len(script['lines'])} -> {len(lines)} lines; "
          f"{w0 * rate / 60:.2f} -> {w1 * rate / 60:.2f} min")


if __name__ == "__main__":
    main()
