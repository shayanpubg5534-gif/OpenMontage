"""Episode 006 Phase 2B: robustness model.

Usage (from the repository root, after build_evidence.py and build_phase2b.py):
    python3 -I .../research/scripts/model_2b.py DERIVED_DIR

The model:
- tests every headline comparison against SEVEN income definitions, each kept separate (none is
  spliced to another);
- tests down payments of 5%, 10% and 20%, with mortgage insurance as a labelled assumption;
- separates gross income, P&I, and PITI (P&I + tax + insurance; not every ownership cost);
- verifies the payment formula independently, and the inflation adjustment against the
  Census Bureau's own deflator;
- validates homeownership rates against published HVS Table 19;
- tests the NMDB average-payment field.

It writes model_2b_outputs.json and model_2b_vertical.md (the mobile-friendly comparison).
"""
import json, os, sys

D = sys.argv[1]
M1 = json.load(open(os.path.join(D, "measured.json")))
M2 = json.load(open(os.path.join(D, "measured_2b.json")))

YEARS = [1970, 1981, 1982, 1987, 2008, 2020, 2021, 2025]
TERM = 30

# ---------- assumptions (labelled; none of these is measured) ----------
A = {
    "savings_rate_pct_of_gross": [5, 10, 15],  # base 10
    "pmi_annual_pct_of_loan": {"5": [0.4, 0.6, 1.0], "10": [0.3, 0.45, 0.8], "20": [0, 0, 0]},  # low/base/high
    "pmi_note": "Conventional private mortgage insurance; no cleared official source (hud.gov blocked; "
                "industry rate cards not licensed). Range is an assumption.",
    "tax_ins_basis": "AHS 2023 measured median ratios for owner-occupied homes, applied to other years "
                     "as an ASSUMPTION (no comparable measured history cleared)",
    "ahe_hours_per_year": 2080,
    "weeks_per_year": 52,
}


def pmt(L, rate, years=TERM):
    i = rate / 1200
    n = round(years * 12)
    return L * i / (1 - (1 + i) ** -n)


def amortise_check(L, rate, years=TERM):
    """Independent check: simulate the schedule and confirm the balance reaches zero."""
    p, bal = pmt(L, rate, years), L
    for _ in range(round(years * 12)):
        bal = bal * (1 + rate / 1200) - p
    return abs(bal) < 1e-6 * L


def g(d, y):
    v = d.get(str(y))
    return v[0] if isinstance(v, list) else v


def bls(sid, y):
    v = M1["bls_annual"].get(sid, {}).get(str(y))
    return v[0] if v else None


def rate(y):
    m = M1["mirs"].get(str(y))
    if m and y <= 2018:
        return m[0], "MIRS contract (conventional; FRM+ARM mix)", m[2]
    n = M1["nmdb_new_annual"].get(str(y), {}).get("AVE_INTRATE")
    return n, "NMDB average contract (all purchase loans)", None


INCOMES = {
    "A_household_median_all (Census H-5)": lambda y: g(M2["hh_median_income"], y),
    "B_one_earner_household_median (Census H-12, 1987+)": lambda y: g(M2["earners_hh_median_income"]["One Earner"], y),
    "C_two_earner_household_median (Census H-12, 1987+)": lambda y: g(M2["earners_hh_median_income"]["Two Earners"], y),
    "D_ftyr_median_earnings_men (Census P-38)": lambda y: g(M2["ftyr_median_earnings_men"], y),
    "E_ftyr_median_earnings_women (Census P-38)": lambda y: g(M2["ftyr_median_earnings_women"], y),
    "F_ft_median_weekly_x52 (BLS CPS, 1979+)": lambda y: (bls("LEU0252881500", y) or 0) * 52 or None,
    "G_prod_nonsup_avg_hourly_x2080 (BLS CES; average, assumption on hours)": lambda y: (bls("CES0500000008", y) or 0) * 2080 or None,
}

