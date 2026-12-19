"""Episode 006 Phase 2B: extract income, household and validation series.

Usage (from the repository root):
    python3 -I .../research/scripts/build_phase2b.py RAW2B RAW2 AHS_HOUSEHOLD_CSV OUT_DIR

RAW2B: Census CPS historical income tables (h05, h06ar, h12ar, p38ar), hh1.xlsx (converted from hh1.xls)
RAW2:  Phase 2 raw folder (histtab19.xlsx is read from here)
AHS_HOUSEHOLD_CSV: household.csv from "AHS 2023 National PUF v1.1 CSV.zip" (not archived: 410 MB)
Writes OUT_DIR/measured_2b.json and tidy CSVs. Measured values only; nothing is filled in.

CPS tables list some years twice after methodology changes (e.g. "2013 (39)" and "2013 (38)",
"2017 (41)" and "2017 (40)"). The FIRST listed row is kept, which is the one consistent with later
years; the duplicate is recorded in measured_2b.json["cps_duplicates"].
"""
import csv, json, os, re, sys
import openpyxl

RAW2B, RAW2, AHS, OUT = sys.argv[1:5]
os.makedirs(OUT, exist_ok=True)
M = {"cps_duplicates": []}


def rows(path):
    return [list(r) for r in openpyxl.load_workbook(path, read_only=True, data_only=True).active.iter_rows(values_only=True)]


def num(x):
    try:
        return float(str(x).replace(",", "").strip())
    except (TypeError, ValueError):
        return None


def cps_blocks(path, ncols):
    """Return {block_name: {year: [values...]}} for Census CPS historical tables."""
    out, block = {}, None
    for r in rows(path):
        cells = [c for c in r if c is not None]
        if not cells:
            continue
        first = str(cells[0]).strip()
        m = re.match(r"^(\d{4})\b", first)
        if m and len(cells) >= 2 and block:
            y = int(m.group(1))
            vals = [num(c) for c in r[1:1 + ncols]]
            if y in out[block]:
                M["cps_duplicates"].append([os.path.basename(path), block, first])
            else:
                out[block][y] = vals + [first]
        elif len(cells) == 1 and not first.startswith(("Table", "Information", "Footnote", "Source", "(", "Note")):
            block = first
            out.setdefault(block, {})
    return out

# H-5 (all races), H-6 (regions), H-12 (earners): number, median current, median 2025$, mean current, mean 2025$
h5 = cps_blocks(os.path.join(RAW2B, "h05.xlsx"), 5)["All Races"]
h6 = cps_blocks(os.path.join(RAW2B, "h06ar.xlsx"), 5)
h12 = cps_blocks(os.path.join(RAW2B, "h12ar.xlsx"), 5)
# P-38: median earnings of full-time, year-round workers: male n, male current, male 2025$, female n, female current, female 2025$
p38 = list(cps_blocks(os.path.join(RAW2B, "p38ar.xlsx"), 6).values())
p38 = p38[0] if p38 else {}
if not p38:  # P-38 has no block-title row; parse directly
    p38 = {}
    for r in rows(os.path.join(RAW2B, "p38ar.xlsx")):
        m = re.match(r"^(\d{4})\b", str(r[0] or ""))
        if m and int(m.group(1)) not in p38:
            p38[int(m.group(1))] = [num(c) for c in r[1:7]] + [str(r[0])]

def col(d, i):
    return {y: v[i] for y, v in d.items() if v[i] is not None}

M["hh_median_income"] = col(h5, 1)
M["hh_median_income_2025usd_census"] = col(h5, 2)
M["hh_count_k_cps_asec"] = col(h5, 0)
M["region_hh_median_income"] = {b: col(d, 1) for b, d in h6.items()}
M["earners_hh_median_income"] = {b: col(d, 1) for b, d in h12.items()}
M["ftyr_median_earnings_men"] = col(p38, 1)
M["ftyr_median_earnings_women"] = col(p38, 4)
with open(os.path.join(OUT, "census_cps_income_measures.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["year", "hh_median_all", "hh_median_one_earner", "hh_median_two_earners",
                "ftyr_median_earnings_men", "ftyr_median_earnings_women",
                "hh_median_northeast", "hh_median_midwest", "hh_median_south", "hh_median_west"])
    for y in sorted(M["hh_median_income"]):
        w.writerow([y, M["hh_median_income"].get(y), M["earners_hh_median_income"].get("One Earner", {}).get(y),
                    M["earners_hh_median_income"].get("Two Earners", {}).get(y),
                    M["ftyr_median_earnings_men"].get(y), M["ftyr_median_earnings_women"].get(y),
                    *[M["region_hh_median_income"].get(r, {}).get(y) for r in ("Northeast", "Midwest", "South", "West")]])

