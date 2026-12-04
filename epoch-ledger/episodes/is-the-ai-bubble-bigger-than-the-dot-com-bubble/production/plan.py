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
    import opening_v3 as O
    return getattr(O, name)


def _a1(sid):
    import act1
    return act1.CUTS[sid]


def _a2(sid):
    import act2
    return act2.CUTS[sid]


def _a3(sid):
    import act3
    return act3.CUTS[sid]


def _a4(sid):
    import act4
    return act4.CUTS[sid]


def _v(name):
    import opening_v3 as O
    return getattr(O, name)


# ── q01 · hook: right about the technology, and still the value fell (built: opening_v3.py, editorial direction) ──
ED = "abstract: editorial documentary (approved mixed-media direction, 2026-12-03)"
S("s01a", 0.0, "medium", ED + " · a 1999 online brokerage page", ["diegetic", "kinetic-type"], "the account total and the IPO calendar",
  "In 1999 ordinary investors traded internet shares online: the page, the rising account, the .com IPOs, an order going in", None,
  [("in", "a 1999 brokerage page loads in a Navigator-style browser (RECREATION)", "x", ""), ("investors", "the account total is already on the page", "f", "H"),
   ("internet", "the camera moves to the IPO calendar; SkyLattice.com lights up", "k", "KM", -.2), ("change", "the cursor presses Place Order: Order Sent", "f", "K", -.05)], "the film opens")
S("s01b", _cut("B0"), "chart", ED + " · World Bank data", ["standalone-chart"], "75% by 2015",
  f"They were right: US internet use went from {round(_v('WB')[1999])}% in 1999 to {round(_v('WB')[2015])}% in 2015 (World Bank)", None,
  [("they", "a chart of US internet use draws 1990 → 2015", "x", ""), ("right", "75% by 2015 lands at the end of the line", "g", "K", .25)],
  "from what investors believed to what came true", pace="hook")
S("s01c", _cut("C0"), "chart", ED + " · Federal Reserve data", ["standalone-chart"], "the column draining",
  f"The market value of US companies' shares fell from {F['z1_peak'].fmt()} to {F['z1_low'].fmt()}, about $7.6 trillion (Fed Z.1)", None,
  [("trillions", "a gold column rises: $16.26 trillion, Q1 2000", "x", "K", -.3), ("disappearing", "the column drains to $8.67 trillion; −$7.6 trillion gone", "g", "K", -.2)],
  "'but': from the technology that worked to the money that vanished")
S("s01d", _cut("D0"), "insert", ED + " · documents on a desk", ["diegetic"], "the headline, then the statement",
  "Companies collapsed (Winstar's Chapter 11, a real filing) and investors lost fortunes (a fictional investor's statement, −90.8%)", None,
  [("companies", "a newspaper drops onto the desk: Winstar Files for Chapter 11", "x", ""), ("collapsed", "the headline reads: Winstar Files for Chapter 11", "p", "K", -.3),
   ("investors", "an investor's statement slides over the paper", "p", "K", -.35), ("fortunes", "the account value counts down to $37,867.55: −90.8%", "f", "K", -.15)],
  "from the market's loss to the companies and people inside it",
  insert="documents make the collapse concrete: a real failure and one account's loss, legible on a phone")
S("s01f", _cut("F0"), "chart", ED + " · Nasdaq data", ["standalone-chart"], "the Nasdaq line: rise, peak, fall",
  "The internet boom and bust in one line: the Nasdaq rose to 5,048.62 (10 Mar 2000) and fell 77.9% to 1,114.11 (9 Oct 2002)", None,
  [("and", "the Nasdaq line draws its rise through the 1990s", "x", ""), ("associated", "the peak: 5,048.62 on 10 March 2000", "g", "K", -.15),
   ("spectacular", "the line turns down from the peak", "g", "", -.1),
   ("disasters", "the line falls to 1,114.11: −77.9% in 31 months", "g", "K", -.05)], "one line holds both the revolution and the disaster")
# ── q02 · the AI build-out, 2026 (built: opening_v3.py) ──────────────────────────────────────────────────────────
S("s02a", _cut("G0"), "diagram", ED + " · the calendar", ["kinetic-type"], "the year counter",
  "More than two decades later: the calendar runs from 2002 to 2026", None,
  [("more", "a year counter at 2002 on a timeline", "x", ""), ("two", "the counter runs to 2026", "g", "K", -.1)], "the time jump, stated", pace="transition")
S("s02b", _cut("H0"), "wide", ED + " · an AI data hall (generic)", ["three_kit", "kinetic-type"], "the hall, then the $5.5 trillion",
  "Another technological revolution, attracting extraordinary money: a forecast $5.5 trillion of capital spending by seven big US tech firms to 2030 (all capex, not only AI); its name is artificial intelligence", None,
  [("another", "a dim AI data hall; the camera glides along the racks", "x", ""), ("extraordinary", "$5.5 trillion counts up (FORECAST, ECB)", "f", "K", -.25),
   ("artificial", "the hall's lights come up: Artificial intelligence", "d", "K", -.05),
   ("constructing", "the camera cranes up over row after row of racks", "k", "KM", -.35), ("enormous", "the crane reveals racks rows deep, to the far wall", "d", "K", -.1)],
  "from 2026 on the calendar to the place the money goes", pace="illustration")
S("s02d", _cut("J0"), "insert", ED + " · an AI accelerator (generic)", ["three_kit"], "the dies and memory",
  "Semiconductor companies sell advanced processors: an accelerator opens to show its compute dies and memory", None,
  [("semiconductor", "an AI accelerator package, studio-lit; its heat spreader lifts away", "x", ""),
   ("advanced", "callout: two compute dies", "f", "", -.1), ("processors", "callout: high-bandwidth memory", "f", "K", .2)],
  "inside the halls: what they are filled with", pace="illustration", insert="the processor is the product being sold; its parts need a close-up")
S("s02e", _cut("K0"), "medium", ED + " · a fictional investing app; the industries", ["diegetic", "kinetic-type"], "the order, then the industries",
  "Investors are betting that AI will transform nearly every industry: an expectation, not a result", None,
  [("investors", "a phone: a fictional AI fund order", "x", ""), ("betting", "Confirm order: Order placed", "f", "K", .1), ("future", "THE BET: AI transforms nearly every industry", "f", "K", -.1),
   ("transform", "a pulse leaves an AI chip along a circuit; each industry comes alive as it arrives: a scan finds a spot, a robot arm works a line, a drone greens a field…", "g", "K", -.15)], "from the hardware to the money betting on it", pace="illustration")
S("s02f", _cut("L0"), "chart", ED + " · ECB data; illustrative chips", ["standalone-chart", "diagram"], "a chip at work against the six-year clock",
  "Beneath the $5.5 trillion boom: an AI chip's economic usefulness is estimated at about 1–3 years, while most hyperscalers now depreciate servers over 6 years (ECB); the chip still runs after its edge fades", None,
  [("but", "$5.5 trillion, a line beneath it", "x", ""), ("beneath", "the frame moves down beneath the figure", "k", "KM", -.05),
   ("investment", "the clock starts: a chip at work, its output rising; both lives fill year by year", "g", "K", .2),
   ("boom", "a newer chip arrives; the first one's output thins and its die dims: outpaced, but still running", "g", "A", -.15),
   ("uncomfortable", "past year 3 the edge is gone while the cost stays on the books to year 6", "g", "K", -.1)], "'beneath', as a move down under the headline figure", pace="illustration")
S("s02g", _cut("M0"), "wide", ED + " · split screen", ["diagram", "standalone-chart"], "the two panels",
  "The question: building the next great economic revolution, or repeating one of the most expensive financial mistakes?", None,
  [("is", "an AI campus at work: power pulses in, cooling vapour rises", "x", ""), ("building", "a crane lowers the roof onto a new hall; it powers up", "g", "KA", -.2),
   ("repeating", "the 2000 panel slides in beside it", "g", "K", -.35), ("expensive", "the Nasdaq line falls: −77.9%", "g", "K")], "the two answers side by side", pace="illustration")
S("s02h", _cut("N0"), "diagram", ED + " · the calendar; a 1990s screen", ["kinetic-type", "diegetic"], "the counter, then the dial-up dialog",
  "To answer it we go back to when the internet was new: 1995, when 9% of Americans used it", None,
  [("to", "the timeline at 2026", "x", ""), ("travel", "the counter runs back to 1995", "g", "K", -.1), ("time", "a 1990s dial-up dialog: Dialing…", "f", "", .25),
   ("new", "Connected at 28,800 bps · 1995: 9% online", "f", "K", -.1)], "follow the calendar back", pace="illustration")
# ── q03 · the internet reaches homes and businesses (built: act1.py, editorial direction) ─────────────────────────
S("s03a", _a1("s03a"), "medium", ED + " · an illustrative computer", ["diegetic", "kinetic-type"], "the screen: a lab terminal becomes a home desktop",
  "In the early 1990s the internet was a specialists' network; by the mid-1990s ordinary people used it at home", None,
  [("during", "a beige computer in a cold lab: research-network commands type out line by line (RECREATION)", "x", ""),
   ("specialized", "a map of labs and universities: each link draws node to node, a packet runs along it", "g", "K", -.15),
   ("ordinary", "the screen wipes to a home desktop and browser; the room warms into a living room", "f", "K", -.2),
   ("could", "a pointer moves to a link and clicks it", "f", "", -.3)],
  "from 2026 back to the 1990s through a 1990s screen", pace="illustration")