# ---------- core rows per year ----------
cpi25 = bls("CUUR0000SA0", 2025)
out = {"assumptions": A, "years": {}, "checks": {}}
for y in YEARS:
    P = M1["nrs_median"].get(str(y))
    r, rsrc, eff = rate(y)
    row = {"price": P, "rate": r, "rate_source": rsrc, "effective_rate_incl_fees": eff,
           "price_real_2025_cpiu": P * cpi25 / bls("CUUR0000SA0", y)}
    # Census's own 2025-dollar factor (implied by H-5: 2025$ median / current median)
    hc, hr = M2["hh_median_income"].get(str(y)), M2["hh_median_income_2025usd_census"].get(str(y))
    row["price_real_2025_census_factor"] = P * hr / hc if hc and hr else None
    for dp in (5, 10, 20):
        L = P * (1 - dp / 100)
        pi = pmt(L, r)
        mi = [L * x / 100 / 12 for x in A["pmi_annual_pct_of_loan"][str(dp)]]
        row[f"dp{dp}"] = {"down_payment": P * dp / 100, "loan": L, "pi": pi, "pmi_low_base_high": mi}
    t = M2["ahs2023_owner_medians"]
    row["tax_monthly_assumed"] = P * t["tax_pct_value"] / 100 / 12
    row["insurance_monthly_assumed"] = P * t["ins_pct_value"] / 100 / 12
    row["full_cost_dp20"] = row["dp20"]["pi"] + row["tax_monthly_assumed"] + row["insurance_monthly_assumed"]
    row["full_cost_dp5_base"] = (row["dp5"]["pi"] + row["dp5"]["pmi_low_base_high"][1]
                                 + row["tax_monthly_assumed"] + row["insurance_monthly_assumed"])
    inc = {}
    for name, f in INCOMES.items():
        I = f(y)
        if not I:
            inc[name] = None
            continue
        inc[name] = {
            "income": I,
            "price_to_income": P / I,
            "pi_share_dp20_pct": 100 * row["dp20"]["pi"] / (I / 12),
            "full_cost_share_dp20_pct": 100 * row["full_cost_dp20"] / (I / 12),
            "full_cost_share_dp5_pct": 100 * row["full_cost_dp5_base"] / (I / 12),
            "years_to_save_dp20": {s: row["dp20"]["down_payment"] / (I * s / 100) for s in A["savings_rate_pct_of_gross"]},
            "years_to_save_dp5": {s: row["dp5"]["down_payment"] / (I * s / 100) for s in A["savings_rate_pct_of_gross"]},
        }
    row["by_income"] = inc
    hv = M1["hvs15"].get(str(y)) or {}
    row["u35_rate_computed_t15"] = hv.get("u35_ownership_rate_pct")
    q = M2["hvs19_quarterly_us_u35"].get(str(y))
    row["u35_rate_published_t19_mean_of_quarters"] = sum(x[1] for x in q) / len(q) if q else None
    row["sqft_sold"] = M1["sqft_median_us"].get(str(y))
    row["sqft_completed"] = M1["sqft_completed_median_us"].get(str(y))
    row["lot_sold"] = M1["lot_median_us"].get(str(y))
    out["years"][y] = row

# ---------- robustness: do the conclusions survive every income definition? ----------
rob = {}
for name in INCOMES:
    v = {y: out["years"][y]["by_income"][name] for y in YEARS}
    have = [y for y in YEARS if v[y]]
    rob[name] = {
        "years_available": have,
        "price_to_income": {y: round(v[y]["price_to_income"], 2) for y in have},
        "pi_share_pct": {y: round(v[y]["pi_share_dp20_pct"], 1) for y in have},
        "years_to_save_20pct_at_10pct": {y: round(v[y]["years_to_save_dp20"][10], 1) for y in have},
        "test_price_to_income_2025_above_all_earlier": all(v[2025]["price_to_income"] > v[y]["price_to_income"]
                                                            for y in have if y < 2020),
        "test_pi_share_1981_above_2025": (v[1981]["pi_share_dp20_pct"] > v[2025]["pi_share_dp20_pct"]) if v.get(1981) else None,
        "test_pi_share_2025_above_2020": v[2025]["pi_share_dp20_pct"] > v[2020]["pi_share_dp20_pct"],
        "test_save_years_2025_above_1981": (v[2025]["years_to_save_dp20"][10] > v[1981]["years_to_save_dp20"][10]) if v.get(1981) else None,
    }
