"""Episode 006 Phase 2: illustrative affordability calculations built on measured series.

Usage (from the repository root, after build_evidence.py):
    python3 -I epoch-ledger/episodes/american-housing-affordability/research/scripts/model.py DERIVED_DIR

Reads DERIVED_DIR/measured.json; writes DERIVED_DIR/model_outputs.json and prints the tables
that are copied into ../02_COMPARISON_TABLE.md and ../05_METHODOLOGY.md.

Everything here is a CALCULATION on measured inputs, under the assumptions in ASSUMPTIONS.
Measured inputs are named in each row. No observation is estimated or filled in.
"""
import json, os, sys

D = sys.argv[1]
M = json.load(open(os.path.join(D, "measured.json")))

ASSUMPTIONS = {
    "loan_term_years": 30,  # fixed-rate, fully amortising; sensitivity uses the MIRS average term
    "down_payment_pct": 20,  # sensitivity: 10 and 3.5
    "savings_rate_pct_of_gross": 10,  # sensitivity: 5, 15, 20; no investment return, no price drift
    "full_time_hours_per_year": 2080,  # only used to annualise average hourly earnings
    "weeks_per_year": 52,  # used to annualise median usual weekly earnings
    "dual_income_multiplier": 2,  # ILLUSTRATIVE: two earners each at the individual median
    "property_tax_pct_of_price_range": [0.8, 1.1, 1.5],  # assumption range, not measured (gap)
    "insurance_pct_of_price_range": [0.3, 0.5, 0.8],  # assumption range, not measured (gap)
    "cpi_base_year": 2025,  # CPI-U, U.S. city average, all items, NSA annual average
}


def pmt(principal, annual_rate_pct, years):
    i = annual_rate_pct / 100 / 12
    n = int(round(years * 12))
    return principal / n if i == 0 else principal * i / (1 - (1 + i) ** -n)


def bls(sid, y):
    v = M["bls_annual"].get(sid, {}).get(str(y))
    return (v[0], v[1], v[2]) if v and v[0] is not None else (None, "not available", 0)


cpi_base = bls("CUUR0000SA0", ASSUMPTIONS["cpi_base_year"])[0]


def real(x, y):
    c = bls("CUUR0000SA0", y)[0]
    return None if x is None or c is None else x * cpi_base / c


def rate_for(y):
    """Mortgage contract rate for the year, with its source. MIRS covers 1963-2018 annually
    (conventional purchase loans); NMDB covers 1998-2025 (all purchase loans incl. FHA/VA).
    Where both exist, MIRS is used up to 2018 and NMDB from 2019, and both are reported."""
    m = M["mirs"].get(str(y))
    n = M["nmdb_new_annual"].get(str(y), {}).get("AVE_INTRATE")
    if m and y <= 2018:
        return m[0], "FHFA MIRS Table 10 contract rate (conventional, purchase)", n
    if n is not None:
        return n, "FHFA NMDB average interest rate (all purchase mortgages)", m[0] if m else None
    return None, "no cleared rate source", None


