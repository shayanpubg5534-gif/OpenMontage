"""Episode 006 Phase 2: extract measured series from primary-source files.

Usage (from the repository root):
    python3 -I epoch-ledger/episodes/american-housing-affordability/research/scripts/build_evidence.py RAW_DIR OUT_DIR

RAW_DIR holds the downloaded source files (see ../DATASETS.md for names and URLs).
OUT_DIR receives one tidy CSV per measured series plus measured.json.

Rules this script follows:
- Measured values only. No interpolation, no gap filling. A missing observation stays missing.
- Each series keeps its own concept (new-home median price, mortgage average purchase price,
  repeat-sales index, etc.). Nothing is merged across concepts here; see model.py for the
  calculations, which are labelled as calculations.
- Partial years are flagged with the number of months/quarters observed.
"""
import csv, glob, json, os, re, sys
from collections import defaultdict
import openpyxl

RAW, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
M = {}  # measured.json


def rows(path, sheet=None):
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    ws = wb[sheet] if sheet else wb[wb.sheetnames[0]]
    return [list(r) for r in ws.iter_rows(values_only=True)]


def num(x):
    if x is None:
        return None
    s = str(x).strip().replace(",", "")
    try:
        return float(s)
    except ValueError:
        return None


def year(x):
    m = re.match(r"^\s*(\d{4})", str(x or ""))
    return int(m.group(1)) if m else None