# HH-1 households (CPS ASEC, thousands)
hh1 = {}
for r in rows(os.path.join(RAW2B, "hh1.xlsx")):
    m = re.match(r"^(\d{4})(\S*)", str(r[0] or ""))
    if m and num(r[1]) and int(m.group(1)) not in hh1:
        hh1[int(m.group(1))] = (num(r[1]), str(r[0]))
M["hh1_households_k"] = hh1

# HVS Table 19: published quarterly homeownership rates by age (under 35 = column 2)
t19, cur = {}, None
for r in rows(os.path.join(RAW2, "hvs_19.xlsx")):
    m = re.match(r"^(\d{4})", str(r[0] or ""))
    if m and num(r[1]) is None:
        cur = int(m.group(1))
    elif cur and str(r[0] or "").strip()[:3] in ("1st", "2nd", "3rd", "4th") and num(r[2]) is not None:
        t19.setdefault(cur, []).append((num(r[1]), num(r[2])))
M["hvs19_quarterly_us_u35"] = t19

# AHS 2023 national PUF: owner-occupied weighted medians (monthly amounts)
def wmed(p):
    p.sort()
    tot = sum(w for _, w in p)
    c = 0
    for v, w in p:
        c += w
        if c >= tot / 2:
            return v

if os.path.exists(AHS):
    cl = lambda s: s.strip("'\"")
    acc = {k: [] for k in ["MARKETVAL", "PROTAXAMT", "INSURAMT", "HOAAMT", "HINCP", "tax_pct_value",
                           "ins_pct_value", "tax_ins_pct_value"]}
    recent = {k: [] for k in ["MARKETVAL", "PROTAXAMT", "INSURAMT", "tax_ins_pct_value"]}
    with open(AHS) as f:
        r = csv.reader(f)
        h = next(r)
        ix = {k: i for i, k in enumerate(h)}
        for row in r:
            if cl(row[ix["TENURE"]]) != "1":
                continue
            w = float(row[ix["WEIGHT"]])
            g = {k: float(cl(row[ix[k]])) for k in ["MARKETVAL", "PROTAXAMT", "INSURAMT", "HOAAMT", "HINCP", "HHMOVE"]}
            for k in ["MARKETVAL", "PROTAXAMT", "INSURAMT", "HOAAMT", "HINCP"]:
                if g[k] >= 0:
                    acc[k].append((g[k], w))
            if g["MARKETVAL"] > 0 and g["PROTAXAMT"] >= 0 and g["INSURAMT"] >= 0:
                t, i_ = 1200 * g["PROTAXAMT"] / g["MARKETVAL"], 1200 * g["INSURAMT"] / g["MARKETVAL"]
                acc["tax_pct_value"].append((t, w)); acc["ins_pct_value"].append((i_, w)); acc["tax_ins_pct_value"].append((t + i_, w))
                if g["HHMOVE"] >= 2019:  # moved in 2019 or later: closer to recent buyers
                    for k in ["MARKETVAL", "PROTAXAMT", "INSURAMT"]:
                        recent[k].append((g[k], w))
                    recent["tax_ins_pct_value"].append((t + i_, w))
    M["ahs2023_owner_medians"] = {k: wmed(v) for k, v in acc.items()}
    M["ahs2023_owner_moved_2019plus_medians"] = {k: wmed(v) for k, v in recent.items()}
    M["ahs2023_n_owner_records"] = len(acc["MARKETVAL"])

json.dump(M, open(os.path.join(OUT, "measured_2b.json"), "w"), indent=1, default=str)
print("ok", {k: (len(v) if hasattr(v, "__len__") else v) for k, v in M.items()})