PERIODS = [1970, 1981, 1982, 2008, 2020, 2021, 2025]
rows = []
for y in PERIODS:
    P = M["nrs_median"].get(str(y))
    r, rsrc, r_alt = rate_for(y)
    wk = bls("LEU0252881500", y)
    ahe = bls("CES0500000008", y)
    inc_a = wk[0] * ASSUMPTIONS["weeks_per_year"] if wk[0] else None
    inc_b = ahe[0] * ASSUMPTIONS["full_time_hours_per_year"] if ahe[0] else None
    loan = P * (1 - ASSUMPTIONS["down_payment_pct"] / 100)
    pi = pmt(loan, r, ASSUMPTIONS["loan_term_years"])
    pi10 = pmt(P * 0.9, r, ASSUMPTIONS["loan_term_years"])
    mirs_term = M["mirs"].get(str(y), [None] * 7)[3]
    pi_mirs_term = pmt(loan, r, mirs_term) if mirs_term else None
    down = P * ASSUMPTIONS["down_payment_pct"] / 100
    hv = M["hvs15"].get(str(y)) or {}
    row = dict(
        year=y,
        new_home_median_usd=P,
        new_home_median_real_2025usd=real(P, y),
        median_sqft=M["sqft_median_us"].get(str(y)),
        median_lot_sqft=M["lot_median_us"].get(str(y)),
        rate_pct=r, rate_source=rsrc, rate_other_source_pct=r_alt,
        ind_median_weekly_x52=inc_a, ind_weekly_basis=wk[1],
        prod_nonsup_ahe_x2080=inc_b, ahe_basis=ahe[1],
        price_to_individual_income=P / inc_a if inc_a else None,
        price_to_prod_worker_income=P / inc_b if inc_b else None,
        pi_monthly_20down=pi, pi_monthly_20down_real_2025usd=real(pi, y),
        pi_monthly_10down=pi10,
        pi_monthly_20down_at_mirs_avg_term=pi_mirs_term, mirs_avg_term_years=mirs_term,
        pi_share_individual_income_pct=100 * pi / (inc_a / 12) if inc_a else None,
        pi_share_dual_income_pct=100 * pi / (2 * inc_a / 12) if inc_a else None,
        pi_share_prod_worker_income_pct=100 * pi / (inc_b / 12) if inc_b else None,
        down20_usd=down,
        years_to_save_down20_individual=(down / (inc_a * ASSUMPTIONS["savings_rate_pct_of_gross"] / 100)
                                         if inc_a else None),
        years_to_save_down20_prod_worker=(down / (inc_b * ASSUMPTIONS["savings_rate_pct_of_gross"] / 100)
                                          if inc_b else None),
        ownership_rate_pct=hv.get("ownership_rate_pct"),
        under35_ownership_rate_pct=hv.get("u35_ownership_rate_pct"),
        cpi_u_annual=bls("CUUR0000SA0", y)[0],
    )
    rows.append(row)

# --- sensitivity (latest complete year, 2025) ---
r25 = next(r for r in rows if r["year"] == 2025)
r20 = next(r for r in rows if r["year"] == 2020)
P25, inc25 = r25["new_home_median_usd"], r25["ind_median_weekly_x52"]
sens_rate = {str(rt): 100 * pmt(P25 * 0.8, rt, 30) / (inc25 / 12) for rt in [3.0, 4.0, 5.0, 6.0, 6.3, 7.0, 8.0]}
sens_price = {f"{d:+d}%": 100 * pmt(P25 * (1 + d / 100) * 0.8, r25["rate_pct"], 30) / (inc25 / 12)
              for d in [-30, -20, -10, 0, 10]}
sens_down = {f"{d}%": pmt(P25 * (1 - d / 100), r25["rate_pct"], 30) for d in [3.5, 10, 20]}
sens_save = {f"{s}%": (P25 * 0.2) / (inc25 * s / 100) for s in [5, 10, 15, 20]}
# what would restore the 2020 payment burden in 2025?
target = r20["pi_share_individual_income_pct"]
lo, hi = 0.0, 20.0
for _ in range(60):
    mid = (lo + hi) / 2
    if 100 * pmt(P25 * 0.8, mid, 30) / (inc25 / 12) > target:
        hi = mid
    else:
        lo = mid
rate_to_match_2020 = lo
price_to_match_2020 = target / 100 * (inc25 / 12) / pmt(1, r25["rate_pct"], 30) / 0.8
income_to_match_2020 = 12 * pmt(P25 * 0.8, r25["rate_pct"], 30) / (target / 100)
# taxes and insurance (assumption ranges, not measured)
piti = {}
for y in (2020, 2025):
    rr = next(r for r in rows if r["year"] == y)
    piti[y] = {f"tax{t}_ins{i}": 100 * (rr["pi_monthly_20down"] + rr["new_home_median_usd"] * (t + i) / 100 / 12)
               / (rr["ind_median_weekly_x52"] / 12)
               for t, i in zip(ASSUMPTIONS["property_tax_pct_of_price_range"], ASSUMPTIONS["insurance_pct_of_price_range"])}