def write(name, header, data):
    with open(os.path.join(OUT, name), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(data)


# --- Census NRS: median and average sales price of new single-family houses sold (annual) ---
nrs = {}
for r in rows(os.path.join(RAW, "nrs_price.xlsx"), "Annual"):
    y = year(r[0])
    if y and num(r[1]):
        nrs[y] = (num(r[1]), num(r[2]))
write("census_nrs_new_home_price_annual.csv", ["year", "median_usd", "average_usd"],
      [[y, *v] for y, v in sorted(nrs.items())])
M["nrs_median"] = {y: v[0] for y, v in nrs.items()}
M["nrs_average"] = {y: v[1] for y, v in nrs.items()}

# monthly (latest partial-year observations)
mon = []
cur = None
for r in rows(os.path.join(RAW, "nrs_price.xlsx"), "Monthly"):
    d0 = r[0]
    if hasattr(d0, "year") and num(r[1]):  # first column is a date (month start)
        mon.append([d0.year, d0.month, num(r[1]), num(r[2]) if len(r) > 2 else None])
    elif str(d0 or "").startswith("Note"):
        M["nrs_monthly_note"] = str(d0)
write("census_nrs_new_home_price_monthly.csv", ["year", "month", "median_usd", "average_usd"], mon)
M["nrs_monthly_latest"] = mon[-6:]

# regional medians (annual)
reg = {}
for r in rows(os.path.join(RAW, "nrs_pricereg.xlsx"), "Q6-Price Ann"):
    y = year(r[0])
    if y and num(r[1]):
        reg[y] = [num(v) for v in r[1:6]]
write("census_nrs_new_home_median_price_by_region_annual.csv",
      ["year", "us", "northeast", "midwest", "south", "west"], [[y, *v] for y, v in sorted(reg.items())])
M["nrs_region_median"] = reg

# --- Census Characteristics of New Housing: median sq ft, median lot, median price per sq ft ---
def chars(fname, sheet):
    out = {}
    for r in rows(os.path.join(RAW, "conv", fname), sheet):
        y = year(r[0])
        vals = [num(v) for v in r[1:11]]
        if y and vals and vals[0]:
            out[y] = vals
    return out

sq = chars("chars_soldsqft.xlsx", "SoldMedAvgSF")
lot = chars("chars_soldlot.xlsx", "MALotSizeSold")
ppsf = chars("chars_soldpricesqft.xlsx", "SoldMedAvgPPSF")
hdr = ["year", "median_us", "median_ne", "median_mw", "median_s", "median_w",
       "average_us", "average_ne", "average_mw", "average_s", "average_w"]
write("census_chars_new_sold_median_sqft.csv", hdr, [[y, *v] for y, v in sorted(sq.items())])
write("census_chars_new_sold_median_lot_sqft.csv", hdr, [[y, *v] for y, v in sorted(lot.items())])
write("census_chars_new_sold_median_price_per_sqft.csv", hdr, [[y, *v] for y, v in sorted(ppsf.items())])
sqc = chars("chars_compsqft.xlsx", "SFTotalMedAvgSqFt")  # all COMPLETED single-family (from 1973)
write("census_chars_new_completed_median_sqft.csv", hdr, [[y, *v] for y, v in sorted(sqc.items())])
M["sqft_completed_median_us"] = {y: v[0] for y, v in sqc.items()}
M["sqft_median_us"] = {y: v[0] for y, v in sq.items()}
M["sqft_median_region"] = {y: v[0:5] for y, v in sq.items()}
M["lot_median_us"] = {y: v[0] for y, v in lot.items()}
M["ppsf_median_us"] = {y: v[0] for y, v in ppsf.items()}

# --- FHFA MIRS Table 10 (annual, conventional single-family purchase mortgages, all homes) ---
mirs = {}
for r in rows(os.path.join(RAW, "conv", "mirs_t10.xlsx")):
    y = year(r[0])
    v = [num(x) for x in r[1:8]]
    if y and v[0]:
        mirs[y] = v
write("fhfa_mirs_table10_annual.csv",
      ["year", "contract_rate_pct", "fees_pct", "effective_rate_pct", "term_years",
       "loan_amount_k", "purchase_price_k", "loan_to_price_pct"], [[y, *v] for y, v in sorted(mirs.items())])
M["mirs"] = mirs

# --- FHFA NMDB new originations, national, home purchase, annual ---
def nmdb(path, market, wanted, freq_key):
    out = defaultdict(dict)
    with open(path, encoding="latin-1") as f:
        for d in csv.DictReader(f):
            if d["GEONAME"] == "United States" and d["MARKET"] == market and d["SERIESID"] in wanted:
                out[d[freq_key]][d["SERIESID"]] = (num(d["VALUE1"]), num(d["VALUE2"]), d["SUPPRESSED"])
    return out

NEW = ["AVE_INTRATE", "AVE_PROPVAL", "AVE_LOANAMT", "AVE_PAYMENT", "AVE_LTV", "AVE_DTI",
       "PCT_FTHB", "AVE_AGE_BORROWER", "PCT_TERM_FRM_30", "PCT_TWOBOR", "TOT_ORIG", "PCT_OWNOCC"]
ann_files = glob.glob(os.path.join(RAW, "nmdbnew_annual", "*.csv"))
nm_a = nmdb(ann_files[0], "All Mortgages (Home Purchase)", NEW, "PERIOD") if ann_files else {}
nm_q = nmdb(glob.glob(os.path.join(RAW, "nmdbnew", "*.csv"))[0], "All Mortgages (Home Purchase)", NEW, "PERIOD")
for name, d in [("fhfa_nmdb_new_purchase_national_annual.csv", nm_a),
                ("fhfa_nmdb_new_purchase_national_quarterly.csv", nm_q)]:
    write(name, ["period"] + [f"{s}_v1" for s in NEW] + [f"{s}_v2" for s in NEW],
          [[p] + [d[p].get(s, (None,))[0] for s in NEW] + [d[p].get(s, (None, None))[1] for s in NEW]
           for p in sorted(d)])
M["nmdb_new_annual"] = {p: {s: v[0] for s, v in d.items()} for p, d in nm_a.items()}
M["nmdb_new_q_latest"] = {p: {s: v[0] for s, v in nm_q[p].items()} for p in sorted(nm_q)[-4:]}

# --- FHFA NMDB outstanding, national, all mortgages, quarterly (lock-in) ---
OUTS = ["AVE_INTRATE", "PCT_INTRATE_LT_3", "PCT_INTRATE_3_4", "PCT_INTRATE_4_5", "PCT_INTRATE_5_6",
        "PCT_INTRATE_GE_6", "TOT_LOANS", "TOT_UPB", "AVE_MTMLTV"]
no = nmdb(glob.glob(os.path.join(RAW, "nmdb", "*.csv"))[0], "All Mortgages", OUTS, "PERIOD")
write("fhfa_nmdb_outstanding_national_quarterly.csv", ["period"] + OUTS,
      [[p] + [no[p].get(s, (None,))[0] for s in OUTS] for p in sorted(no)])
M["nmdb_out"] = {p: {s: v[0] for s, v in no[p].items()} for p in sorted(no)}

# --- BLS (API v2 JSON responses; key injected by proxy, never stored) ---
bls = defaultdict(dict)
for f in sorted(glob.glob(os.path.join(RAW, "bls", "*.json"))):
    for s in json.load(open(f))["Results"]["series"]:
        for o in s["data"]:
            if o["value"] not in ("-", ""):
                bls[s["seriesID"]][(int(o["year"]), o["period"])] = float(o["value"])
blsrows = []
for sid, d in bls.items():
    for (y, p), v in sorted(d.items()):
        blsrows.append([sid, y, p, v])
write("bls_series_observations.csv", ["series_id", "year", "period", "value"], blsrows)


def annual(sid, y):
    """Published annual average where BLS publishes one (M13 for CPI, Q05 for CPS weekly
    earnings). For CES hourly earnings the API returns no annual average, so the mean of the
    published monthly values is computed and flagged."""
    d = bls[sid]
    if (y, "M13") in d:
        return d[(y, "M13")], "published annual average (M13)", 12
    if (y, "Q05") in d:
        return d[(y, "Q05")], "published annual average (Q05)", 4
    ms = [d[(y, f"M{i:02d}")] for i in range(1, 13) if (y, f"M{i:02d}") in d]
    qs = [d[(y, f"Q0{i}")] for i in range(1, 5) if (y, f"Q0{i}") in d]
    if ms:
        return sum(ms) / len(ms), f"mean of {len(ms)} published monthly values (computed)", len(ms)
    if qs:
        return sum(qs) / len(qs), f"mean of {len(qs)} published quarterly values (computed)", len(qs)
    return None, "not available", 0

M["bls_annual"] = {}
for sid in bls:
    ys = sorted({y for y, _ in bls[sid]})
    M["bls_annual"][sid] = {y: annual(sid, y) for y in ys}
write("bls_annual_values.csv", ["series_id", "year", "value", "basis", "periods_observed"],
      [[sid, y, *M["bls_annual"][sid][y]] for sid in M["bls_annual"] for y in sorted(M["bls_annual"][sid])])
M["bls_latest"] = {sid: max((k for k in d if k[1] not in ("M13", "Q05")), key=lambda k: (k[0], k[1]))
                   for sid, d in bls.items()}
M["bls_latest"] = {sid: [k[0], k[1], bls[sid][k]] for sid, k in M["bls_latest"].items()}

# --- Census HVS Table 15: households and owners by age (annual, 1982-) ---
h = rows(os.path.join(RAW, "hvs_15.xlsx"))
hvs = {}
i = 0
while i < len(h):
    r = h[i]
    if str(r[0] or "").startswith("Age of House"):
        cols = [(j, year(c)) for j, c in enumerate(r) if year(c)]
        flag = {yy: str(r[j]) for j, yy in cols}
        k = next((kk for kk in range(i + 1, i + 5) if str(h[kk][0] or "").startswith("United States")), None)
        if k is None:  # family-type sub-tables share the header; only the US-total block is used
            i += 1
            continue
        tot = h[k]
        u35 = None
        for kk in range(k + 1, min(k + 30, len(h))):
            if "Less than 35" in str(h[kk][0] or ""):
                u35 = h[kk]
                break
        for j, yy in cols:
            hvs[yy] = dict(households_k=num(tot[j]), owners_k=num(tot[j + 1]),
                           u35_households_k=num(u35[j]) if u35 else None,
                           u35_owners_k=num(u35[j + 1]) if u35 else None, label=flag[yy])
        i = k
    i += 1
for yy, d in hvs.items():
    d["ownership_rate_pct"] = round(100 * d["owners_k"] / d["households_k"], 1) if d["households_k"] else None
    d["u35_ownership_rate_pct"] = (round(100 * d["u35_owners_k"] / d["u35_households_k"], 1)
                                   if d["u35_households_k"] else None)
write("census_hvs15_households_owners_by_age_annual.csv",
      ["year", "label", "households_k", "owners_k", "ownership_rate_pct_computed",
       "u35_households_k", "u35_owners_k", "u35_ownership_rate_pct_computed"],
      [[y, d["label"], d["households_k"], d["owners_k"], d["ownership_rate_pct"], d["u35_households_k"],
        d["u35_owners_k"], d["u35_ownership_rate_pct"]] for y, d in sorted(hvs.items())])
M["hvs15"] = hvs

# --- Census NRC: housing starts and completions (annual, thousands) ---
def nrc(fname):
    out = {}
    for r in rows(os.path.join(RAW, fname), "Annual"):
        y = year(r[0])
        if y and num(r[1]):
            out[y] = (num(r[1]), num(r[2]))
    return out
st, co = nrc("nrc_starts.xlsx"), nrc("nrc_comps.xlsx")
write("census_nrc_starts_completions_annual.csv",
      ["year", "starts_total_k", "starts_1unit_k", "completions_total_k", "completions_1unit_k"],
      [[y, *(st.get(y, (None, None))), *(co.get(y, (None, None)))] for y in sorted(set(st) | set(co))])
M["starts"], M["completions"] = st, co

# --- FHFA HPI: national, all-transactions (quarterly, NSA) and purchase-only (monthly, SA) ---
hpi_at, hpi_po = {}, {}
with open(os.path.join(RAW, "fhfa_hpi_master.csv")) as f:
    for d in csv.DictReader(f):
        if d["place_name"] != "United States" or d["hpi_type"] != "traditional":
            continue
        key = (int(d["yr"]), int(d["period"]))
        if d["hpi_flavor"] == "all-transactions" and d["frequency"] == "quarterly":
            hpi_at[key] = num(d["index_nsa"])
        if d["hpi_flavor"] == "purchase-only" and d["frequency"] == "monthly":
            hpi_po[key] = (num(d["index_nsa"]), num(d["index_sa"]))
write("fhfa_hpi_us_all_transactions_quarterly_nsa.csv", ["year", "quarter", "index_nsa_1980q1_100"],
      [[*k, v] for k, v in sorted(hpi_at.items())])
write("fhfa_hpi_us_purchase_only_monthly.csv", ["year", "month", "index_nsa", "index_sa"],
      [[*k, *v] for k, v in sorted(hpi_po.items())])
M["hpi_at_annual_mean"] = {}
for y in sorted({k[0] for k in hpi_at}):
    qs = [hpi_at[(y, q)] for q in range(1, 5) if (y, q) in hpi_at]
    M["hpi_at_annual_mean"][y] = (sum(qs) / len(qs), len(qs))
M["hpi_po_latest"] = [*max(hpi_po), *hpi_po[max(hpi_po)]]

json.dump(M, open(os.path.join(OUT, "measured.json"), "w"), indent=1, default=str)
print("wrote", len(os.listdir(OUT)), "files to", OUT)