S("s03b", _a1("s03b"), "diagram", ED + " · a fictional web shop; an illustrative globe", ["diegetic", "map"], "the web shop and the turning globe",
  "A business could reach customers around the world without a single shop, and information crossed the world almost at once", None,
  [("for", "a fictional 1990s web shop beside a turning globe", "x", ""), ("customers", "order arcs fly to the shop from cities around the world; its order count climbs", "g", "K", -.1),
   ("store", "a struck-through shopfront: no shop on any street", "f", "K", -.3), ("information", "pulses race out to every city in a blink", "g", "K", .1)],
  "from one home computer to everyone it could now reach", pace="illustration")
S("s03c", _a1("s03c"), "diagram", ED + " · fictional shops; a fictional plan", ["diagram"], "the high street, then the whiteboard plan",
  "Whole industries looked open to disruption, and entrepreneurs saw an enormous opportunity", None,
  [("entire", "a high street: books, travel agent, records, bank, classifieds", "x", ""), ("industries", "the shops rise into place one by one", "g", "", -.2),
   ("vulnerable", "a browser window sweeps along the street; each shop it passes tilts and greys", "g", "K", -.35),
   ("entrepreneurs", "a garage desk: www.yourstore.com is typed onto the board", "p", "K", .1),
   ("recognised", "a red marker underlines it", "p", "", .05),
   ("enormous", "a growth arrow draws itself up the board: sell to everyone, everywhere", "g", "K", -.3)],
  "from the businesses at risk to the people who saw the gap", pace="illustration")
S("s03d", _a1("s03d"), "diagram", ED + " · four fictional 1990s sites", ["diegetic"], "four screens, each doing its job",
  "Online shopping, advertising, banking and communication promised to change how economies worked", None,
  [("online", "four 1990s browser windows open one by one (RECREATION)", "x", ""), ("shopping", "a shop page: Add to cart, Cart: 1 item", "f", "K", -.35),
   ("advertising", "a news page: the banner ad rotates, ad views count up", "f", "K", -.35), ("banking", "a bank page: $200 moves from checking to savings, Done", "f", "K", -.35),
   ("communication", "a mail window: the envelope flies off, delivered in seconds", "f", "K", -.35),
   ("change", "the windows draw apart around a hub; links draw to each", "g", "", -.25), ("economies", "packets travel between the four screens through the hub", "g", "K", .1)],
  "the opportunity, shown as four working screens", pace="illustration")
S("s03e", _a1("s03e"), "diagram", ED + " · five fictional .com companies", ["diagram"], "coins pouring into five towers",
  "Investors wanted in: money poured into internet companies faster and faster", None,
  [("investors", "investors on the left; five .com companies' cash towers begin to fill", "x", ""), ("wanted", "the towers fill a little", "g", "", .25),
   ("money", "coins stream from the investors into the towers; the towers rise", "g", "K", -.2),
   ("remarkable", "the coin stream speeds up to a flood", "g", "K", -.35)], "from what the companies did to who paid for them", pace="illustration")
# ── q04 · a business that loses money per order (built: act1.py) ─────────────────────────────────────────────────
S("s04a", _a1("s04a"), "insert", ED + " · a fictional analyst's report", ["diegetic"], "the report, re-marked",
  "Investors stopped valuing companies on profits and started valuing them on potential", None,
  [("but", "a 1999 equity research report on a fictional grocer lands on the desk (RECREATION)", "x", ""),
   ("unusual", "its figures print line by line: a $58 million loss", "p", "H", -.1),
   ("instead", "the old yardstick prints, price ÷ earnings: not meaningful; a highlighter sweeps across it", "p", "", -.1), ("profits", "the loss is ringed in red", "p", "K", -.15),
   ("investors", "a red pen strikes the earnings method out", "p", "A", -.1),
   ("increasingly", "handwritten in blue, line by line: value per customer $1,800 × 1.2 million customers", "p", "", 0),
   ("potential", "= $2.2 billion: the new yardstick", "p", "K", -.25)],
  "a new measuring stick, written over the old one", pace="illustration",
  insert="the change of method is clearest as a real-looking document being re-marked")
S("s04b", _a1("s04b"), "diagram", ED + " · a fictional investor dashboard", ["diegetic"], "three green tiles and a red one",
  "Visitors, users and market share became the measures of success, even while the company lost money", None,
  [("website", "a fictional company's investor dashboard, 1999", "x", ""), ("website", "visitors stream into the site; visitors per month climbs", "f", "K", -.1),
   ("user", "a crowd of users fills person by person; the count climbs", "f", "K", -.3),
   ("market", "the market-share wedge grows 8% → 31%; the three green figures glow", "g", "K", -.3),
   ("even", "the net income card: cash drains out of the safe as net income sinks to −$58M", "f", "K", -.2)],
  "the measures investors watched, side by side with the one they ignored", pace="illustration")
S("s04c", _a1("s04c"), "diagram", ED + " · a fictional plan board", ["diagram"], "the PROFIT note moving right",
  "Profit could come later; expansion came first", None,
  [("many", "a plan board, 1999 → 2003; a green PROFIT note is pinned on 2000", "x", ""), ("believed", "the pin comes out; a dotted path draws ahead and PROFIT travels along it to 2001", "p", "K", .1), ("later", "the path extends; PROFIT moves on to 2002", "p", "K", -.1),
   ("immediate", "yellow EXPAND notes are slapped on, one after another", "p", "K", -.3), ("expansion", "PROFIT is pushed off the edge of the board", "p", "K", .25)],
  "the plan board makes 'later' a physical move", pace="illustration")
S("s04d", _a1("s04d"), "diagram", ED + " · one order, followed", ["diagram"], "the carton passing three costs",
  f"One order: a ${ORDER_SALE} sale that costs ${ORDER_COST} to deliver, so each order loses $5", None,
  [("imagine", "an empty belt, a till and a customer", "x", ""), ("launching", "a fictional web store opens; OPEN; its products, the till and the customer appear", "f", "K", -.15),
   ("loses", "coins leak out of the till", "g", "K", -.1), ("order", "Order is pressed; a carton is packed", "p", "K", -.2),
   ("$20", "a $20 note travels from the customer to the till; the till and the ledger count +$20", "g", "K", -.25),
   ("costs", "the carton passes the goods, the warehouse and delivery; coins fly from the till to each as the ledger counts to $25", "g", "K", -.2),
   ("deliver", "per order: −$5, in red; the carton leaves", "f", "K", -.1)], "close in on one order", pace="illustration")
S("s04e", _a1("s04e"), "diagram", ED + " · fictional figures", ["diagram"], "the coin pile shrinking",
  "Normally investors would ask whether a business losing money on every order could survive", None,
  [("under", "orders tick up; the cash pile loses a coin with each batch", "x", ""), ("question", "a note: 'When does the money run out?'", "p", "K", -.3),
   ("survive", "the cash figure turns red as it nears zero", "f", "K", -.35)], "from one order to thousands of them", pace="illustration")
S("s04f", _a1("s04f"), "diagram", ED + " · fictional figures", ["standalone-chart"], "three bars growing together",
  "During the boom, growth attracted investment: more orders meant bigger losses and yet a higher price", None,
  [("but", "three empty bars: orders, losses, valuation", "x", ""), ("boom", "a small start: 10,000 orders, −$50K, $50M", "g", "K", -.25),
   ("expansion", "orders grow to 100,000; the losses follow to −$500K", "g", "K", -.1),
   ("investment", "investors' coins travel into the company", "g", "K", -.25), ("valuation", "the valuation rises to $200M", "g", "K", -.2),
   ("higher", "and higher: $400M", "g", "", -.3), ("more", "more orders: 1,000,000", "g", "K", -.1),
   ("losses", "bigger losses: −$5M", "g", "K", -.3), ("price", "a higher price: $2.0B", "g", "K", -.35)],
  "the mechanism behind the boom, in three linked bars", pace="mechanism")
S("s04g", _a1("s04g"), "chart", ED + " · two hypothetical companies", ["standalone-chart"], "cost per order splitting into two futures",
  "The bet was that size would cut costs below the price: sometimes reasonable, sometimes only speculation", None,
  [("the", "cost per order traced at $25, above a $20 price", "x", ""), ("expectation", "the expectation: costs fall with scale", "f", "K", .1),
   ("once", "as the company grows (orders counting along the size axis) the dashed expectation draws downward", "g", "K", -.1),
   ("profits", "the zone below $20 fills: profit on each order", "g", "K", -.2),
   ("sometimes", "the fork is marked", "g", "", 0), ("reasonable", "the green future is drawn through $20", "g", "K", -.25),
   ("speculation", "the red future crawls along at $25: it never did", "g", "K", 0)], "the expectation drawn as a path, then tested", pace="mechanism")
S("s04h", _a1("s04h"), "chart", ED + " · two hypothetical companies", ["standalone-chart"], "two price lines becoming one",
  "As prices kept rising, the sound companies and the speculative ones became hard to tell apart", None,
  [("and", "two share prices are traced, each marker carrying its price", "x", ""), ("stock", "company A · costs falling; company B · costs never falling", "f", "K", -.1),
   ("distinguishing", "the two labels slide together and blur away", "g", "K", -.1), ("difficult", "one gold line: which is which?", "g", "K", -.35)],
  "the two futures from the last shot, now as share prices", pace="illustration")