# --- cross-checks ---
def g(a, b):
    return 100 * (b / a - 1)

hpi = M["hpi_at_annual_mean"]
nm = M["nmdb_new_annual"]
checks = {
    "growth_2020_2025_pct": {
        "census_new_home_median": g(M["nrs_median"]["2020"], M["nrs_median"]["2025"]),
        "fhfa_hpi_all_transactions_annual_mean": g(hpi["2020"][0], hpi["2025"][0]),
        "nmdb_avg_purchase_price": g(nm["2020"]["AVE_PROPVAL"], nm["2025"]["AVE_PROPVAL"]),
        "median_new_home_price_per_sqft": g(M["ppsf_median_us"]["2020"], M["ppsf_median_us"]["2025"]),
        "median_weekly_earnings": g(bls("LEU0252881500", 2020)[0], bls("LEU0252881500", 2025)[0]),
        "cpi_u": g(bls("CUUR0000SA0", 2020)[0], bls("CUUR0000SA0", 2025)[0]),
    },
    "growth_2002_2025_pct": {
        "census_new_home_median": g(M["nrs_median"]["2002"], M["nrs_median"]["2025"]),
        "median_new_home_price_per_sqft": g(M["ppsf_median_us"]["2002"], M["ppsf_median_us"]["2025"]),
        "fhfa_hpi_all_transactions_annual_mean": g(hpi["2002"][0], hpi["2025"][0]),
    },
    "growth_1976_2025_hpi_vs_new_median_pct": {
        "fhfa_hpi_all_transactions_annual_mean": g(hpi["1976"][0], hpi["2025"][0]),
        "census_new_home_median": g(M["nrs_median"]["1976"], M["nrs_median"]["2025"]),
        "cpi_u": g(bls("CUUR0000SA0", 1976)[0], bls("CUUR0000SA0", 2025)[0]),
    },
    "rate_2008_mirs_vs_nmdb": [M["mirs"]["2008"][0], nm["2008"]["AVE_INTRATE"]],
    "rate_2018_mirs_vs_nmdb": [M["mirs"]["2018"][0], nm.get("2018", {}).get("AVE_INTRATE")],
    "nmdb_payment_check_2025": {
        "reported_AVE_PAYMENT": nm["2025"]["AVE_PAYMENT"],
        "computed_PI_on_AVE_LOANAMT_at_AVE_INTRATE_30y": pmt(nm["2025"]["AVE_LOANAMT"] * 1000, nm["2025"]["AVE_INTRATE"], 30),
    },
    "nmdb_payment_check_2021": {
        "reported_AVE_PAYMENT": nm["2021"]["AVE_PAYMENT"],
        "computed_PI_on_AVE_LOANAMT_at_AVE_INTRATE_30y": pmt(nm["2021"]["AVE_LOANAMT"] * 1000, nm["2021"]["AVE_INTRATE"], 30),
    },
    "concept_gap_1970": {"census_new_home_median": M["nrs_median"]["1970"],
                         "mirs_avg_purchase_price_conventional": M["mirs"]["1970"][5] * 1000},
    "concept_gap_2008": {"census_new_home_median": M["nrs_median"]["2008"],
                         "mirs_avg_purchase_price_conventional": M["mirs"]["2008"][5] * 1000,
                         "nmdb_avg_purchase_price": nm["2008"]["AVE_PROPVAL"] * 1000},
}

# --- supply vs households (crude, flagged) ---
hv = M["hvs15"]
co = M["completions"]
spans = [(1982, 1990), (1990, 2000), (2000, 2010), (2010, 2020), (2020, 2025)]
supply = []
for a, b in spans:
    comp = sum(co[str(y)][0] for y in range(a + 1, b + 1) if str(y) in co)
    comp1 = sum(co[str(y)][1] for y in range(a + 1, b + 1) if str(y) in co)
    dh = hv[str(b)]["households_k"] - hv[str(a)]["households_k"]
    supply.append(dict(span=f"{a}-{b}", completions_total_k=comp, completions_1unit_k=comp1,
                       household_change_k=dh, completions_per_new_household=comp / dh if dh else None))