out["robustness"] = rob

# ---------- household-income burden series 1967-2025 ----------
ser = []
for y in range(1967, 2026):
    P, (r, src, _), I = M1["nrs_median"].get(str(y)), rate(y), M2["hh_median_income"].get(str(y))
    if P and r and I:
        ser.append([y, P, r, I, P / I, 100 * pmt(0.8 * P, r) * 12 / I, 0.2 * P / (0.1 * I)])
with open(os.path.join(D, "model_2b_household_series_1967_2025.csv"), "w") as f:
    f.write("year,new_home_median,rate_pct,hh_median_income,price_to_hh_income,pi_share_hh_pct,years_save_20pct_at_10pct\n")
    for s in ser:
        f.write(",".join(f"{x:.3f}" if isinstance(x, float) else str(x) for x in s) + "\n")
b25 = ser[-1]
out["household_series"] = {
    "years_pi_share_at_or_above_2025": [s[0] for s in ser[:-1] if s[5] >= b25[5]],
    "years_price_to_income_at_or_above_2025": [s[0] for s in ser[:-1] if s[4] >= b25[4]],
    "max_price_to_income": max(ser, key=lambda s: s[4])[:5],
    "max_years_to_save": max(ser, key=lambda s: s[6])[0:1] + [round(max(s[6] for s in ser), 2)],
    "min_pi_share": min(ser, key=lambda s: s[5])[0:1] + [round(min(s[5] for s in ser), 1)],
}

# ---------- independent checks ----------
out["checks"]["payment_textbook_100k_6pct_30y"] = round(pmt(100000, 6.0), 2)  # 599.55 expected
out["checks"]["amortisation_balance_zero_all_years"] = all(
    amortise_check(out["years"][y]["dp20"]["loan"], out["years"][y]["rate"]) for y in YEARS)
out["checks"]["deflators_1970_to_2025"] = {
    "cpi_u_multiplier": cpi25 / bls("CUUR0000SA0", 1970),
    "census_income_table_multiplier": M2["hh_median_income_2025usd_census"]["1970"] / M2["hh_median_income"]["1970"],
}
# NMDB payment field: gap between reported average payment and computed P&I, as % of average value
nm = M1["nmdb_new_annual"]
gap = {}
for y in sorted(nm):
    d = nm[y]
    if all(d.get(k) for k in ("AVE_PAYMENT", "AVE_LOANAMT", "AVE_INTRATE", "AVE_PROPVAL")):
        pi = pmt(d["AVE_LOANAMT"] * 1000, d["AVE_INTRATE"])
        gap[y] = {"reported": d["AVE_PAYMENT"], "computed_pi_30y": round(pi), "gap": round(d["AVE_PAYMENT"] - pi),
                  "gap_annual_pct_of_avg_value": round(1200 * (d["AVE_PAYMENT"] - pi) / (d["AVE_PROPVAL"] * 1000), 2)}
out["checks"]["nmdb_payment_gap"] = gap
out["checks"]["ahs2023_tax_plus_insurance_pct_of_value_median"] = round(M2["ahs2023_owner_medians"]["tax_ins_pct_value"], 2)

# ---------- supply vs household growth (CPS ASEC HH-1, March of each year) ----------
hh = M2["hh1_households_k"]
co = M1["completions"]
sup = []
for a, b in [(1970, 1980), (1980, 1990), (1990, 2000), (2000, 2010), (2010, 2020), (2020, 2025)]:
    comp = sum(co[str(y)][0] for y in range(a, b) if str(y) in co)  # completions during years a..b-1
    dh = hh[str(b)][0] - hh[str(a)][0]
    sup.append({"span": f"Mar {a} to Mar {b}", "completions_k": round(comp), "household_change_k": round(dh),
                "completions_per_added_household": round(comp / dh, 2)})