# ── q05 · fever pitch (built: act1.py) ───────────────────────────────────────────────────────────────────────────
S("s05a", _a1("s05a"), "diagram", ED + " · a calendar; fictional tickers", ["kinetic-type", "diagram"], "the calendar page and the gauge",
  "By the start of 2000, enthusiasm for internet companies was at fever pitch", None,
  [("by", "31 December 1999 on a calendar; a ticker tape of green .com prices runs", "x", ""), ("2000", "the page flips to 1 January 2000", "p", "K", -.25),
   ("enthusiasm", "an enthusiasm gauge climbs; the tape speeds up", "g", "K", -.1), ("fever", "the gauge hits FEVER PITCH", "g", "K", -.25)],
  "the calendar carries us to 2000", pace="transition")
S("s05b", _a1("s05b"), "chart", ED + " · Nasdaq data", ["standalone-chart"], "the 1999 line and the +85.6% counter",
  f"The Nasdaq Composite, heavy in technology stocks, rose 85.6% in 1999 (daily closes {F['nasdaq_1998'].fmt()} → {F['nasdaq_1999'].fmt()})", None,
  [("the", "Daily closing values, Nasdaq", "x", ""), ("nasdaq", "the chart builds gridline by gridline; 2,192.69 on 31 Dec 1998 is set down", "g", "K", -.2),
   ("heavily", "a tag writes on: an index heavily weighted toward technology stocks", "f", "K", -.05),
   ("climbed", "the real daily line is traced through 1999, its date riding the tip; the bracket and the percentage grow with it", "g", "K", -.2),
   ("alone", "4,069.31 on 31 Dec 1999: +85.6%", "g", "K", .05)],
  "from the gauge to the real number behind it", pace="illustration")
S("s05c", _a1("s05c"), "diagram", ED + " · a fictional company", ["diagram"], "the cash tank",
  "Beneath the rising prices, many companies spent more than they earned and lived on investors' money", None,
  [("but", "a fictional company's cash tank; its share price ticks up in the corner", "x", ""), ("rising", "BENEATH THE RISING PRICES: the share price keeps climbing", "f", "K", -.2),
   ("struggling", "the tank level is low and falling", "g", "K", -.3), ("advertising", "the advertising pipe opens; cash flows out", "g", "K", -.2),
   ("employees", "the payroll pipe opens", "g", "K", -.2), ("infrastructure", "the infrastructure pipe opens; the tank drains", "g", "K", -.2),
   ("revenue", "revenue arrives as a thin trickle", "g", "K", -.2), ("investors", "the investor valve opens; a gold stream refills the tank", "g", "K", -.3)],
  "under the share price, the mechanism that kept it alive", pace="mechanism")
# ── q06 · the crash (built: act1.py) ─────────────────────────────────────────────────────────────────────────────
S("s06a", _a1("s06a"), "chart", ED + " · Nasdaq data", ["standalone-chart"], "the line to the peak, then the turn",
  f"Confidence went; investors worried about valuations and profits; prices fell from the 10 March 2000 peak ({F['nasdaq_peak'].fmt()})", None,
  [("then", "the Nasdaq daily line is traced from November 1999, its value riding the tip", "x", ""),
   ("confidence", "a halo of confidence swells as the line climbs", "g", "K", 0),
   ("disappear", "the peak lands (5,048.62, 10 March 2000); the halo shrinks away", "g", "K", -.3),
   ("investors", "a note arrives", "p", "", -.2), ("worry", "a doubt is written on it: 'Is it really worth 200 times sales?'", "p", "K", -.1),
   ("profitability", "a second note: 'When will it ever make a profit?'", "p", "K", -.2),
   ("stock", "the fall is traced from the peak in red, its value riding down", "g", "K", -.2)], "from the money going in to confidence going out", pace="illustration")
S("s06b", _a1("s06b"), "diagram", ED + " · a fictional company", ["diagram"], "the tank running dry",
  "Without fresh capital, companies that lived on investors' money could not keep running", None,
  [("for", "the cash tank again, full, with the investor stream still running", "x", ""), ("declining", "the investor valve closes; the gold stream stops", "g", "K"),
   ("existential", "months of cash left counts down, turning red", "f", "K", -.2),    ("operations", "the outflows stop: OUT OF CASH", "g", "K", -.35)], "the same tank, with its lifeline cut", pace="mechanism")
S("s06c", _a1("s06c"), "diagram", ED + " · illustrative office, staff and account", ["diagram"], "three panels",
  "Companies shut, employees lost their jobs, investors' savings vanished", None,
  [("companies", "an office building, every window lit", "x", ""), ("shutting", "its lights go out window by window; CLOSED", "g", "K", -.3),
   ("employees", "staff walk out carrying boxes", "g", "K", -.2), ("savings", "a brokerage statement counts down from $48,200 and blurs away: savings gone", "f", "K", -.3)], "the consequences of the empty tank", pace="illustration")
S("s06d", _a1("s06d"), "chart", ED + " · Nasdaq data", ["standalone-chart"], "the drawdown filling down",
  f"From the March 2000 peak to the 2002 bottom the Nasdaq lost about 78% (daily closes {F['nasdaq_peak'].fmt()} → {F['nasdaq_low'].fmt()})", None,
  [("between", "a chart: 0% at the 10 March 2000 peak", "x", ""), ("peak", "the gap below the peak fills in day by day as a date ticker runs", "g", "K", .25),
   ("2002", "the low is marked: 9 Oct 2002", "g", "K", .25),
   ("nasdaq", "an arrow grows down from the peak level, its percentage counting to −77.9%", "g", "K", -.1),
   ("value", "the index level counts down: 5,048.62 → 1,114.11", "g", "K", -.35)], "the fall, measured from the top", pace="illustration")
S("s06e", _a1("s06e"), "diagram", ED + " · Nasdaq data; illustrative notes", ["diagram", "standalone-chart"], "100 notes and the index path",
  f"$10,000 invested at the peak in an index tracker would have fallen to about ${STAKE_LEFT:,} (index level only, no dividends or fees)", None,
  [("imagine", "IMAGINE: $10,000 near the peak", "x", ""), ("$10,000", "100 $100 notes are dealt in as the sum counts to $10,000", "p", "K", -.3),
   ("peak", "the index peak is marked: 5,048.62", "g", "K", -.2), ("portfolio", "a portfolio outline draws around the notes", "g", "K", -.2),
   ("tracked", "it is linked to the index", "g", "", -.1),
   ("ignoring", "+ dividends, − fees: named", "f", "K", -.1), ("dividends", "dividends struck out", "f", "", -.05), ("fees", "fees struck out", "f", "", -.1),
   ("investment", "the index path is traced from the peak; the value counts down and the notes fade with it", "g", "K", -.1),
   ("$2,200", "about $2,200 left", "f", "K", .25)],
  "from the index to one person's money", pace="illustration")
# ── q07 · the internet kept growing (built: act1.py) ─────────────────────────────────────────────────────────────
S("s07a", _a1("s07a"), "chart", ED + " · World Bank and Nasdaq data", ["standalone-chart"], "ten people and the falling index",
  f"After the crash the internet kept growing: US use went from {F['net_2000'].fmt()} (2000) to {F['net_2002'].fmt()} (2002) while the Nasdaq hit its low", None,
  [("yet", "AFTER THE CRASH: the Nasdaq traced from January 2000, its value riding the tip", "x", ""),
   ("crash", "the trace reaches the crash of 2000–01", "g", "K", -.1),
   ("internet", "ten figures brighten", "g", "", -.2), ("growing", "a green arrow grows upward: still growing", "g", "K", -.35),
   ("2000", "the year 2000 lights", "f", "", -.1), ("four", "the figures fill one by one to 4.3 of 10, counting to 43%", "g", "K", -.35),
   ("used", "the filled figures light up", "f", "", 0),
   ("2002", "the year counts to 2002; the index is traced down as the figures keep filling", "g", "K", -.2),
   ("lowest", "its lowest close: 1,114.11, 9 Oct 2002", "g", "K", .15), ("six", "5.9 of 10 figures filled: 59%", "g", "K", .1)], "the two lines from the opening, now side by side", pace="illustration")
S("s07b", _a1("s07b"), "chart", ED + " · Census data", ["standalone-chart"], "five rising bars and the crash band",
  "Online shopping kept growing: US retail e-commerce sales rose from $27.2 billion (2000) to $70.3 billion (2004)", None,
  [("online", "bars grow year by year, their values counting: US retail e-commerce sales", "x", ""), ("growing", "2004: $70.3B", "g", "K", .1),
   ("built", "an arrow climbs from 2000 to 2004, counting ×1.0 → ×2.6", "g", "K", -.1),
   ("technologies", "in four years", "f", "", .1),
   ("once", "the years the Nasdaq fell 78% sweep in, the real index falling inside: sales grew straight through them", "g", "K", -.25)],
  "from people online to what they bought", pace="illustration")
