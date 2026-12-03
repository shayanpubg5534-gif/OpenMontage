"""Every financial figure the film shows, in one place (STANDARD §2: one source of truth per figure).

Scenes never type a number: they read it from here (`F["nasdaq_peak"].fmt()`, `FCF.balance`, …). Each actual figure
carries its evidence tag, source and the exact period, as fact_check.md verified them; illustrative figures are built
with kit.finstate.Ledger so the arithmetic on every screen agrees, and `check()` asserts it (run by the tests and by
plan.py). The Nasdaq is a DAILY close series: daily values are never labelled or plotted as monthly (the October 2002
monthly close is a different number, kept separately so the two can never be confused).

    python3 production/figures.py           # prints the table and runs the checks
Original implementation.
"""
from __future__ import annotations

import csv
import json
import sys
from dataclasses import dataclass
from pathlib import Path

HERE = Path(__file__).resolve().parent
EP = HERE.parent
sys.path.insert(0, str(EP.parents[1]))
from kit.finstate import Ledger  # noqa: E402

DATA = EP / "data"


@dataclass(frozen=True)
class Fig:
    value: float
    unit: str                 # "$T", "$B", "$M", "$", "%", "index", "years", "deals"
    tag: str                  # ACTUAL · FORECAST · ESTIMATE · ILLUSTRATION
    what: str
    period: str
    source: str
    line: str = ""            # narration line(s) it serves

    def fmt(self, digits: int | None = None) -> str:
        v, u = self.value, self.unit
        if u == "index":
            return f"{v:,.2f}"
        if u == "%":
            d = 1 if digits is None else digits
            return f"{v:.{d}f}%"
        if u in ("years", "deals"):
            return f"{v:g}"
        if u == "$":
            return f"${v:,.0f}"
        d = 1 if digits is None else digits
        n = f"{v:.{d}f}".rstrip("0").rstrip(".")
        return f"${n}{u[1:]}"


def _z1(series: str) -> dict[str, float]:
    """Fed Z.1 quarterly levels, $ trillions (CSV in millions)"""
    out = {}
    with open(DATA / series) as f:
        for r in csv.DictReader(f):
            k = [c for c in r if c.lower() != "observation_date" and c.upper() != "DATE"][0]
            out[r.get("observation_date") or r.get("DATE")] = float(r[k]) / 1e6
    return out


def _nasdaq_daily() -> dict[str, float]:
    with open(DATA / "nasdaq_composite_daily_1994-12_2004-01.csv") as f:
        rows = list(csv.DictReader(f))
    dk = next(k for k in rows[0] if "date" in k.lower())
    vk = next(k for k in rows[0] if k != dk and ("close" in k.lower() or "value" in k.lower()))
    return {r[dk]: float(str(r[vk]).replace(",", "")) for r in rows}


Z1 = _z1("fed_z1_nonfin_corp_equities_1999_2003.csv")
NQ = _nasdaq_daily()
WB = {int(r["date"]): r["value"] for r in json.loads((DATA / "worldbank_internet_users_pct_usa.json").read_text())[1] if r["value"] is not None}
with open(DATA / "nasdaq_composite_monthly_close_1995_2003.csv") as _f:
    NQ_MONTHLY = {r["month_end_date"]: float(r["close"]) for r in csv.DictReader(_f)}

FED = "Federal Reserve Financial Accounts (Z.1), via FRED"
NASDAQ = "Nasdaq (COMP daily closes)"
ECB = "ECB Financial Stability Review, Nov 2026"
IMF = "IMF Global Financial Stability Report, Oct 2026"
LUCENT = "Lucent Technologies Annual Report 2002 (Form 10-K, Exhibit 13)"