out["supply_hh1"] = sup

# ---------- regional price to household income ----------
reg = {}
for y in (1975, 1981, 2008, 2020, 2025):
    rp = M1["nrs_region_median"].get(str(y))
    if not rp:
        continue
    reg[y] = {}
    for k, name in zip(range(5), ["United States", "Northeast", "Midwest", "South", "West"]):
        I = M2["region_hh_median_income"][name].get(str(y))
        reg[y][name] = round(rp[k] / I, 2) if I else None
out["regional_price_to_hh_income"] = reg

json.dump(out, open(os.path.join(D, "model_2b_outputs.json"), "w"), indent=1, default=str)

# ---------- vertical (mobile) comparison ----------
def f0(x):
    return "n/a" if x is None else f"${x:,.0f}"

L = ["# Vertical historical comparison (generated by scripts/model_2b.py)\n",
     "Median **new** single-family house sold (Census). This is NOT the same house across years. "
     "Payments assume a 30-year fixed loan. Tax and insurance use measured 2023 AHS ratios applied as an assumption. "
     "Income measures are never mixed.\n"]
for y in YEARS:
    r = out["years"][y]
    L.append(f"\n## {y}\n")
    L.append(f"- Median new-home price: **{f0(r['price'])}** (CPI-U 2025$: {f0(r['price_real_2025_cpiu'])}; "
             f"Census income-table factor: {f0(r['price_real_2025_census_factor'])})")
    L.append(f"- Mortgage rate: **{r['rate']:.2f}%**, {r['rate_source']}"
             + (f"; with fees: {r['effective_rate_incl_fees']:.2f}%" if r['effective_rate_incl_fees'] else ""))
    L.append(f"- Median floor area (sold / completed): {r['sqft_sold'] or 'n/a'} / {r['sqft_completed'] or 'n/a'} sq ft. "
             f"Median lot: {r['lot_sold'] or 'n/a'} sq ft")
    for dp in (5, 10, 20):
        d = r[f"dp{dp}"]
        L.append(f"- {dp}% down: deposit {f0(d['down_payment'])}; P&I {f0(d['pi'])}/mo"
                 + (f"; plus mortgage insurance {f0(d['pmi_low_base_high'][0])}–{f0(d['pmi_low_base_high'][2])}/mo (assumption)" if dp < 20 else ""))
    L.append(f"- PITI at 20% down (P&I + tax + insurance; excludes maintenance, HOA, utilities, closing costs): {f0(r['full_cost_dp20'])}/mo")
    for name, v in r["by_income"].items():
        if v:
            L.append(f"  - {name.split(' (')[0][2:].replace('_', ' ')}: income {f0(v['income'])}; "
                     f"price/income **{v['price_to_income']:.2f}**; P&I share {v['pi_share_dp20_pct']:.0f}%; "
                     f"PITI share {v['full_cost_share_dp20_pct']:.0f}%; years to save 20% at 10%: {v['years_to_save_dp20'][10]:.1f}")
    if r["u35_rate_computed_t15"] or r["u35_rate_published_t19_mean_of_quarters"]:
        p = r["u35_rate_published_t19_mean_of_quarters"]
        L.append(f"- Under-35 homeownership: computed {r['u35_rate_computed_t15']}%; "
                 f"published quarterly mean {('%.1f%%' % p) if p else 'n/a (Table 19 starts 1994)'}")
open(os.path.join(D, "model_2b_vertical.md"), "w").write("\n".join(L) + "\n")

print(json.dumps({k: out[k] for k in ("robustness", "household_series", "checks", "supply_hh1", "regional_price_to_hh_income")},
                 indent=1, default=str)[:9000])