S("s07c", _a1("s07c"), "chart", ED + " · World Bank and Nasdaq data", ["standalone-chart", "diagram"], "the two panels; the bubble popping",
  "The internet was real; the unrealistic financial expectations were the illusion, and that distinction is the lens for AI", None,
  [("the", "THE TECHNOLOGY: US internet use draws 1995 → 2003", "x", ""), ("illusion", "real, and still growing: the line strengthens", "g", "K", -.1),
   ("unrealistic", "THE EXPECTATIONS: the Nasdaq's rise and fall is traced", "g", "K", -.2), ("expectations", "a gold bubble swells around the peak", "g", "K"),
   ("surrounding", "fictional .com names float up inside it", "g", "", -.1),
   ("were", "the bubble bursts; the names fall away; the index line dims", "g", "K", -.05), ("distinction", "a divider draws between the two panels", "g", "K", -.2),
   ("essential", "the technology side is framed", "g", "", -.2), ("understanding", "the expectations side is framed", "g", "", -.2),
   ("artificial", "AI today: how real is the technology? how realistic are the expectations?", "f", "K", -.1)],
  "the lesson, set up as the question for AI", pace="illustration")
# ── q08 · one request, followed down (built: act2.py, editorial direction 2026-12-04) ─────────────────────────────
S("s08a", _a2("s08a"), "diagram", ED + " · an illustrative prompt box", ["kinetic-type", "diagram"], "a prompt box and the lights spreading from it",
  "Around 2022 an AI boom began: generative AI spread widely", None,
  [("boom", "a prompt box types a request; a first light answers", "x", ""), ("accelerated", "lights spread outward from it across the frame", "g", "K", -.2),
   ("generative", "the spread accelerates: hundreds of points light", "g", "K", -.2), ("widely", "a ring closes around the whole field", "g", "K", -.2)],
  "from the 2000 lesson to the new boom", pace="illustration")
S("s08b", _a2("s08b"), "diagram", ED + " · four illustrative tasks; a fictional business", ["diegetic", "diagram"], "four task cards doing their job; a business cost bar",
  "Anyone can ask it to write, code, draw or help; businesses use it to cut costs and create services", None,
  [("ask", "a prompt card opens", "x", ""), ("write", "a letter types itself", "f", "K", -.2), ("code", "code types itself", "f", "K", -.2),
   ("draw", "a drawing draws itself", "g", "K", -.2), ("help", "a checklist ticks", "f", "K", -.2), ("businesses", "a business panel slides in", "g", "K", -.2),
   ("cut", "a cost bar shrinks from 20 minutes to 2", "g", "K", -.2), ("create", "a NEW SERVICE card is stamped", "g", "K", -.2)],
  "what it does for people, then for businesses", pace="illustration")
S("s08c", _a2("s08c"), "diagram", ED + " · an illustrative campus", ["diagram"], "a cable from the prompt down to growing halls",
  "Behind the software lies a vast physical system", None,
  [("requires", "a cable leaves the prompt and goes underground", "g", "K", -.2), ("behind", "it runs under the ground line", "g", "", -.2),
   ("advanced", "isometric halls grow on its path", "g", "K", -.2), ("vast", "more halls; their lights come on", "g", "K", -.2)],
  "follow the request out of the screen", pace="mechanism")
S("s08d", _a2("s08d"), "diagram", ED + " · an illustrative processor", ["diagram"], "a processor with its cores lit",
  "Specialized processors perform enormous numbers of calculations", None,
  [("specialized", "an isometric chip assembles; 16 cores", "g", "K", -.2), ("perform", "pulses run from the cores into a number matrix", "g", "K", -.2),
   ("enormous", "a counter runs up", "g", "K", -.2)], "inside one hall, one chip", pace="illustration")
S("s08e", _a2("s08e"), "diagram", ED + " · an illustrative data hall; energy figures illustrative", ["diagram"], "the hall: racks, heat, cooling loop, power line",
  "Servers sit in data centres; cooling stops them overheating; power networks keep them running", None,
  [("servers", "racks grow row by row; LEDs light", "g", "K", -.2), ("data", "the hall completes", "g", "", -.2), ("cooling", "heat glows; the chip gauge climbs", "g", "K", -.2),
   ("prevent", "a chiller starts; drops travel the cooling loop", "g", "K", -.2), ("electricity", "pylons rise; the wire draws", "g", "K", -.2),
   ("energy", "bolts travel the wire into the hall", "g", "K", -.2), ("keep", "the meter counts up", "g", "K", -.2)],
  "from one chip to the whole building", pace="mechanism")
# ── q09 · the bill, and the forecast (built: act2.py) ────────────────────────────────────────────────────────────
S("s09a", _a2("s09a"), "diagram", ED + " · an illustrative site", ["diagram"], "capital arriving and a site rising",
  "Building this takes substantial investment", None,
  [("building", "money bundles flow into a site", "g", "K", -.2), ("requires", "cranes rise", "g", "", -.2), ("substantial", "halls grow under them", "g", "K", -.2)],
  "the hall needs paying for", pace="illustration")
S("s09b", _a2("s09b"), "chart", ED + " · ECB FSR Nov 2026 (broker estimates)", ["diegetic", "standalone-chart"], "the ECB passage, seven name plates, the $5.5T outline tower",
  "The ECB cites estimates that seven US big tech firms' cumulative capital spending could reach about $5.5T by 2030", None,
  [("november", "the ECB source card", "x", ""), ("european", "its passage; a highlight sweeps the quoted line", "f", "K", -.2),
   ("cumulative", "capital spending defined", "f", "K", -.2), ("seven", "seven equal name plates, each on its word", "g", "K", -.2),
   ("could", "a bracket gathers them; an arrow grows", "g", "", -.2), ("approximately", "an outline tower grows, counting", "g", "K", -.2),
   ("trillion", "$5.5T · FORECAST", "g", "K", -.2)], "from the building to the bill", pace="mechanism")
S("s09c", _a2("s09c"), "diagram", ED + " · how a forecast is made", ["diegetic", "diagram"], "the FORECAST stamp, a receipt NOT YET SPENT, the range",
  "It is a forecast, not money spent; estimates vary and include all capital spending, not only AI", None,
  [("forecast", "FORECAST stamped", "g", "K", -.2), ("analysts", "analyst notes", "f", "", -.2), ("not", "a receipt stamped NOT YET SPENT", "g", "K", -.2),
   ("vary", "a range band widens", "g", "K", -.2), ("include", "tiles split AI from other spending", "g", "K", -.2), ("only", "the estimate does not separate the two", "f", "K", -.2)],
  "reading the number correctly", pace="diagram")
S("s09d", _a2("s09d"), "diagram", ED + " · illustrative", ["diagram"], "a ruler climbing beside a small campus",
  "Even so, it shows the sheer scale", None, [("even", "a small campus", "x", ""), ("shows", "a ruler climbs $1T…$5T", "g", "K", -.2), ("scale", "it towers over the campus", "g", "K", -.2)],
  "scale made physical", pace="illustration")
S("s09e", _a2("s09e"), "diagram", ED + " · illustrative", ["diagram"], "coins into a site today, an arrow to tomorrow's outline",
  "Companies spend today expecting AI services to generate value tomorrow", None,
  [("companies", "coins flow into a site: today", "g", "K", -.2), ("expect", "an arrow grows to the future", "g", "K", -.2), ("generate", "an outline of tomorrow's value", "g", "K", -.2),
   ("tomorrow", "TOMORROW · expected", "f", "", -.2)], "spending now for value later", pace="illustration")
S("s09f", _a2("s09f"), "diagram", ED + " · illustrative", ["diagram"], "two gauges: money spent and profitable returns",
  "Spending money and earning profitable returns are different things", None,
  [("spending", "the spending gauge fills", "g", "K", -.2), ("earning", "the returns gauge stays low", "g", "K", -.2), ("different", "≠", "g", "K", -.2)],
  "the question the act turns on", pace="illustration")
# ── q10 · a simplified economy (built: act2.py) ──────────────────────────────────────────────────────────────────
S("s10a", _a2("s10a"), "diagram", ED + " · a simplified model; fictional companies", ["diagram"], "a blueprint ground with four empty plots",
  "To understand the risks, imagine a simplified economy", None,
  [("understand", "a blueprint grid draws", "g", "", -.2), ("imagine", "four plots mark out", "g", "K", -.2), ("economy", "a question mark over them", "g", "", -.2)],
  "the model is built in front of us", pace="illustration")
S("s10b", _a2("s10b"), "diagram", ED + " · a simplified model; fictional companies", ["diagram"], "four stations: chips, cloud, AI developer, customers, with flows between",
  "Chip maker → cloud provider → AI developer → businesses and customers, each paying the one before", None,
  [("semiconductor", "the chip fab grows", "g", "K", -.2), ("chips", "chips travel to the next plot", "g", "K", -.2), ("cloud", "the cloud station grows; coins pay back", "g", "K", -.2),
   ("installs", "racks in the hall", "g", "", -.2), ("developer", "the developer station grows", "g", "K", -.2), ("rents", "computing pulses flow; coins back", "g", "K", -.2),
   ("train", "the model glyph lights", "g", "", -.2), ("businesses", "the town grows", "g", "K", -.2), ("pay", "services out, coins in", "g", "K", -.2)],
  "a chain, link by link", pace="mechanism")
S("s10c", _a2("s10c"), "diagram", ED + " · a simplified model", ["diagram"], "revenue meters; one green coin followed from outside; blue funding gauges",
  "Money supports every company's revenue, but only final customers bring new money from outside; investors and lenders bring funding, not sales", None,
  [("money", "revenue meters rise on each station", "g", "K", -.2), ("every", "each meter fills", "g", "", -.2), ("only", "green coins enter only from outside", "g", "K", -.2),
   ("new", "one green coin is followed through the whole chain", "g", "K", -.2), ("investors", "blue bundles fill funding gauges", "g", "K", -.2),
   ("funding", "funding, not sales", "f", "K", -.2)], "where the money really comes from", pace="mechanism")