F: dict[str, Fig] = {
    # q01 · the sky chart (quarterly levels; the fall is the difference of the two)
    "z1_peak": Fig(Z1["2000-01-01"], "$T", "ACTUAL", "market value of US nonfinancial companies' shares", "Q1 2000", FED, "c01_03"),
    "z1_low": Fig(Z1["2002-07-01"], "$T", "ACTUAL", "market value of US nonfinancial companies' shares", "Q3 2002", FED, "c01_03"),
    # q05–q06 · the Nasdaq Composite, DAILY closes
    "nasdaq_1998": Fig(NQ["1998-12-31"], "index", "ACTUAL", "Nasdaq Composite, daily close", "31 Dec 1998", NASDAQ, "c03_02"),
    "nasdaq_1999": Fig(NQ["1999-12-31"], "index", "ACTUAL", "Nasdaq Composite, daily close", "31 Dec 1999", NASDAQ, "c03_02"),
    "nasdaq_peak": Fig(NQ["2000-03-10"], "index", "ACTUAL", "Nasdaq Composite, daily close (peak)", "10 Mar 2000", NASDAQ, "c03_12"),
    "nasdaq_low": Fig(NQ["2002-10-09"], "index", "ACTUAL", "Nasdaq Composite, daily close (low)", "9 Oct 2002", NASDAQ, "c03_12"),
    "nasdaq_oct02_monthly": Fig(NQ_MONTHLY["2002-10-31"], "index", "ACTUAL", "Nasdaq Composite, MONTHLY close", "Oct 2002", NASDAQ, ""),
    # q07 · internet use (World Bank / ITU, annual)
    "net_2000": Fig(round(WB[2000], 1), "%", "ACTUAL", "US population using the internet", "2000", "World Bank WDI (ITU)", "c03_17"),
    "net_2002": Fig(round(WB[2002], 1), "%", "ACTUAL", "US population using the internet", "2002", "World Bank WDI (ITU)", "c03_17"),
    # q09 · the forecast
    "ecb_capex_2030": Fig(5.5, "$T", "FORECAST", "cumulative capex, 7 US tech companies, by 2030", "forecast to 2030", ECB + " (LSEG broker estimates)", "c04_12"),
    # q12 · the IMF count of circular deals
    "imf_deals": Fig(14, "deals", "ACTUAL", "publicly disclosed deals since 2023", "2023–2026", IMF, "c05_17c"),
    "imf_equity": Fig(300, "$B", "ACTUAL", "investment in shares", "2023–2026", IMF, "c05_17c"),
    "imf_debt": Fig(650, "$B", "ACTUAL", "borrowing", "2023–2026", IMF, "c05_17c"),
    "imf_promised": Fig(1.4, "$T", "ACTUAL", "promised future purchases (computing services and chips)", "2023–2026", IMF, "c05_17c"),
    # q13 · Lucent
    "lucent_commit": Fig(8.1, "$B", "ACTUAL", "customer financing: loans and guarantees", "30 Sep 2000", LUCENT, "c05_20a"),
    "lucent_ch01": Fig(1.8, "$B", "ACTUAL", "charges on customer financing", "fiscal 2001", LUCENT, "c05_20b"),
    "lucent_ch02": Fig(765, "$M", "ACTUAL", "charges on customer financing", "fiscal 2002", LUCENT, "c05_20b"),
    # q14 · borrowing
    "ig_share_2024": Fig(1, "%", "ACTUAL", "hyperscalers' share of global investment-grade bond issuance (less than)", "2024", IMF, "c06_06"),
    "ig_share_2026": Fig(10, "%", "ACTUAL", "hyperscalers' share of global investment-grade bond issuance", "2026 (to July)", IMF, "c06_06"),
    # q16 · lifetimes
    "chip_life_lo": Fig(1, "years", "ESTIMATE", "economic life of advanced AI chips (low)", "market estimates", ECB, "c06_13"),
    "chip_life_hi": Fig(3, "years", "ESTIMATE", "economic life of advanced AI chips (high)", "market estimates", ECB, "c06_13"),
    "server_life_2020": Fig(3, "years", "ACTUAL", "accounting life of servers, most large cloud companies", "2020", ECB, "c06_14"),
    "server_life_2026": Fig(6, "years", "ACTUAL", "accounting life of servers, most large cloud companies", "2026", ECB, "c06_14"),
    # q17 · scale
    "ai_gdp": Fig(3, "%", "ESTIMATE", "AI investment needs, share of US GDP a year (more than)", "2025–2032", ECB, "c07_07"),
    "net_gdp": Fig(1.10, "%", "ACTUAL", "internet boom investment, share of US GDP a year", "1996–2003", ECB, "c07_08"),
    "offbs": Fig(4, "$T", "ESTIMATE", "big tech commitments to future payments not shown as liabilities (more than)", "Q2 2026", ECB, "c07_10"),
}