# --- lock-in ---
no = M["nmdb_out"]
latest_q = max(no)
lock = {q: dict(avg_outstanding_rate=no[q]["AVE_INTRATE"],
                share_below_3=no[q]["PCT_INTRATE_LT_3"],
                share_below_4=no[q]["PCT_INTRATE_LT_3"] + no[q]["PCT_INTRATE_3_4"],
                share_6_plus=no[q]["PCT_INTRATE_GE_6"]) for q in ["2013Q1", "2019Q4", "2021Q4", "2023Q4", "2025Q4", latest_q]}
lock["new_purchase_rate_2025Q4"] = M["nmdb_new_q_latest"]["2025Q4"]["AVE_INTRATE"]

out = dict(assumptions=ASSUMPTIONS, periods=rows,
           sensitivity_2025=dict(rate=sens_rate, price=sens_price, monthly_pi_by_down_payment=sens_down,
                                 years_to_save_20pct_by_savings_rate=sens_save,
                                 rate_to_match_2020_burden=rate_to_match_2020,
                                 price_to_match_2020_burden=price_to_match_2020,
                                 income_to_match_2020_burden=income_to_match_2020,
                                 burden_2020_pct=target, piti_share_individual_income_pct=piti),
           cross_checks=checks, supply=supply, lock_in=lock,
           latest_partial=dict(nrs_monthly=M["nrs_monthly_latest"], bls_latest=M["bls_latest"],
                               hpi_purchase_only_latest=M["hpi_po_latest"]))
json.dump(out, open(os.path.join(D, "model_outputs.json"), "w"), indent=1)


def f(x, d=0):
    return "n/a" if x is None else f"{x:,.{d}f}"

print("year | price | real2025 | rate | src | indInc | P/I | PI | PI%ind | PI%dual | prodInc | P/Iprod | PI%prod | yrsSave | sqft | u35own")
for r in rows:
    print(r["year"], f(r["new_home_median_usd"]), f(r["new_home_median_real_2025usd"]), f(r["rate_pct"], 2),
          r["rate_source"][:9], f(r["ind_median_weekly_x52"]), f(r["price_to_individual_income"], 2),
          f(r["pi_monthly_20down"]), f(r["pi_share_individual_income_pct"], 1), f(r["pi_share_dual_income_pct"], 1),
          f(r["prod_nonsup_ahe_x2080"]), f(r["price_to_prod_worker_income"], 2), f(r["pi_share_prod_worker_income_pct"], 1),
          f(r["years_to_save_down20_individual"] or r["years_to_save_down20_prod_worker"], 1),
          f(r["median_sqft"]), f(r["under35_ownership_rate_pct"], 1), sep=" | ")
print(json.dumps({k: v for k, v in out.items() if k not in ("periods", "assumptions")}, indent=1, default=str))

# --- annual burden series 1979-2025 (median new-home price, 20% down, 30y, individual median FT earnings) ---
series = []
for y in range(1979, 2026):
    P = M["nrs_median"].get(str(y)); r, src, _ = rate_for(y); wk = bls("LEU0252881500", y)[0]
    if P and r and wk:
        series.append([y, P, r, src[:9], wk * 52, P / (wk * 52), 100 * pmt(P * 0.8, r, 30) / (wk * 52 / 12)])
with open(os.path.join(D, "model_burden_series_1979_2025.csv"), "w") as fh:
    fh.write("year,new_home_median_usd,rate_pct,rate_source,individual_income_usd,price_to_income,pi_share_pct\n")
    for s in series:
        fh.write(",".join(str(round(v, 3)) if isinstance(v, float) else str(v) for v in s) + "\n")
b25 = series[-1][6]
higher = [s[0] for s in series[:-1] if s[6] >= b25]
print("2025 burden", round(b25, 1), "| years with burden >= 2025:", higher)
print("price/income max years:", sorted(series, key=lambda s: -s[5])[:5])
print("missing years (no rate):", [y for y in range(1979, 2026) if y not in [s[0] for s in series]])