S("s10d", _a2("s10d"), "diagram", ED + " · a simplified model", ["diagram"], "the chain growing busier and the meters rising",
  "When demand grows, the whole chain benefits, and investors anticipate higher future profits", None,
  [("demand", "more houses and people", "g", "K", -.2), ("entire", "flows thicken along the chain", "g", "K", -.2), ("chip", "the chip meter rises", "g", "K", -.2),
   ("cloud", "the cloud meter rises", "g", "K", -.2), ("ai", "the developer meter rises", "g", "K", -.2), ("investors", "a dashed arrow: expected future profits", "g", "K", -.2)],
  "the good case first", pace="mechanism")
# ── q11 · the marked billion (built: act2.py, hero H3 in the editorial direction) ────────────────────────────────
S("s11a", _a2("s11a"), "diagram", ED + " · a simplified model; fictional companies", ["diagram"], "the row folding into a triangle",
  "But companies in the system can finance one another", None,
  [("businesses", "the row moves into a triangle; the town fades", "g", "K", -.2), ("finance", "loop arrows draw between them", "g", "K", -.2)],
  "the chain closes on itself", pace="diagram")
S("s11b", _a2("s11b"), "diagram", ED + " · a simplified model", ["diagram", "diegetic"], "the marked $1B travelling to the developer; a certificate back",
  "The chip maker invests $1B in the developer for shares: an investment, not a sale", None,
  [("imagine", "the three ledgers open", "f", "", -.2), ("investing", "the marked $1B travels to the developer", "g", "K", -.2), ("developer", "its ledger counts to $1B", "g", "K", -.2),
   ("exchange", "a share certificate travels back", "g", "K", -.2), ("investment", "the fab books investment in shares", "f", "K", -.2), ("sale", "revenue $0 ringed: not a sale", "f", "K", -.2)],
  "follow the marked money", pace="mechanism")
S("s11c", _a2("s11c"), "diagram", ED + " · a simplified model", ["diagram", "diegetic"], "part of the $1B to the cloud, then to the chip maker",
  "The developer spends part on computing; the cloud provider buys chips from the original chip maker", None,
  [("uses", "part of the money travels to the cloud", "g", "K", -.2), ("purchase", "computing flows back; the cloud books a sale", "g", "K", -.2),
   ("provider", "the part travels on to the chip maker", "g", "K", -.2), ("chips", "chips travel to the cloud", "g", "K", -.2)],
  "round the loop", pace="mechanism")
S("s11d", _a2("s11d"), "diagram", ED + " · a simplified model", ["diagram", "diegetic"], "GENUINE REVENUE, and where it began",
  "Each sale is genuine revenue, yet part of the payment began as the chip maker's own investment", None,
  [("genuine", "GENUINE REVENUE stamped", "g", "K", -.2), ("part", "the part at the fab grows", "g", "K", -.2), ("began", "a tracer runs back round the loop", "g", "K", -.2),
   ("own", "began as the chip maker's own $1B", "f", "K", -.2), ("benefit", "all three glow", "g", "K", -.2)], "the twist: follow the money back to where it began", pace="mechanism")
S("s11e", _a2("s11e"), "diagram", ED + " · a simplified model", ["diagram"], "a balance: customers' money against financed money",
  "Analysts ask how much demand comes from paying customers and how much from financing within the industry", None,
  [("analysts", "a balance appears", "g", "", -.2), ("demand", "it starts to swing", "g", "K", -.2), ("paying", "green coins in one pan", "g", "K", -.2),
   ("financing", "marked money in the other", "g", "K", -.2), ("industry", "the beam hangs on the question", "g", "K", -.2)], "the analysts' question, weighed", pace="diagram")
S("s11f", _a2("s11f"), "diagram", ED + " · a simplified model; illustrative values", ["diagram", "diegetic"], "the developer cracking; two losses counted",
  "If the developer struggles, the chip maker loses twice: its investment and the orders it expected", None,
  [("struggles", "the developer dims and cracks", "g", "K", -.2), ("twice", "losses counter starts", "g", "K", -.2), ("investment", "shares $1B → $0.2B (illustrative)", "g", "K", -.2),
   ("orders", "expected orders fade", "g", "K", -.2)], "the risk, shown", pace="diagram")
# ── q12 · the real deals (built: act2.py) ────────────────────────────────────────────────────────────────────────
S("s12a", _a2("s12a"), "diagram", ED + " · ECB FSR Nov 2026", ["diegetic", "diagram"], "one chip maker; three equal stake lines",
  "The ECB notes Nvidia has taken stakes in its customers' world, including CoreWeave, OpenAI and Anthropic", None,
  [("european", "the ECB source card", "f", "K", -.2), ("nvidia", "the chip maker, named", "g", "K", -.2), ("stakes", "stakes (shares owned)", "f", "K", -.2),
   ("coreweave", "an arrow and certificate: CoreWeave", "g", "K", -.2), ("openai", "the same: OpenAI", "g", "K", -.2), ("anthropic", "the same: Anthropic", "g", "K", -.2)],
  "from the model to the real industry", pace="diagram")
S("s12b", _a2("s12b"), "chart", ED + " · IMF GFSR Oct 2026", ["diegetic", "standalone-chart"], "14 deal cards; three columns to scale",
  "The IMF counted 14 deals since 2023: ~$300B of shares, ~$650B of borrowing, for ~$1.4T of promised purchases", None,
  [("october", "the IMF source card", "f", "K", -.2), ("counted", "the deal counter", "f", "", -.2), ("14", "14 deal cards dealt", "g", "K", -.2),
   ("investment", "the share column grows to $300B", "g", "K", -.2), ("borrowing", "the borrowing column grows from the lenders' edge to $650B", "g", "K", -.2),
   ("exchange", "in exchange for", "g", "", -.2), ("trillion", "the $1.4T outline grows", "g", "K", -.2), ("promised", "promised future purchases", "f", "K", -.2)],
  "the scale of the loops", pace="mechanism")
S("s12c", _a2("s12c"), "diagram", ED + " · illustration of the accounting", ["diagram"], "NOT REVENUE YET; deliveries, then revenue, then cash",
  "Promises are not revenue: revenue is earned on delivery; cash arrives when buyers pay", None,
  [("not", "NOT REVENUE YET stamped", "g", "K", -.2), ("delivered", "deliveries leave; revenue meter rises", "g", "K", -.2),
   ("cash", "cash meter waits", "g", "", -.2), ("pay", "coins arrive; cash rises", "g", "K", -.2)], "how the promise becomes money", pace="diagram")
# ── q13 · it has gone wrong before (built: act2.py) ──────────────────────────────────────────────────────────────
S("s13a", _a2("s13a"), "diagram", ED + " · a simplified model", ["diagram"], "a magnifier over the loop; a partnership product",
  "Such arrangements are not automatically fraud; partnerships can develop useful technology", None,
  [("arrangements", "a magnifier passes over the loop", "g", "", -.2), ("fraud", "the card answers: not by itself", "f", "K", -.2),
   ("partnerships", "a link draws between two stations; a product appears", "g", "K", -.2)],
  "fairness before the precedent", pace="diagram")
S("s13b", _a2("s13b"), "diagram", ED + " · illustration", ["diagram"], "a supplier lending to its customers; the year rolling back",
  "Supplier financing has gone badly wrong before", None,
  [("supplier", "a supplier lends money and ships equipment to its customers", "g", "K", -.2),
   ("badly", "the year rolls back 2026 → 2000; the frame warms to the archive tone", "g", "K", -.2)], "back to 2000", pace="transition")
S("s13c", _a2("s13c"), "diagram", ED + " · Lucent Annual Report 2002", ["diegetic", "diagram"], "Lucent lending to customers; the $8.1B bar",
  "Lucent financed customers, including start-ups, sometimes as a condition of winning contracts: $8.1B committed by Sep 2000", None,
  [("equipment", "Lucent's station", "g", "K", -.2), ("financed", "loans and equipment flow to four customers; the start-ups light", "g", "K", -.2),
   ("condition", "a contract ticks: financing included", "f", "K", -.2), ("committed", "the commitments bar grows, counting to $8.1B", "g", "K", -.2)], "the precedent, sourced", pace="mechanism")
S("s13d", _a2("s13d"), "diagram", ED + " · Lucent Annual Report 2002", ["diegetic", "diagram"], "customers going dark; Winstar bankrupt; charges added",
  "Telecom collapsed; customers such as Winstar went bankrupt; Lucent took about $2.6B in charges", None,
  [("collapsed", "customers go dark one by one", "g", "K", -.2), ("winstar", "Winstar named", "f", "K", -.2), ("bankrupt", "BANKRUPT · Chapter 11", "g", "K", -.2),
   ("took", "$1.8B FY2001 stamped", "g", "K", -.2), ("about", "$765M FY2002 stamped", "g", "K", -.2), ("billion", "the total counts to ≈ $2.6B", "g", "K", -.2)],
  "how it ended", pace="diagram")