# ── illustrative figures, each one Ledger so every screen agrees ─────────────────────────────────────────────────
# q01/q06 · $10,000 at the Nasdaq's daily peak, held to the daily low (index level only: no dividends or fees)
STAKE = Ledger(start=10_000, unit=1.0, currency="$", scale="")
STAKE.events.append(("index fall, peak to low", 10_000 * (F["nasdaq_low"].value / F["nasdaq_peak"].value - 1)))
STAKE_LEFT = round(10_000 * F["nasdaq_low"].value / F["nasdaq_peak"].value)

# q04 · the fictional store: one $20 order that costs $25 to deliver (ILLUSTRATION)
ORDER = Ledger(start=0, unit=1.0, currency="$", scale="").earn({"ORDER": 20}).spend({"DELIVERY": 25})

# q11 · the marked billion (ILLUSTRATION): an investment for shares, then two genuine sales of the same money
BILLION = Ledger(start=1, unit=1.0, currency="$", scale="B")
BILLION.events += [("chip maker → developer: shares (asset, not revenue)", 0), ("developer → cloud: computing (revenue)", 1),
                   ("cloud → chip maker: chips (revenue)", 1)]
CHAIN_REVENUE_BOOKED = sum(d for _, d in BILLION.events)          # $2B of revenue from $1B of outside money
CHAIN_OUTSIDE_MONEY = 0                                            # no end customer has paid yet

# q14 · free cash flow (ILLUSTRATION, $B a year)
FCF = Ledger(start=10, unit=1.0, currency="$", scale="B").spend({"CAPEX": 6})
FCF_GAP = Ledger(start=10, unit=1.0, currency="$", scale="B").spend({"CAPEX": 14})


def check() -> list[str]:
    """the arithmetic every screen relies on"""
    e = []
    fall = F["z1_peak"].value - F["z1_low"].value
    if round(fall, 1) != 7.6: e.append(f"Z.1 fall {fall:.2f} ≠ 7.6")
    if round(F["z1_peak"].value, 2) != 16.26 or round(F["z1_low"].value, 2) != 8.67: e.append("Z.1 levels differ from fact_check.md")
    exp = {"nasdaq_1998": 2192.69, "nasdaq_peak": 5048.62, "nasdaq_low": 1114.11, "nasdaq_1999": 4069.31}
    for k, v in exp.items():
        if abs(F[k].value - v) > .005: e.append(f"{k} {F[k].value} ≠ {v} (daily close)")
    if round((F["nasdaq_1999"].value / F["nasdaq_1998"].value - 1) * 100, 1) != 85.6: e.append("1999 Nasdaq gain ≠ 85.6%")
    if round((1 - F["nasdaq_low"].value / F["nasdaq_peak"].value) * 100, 1) != 77.9: e.append("peak-to-low ≠ 77.9%")
    if (F["net_2000"].value, F["net_2002"].value) != (43.1, 58.8): e.append("World Bank internet use ≠ 43.1% / 58.8%")
    if abs(F["nasdaq_oct02_monthly"].value - 1329.75) > .005: e.append("Oct 2002 monthly close ≠ 1,329.75")
    if STAKE_LEFT != 2207: e.append(f"$10,000 → {STAKE_LEFT}, not 2,207")
    if "daily" in F["nasdaq_oct02_monthly"].what.lower() or "monthly" in F["nasdaq_low"].what.lower(): e.append("daily/monthly labels mixed")
    if ORDER.balance != -5: e.append("the $20 order should lose $5")
    if FCF.balance != 4 or FCF_GAP.balance != -4: e.append("free cash flow example must be 4 and −4")
    if CHAIN_REVENUE_BOOKED != 2 or CHAIN_OUTSIDE_MONEY != 0: e.append("the billion books $2B revenue with no outside money")
    if round(F["lucent_ch01"].value * 1000 + F["lucent_ch02"].value) != 2565: e.append("Lucent charges ≠ $2.565B")
    return e


if __name__ == "__main__":
    for k, f in F.items():
        print(f"{k:22} {f.fmt():>10}  {f.tag:11} {f.period:18} {f.what} · {f.source}")
    print(f"{'stake_left':22} {'$' + format(STAKE_LEFT, ','):>10}  ILLUSTRATION")
    errs = check()
    print("checks:", "ok" if not errs else errs)
    sys.exit(1 if errs else 0)
