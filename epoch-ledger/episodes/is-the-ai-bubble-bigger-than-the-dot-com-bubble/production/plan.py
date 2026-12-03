#!/usr/bin/env python3
"""The full-film plan: every shot of all 21 sequences, and the narration-to-visual map, from one table.

    python3 production/plan.py            # writes scene_plan.json (direction 2) and visual_map.json, then checks both

One row per shot: where it starts (a narration line or a word), its size, world, techniques, what the viewer must
understand, who acts and how, and its visual events, each anchored to the word that carries the idea. The cut times of
the built sequences come from the build itself (opening.py for q01–q02; Q11_CUTS here, which financing.py imports), so
the plan and the film cannot drift apart. Every narration clause gets an event: authored where the picture changes, and
otherwise an explicit "held" event (served by the composition already on screen, STANDARD §3B). Concepts (the ideas a
viewer must see on their word) come from the events marked K (shown) or A (a narrated action, shown by an action).
Figures quoted in the rows are read from production/figures.py. Original implementation.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EP = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(EP.parents[1]))
from common import LINES, WORDS, D, W, line  # noqa: E402
from figures import F, STAKE_LEFT  # noqa: E402

TREAT = json.loads((EP / "treatment.json").read_text())
SEQ = {q["id"]: q for q in TREAT["sequences"]}
norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())

# q11, circular financing (built in financing.py from these cuts)
Q11_CUTS = {"q11a": line("c05_12")[0] - .25, "q11c": line("c05_14")[0] - .25,
            "q11d": line("c05_15")[0] - .25, "q11e": line("c05_15a")[0] - .25, "q11f": line("c05_17e")[0] - .25}

ORDER_SALE, ORDER_COST = 20, 25          # figures.ORDER (kept as names so the rows read as prose)
FCF_START, FCF_CAPEX, FCF_LEFT = 10, 6, 4  # figures.FCF

M = dict(c="character-action", p="prop", i="insert", d="3d", g="diagram", f="graphic", k="camera", x="cut")

# (id, start, size, world, techniques, focal point, what the viewer understands, acting, events, transition motive)
#   start: a line id, ("word", seconds-after) or a number (seconds)
#   events: (word, what, medium key, flags[, offset][, skip]) — word is found from the shot's start; flags: K concept,
#           A narrated action (shown by an action), H held (the composition already says it), "" a plain event
R = []


PACE = {}


def S(*a, insert=None, pace=None):
    a = list(a)
    if pace:
        PACE[a[0]] = pace
    if insert:
        a += [None] * (10 - len(a)) + [insert]
    R.append(tuple(a))


def _cut(name):
    import opening as O
    return getattr(O, name)


# ── q01 · hook: right about the technology, and still the value fell (built: opening.py) ─────────────────────────
S("s01a", 0.0, "wide", "w3", ["scene3d", "peeps", "lightfx"], "the packer passing a sealed carton; the share-price board",
  "In 1999 people believed in the internet: a busy online store's floor, its share price climbing",
  [dict(who="packer", wants="to keep the line moving", does="passes a sealed carton from his palm onto the conveyor, then looks up at the climbing share-price board", feels="pride")],
  [("in", "the packing floor at full tilt: cartons riding the line", "x", ""), ("investors", "the share-price board starts to climb", "f", "K"),
   ("internet", "a packer tips a sealed carton from his palm onto the moving line", "c", "A", .2), ("change", "the packer looks up at the price as it ticks higher; the lead nods", "c", "K", -.2)], "the film opens")
S("s01b", _cut("CUT_RIGHT"), "medium-close", "w1", ["scene3d", "peeps"], "one glass fibre in Dale's hand",
  "They were right: the technology was real, and it was being laid in the ground",
  [dict(who="Dale", wants="to finish the splice before sunrise", does="draws one glass fibre out of the bundle; it catches the sun", feels="quiet pride")],
  [("they", "cut to the 1999 trench: Dale crouched at the bundle", "x", ""), ("right", "the fibre in his hand flares in the low sun", "p", "K", -.15)],
  "match on belief: from the store that sold online to the cable that carried it")
S("s01c", _cut("CUT_LEDGER"), "chart", "w6", ["standalone-chart", "diagram"], "the falling brass line",
  f"The market value of US companies' shares fell from {F['z1_peak'].fmt()} to {F['z1_low'].fmt()}, a fall of about $7.6 trillion (Fed Z.1)", None,
  [("trillions", "the ledger page: a brass line grows out of its rule lines", "x", ""), ("market", f"the line peaks: {F['z1_peak'].fmt()} trillion, Q1 2000", "g", "K"),
   ("dollars", "the line falls", "g", ""), ("disappearing", "the gap is measured: −$7.6 trillion", "g", "K")], "the strand's light becomes the ledger's brass line")
S("s01d", _cut("CUT_DARK"), "medium", "w3", ["scene3d", "peeps", "lightfx"], "the packer under the failing lamps",
  "Companies collapsed: the same store, 2001, stops; the lamps go out",
  [dict(who="packer", wants="to keep working", does="looks up as the lamps die, sets his carton down on the dead belt, his shoulders drop", feels="disbelief, then defeat")],
  [("companies", "the same floor, 2001: the line has stopped", "x", ""), ("collapsed", "the board crashes and the lamps clunk off; he sets the carton down", "c", "A")],
  "the same place two years later: what the belief built, switched off")
S("s01e", _cut("CUT_KITCHEN"), "medium-close", "w2", ["peeps", "2.5d"], "Dale's face over the statement",
  "Investors lost fortunes: Dale, at his kitchen table, reads his statement",
  [dict(who="Dale", wants="for the number to be wrong", does="reads the statement on the table, lowers his head and shuts his eyes", feels="shame and loss")],
  [("investors", "the statement on the kitchen table: its line falls", "x", ""), ("fortunes", "Dale lowers his head and shuts his eyes", "c", "A")],
  "from the company's loss to one investor's: the human cost")
S("s01f", _cut("CUT_WIDE"), "establishing", "w1", ["scene3d", "peeps"], "the trench running to the horizon",
  "One of the greatest technological revolutions: the fibre build-out, coast to coast", [dict(who="Dale", wants="to see how far it goes", does="sits on the spoil at the trench edge and looks down its length", feels="awe")],
  [("one", "wide: the trench runs to the horizon; the camera cranes up", "x", ""), ("greatest", "Dale looks down the line in awe", "c", "K"),
   ("history", "the crane-up reveals the full length of the route", "k", "")], "back to the trench, wider: the scale of what was being built")
S("s01g", _cut("CUT_LOWER"), "medium", "w1", ["scene3d", "peeps", "lightfx"], "Dale feeding the dark bundle into the duct",
  "…and it became associated with a spectacular financial disaster: the strand goes into the ground, dark",
  [dict(who="Dale", wants="to land the bundle", does="feeds the dark bundle down into the duct hand over hand, stops on 'disasters' and looks up as the sun goes in", feels="unease")],
  [("associated", "Dale feeds the dark bundle into the duct, hand over hand", "c", "A"), ("spectacular", "cloud crosses the sun", "f", ""),
   ("disasters", "he stops and looks up at the darkening sky", "c", "K", .2)], "closer again: the same work, now under the shadow of what followed")
# ── q02 · the daughter's trench, 2026 (built: opening.py) ──────────────────────────────────────────────────────────
S("s02a", _cut("CUT_HER"), "medium", "w4", ["scene3d", "peeps", "lightfx"], "Ines pulling cable",
  "Twenty-seven years later, his daughter lays cable for AI data centres: another revolution, more money",
  [dict(who="Ines", wants="to land the cable before the crane needs the bay", does="pulls high-voltage cable into the duct hand over hand, stops and looks up as the halls light", feels="pride, and the size of it")],
  [("more", "match cut: the same framing, 2026, night; Ines pulls cable", "x", ""), ("extraordinary", "she leans into the pull", "c", "A"),
   ("artificial", "the halls behind her light up; she stops and looks up", "c", "K")], "match cut on the trench: father to daughter, 1999 to 2026")
S("s02b", _cut("CUT_BUILD"), "establishing", "w4", ["scene3d", "three_kit"], "the roof truss rising on the crane",
  "Technology giants are building enormous data centres", None,
  [("technology", "aerial over the halls under construction", "x", ""), ("constructing", "a roof truss rises on the crane", "d", "K")], "she looks up; we rise to what she sees")
S("s02c", _cut("CUT_CHIPS"), "insert", "w4", ["diagram", "2.5d"], "the server tray's processors",
  "Chip makers are selling advanced processors: a tray of them slides into a rack", None,
  [("semiconductor", "a server tray with four processors slides toward the rack", "x", ""), ("processors", "the rack's lights come on", "p", "K")],
  "inside the hall: what the building is for", "insert: the processors are the product being sold; their scale needs a close-up")
S("s02d", _cut("CUT_BETS"), "diagram", "abstract: the investors' bet, beyond any one place", ["diagram", "motion.js"], "brass lines reaching the industries",
  "Investors are betting that AI will change nearly every industry (brass: expected, not earned)", None,
  [("investors", "a pile of investors' money", "x", ""), ("future", "a brass line reaches health care", "g", "K"), ("intelligent", "…manufacturing", "g", ""),
   ("transform", "…farming", "g", ""), ("every", "…transport; all four glow", "g", "K")], "from the hardware to the money betting on it")
S("s02e", _cut("CUT_BENEATH"), "establishing", "w4", ["scene3d", "diagram"], "the old strand under the new cables",
  "Beneath the boom: her new cables near the surface, and under them the old 1999 strand, still dark", None,
  [("but", "the campus at night", "x", ""), ("beneath", "the frame sinks below the ground: new cables, then the old dark strand", "k", "K")], "'beneath', literally")
S("s02f", _cut("CUT_SPLIT"), "wide", "w4", ["scene3d", "peeps"], "Ines, small under the halls; then the split",
  "The question: a new revolution, or a repeat of an expensive mistake?",
  [dict(who="Ines", wants="to take in what she is building", does="stands on the campus looking up at the halls; the frame widens until she is small", feels="the size of it, and doubt")],
  [("is", "Ines on the lit campus, looking up at the halls", "x", ""), ("humanity", "the frame widens until she is small", "k", "K"),
   ("repeating", "the dark 2001 floor wipes in beside the campus", "g", "K")], "up from the strand to the people above it")
S("s02g", _cut("CUT_BACK"), "establishing", "w1", ["scene3d", "diagram"], "the old strand, then the 1999 trench",
  "To answer it we go back to 1999", None,
  [("to", "down to the old strand", "x", ""), ("travel", "the strand dissolves into the 1999 trench at dawn", "k", "K")], "follow the strand back in time")
# ── q03 · the strand's reach (planned) ───────────────────────────────────────────────────────────────────────────
S("q03a", "c02_01", "establishing", "w1", ["scene3d", "peeps", "map"], "the strand leaving the trench",
  "In the 1990s the internet went from a specialist network to something ordinary people used",
  [dict(who="Dale", wants="to close the splice case", does="seals the splice case and lowers it into the trench", feels="satisfaction")],
  [("during", "dawn, 1999: Dale seals a splice case at the trench", "x", ""), ("specialized", "the camera rises off the trench along the strand", "k", ""),
   ("ordinary", "a house along the route: a window lights with a home computer screen", "i", "K")])
S("q03b", "c02_02", "map", "abstract: a map of the US (illustrative routes)", ["map", "diagram"], "routes drawing between towns",
  "A business could reach customers anywhere without a shop; information travelled almost instantly", None,
  [("for", "a US map: fibre routes draw town to town (illustrative)", "x", ""), ("customers", "parcel routes run from one warehouse to many doors", "g", "K"),
   ("instantly", "a pulse of light crosses the map in a blink", "g", "K")], "the camera rises from one trench to the network it joins")
S("q03c", "c02_04", "map", "abstract: a map of the US", ["map", "diagram"], "high-street shops dimming",
  "Whole industries looked open to disruption", None, [("entire", "high-street shop icons sit along the old roads", "x", ""), ("disruption", "the shops dim as the online routes brighten", "g", "K")])
S("q03d", "c02_05", "diagram", "abstract: the new businesses on the map", ["diagram", "motion.js"], "four new businesses lighting",
  "Entrepreneurs saw the opportunity: online shopping, advertising, banking and communication", None,
  [("entrepreneurs", "four new start-up windows open on the map", "x", "K"), ("shopping", "a basket lights", "g", ""), ("advertising", "a banner lights", "g", ""),
   ("banking", "a bank card lights", "g", ""), ("communication", "an envelope lights", "g", ""), ("economies", "lines link them across the map", "g", "")])
S("q03e", "c02_07", "diagram", "abstract: the new businesses on the map", ["diagram", "motion.js"], "brass money flowing in",
  "Investors wanted in: money flowed into internet companies at a remarkable pace", None,
  [("investors", "brass streams appear at the map's edge", "x", ""), ("money", "the brass streams pour into the start-up windows", "g", "K"), ("remarkable", "the flow speeds up", "g", "")])
# ── q04 · the packing floor (planned) ────────────────────────────────────────────────────────────────────────────
S("q04a", "c02_09", "diagram", "w3", ["diagram", "scene3d"], "two columns: profits and potential",
  "Investors began valuing companies on potential, not profits", None,
  [("but", "on the store's wall: two measuring columns, PROFITS and POTENTIAL", "x", ""), ("profits", "the profits column stays empty", "g", "K"), ("potential", "the potential column climbs in brass", "g", "K")],
  "the board from the opening, now explained")
S("q04b", "c02_11", "wide", "w3", ["scene3d", "peeps", "diagram"], "counters ticking up over a losing floor",
  "Visitors, growth and market share became the measures of success, even while losing money; profit could wait, expansion came first",
  [dict(who="shift lead", wants="to hit the visitor target", does="ticks the visitor count on her clipboard and waves another bay into use", feels="drive")],
  [("website", "screens on the floor: visitors, users, share tick up", "x", "K"), ("losing", "a coral loss counter turns beside them", "g", "K"),
   ("later", "a 'profit: later' tag swings on the board", "p", ""), ("expansion", "a new bay lights up; the lead waves it into use", "c", "A")])
S("q04c", "c02_14", "medium-close", "w3", ["scene3d", "peeps", "diegetic"], "one carton with two tags",
  f"One order: a ${ORDER_SALE}-dollar sale that costs ${ORDER_COST} to deliver", [dict(who="packer", wants="to get the order out", does="tapes the carton shut and slaps on the label", feels="busy")],
  [("imagine", "a carton on the bench; the packer tapes it shut", "x", "A"), ("20", "a green $20 sale tag", "p", "K"), ("costs", "a coral $25 delivery tag", "p", "K"),
   ("deliver", "a $5 coin drops into the loss tray", "p", "K")], "close in on one order")
S("q04d", "c02_15", "wide", "w3", ["scene3d", "peeps", "diegetic"], "the loss counter and valuation board climbing together",
  "More orders meant bigger losses, and a higher price for the company",
  [dict(who="packer", wants="to keep up with the line", does="slides carton after carton to the van, glancing up at the climbing board", feels="pride turning to doubt")],
  [("under", "the floor wide: the line runs", "x", ""), ("survive", "the packer glances at the loss tray", "c", ""), ("expansion", "the conveyor speeds up", "p", "A"),
   ("valuation", "the brass valuation board climbs", "f", "K"), ("losses", "the coral loss counter climbs with it", "f", "K"), ("higher", "both climb together", "f", "")])
S("q04e", "c02_17", "medium", "w3", ["scene3d", "diagram"], "the road to 'profits'",
  "The bet was that size would bring profits; sometimes reasonable, sometimes speculation, and rising prices hid the difference", None,
  [("expectation", "a road from the dock to a green 'profits' sign far off", "x", "K"), ("reasonable", "some cartons carry a sound green seal", "g", "K"),
   ("speculation", "others are brass foam", "g", "K"), ("rising", "the board climbs and blurs the two together", "g", "K")])
# ── q05 · the statement on the table (planned) ───────────────────────────────────────────────────────────────────
S("q05a", "c03_01", "medium", "w2", ["peeps", "2.5d"], "Dale opening the welcome statement",
  "By 2000 the fever peaked: Dale put $10,000 into a tech fund",
  [dict(who="Dale", wants="to share in the boom he is building", does="opens the fund's welcome letter at the kitchen table and smiles", feels="hope")],
  [("by", "kitchen, 2000, morning: Dale with an envelope", "x", ""), ("fever", "he opens it: $10,000 invested", "c", "A")], "from the store's board to one family's stake")
S("q05b", "c03_02", "chart", "w2", ["standalone-chart"], "the Nasdaq 1999 line climbing up the wall",
  f"The Nasdaq Composite rose about 86% in 1999 (daily closes {F['nasdaq_1998'].fmt()} → {F['nasdaq_1999'].fmt()})", None,
  [("the", "the statement's rule line extends onto the kitchen wall", "x", ""), ("nasdaq", "the real Nasdaq daily line climbs through 1999", "g", "K"),
   ("86", "+85.6% in 1999 (daily closes)", "g", "K")], "the printed line becomes the real one")
S("q05c", "c03_03", "wide", "w3", ["scene3d", "diagram"], "a cash tank kept full from outside",
  "Underneath, many businesses spent more than they earned and survived only on new investment", None,
  [("but", "the store's cash tank, with three taps open", "x", ""), ("advertising", "the advertising tap", "g", ""), ("employees", "payroll", "g", ""),
   ("infrastructure", "servers: the tank drains", "g", "K"), ("investors", "a brass pipe from outside tops it up", "g", "K")])
# ── q06 · the floor goes dark; the statement arrives (planned) ───────────────────────────────────────────────────
S("q06a", "c03_06", "medium", "w3", ["scene3d", "peeps", "lightfx", "diegetic"], "the brass pipe slowing, its valve shutting, the bays going dark",
  "Confidence went, prices fell; without new money companies could not pay their way, and shut",
  [dict(who="shift lead", wants="good news", does="watches the board fall, lowers her clipboard and looks to the tank as its valve shuts", feels="dread"),
   dict(who="packer", wants="to keep his job", does="carries a box of his things past the stopped line toward the door", feels="loss")],
  [("then", "the floor; the brass pipe into the cash tank slows", "x", ""), ("disappear", "the pipe sputters", "p", "K"), ("falling", "the board's line falls", "f", "K"),
   ("existential", "the camera pushes in to the tank's brass valve as it shuts", "p", "K"), ("capital", "the tank level drops to the floor", "p", "K"),
   ("companies", "pulling back, bay lights go off one by one", "f", "K"), ("employees", "the packer carries his things past the stopped line", "c", "A")])
S("q06d", "c03_12", "chart", "w2", ["standalone-chart", "peeps", "diegetic"], "the Nasdaq line falling down the wall to the statement",
  f"Peak to low the Nasdaq lost about 78% (daily closes {F['nasdaq_peak'].fmt()}, 10 Mar 2000 → {F['nasdaq_low'].fmt()}, 9 Oct 2002): $10,000 at the peak became about ${STAKE_LEFT:,} (index level only)",
  [dict(who="Dale", wants="to be wrong about the number", does="sets the statement down and rubs his face", feels="loss")],
  [("between", "on the kitchen wall: the line at its peak", "x", "K"), ("bottom", "the line falls to the low", "g", "K"), ("78", "−77.9%", "g", "K"),
   ("imagine", "the line runs down the wall onto the statement on the table: $10,000", "k", ""), ("ignoring", "the figure counts down", "g", "K"),
   ("2200", f"${STAKE_LEFT:,}; Dale sets it down and rubs his face", "c", "A")])
# ── q07 · two real lines, one window (planned) ───────────────────────────────────────────────────────────────────
S("q07a", "c03_15", "chart", "w2", ["standalone-chart", "2.5d"], "houses lighting along the street",
  f"The internet kept growing: US users rose from {F['net_2000'].fmt()} (2000) to {F['net_2002'].fmt()} (2002)", None,
  [("yet", "the kitchen window at night", "x", ""), ("growing", "houses on the street light up", "g", "K"), ("four", f"a green line: {F['net_2000'].fmt()}, 2000", "g", "K"),
   ("six", f"… {F['net_2002'].fmt()}, 2002, beside the falling Nasdaq on its own axis", "g", "K")])
S("q07b", "c03_17", "wide", "w2", ["2.5d", "peeps"], "a delivery van and a billboard on the street",
  "Online shopping and advertising kept growing into real businesses", [dict(who="Ines (17)", wants="her parcel", does="takes a delivery at the door", feels="ordinary")],
  [("online", "a delivery van stops at a lit house; Ines takes the parcel", "c", "A"), ("advertising", "a lit billboard", "p", "K"), ("successful", "the street's windows all lit", "g", "")])
S("q07c", "c03_18", "diagram", "abstract: the two lines", ["diagram"], "the green line staying, the brass outline popping",
  "The internet was real; the financial expectations were the illusion", None,
  [("the", "the two lines side by side", "x", ""), ("illusion", "the green line holds", "g", "K"), ("unrealistic", "the brass outline above it bursts", "g", "K"),
   ("artificial", "dissolve toward 2026", "k", "")])
# ── q08 · one request, followed down (planned) ───────────────────────────────────────────────────────────────────
S("q08a", "c04_01", "medium", "w2", ["peeps", "2.5d"], "Dale, 71, asking his phone",
  "AI became something ordinary people could use: ask a machine to write, code or draw",
  [dict(who="Dale (71)", wants="help with a letter", does="points at his phone as it answers", feels="amused surprise")],
  [("the", "the kitchen, 2026: Dale with a phone", "x", ""), ("accessible", "he asks it; it answers", "c", "A"), ("write", "a letter writes itself", "g", ""),
   ("code", "code", "g", ""), ("draw", "a drawing", "g", "K"), ("services", "a business icon lights", "g", "")])
S("q08b", "c04_05", "establishing", "w4", ["scene3d", "three_kit"], "the request travelling underground",
  "AI needs more than software: a vast physical system", None, [("but", "the request leaves the house as a pulse", "x", ""), ("physical", "it runs along the fibre into the campus", "k", "K")],
  "follow the request out of the phone")
S("q08c", "c04_07", "close-up", "w4", ["three_kit", "scene3d"], "processor → rack → chiller → substation",
  "Processors, servers, cooling and power, each revealed on its word", None,
  [("specialized", "a processor, its die lit", "d", "K"), ("servers", "pull back: rows of servers", "d", "K"), ("cooling", "the chillers on the roof", "d", "K"),
   ("electricity", "the substation feeding it", "d", "K")])
# ── q09 · brass scaffolding (planned) ────────────────────────────────────────────────────────────────────────────
S("q09a", "c04_11", "chart", "w4", ["standalone-chart", "scene3d"], "a brass outline bar rising over the campus",
  f"The ECB cited forecasts of about {F['ecb_capex_2030'].fmt()} of cumulative capex by seven US tech companies by 2030", None,
  [("building", "the night campus", "x", ""), ("european", "a brass outline bar begins to rise (FORECAST)", "g", "K"), ("alphabet", "seven names along its base, each on its word", "g", "K"),
   ("55", f"the bar reaches {F['ecb_capex_2030'].fmt()} by 2030", "g", "K")])
S("q09b", "c04_13", "chart", "w4", ["standalone-chart"], "the FORECAST stamp and the range",
  "It is a forecast, estimates vary, and it covers all their capital spending, not only AI", None,
  [("forecast", "a FORECAST stamp", "g", "K"), ("vary", "a wide range band", "g", "K"), ("ai", "the bar splits: AI and the rest", "g", ""), ("scale", "pull back: the bar towers over the halls", "k", "")])
S("q09c", "c04_15", "medium", "w4", ["scene3d", "peeps", "diagram"], "Ines between a brass outflow and an empty green meter",
  "Spending now on expected value; spending is not the same as earning a return",
  [dict(who="Ines", wants="to finish the hall", does="walks past the hall as brass flows out and an empty green meter waits", feels="doubt")],
  [("companies", "brass spending flows into the hall", "x", "K"), ("tomorrow", "a green returns meter waits, empty", "g", "K"), ("different", "the two split apart", "g", "K")])
# ── q10 · the Chain at night (planned) ───────────────────────────────────────────────────────────────────────────
S("q10a", "c05_01", "establishing", "w5", ["scene3d", "diagram"], "the Chain landscape",
  "A simplified AI economy: chips, cloud, developer, customers", None,
  [("to", "the model landscape at night", "x", ""), ("semiconductor", "the chip plant lights", "d", "K"), ("cloud", "the cloud campus lights", "d", "K"),
   ("developer", "the developer's office lights", "d", "K"), ("finally", "the customers' town lights", "d", "K")])
S("q10b", "c05_06", "wide", "w5", ["scene3d", "diagram"], "green entering only from the town",
  "Money flows through; only final customers bring in new revenue from outside; investors' money is funding, not sales", None,
  [("money", "payments travel along the road", "g", "K"), ("only", "green enters only from the town", "g", "K"), ("investors", "a funding gate adds brass and coral", "g", "K"),
   ("funding", "labelled FUNDING, not sales", "f", "")])
S("q10c", "c05_07", "wide", "w5", ["scene3d", "diagram"], "the chain brightening station by station",
  "When demand grows, everyone benefits", None,
  [("when", "more green from the town", "x", "K"), ("chip", "the chip plant brightens", "d", ""), ("cloud", "the campus", "d", ""), ("developers", "the office", "d", ""),
   ("investors", "brass expectations rise over it all", "g", "K")])
# ── q11 · the marked billion, booked (built: financing.py) ───────────────────────────────────────────────────────
S("q11a", Q11_CUTS["q11a"], "establishing", "w5", ["scene3d", "diagram", "diegetic"], "the brass $1B leaving the chip maker; then the pen in its ledger",
  "A chip maker invests $1B in an AI developer for shares: it is booked as an investment (an asset), not a sale, so revenue stays empty", None,
  [("but", "the Chain: four places named", "x", ""), ("finance", "a faint brass loop previews 'one another'", "g", "K"),
   ("investing", "the $1B leaves the chip maker for the developer; shares come back", "g", "K"),
   ("shares", "the camera pushes in to the ledger on the chip maker's desk", "k", ""),
   ("investment", "a hand writes 'Stake in AI developer +$1B' under ASSETS, hovers over REVENUE and writes a dash", "i", "A")],
  "pull in from the whole chain to one deal")
S("q11c", Q11_CUTS["q11c"], "wide", "w5", ["scene3d", "diagram", "diegetic"], "the payment to the cloud and computing back",
  "The developer pays the cloud for computing: real revenue as computing is provided", None,
  [("that", "back on the Chain: the developer", "x", ""), ("computing", "a payment leaves the developer; computing flows back and the cloud books revenue", "g", "K")],
  "back to the map to follow the money")
S("q11d", Q11_CUTS["q11d"], "medium", "w4", ["scene3d", "peeps", "three_kit"], "Ines signing for the rack truck",
  "The cloud company buys more chips from the original chip maker",
  [dict(who="Ines", wants="the racks in before the shift ends", does="waves the rack truck in and signs for the delivery", feels="busy")],
  [("the", "the campus gate at night: a truck of server racks", "x", ""), ("purchases", "Ines waves it in; the racks roll past her with a green 'chips sold' tag", "c", "A")], "the money arrives as something physical at her site")
S("q11e", Q11_CUTS["q11e"], "diagram", "w5", ["scene3d", "diagram", "diegetic"], "the brass loop through both books",
  "Both sales are genuine, but part of the money began as the chip maker's own investment; analysts ask how much demand comes from paying customers",
  None, [("each", "both revenue lines pulse green", "g", ""), ("genuine", "'genuine' on both books", "g", "K"), ("money", "a brass trace runs the loop back to the start", "g", "K"),
         ("own", "'partly funded by its own $1B'", "g", ""), ("benefit", "the three places brighten", "g", "K"), ("analysts", "two labels: paying customers / financing from within", "g", ""),
         ("paying", "green from the town", "g", "K"), ("continued", "the brass loop pulses", "g", "K")], "pull back to see the whole loop")
S("q11f", Q11_CUTS["q11f"], "medium", "w5", ["scene3d", "diagram", "diegetic"], "the developer going dark; two lines dimming",
  "If the developer struggles, the chip maker loses twice: its investment and the orders it expected", None,
  [("and", "settle on the developer", "x", ""), ("struggles", "its lights go out", "g", "K"), ("twice", "two chip-maker lines dim together", "g", "K"),
   ("orders", "'the orders it expected' dims", "g", "")], "settle on the weakest link")
# ── q12 · three objects (planned) ────────────────────────────────────────────────────────────────────────────────
S("q12a", "c05_17a", "diagram", "w5", ["diagram", "standalone-chart"], "three stakes from one chip maker",
  "In the real industry, the ECB notes Nvidia's stakes in CoreWeave, OpenAI and Anthropic", None,
  [("in", "pull back from the marked coin to the real landscape", "x", ""), ("nvidia", "the chip maker named", "f", "K"), ("coreweave", "a stake line to CoreWeave", "g", ""),
   ("openai", "…to OpenAI", "g", ""), ("anthropic", "…to Anthropic", "g", "")], "pull back from the hypothetical to the real totals")
S("q12b", "c05_17b", "diagram", "w5", ["diagram", "standalone-chart"], "brass, coral and an outline block",
  f"IMF: {F['imf_deals'].fmt()} deals since 2023: about {F['imf_equity'].fmt()} in shares and {F['imf_debt'].fmt()} borrowed, for {F['imf_promised'].fmt()} of promised purchases", None,
  [("international", "the IMF's count opens", "x", ""), ("14", "fourteen deal lines", "g", "K"), ("300", f"{F['imf_equity'].fmt()} arrives as a solid brass block (shares)", "g", "K"),
   ("650", f"{F['imf_debt'].fmt()} as a solid coral block (borrowing)", "g", "K"), ("14", f"{F['imf_promised'].fmt()} as an outline, never filled (promised)", "g", "K", 0, 1)])
S("q12c", "c05_17d", "insert", "w5", ["diegetic", "scene3d"], "a revenue meter on a loading dock that fills only on delivery",
  "Promises are not revenue: revenue is earned as chips are delivered and computing provided; cash comes when buyers pay", None,
  [("those", "the outline stays empty", "x", "K"), ("delivered", "a revenue meter ticks as a crate is delivered", "g", "K"), ("provided", "…and as computing runs", "g", ""),
   ("cash", "cash arrives only when the buyer pays", "g", "K")],
  None, "insert: the difference between a promise and revenue is a physical delivery, so we watch one crate land")
# ── q13 · the filing, and the strand (planned) ───────────────────────────────────────────────────────────────────
S("q13a", "c05_18", "diagram", "w5", ["diagram"], "a handshake between two stations",
  "Such deals are not automatically fraud; partnerships can build useful technology", None,
  [("such", "two stations linked", "x", ""), ("fraud", "no alarm: the link stays neutral", "g", "K"), ("partnerships", "a shared project lights between them", "g", "K")])
S("q13b", "c05_20", "insert", "w8", ["photo-archive", "diegetic"], "Lucent's 2002 annual report on the evidence desk",
  f"It has gone wrong before: Lucent financed its own customers, {F['lucent_commit'].fmt()} in loans and guarantees by September 2000", None,
  [("but", "the evidence desk: Lucent's 2002 annual report", "x", ""), ("lucent", "the filing opens", "p", "K"), ("81", f"the commitments table: {F['lucent_commit'].fmt()}", "g", "K")],
  "from a hypothetical to the record", "insert: the source document itself is the evidence")
S("q13c", "c05_20b", "insert", "w8", ["diegetic", "2.5d"], "coral charge stamps",
  f"When telecom collapsed, customers like Winstar went bankrupt; Lucent took about $2.6B of charges ({F['lucent_ch01'].fmt()} + {F['lucent_ch02'].fmt()})", None,
  [("winstar", "Winstar's bankruptcy filing slides in", "p", "K"), ("26", f"coral stamps: {F['lucent_ch01'].fmt()} (FY2001) + {F['lucent_ch02'].fmt()} (FY2002)", "g", "K")],
  insert="the stamps make the loss physical on the record")
S("q13d", "c05_21", "medium", "w8", ["peeps", "diegetic"], "a cut fibre sample on the desk",
  "The whole chain must earn enough from outside; otherwise it runs on expectations, which can change fast",
  [dict(who="Dale (71)", wants="to understand what happened to his work", does="turns the cut fibre sample over in his fingers", feels="rueful")],
  [("in", "on the desk, a cut fibre sample from 2001", "x", ""), ("external", "green arrives from outside the chain", "g", "K"), ("expectations", "a brass outline holds the chain up", "g", "K"),
   ("frighteningly", "the outline wobbles and drops", "g", "K")])
# ── q14 · the cash ledger at the site office (planned) ───────────────────────────────────────────────────────────
S("q14a", "c06_01", "medium", "w4", ["peeps", "diegetic"], "the ledger board in the site office",
  "How the build is financed matters", [dict(who="Ines", wants="her shift's paperwork done", does="pins the day's sheet on the office board", feels="tired")],
  [("another", "Ines's site office; a ledger board on the wall", "x", ""), ("financed", "she pins a sheet beside it", "c", "A")])
S("q14b", "c06_02", "diagram", "w4", ["diagram", "diegetic"], "the green column, capex out, 4 left",
  f"Operating cash ${FCF_START}B, capital spending ${FCF_CAPEX}B, free cash flow ${FCF_LEFT}B", None,
  [("imagine", "a green column fills to 10", "g", "K"), ("6", "6 drains out to buildings and equipment", "g", "K"), ("4", "4 left: free cash flow", "g", "K")])
S("q14c", "c06_04", "diagram", "w4", ["diagram", "diegetic"], "the level crossing zero; four drawers",
  "Spending rises to 14: free cash flow turns negative; the gap is covered by cash, asset sales, shares or borrowing", None,
  [("now", "capex grows to 14", "g", "K"), ("negative", "the level crosses zero into coral", "g", "K"), ("reserves", "four drawers: cash, assets, shares, borrow", "g", "K"),
   ("borrow", "the borrow drawer opens", "g", "K")])
S("q14d", "c06_06a", "chart", "w4", ["standalone-chart"], "the real share of bond issuance",
  f"No longer hypothetical: most big US cloud companies' free cash flow turned negative; their share of investment-grade bonds rose from under 1% to {F['ig_share_2026'].fmt(0)}", None,
  [("by", "ECB: free cash flow below zero", "x", "K"), ("borrowing", "a bond market pie", "g", ""), ("less", "under 1% in 2024", "g", "K"), ("10", f"{F['ig_share_2026'].fmt(0)}", "g", "K")])
# ── q15 · twin streets (planned) ────────────────────────────────────────────────────────────────────────────────
S("q15a", "c06_08", "wide", "w7", ["2.5d", "diagram"], "a coral payment notice",
  "Debt creates obligations that do not go away when demand weakens", None,
  [("this", "two identical streets, two identical data-centre companies", "x", ""), ("obligations", "a coral notice arrives on the right", "p", "K"),
   ("lenders", "a lender's clock ticks", "p", "K"), ("interest", "an interest coupon tears off", "p", "K")])
S("q15b", "c06_10a", "wide", "w7", ["2.5d", "diagram"], "the loss landing on owners",
  "With shares, the loss falls on owners, who cannot demand their money back, and they spend less", None,
  [("shares", "left street: the same loss lands on owners", "x", "K"), ("demand", "no one knocks", "g", ""), ("pension", "a pension office and a household", "g", "K"),
   ("spend", "their shop windows dim slightly", "g", "K")])
S("q15c", "c06_10c", "wide", "w7", ["2.5d", "diagram"], "default and the loss passing on",
  "With debt, default passes the loss to lenders, who cut lending to others: that is how losses spread", None,
  [("with", "right street: the borrower defaults", "x", "K"), ("lenders", "the loss passes to the lender", "g", "K"), ("cut", "the lender's other loans shut", "g", "K"),
   ("spread", "the dimming spreads along the street", "g", "K")])
# ── q16 · installation day (planned) ────────────────────────────────────────────────────────────────────────────
S("q16a", "c06_11", "insert", "w4", ["peeps", "three_kit"], "Ines's gloved hands sliding a server tray",
  "Long financial commitments can outlast the technology they paid for",
  [dict(who="Ines", wants="the rack live tonight", does="slides a server tray into a rack and locks it", feels="care")],
  [("and", "Ines slides a server tray into a rack", "c", "A"), ("outdated", "a dated tag on the tray", "p", "K")], insert="installation day is the moment every timeline starts")
S("q16b", "c06_12", "diagram", "w4", ["diagram", "scene3d"], "a loan timeline against the equipment",
  "A data centre on a long loan can be overtaken by newer chips before it has paid back", None,
  [("consider", "a long coral loan bar along the hall floor", "x", "K"), ("newer", "a newer chip glows ahead", "g", "K"), ("difficulties", "the old rack's earnings line falls short", "g", "K"),
   ("improved", "the new chip's line climbs", "g", ""), ("deteriorated", "the old investment's line sags", "g", "K")])
S("q16c", "c06_16", "diagram", "w4", ["diagram", "scene3d"], "four timelines on the hall floor",
  f"Buildings and power last decades; chips about {F['chip_life_lo'].fmt()}–{F['chip_life_hi'].fmt()} years (ESTIMATE); servers now depreciated over {F['server_life_2026'].fmt()} years, up from {F['server_life_2020'].fmt()}", None,
  [("building", "the building's baseline runs for decades", "g", "K"), ("chips", "the chip band: 1–3 years", "g", "K"), ("accounts", "the accounting ruler at 6 years", "g", "K"),
   ("three", "…up from 3 in 2020", "g", ""), ("obsolete", "the chip fades early; a write-down stamp", "g", "K"), ("debt", "the debt bar runs on past it", "g", "K"),
   ("tension", "all four lines side by side", "g", "")])
# ── q17 · four ledger columns at dawn (planned) ──────────────────────────────────────────────────────────────────
S("q17a", "c07_01", "diagram", "w6", ["diagram"], "four empty columns",
  "The answer depends on what you measure", None,
  [("the", "the ledger at dawn", "x", ""), ("infrastructure", "column 1: infrastructure", "g", "K"), ("market", "column 2: market value", "g", "K"), ("debt", "column 3: debt", "g", "K"),
   ("difference", "column 4: price vs value", "g", "K")])
S("q17b", "c07_06a", "chart", "w6", ["standalone-chart"], "two bars: >3% and 1.10%",
  f"AI investment needs: more than {F['ai_gdp'].fmt(0)} of US GDP a year 2025–32 (ESTIMATE) vs {F['net_gdp'].fmt(2)} for the internet boom 1996–2003; not an exact comparison", None,
  [("start", "the infrastructure column opens", "x", ""), ("3", ">3% a year (ESTIMATE)", "g", "K"), ("11", "1.10% (1996–2003)", "g", "K"), ("projection", "a 'projection' hatching", "g", "K"),
   ("larger", "the bars compared", "g", "")])
S("q17c", "c07_11", "close-up", "w6", ["diegetic", "standalone-chart"], "a brass valuation gauge on the ledger desk, its needle easing",
  "Bigger investment is not automatically a bigger bubble: valuation pressure eased (IMF)", None,
  [("but", "column 2 opens", "x", ""), ("eased", "the valuation gauge eases", "g", "K")])
S("q17d", "c07_11b", "chart", "w6", ["standalone-chart"], "shares vs borrowing; a hatched hidden bar",
  f"The dot-com boom ran mostly on shares; today's leans on borrowing, plus more than {F['offbs'].fmt()} of commitments off the balance sheet", None,
  [("debt", "column 3 opens", "x", ""), ("shares", "1999: mostly brass shares", "g", "K"), ("unemployment", "unemployment rises from under 4% to over 6%", "g", "K"),
   ("today", "today: a growing coral bar", "g", "K"), ("4", "a hatched bar of hidden commitments", "g", "K", 0, 1)])
S("q17e", "c07_11d", "chart", "w6", ["standalone-chart"], "an outline column",
  "The last measure depends on profits not yet earned", None, [("the", "column 4 is an outline", "x", "K")])
# ── q18 · three scales (planned) ────────────────────────────────────────────────────────────────────────────────
S("q18a", "c07_12", "wide", "abstract: two railways", ["2.5d", "diagram"], "two railways",
  "A railway to busy cities pays off; one to too few people can ruin its backers", None,
  [("a", "a railway between busy cities, trains full", "x", "K"), ("expensive", "a second railway to empty towns", "g", "K"), ("disaster", "it rusts", "g", "")])
S("q18b", "c07_16", "diagram", "w6", ["diagram"], "three brass balance scales",
  "Is it bigger? As an investment boom probably yes; as a share-price bubble the evidence is weaker; as financial risk, different", None,
  [("so", "three balance scales on the ledger", "x", ""), ("investment", "scale 1 tips: investment boom", "g", "K"), ("share", "scale 2 barely moves", "g", "K"),
   ("risk", "scale 3: hidden coral borrowing against a 'banks resilient' weight", "g", "K"), ("returns", "the final pan stays open, empty", "g", "K")])
# ── q19 · the strand lights (planned) ───────────────────────────────────────────────────────────────────────────
S("q19a", "c08_01", "diagram", "w6", ["diagram"], "two eras side by side",
  "Differences: then weak start-ups; now profitable giants with many revenue streams", None,
  [("there", "1999 and 2026 side by side", "x", ""), ("weak", "1999: thin start-up columns", "g", "K"), ("profitable", "2026: solid green columns", "g", "K"),
   ("cloud", "revenue streams labelled", "g", ""), ("practical", "AI at work: code, support, research", "g", "K")])
S("q19b", "c08_09", "diagram", "w6", ["diagram"], "a profitable company making a losing bet",
  "Profitable companies can still make unprofitable investments", None, [("however", "a green company tips brass into a hole", "x", "K"), ("useful", "a useful tool with a small return", "g", "K")])
S("q19c", "c08_11", "wide", "w1", ["scene3d", "peeps", "three_kit"], "the strand lighting under the verge",
  "The fibre overbuilt in 1999 lost money for some, then carried the digital economy; AI may do the same",
  [dict(who="Dale (71)", wants="to see his work", does="stands at the old trench verge and watches", feels="vindication and loss")],
  [("during", "Dale's old trench, now a quiet verge, 2026", "x", ""), ("slowly", "the strand lies dark (3D section)", "d", "K"), ("eventually", "light pulses through it", "d", "K"),
   ("possible", "the light runs to Ines's campus", "k", "K"), ("society", "the campus halls go live", "d", "K")])
S("q19d", "c08_16", "medium-close", "w1", ["peeps"], "Dale's face",
  "Technological success and investment success are not the same", [dict(who="Dale (71)", wants="to accept it", does="nods slowly", feels="peace")],
  [("technological", "Dale watches the light", "c", "K")])
# ── q20 · the Chain in reverse (planned) ────────────────────────────────────────────────────────────────────────
S("q20a", "c09_01", "wide", "w5", ["scene3d", "diagram"], "less green from the town",
  "If customers will not pay enough, the chain slows station by station", None,
  [("imagine", "the Chain re-lit; less green from the town", "x", "K"), ("cloud", "the campus dims", "d", "K"), ("semiconductor", "the chip plant dims", "d", "K"),
   ("tenants", "empty developer floors", "d", "K"), ("obligations", "coral notices", "g", "K")])
S("q20b", "c09_06", "diagram", "w5", ["diagram"], "valuations falling ahead of the economy",
  "Investors revise; valuations can fall before the damage shows; the effects spread to pensions, builders and power", None,
  [("investors", "brass expectations fall", "x", "K"), ("valuations", "prices fall ahead of the lights", "g", "K"), ("beyond", "the dimming spreads off the chain", "g", ""),
   ("retirement", "pension office", "g", "K"), ("construction", "builders and the power company", "g", "K")])
S("q20c", "c09_11", "diagram", "w5", ["diagram"], "three roads branching from the town",
  "A collapse is not inevitable: demand, cheaper operation, new uses, or a gradual adjustment", None,
  [("but", "three roads branch from the town", "x", "K"), ("demand", "road 1: demand grows", "g", "K"), ("costs", "road 2: costs fall", "g", "K"), ("new", "road 3: new uses", "g", "K"),
   ("gradual", "a gentle slope rather than a cliff", "g", "K"), ("future", "the three roads run into fog", "g", "")])
# ── q21 · two generations at the fence (planned) ────────────────────────────────────────────────────────────────
S("q21a", "c10_01", "wide", "w4", ["scene3d", "peeps"], "Dale and Ines at the campus fence at dawn",
  "Right about the technology, wrong about the value: the question is returns",
  [dict(who="Dale (71) and Ines", wants="to understand each other's work", does="stand side by side at the fence; she points to the halls, he looks back at the old verge", feels="shared understanding")],
  [("the", "dawn at the campus fence: Dale and Ines", "x", ""), ("internet", "Dale looks back at the old trench verge", "c", "A"), ("artificial", "Ines points at the halls", "c", "A"),
   ("important", "the halls' lights", "g", ""), ("profits", "a green meter by the gate, still filling", "g", "K")])
S("q21b", "c10_09", "medium", "w4", ["scene3d", "peeps"], "the two of them, the sun rising",
  "History does not predict; it warns when expectations run ahead of reality",
  [dict(who="Dale (71) and Ines", wants="to go in", does="turn and walk toward the gate together", feels="resolve")],
  [("history", "the sun clears the halls", "x", ""), ("dangerous", "the brass outline over the campus thins", "g", "K"), ("learned", "they walk toward the gate", "c", "A"),
   ("generation", "the gate opens", "p", "")])
S("q21c", "c10_13", "wide", "abstract: end screen", ["kinetic-type"], "the end screen",
  "The Epoch Ledger", None, [("this", "the end screen grows over the live dawn", "x", "K")])



def start_of(spec) -> float:
    if isinstance(spec, (int, float)):
        return round(float(spec), 3)
    if isinstance(spec, str):
        return round(line(spec)[0] - .25, 3)
    w, after = spec
    return round(W(w, after) - .25, 3)


def nth(i: int) -> int:
    """global occurrence number of word i (visual_map anchors count every occurrence)"""
    k = norm(WORDS[i]["word"])
    return sum(1 for w in WORDS[:i + 1] if norm(w["word"]) == k)


def find(word: str, t: float, skip: int = 0) -> int:
    k, hits = norm(word), 0
    for i, w in enumerate(WORDS):
        if w["start"] >= t - 1e-6 and norm(w["word"]) == k:
            if hits == skip:
                return i
            hits += 1
    raise KeyError(f"{word!r} after {t:.2f}")


def seq_of(t: float) -> str:
    out = "q01"
    for q in TREAT["sequences"]:
        a = LINES[q["lines"][0]]["start"] - .3
        if t >= a:
            out = q["id"]
    return out


MISS = []


def build():
    rows = sorted(R, key=lambda r: start_of(r[1]))
    starts = [start_of(r[1]) for r in rows]
    starts[0] = 0.0
    ends = starts[1:] + [round(D, 3)]
    shots, events, concepts, plan = [], [], [], []
    for k, (row, a, b) in enumerate(zip(rows, starts, ends)):
        sid, _, size, world, tech, focal, und, acting, evs, *rest = row
        motive = rest[0] if rest and rest[0] else None
        if not acting:      # parallax layers with no person are scene3d depth; "2.5d" names people in kit/scene_plan
            tech = list(dict.fromkeys("scene3d" if t == "2.5d" else t for t in tech))
        insert = rest[1] if len(rest) > 1 else None
        q = SEQ[seq_of(a + .3)]
        pace = PACE.get(sid, q["pace"])
        shots.append({"id": sid, "t0": a, "t1": b, "pace": pace, "medium": tech[0], "introduces": ["context", "information"] if k == 0 else
                      (["action", "information"] if acting else ["information"]) + (["consequence"] if any(x in und.lower() for x in ("lost", "fell", "fall", "loss", "dark", "collapse")) else []),
                      "purpose": und})
        first = None
        for e in evs:
            word, what, med, flags = e[:4]
            off = e[4] if len(e) > 4 else (-.25 if med == "x" else 0.0)
            skip = e[5] if len(e) > 5 else 0
            try:
                i = find(word, a + .2 if med != "x" else a, skip)
                if WORDS[i]["start"] > b + .5:
                    raise KeyError("past shot")
            except KeyError:
                MISS.append(f"{sid} {a:.1f}-{b:.1f}: {word!r} | " + " ".join(w["word"] for w in WORDS if a <= w["start"] < b)[:400])
                continue
            eid = f"{sid}.{len([x for x in events if x['shot'] == sid]) + 1}"
            off = max(off, round(a - WORDS[i]["start"] + .02, 3)) if med == "x" else off
            ev = {"id": eid, "anchor": {"word": norm(WORDS[i]["word"]), "n": nth(i)}, "offset": min(off, .25), "shot": sid, "what": what, "medium": M[med],
                  "region": [0, 0, 1, 1]}
            if "K" in flags or "A" in flags:
                cid = f"k_{sid}_{norm(WORDS[i]['word'])}"
                ev["depicts"] = [cid]
                concepts.append({"id": cid, "idea": what, "anchor": dict(ev["anchor"]), **({"action": True} if "A" in flags else {})})
                if "A" in flags:
                    ev["shows_action"] = True
            if "H" in flags:
                ev["held"] = True
            events.append(ev)
            first = first or ev
        gfx = [{"kind": "standalone" if any(t in tech for t in ("standalone-chart", "diagram", "map")) and not acting else "diegetic",
                "what": evs[1][1] if len(evs) > 1 else evs[0][1], "why": "the narration's idea made visible on its word"}]
        cam = "camera moves with a motive (depth.js / scene3d): " + next((e[1] for e in evs if e[2] == "k"), "a slow push toward the focal point")
        plan.append({"id": sid, "sequence": q["id"], "beat": {"t": f"{a:.3f}-{b:.3f}", "narration": " ".join(w["word"] for w in WORDS if a <= w["start"] < b)},
                     "understanding": und, "shot": size, "focal_point": focal, "technique": tech, "graphics": gfx, "pace": pace,
                     "rationale": f"{q['id']} · {next(c['name'] for c in q['concepts'] if c.get('verdict') == 'chosen')}: {und}",
                     "meaning": {"what": und, "why": q["understand"], "consequence": q["feel"]}, "world": world,
                     "transition_in": {"motive": motive or "continuity: the same world, the camera moves to the next thing the narration names"},
                     **({"acting": acting} if acting else {}), **({"insert_reason": insert} if insert else {}),
                     "camera": cam, "lighting": "the world's key light (lightfx); people lit to match (kit/peeps.js light)",
                     "components": tech, "status": "built" if q["id"] in ("q01", "q02", "q11") else "planned",
                     **({"hold_reason": "a mechanism or chart that develops step by step on its words within one composition"} if b - a > 6 else {})})
    # every clause the narrator speaks is shown: an authored event, or an explicit hold of the composition on screen
    from importlib import util
    vm = util.spec_from_file_location("vm", EP.parents[1] / "charlab" / "p11" / "visual_map.py")
    VM = util.module_from_spec(vm); vm.loader.exec_module(VM)
    res = VM.resolve({"events": events}, WORDS)
    covered = {e["clause"] for e in res["events"]}
    for c in VM.clauses(WORDS):
        if c["id"] in covered:
            continue
        i = c["words"][0]
        t = WORDS[i]["start"]
        s = next(x for x in shots if x["t0"] <= t < x["t1"] + 1e-6)
        events.append({"id": f"{s['id']}.h{c['id']}", "anchor": {"word": norm(WORDS[i]["word"]), "n": nth(i)}, "offset": 0.0, "shot": s["id"],
                       "what": f"held: {s['purpose']}", "medium": "graphic" if s["medium"] in ("diagram", "standalone-chart", "map") else "camera", "held": True})
    vmap = {"title": TREAT["episode"], "words": str((EP / "artifacts" / "words.json").relative_to(EP.parents[2])), "duration": round(D, 3),
            "sync": {"lead": 0.35, "lag": 0.25, "first_event": 0.8, "clause_lag": 0.6, "concept_window": 0.6},
            "shots": shots, "concepts": concepts, "events": events}
    sp = {"episode": TREAT["episode"], "direction": 2, "figures": "production/figures.py", "shots": plan}
    return sp, vmap


def main() -> int:
    from figures import check
    errs = check()
    if errs:
        print("figures:", errs)
        return 1
    sp, vm = build()
    if MISS:
        print("\n".join(MISS))
        return 1
    (EP / "scene_plan.json").write_text(json.dumps(sp, indent=1, ensure_ascii=False))
    (EP / "visual_map.json").write_text(json.dumps(vm, indent=1, ensure_ascii=False))
    held = sum(1 for e in vm["events"] if e.get("held"))
    print(json.dumps({"shots": len(sp["shots"]), "built": sum(s["status"] == "built" for s in sp["shots"]), "events": len(vm["events"]), "held": held,
                      "concepts": len(vm["concepts"])}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