S("s13e", _a2("s13e"), "diagram", ED + " · illustration", ["diagram"], "the chain on a deck; a green pillar of outside value",
  "In the end the chain must generate enough external value to support the money invested", None,
  [("end", "the chain on one deck", "g", "", -.2), ("investment", "invested money stacks on it", "g", "K", -.2),
   ("generate", "a green pillar rises from the ground", "g", "K", -.2), ("external", "external economic value", "f", "K", -.2)], "the condition", pace="diagram")
S("s13f", _a2("s13f"), "diagram", ED + " · illustration", ["diagram"], "the pillar shrinking; dashed expectations; one giving way",
  "Otherwise the system depends on expectations, and expectations can change quickly", None,
  [("system", "the green pillar shrinks", "g", "K", -.2), ("dependent", "dashed pillars of expectation rise", "g", "K", -.2), ("expectations", "expectations about the future", "f", "K", -.2),
   ("change", "one flickers", "g", "", -.2), ("frighteningly", "it gives way; the deck tips", "g", "K", -.2)], "the end of the act", pace="diagram")
# ── q14 · financing the build (built: act3.py) ────────────────────────────────────────
S("s14a", _a3("s14a"), "diagram", ED + " · illustration", ["diagram"], "a site under construction; three money lines",
  "How the build is financed matters as much as how big it is", None,
  [("financed", "three money lines feed the site: cash, shares, borrowing", "g", "K", -.2)], "reveal on the narration: the act's question", pace="transition")
S("s14b", _a3("s14b"), "diagram", ED + " · illustration", ["diagram"], "a lit cash-flow bridge beside a fictional company",
  "$10B operating cash flow, $6B capital spending, $4B left: free cash flow (simplified)", None,
  [("$10", "the green bar rises to $10B", "g", "K", -.2), ("$6", "$6B drains to buildings, equipment, other", "g", "K", -.2), ("$4", "$4B left", "g", "K", -.2), ("free", "free cash flow named", "g", "K", -.2)], "reveal on the narration: the example", pace="mechanism")
S("s14c", _a3("s14c"), "diagram", ED + " · illustration", ["diagram"], "the capital bar through zero",
  "Spending rises to $14B with cash flow unchanged: free cash flow turns negative", None,
  [("$14", "capital spending grows to $14B", "g", "K", -.2), ("unchanged", "UNCHANGED tag", "g", "K", -.2), ("negative", "−$4B; NEGATIVE stamp", "g", "K", -.2)], "reveal on the narration: the turn", pace="diagram")
S("s14d", _a3("s14d"), "diagram", ED + " · illustration", ["diagram"], "four illustrated sources fill the gap",
  "The gap is covered by cash reserves, asset sales, new shares or borrowing", None,
  [("cash", "vault", "g", "K", -.2), ("sell", "SOLD office", "g", "K", -.2), ("raise", "share certificate", "g", "K", -.2), ("borrow", "bank", "g", "K", -.2), ("cover", "their money fills the gap to zero", "g", "K", -.2)], "reveal on the narration: the four options", pace="diagram")
S("s14e", _a3("s14e"), "chart", ED + " · illustration", ["diagram"], "the ECB sentence; the cloud company's gauge below zero",
  "By 2026 most large US cloud companies' free cash flow was negative (ECB)", None,
  [("european", "the ECB source card", "g", "K", -.2), ("free", "the sentence highlighted", "g", "K", -.2), ("negative", "the gauge swings below zero", "g", "K", -.2)], "reveal on the narration: no longer hypothetical", pace="diagram")
S("s14f", _a3("s14f"), "chart", ED + " · illustration", ["diagram"], "two 100-tile waffles",
  "Their share of investment-grade bond issuance rose from under 1% (2024) to about 10% (2026 to July) (IMF)", None,
  [("imf", "the waffles deal in", "g", "K", -.2), ("less", "under 1%: a sliver", "g", "K", -.2), ("10%", "ten tiles light, counting to 10%", "g", "K", -.2)], "reveal on the narration: the borrowing, sized", pace="mechanism")
# ── q15 · debt and shares (built: act3.py) ────────────────────────────────────────
S("s15a", _a3("s15a"), "diagram", ED + " · illustration", ["diagram"], "payments leaving while demand falls",
  "Debt obligations do not disappear when demand weakens; interest and repayment are due", None,
  [("obligations", "the loan agreement; payments begin on schedule", "g", "K", -.2), ("demand", "the demand meter falls", "g", "K", -.2), ("repayment", "PRINCIPAL DUE", "g", "K", -.2), ("interest", "interest coupons", "g", "K", -.2)], "reveal on the narration: the obligation", pace="diagram")
S("s15b", _a3("s15b"), "diagram", ED + " · illustration", ["diagram"], "a falling price; shareholders lose",
  "With shares, owners lose but cannot demand their money back", None,
  [("falls", "the share price falls", "g", "K", -.2), ("lose", "each owner −30%", "g", "K", -.2), ("cannot", "the claim arrow crossed out", "g", "K", -.2)], "reveal on the narration: the contrast", pace="diagram")
S("s15c", _a3("s15c"), "diagram", ED + " · illustration", ["diagram"], "savings fall; the high street dims",
  "Shareholders include pension funds and households who then spend less: the wider economy", None,
  [("spend", "spending flows thin", "g", "K", -.2), ("savings", "savings meters drop", "g", "K", -.2), ("wider", "the shops dim; a ripple", "g", "K", -.2)], "reveal on the narration: the losses still travel", pace="diagram")
S("s15d", _a3("s15d"), "diagram", ED + " · illustration", ["diagram"], "default → lender → credit cut → ripple",
  "With debt, a default passes losses to lenders, who cut back lending to everyone", None,
  [("defaults", "DEFAULT stamp", "g", "K", -.2), ("loss", "the loss travels to the lender", "g", "K", -.2), ("cut", "credit lines retract", "g", "K", -.2), ("spread", "the ripple spreads", "g", "K", -.2)], "reveal on the narration: how losses spread", pace="diagram")
# ── q16 · commitments that outlast the technology (built: act3.py) ────────────────────────────────────────
S("s16a", _a3("s16a"), "diagram", ED + " · illustration", ["diagram"], "a long loan bar under an ageing chip",
  "Commitments can remain after the technology is outdated", None,
  [("long", "the loan bar grows", "g", "K", -.2), ("technology", "newer chips arrive", "g", "K", -.2), ("outdated", "the old chip greys; OUTDATED", "g", "K", -.2)], "reveal on the narration: the problem", pace="diagram")
S("s16b", _a3("s16b"), "diagram", ED + " · illustration", ["diagram"], "the earned-back meter stops short",
  "A data centre on a long loan can be overtaken before it earns back its cost", None,
  [("loan.", "the loan document", "g", "K", -.2), ("newer", "newer processors next door", "g", "K", -.2), ("less", "the hall dims", "g", "K", -.2), ("owner", "the gap still owed", "g", "K", -.2)], "reveal on the narration: the case", pace="diagram")
S("s16c", _a3("s16c"), "diagram", ED + " · illustration", ["diagram"], "two lines diverge",
  "Technology improves while the investment's economics deteriorate", None,
  [("technology", "the teal line rises", "g", "K", -.2), ("economics", "the coral line falls", "g", "K", -.2)], "reveal on the narration: the divergence", pace="diagram")
S("s16d", _a3("s16d"), "diagram", ED + " · illustration", ["diagram"], "lifespans on one ruler",
  "Buildings and power last decades; advanced chips about 1–3 years (ESTIMATE)", None,
  [("power", "the building bar runs for decades", "g", "K", -.2), ("one", "the chip bar: 1 year", "g", "K", -.2), ("three", "…to 3 years, hatched estimate", "g", "K", -.2), ("older", "a faint tail: lighter work", "g", "K", -.2)], "reveal on the narration: the mismatch, measured", pace="mechanism")
S("s16e", _a3("s16e"), "diagram", ED + " · illustration", ["diagram"], "the depreciation slices",
  "Servers now depreciated over six years, up from three in 2020: expense down, profit up", None,
  [("six", "six yearly slices", "g", "K", -.2), ("three", "three slices in 2020", "g", "K", -.2), ("lowers", "the yearly expense halves", "g", "K", -.2), ("raises", "reported profit rises", "g", "K", -.2), ("reasonable", "the condition: if they last", "g", "K", -.2)], "reveal on the narration: the accounting", pace="mechanism")
S("s16f", _a3("s16f"), "diagram", ED + " · illustration", ["diagram"], "value falls early; write-down; debt runs on",
  "If they age faster, profits are overstated, write-downs follow, and the debt remains", None,
  [("obsolete", "the value line falls", "g", "K", -.2), ("overstated", "overstated hatches", "g", "K", -.2), ("write", "WRITE-DOWN", "g", "K", -.2), ("debt", "the debt bar runs past them", "g", "K", -.2)], "reveal on the narration: the consequence", pace="diagram")
S("s16g", _a3("s16g"), "diagram", ED + " · illustration", ["diagram"], "a fast belt tethered to a fixed beam",
  "A fundamental tension between rapid technology and fixed commitments", None,
  [("tension", "the cable pulls taut", "g", "K", -.2), ("rapid", "the belt speeds up", "g", "K", -.2), ("financial", "the coral beam", "g", "K", -.2)], "reveal on the narration: the end of the chapter", pace="diagram")
# ── q17 · how big, by which measure (built: act3.py) ────────────────────────────────────────
S("s17a", _a3("s17a"), "diagram", ED + " · illustration", ["diagram"], "four instruments, four readings",
  "The answer depends on the measure: infrastructure, market value, debt, price vs value", None,
  [("infrastructure", "card 1", "g", "K", -.2), ("market", "card 2", "g", "K", -.2), ("debt", "card 3", "g", "K", -.2), ("difference", "card 4", "g", "K", -.2), ("different", "the needles diverge", "g", "K", -.2)], "reveal on the narration: the frame", pace="diagram")
S("s17b", _a3("s17b"), "chart", ED + " · illustration", ["diagram"], "two lit bars, share of GDP",
  "AI build-out needs more than 3% of US GDP a year 2025–32 (ESTIMATE) vs 1.1% for the internet boom", None,
  [("research", "the ECB/NBER source card", "g", "K", -.2), ("3%", "the outline bar to >3%", "g", "K", -.2), ("1.1%.", "the internet bar to 1.1%", "g", "K", -.2)], "reveal on the narration: measure 1", pace="mechanism")
S("s17c", _a3("s17c"), "chart", ED + " · illustration", ["diagram"], "PROJECTION stamp; considerably larger",
  "A projection, not an exact comparison; still considerably larger relative to the economy", None,
  [("projection", "PROJECTION stamp", "g", "K", -.2), ("not", "≈ not exact", "g", "K", -.2), ("considerably", "the arrow: considerably larger", "g", "K", -.2)], "reveal on the narration: measure 1, qualified", pace="diagram")
S("s17d", _a3("s17d"), "diagram", ED + " · illustration", ["diagram"], "investment ≠ bubble; the gauge eases",
  "Larger investment is not a larger bubble; valuation pressure eased as earnings grew (IMF)", None,
  [("not", "≠ between investment and bubble", "g", "K", -.2), ("market", "price and earnings bars", "g", "K", -.2), ("grew,", "earnings outgrow prices", "g", "K", -.2), ("eased.", "the gauge eases", "g", "K", -.2)], "reveal on the narration: measure 2", pace="diagram")
S("s17e", _a3("s17e"), "chart", ED + " · illustration", ["diagram"], "1990s financing; the unemployment line",
  "The dot-com boom ran on shares with some telecom loans; unemployment rose from 3.8% to 6.3% (FRED)", None,
  [("shares,", "stacked share certificates", "g", "K", -.2), ("telecom", "telecom loans", "g", "K", -.2), ("recession", "the 2001 recession band", "g", "K", -.2), ("under", "3.8% · Apr 2000", "g", "K", -.2), ("six.", "6.3% · Jun 2003", "g", "K", -.2)], "reveal on the narration: measure 3, then", pace="mechanism")
S("s17f", _a3("s17f"), "chart", ED + " · illustration", ["diagram"], "balance sheet; hatched commitments below the line",
  "Today the industry leans on borrowing, plus more than $4T of commitments not on balance sheets (ECB)", None,
  [("borrowing,", "the borrowing bar grows", "g", "K", -.2), ("$4", "two hatched blocks; >$4T", "g", "K", -.2), ("fixed", "fixed payments", "g", "K", -.2), ("others", "contingent", "g", "K", -.2)], "reveal on the narration: measure 3, now", pace="mechanism")
S("s17g", _a3("s17g"), "diagram", ED + " · illustration", ["diagram"], "price against an outline of value",
  "Measure 4 depends on profits not yet earned", None,
  [("gap", "the gap bracket", "g", "K", -.2), ("depends", "outline future-profit coins", "g", "K", -.2), ("profits", "future profits?", "g", "K", -.2)], "reveal on the narration: measure 4", pace="diagram")
# ── q18 · the verdict (built: act3.py) ────────────────────────────────────────
S("s18a", _a3("s18a"), "diagram", ED + " · illustration", ["diagram"], "two railways",
  "A railway between productive cities pays; an expensive one to empty places is a disaster", None,
  [("productive", "busy cities", "g", "K", -.2), ("generate", "returns flow back", "g", "K", -.2), ("expensive", "the second railway", "g", "K", -.2), ("disaster.", "rust; LOSSES", "g", "K", -.2)], "reveal on the narration: the analogy", pace="diagram")
S("s18b", _a3("s18b"), "diagram", ED + " · illustration", ["diagram"], "the question; verdict 1",
  "As an investment boom it is probably bigger, if current plans go ahead", None,
  [("so", "the question", "g", "K", -.2), ("investment", "card 1", "g", "K", -.2), ("probably", "PROBABLY BIGGER", "g", "K", -.2)], "reveal on the narration: verdict 1", pace="diagram")
S("s18c", _a3("s18c"), "diagram", ED + " · illustration", ["diagram"], "verdict 2",
  "As a share-price bubble the evidence is weaker: real profits", None,
  [("share", "card 2", "g", "K", -.2), ("weaker", "EVIDENCE WEAKER", "g", "K", -.2)], "reveal on the narration: verdict 2", pace="diagram")
S("s18d", _a3("s18d"), "diagram", ED + " · illustration", ["diagram"], "verdict 3",
  "As a financial-system risk it is different: more borrowing, some hard to see; banks broadly resilient (IMF)", None,
  [("risk", "card 3", "g", "K", -.2), ("different.", "DIFFERENT", "g", "K", -.2), ("imf", "broadly resilient (IMF)", "g", "K", -.2)], "reveal on the narration: verdict 3", pace="diagram")
S("s18e", _a3("s18e"), "diagram", ED + " · illustration", ["diagram"], "the open returns meter",
  "Whether it is a bubble at all depends on the returns", None,
  [("returns.", "the returns meter, open", "g", "K", -.2)], "reveal on the narration: the open question", pace="diagram")
# ── Act 4 · q19–q21 (editorial direction, act4.py; no characters) ──────────────────────────────────────────────
S("s19a", _a4("s19a"), "diagram", ED + " · illustration", ["diagram"], "1999 page | 2026 campus; a divider drawn",
  "Then and now: several important differences", None,
  [("differences", "the gold divider is drawn", "g", "K", -.2), ("dot", "1999: a recreated brokerage page", "g", "K", -.2), ("current", "2026: the lit campus", "g", "K", -.2)], "reveal on the narration: the act's question becomes two eras side by side", pace="diagram")
S("s19b", _a4("s19b"), "diagram", ED + " · illustration", ["diagram"], "fictional storefronts under floating price tags",
  "Dot-com start-ups: sky-high valuations, weak models, little cash", None,
  [("sky", "price tags float up on strings", "g", "K", -.2), ("weak", "the storefronts crack", "g", "K", -.2), ("limited", "near-empty cash jars drain", "g", "K", -.2)], "reveal on the narration: the 1999 half opens into its storefronts", pace="diagram")
S("s19c", _a4("s19c"), "diagram", ED + " · illustration", ["diagram"], "five revenue rivers into one company; a profit gauge",
  "Today's largest investors already earn profits from many businesses", None,
  [("profitable", "the profit gauge fills", "g", "K", -.2), ("cloud", "river 1: cloud computing", "g", "K", -.2), ("advertising,", "river 2", "g", "K", -.2), ("software,", "river 3", "g", "K", -.2), ("subscriptions,", "river 4", "g", "K", -.2), ("commerce.", "river 5", "g", "K", -.2)], "reveal on the narration: from the dot-coms' empty jars to a company fed by five rivers", pace="diagram")
S("s19d", _a4("s19d"), "diagram", ED + " · illustration", ["diagram"], "a lit pedestal of resources | a dot-com on stilts",
  "Resources the dot-coms never had", None,
  [("resources", "the pedestal rises", "g", "K", -.2), ("speculative", "a dot-com on wobbling stilts", "g", "K", -.2), ("never", "the missing pedestal outlined", "g", "K", -.2)], "reveal on the narration: the five rivers become the pedestal they built", pace="diagram")
S("s19e", _a4("s19e"), "diagram", ED + " · illustration", ["diagram"], "a dolly along four working screens",
  "AI is already used at work, with real benefits", None,
  [("software", "code typed", "g", "K", -.2), ("customer", "a support chat", "g", "K", -.2), ("research,", "a document highlighted", "g", "K", -.2), ("administrative", "a sheet filled", "g", "K", -.2), ("genuine", "value collects from all four", "g", "K", -.2)], "reveal on the narration: from resources to their use", pace="diagram")
S("s19f", _a4("s19f"), "diagram", ED + " · illustration", ["diagram"], "a project returning less than it cost; a core paying only some",
  "Profitable companies can still make unprofitable investments; a useful technology need not pay everyone", None,
  [("unprofitable", "the returns bar stops short; stamp", "g", "K", -.2), ("useful", "the core glows", "g", "K", -.2), ("attractive", "returns flow to two", "g", "K", -.2), ("every", "the others dim", "g", "K", -.2)], "reveal on the narration: from the screens' value to who receives it", pace="diagram")
S("s19g", _a4("s19g"), "diagram", ED + " · illustration", ["diagram"], "a sepia cross-section: fibre laid ahead of demand",
  "In the 1990s fibre was built for traffic that came slowly; some builders lost money", None,
  [("fiber", "the plough lays the strands", "g", "K", -.2), ("future", "sized for expected traffic", "g", "K", -.2), ("unsuccessful", "LOSSES on the builder", "g", "K", -.2), ("slowly", "one pulse crawls", "g", "K", -.2)], "reveal on the narration: the question of who pays goes back to 1999", pace="diagram")
S("s19h", _a4("s19h"), "diagram", ED + " · illustration", ["diagram"], "the same strands light; the town wakes",
  "The networks later supported the digital economy", None,
  [("eventually", "the strands light, the years pass", "g", "K", -.2), ("expansion", "the town above glows", "g", "K", -.2), ("digital", "the digital economy", "g", "K", -.2)], "reveal on the narration: the same geometry, colour returning", pace="diagram")
S("s19i", _a4("s19i"), "diagram", ED + " · illustration", ["diagram"], "light threads from a hall to society; the investors' ledger red",
  "AI may follow the pattern: society benefits, some investors lose", None,
  [("similar", "a similar pattern?", "g", "K", -.2), ("society", "homes and shops light", "g", "K", -.2), ("investors.", "LOSSES in the ledger", "g", "K", -.2)], "reveal on the narration: from the old strands to a new hall", pace="diagram")
S("s19j", _a4("s19j"), "diagram", ED + " · illustration", ["diagram"], "two plaques under two lights",
  "Technological success is not investment success", None,
  [("technological", "plaque 1", "g", "K", -.2), ("investment", "plaque 2", "g", "K", -.2), ("not", "the ≠", "g", "K", -.2)], "reveal on the narration: the chapter's lesson stated", pace="diagram")
S("s20a", _a4("s20a"), "diagram", ED + " · illustration", ["diagram"], "adoption soars; payments trickle into a vast basin",
  "A scenario: use grows but customers do not pay enough", None,
  [("adoption", "the use line soars", "g", "K", -.2), ("customers", "a thin trickle", "g", "K", -.2), ("justify", "the basin outlined", "g", "K", -.2)], "reveal on the narration: dusk: the scenario begins", pace="diagram")
S("s20b", _a4("s20b"), "diagram", ED + " · illustration", ["diagram"], "a dusk panorama, station by station",
  "Expansion cut, orders fall, halls empty, borrowers under pressure", None,
  [("reduce", "plans cut", "g", "K", -.2), ("fewer", "orders thin", "g", "K", -.2), ("tenants.", "TO LET", "g", "K", -.2), ("pressure.", "the gauge in the red", "g", "K", -.2)], "reveal on the narration: the basin's shortfall travels up the chain", pace="mechanism")
S("s20c", _a4("s20c"), "diagram", ED + " · illustration", ["diagram"], "a trading screen: prices fall before the economy",
  "Markets anticipate: valuations could fall before the damage shows", None,
  [("revising", "expectations bend down", "g", "K", -.2), ("fall", "prices fall first", "g", "K", -.2), ("visible.", "the economy later", "g", "K", -.2)], "reveal on the narration: from the stations to the market that prices them", pace="mechanism")
S("s20d", _a4("s20d"), "diagram", ED + " · illustration", ["diagram"], "ripples on dark water reach three floats",
  "Effects reach retirement funds, portfolios and institutions", None,
  [("beyond", "the stone falls", "g", "K", -.2), ("retirement", "float 1", "g", "K", -.2), ("investment", "float 2", "g", "K", -.2), ("institutions", "float 3", "g", "K", -.2), ("exposure", "threads of exposure", "g", "K", -.2)], "reveal on the narration: the price fall spreads outward", pace="mechanism")
S("s20e", _a4("s20e"), "diagram", ED + " · illustration", ["diagram"], "suppliers along one road into a build site",
  "Builders, power providers and equipment makers depend on the build-out", None,
  [("construction", "the builders", "g", "K", -.2), ("electricity", "the grid", "g", "K", -.2), ("equipment", "the factories", "g", "K", -.2), ("depend", "the build-out bar", "g", "K", -.2)], "reveal on the narration: from finance to the physical suppliers", pace="mechanism")
S("s20f", _a4("s20f"), "diagram", ED + " · illustration", ["diagram"], "dawn; three streams fill the returns meter",
  "A collapse is not inevitable: demand, lower costs, new uses", None,
  [("collapse", "not inevitable typed", "g", "K", -.2), ("demand", "stream 1", "g", "K", -.2), ("reduce", "costs shrink", "g", "K", -.2), ("new", "new sources, unknown", "g", "K", -.2)], "reveal on the narration: dawn breaks after the dusk scenario", pace="diagram")
S("s20g", _a4("s20g"), "diagram", ED + " · illustration", ["diagram"], "a gentle slope beside a cliff; the train descends",
  "A gradual adjustment rather than a crash is possible", None,
  [("gradual", "the slope drawn", "g", "K", -.2), ("dramatic", "the cliff, faint", "g", "K", -.2)], "reveal on the narration: the meter's possibilities become a landscape", pace="diagram")
S("s20h", _a4("s20h"), "diagram", ED + " · illustration", ["diagram"], "a balance in fog that never settles",
  "The future depends on competing forces", None,
  [("competing", "the second pan loads", "g", "K", -.2)], "reveal on the narration: the landscape becomes the balance", pace="diagram")
S("s21a", _a4("s21a"), "diagram", ED + " · illustration", ["diagram"], "the Nasdaq printed in a 2002 paper, annotated in ink",
  "Right about the technology, wrong about the value", None,
  [("correctly", "✓ the technology", "g", "K", -.2), ("misunderstand", "✗ the value", "g", "K", -.2)], "reveal on the narration: the lesson opens on the record", pace="diagram")
S("s21b", _a4("s21b"), "diagram", ED + " · data", ["diagram"], "US internet use fills with light",
  "The internet did change the world", None,
  [("internet", "the area fills, the counter climbs", "g", "K", -.2)], "reveal on the narration: the paper's claim checked against the world", pace="diagram")
S("s21c", _a4("s21c"), "diagram", ED + " · illustration", ["diagram"], "the opening's fictional holdings fall away",
  "Not every internet company deserved its valuation", None,
  [("every", "three cards fall", "g", "K", -.2), ("deserved", "the survivors sink", "g", "K", -.2)], "reveal on the narration: from the world to the companies", pace="diagram")
S("s21d", _a4("s21d"), "diagram", ED + " · illustration", ["diagram"], "the campus on the curve of a turning world",
  "AI may transform the global economy", None,
  [("transform", "light arcs to the cities", "g", "K", -.2)], "reveal on the narration: from 1999 to the present", pace="diagram")
S("s21e", _a4("s21e"), "diagram", ED + " · illustration", ["diagram"], "a storm gathers over the hall",
  "Speculation, overinvestment and disappointing returns remain possible", None,
  [("excessive", "word 1", "g", "K", -.2), ("over", "word 2", "g", "K", -.2), ("disappointing", "word 3", "g", "K", -.2)], "reveal on the narration: the same campus, the weather turns", pace="diagram")
S("s21f", _a4("s21f"), "diagram", ED + " · illustration", ["diagram"], "a typed card set aside",
  "The question is not whether AI is useful", None,
  [("most", "the card typed", "g", "K", -.2), ("not", "struck and set aside", "g", "K", -.2)], "reveal on the narration: the storm narrows to one question", pace="diagram")
S("s21g", _a4("s21g"), "diagram", ED + " · illustration", ["diagram"], "the second card; profits against commitments",
  "Will the profits justify the commitments?", None,
  [("profits", "the profits column fills", "g", "K", -.2), ("commitments", "the commitments tower", "g", "K", -.2)], "reveal on the narration: the real question replaces the first", pace="diagram")
S("s21h", _a4("s21h"), "diagram", ED + " · illustration", ["diagram"], "the calendar runs past 2026 to 20??",
  "History does not say what happens next", None,
  [("history", "the calendar rolls", "g", "K", -.2), ("next.", "20??", "g", "K", -.2)], "reveal on the narration: the question moves into the future", pace="diagram")
S("s21i", _a4("s21i"), "diagram", ED + " · illustration", ["diagram"], "a kite pulling away from its stake",
  "Danger when expectations run ahead of reality", None,
  [("dangerous", "the line strains", "g", "K", -.2), ("ahead", "the kite far ahead", "g", "K", -.2)], "reveal on the narration: the open future, and its warning", pace="diagram")
S("s21j", _a4("s21j"), "diagram", ED + " · illustration", ["diagram"], "the 1999 page yellows; −77.9% stamped",
  "The dot-com generation learned the hard way", None,
  [("hard", "the Nasdaq fall stamped", "g", "K", -.2)], "reveal on the narration: the warning recalled in the first generation's record", pace="diagram")
S("s21k", _a4("s21k"), "diagram", ED + " · illustration", ["diagram"], "dawn over the campus",
  "Whether this generation learns it differently is open", None,
  [("generation", "the AI generation", "g", "K", -.2)], "reveal on the narration: the first generation's page gives way to the new dawn", pace="emotional")
S("s21l", _a4("s21l"), "diagram", ED + " · illustration", ["diagram"], "the title over the dawn; fade to black",
  "The Epoch Ledger", None,
  [("epoch", "the title", "g", "K", -.2), ("understanding", "the tagline", "g", "K", -.2)], "reveal on the narration: the dawn holds the title, then black", pace="emotional")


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
            if "M" in flags:       # a camera move with a stated motive (STANDARD §3B.12)
                ev["motivated"] = what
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
                     "components": tech, "status": "built" if q["id"] in ("q01", "q02", "q03", "q04", "q05", "q06", "q07", "q08", "q09", "q10", "q11", "q12", "q13") else "planned",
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
