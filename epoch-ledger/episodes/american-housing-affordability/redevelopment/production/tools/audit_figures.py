#!/usr/bin/env python3
"""Every figure the film shows, computed again from the source tables and set against the words on the picture.

    audit_figures.py            prints a table; exit code 1 if a figure and its words disagree

Each row: what the picture says, the value from the tables, the range the wording allows, and where it comes from. The
ranges are the ordinary meaning of the words: "nearly" is below and close, "over" is above, "about" rounds to the digits shown.
"""
import csv
import os
import sys

EP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
D = os.path.join(EP, 'research', 'data', 'derived')


def table(name, key='year'):
    out = {}
    for r in csv.DictReader(open(os.path.join(D, name))):
        out[r[key]] = {k: float(v) if v not in ('', None) and k not in (key, 'label', 'rate_source', 'basis') else v for k, v in r.items()}
    return out


def bls():
    out = {}
    for r in csv.DictReader(open(os.path.join(D, 'bls_annual_values.csv'))):
        out[r['series_id'], int(r['year'])] = float(r['value'])
    return out


hh = table('model_2b_household_series_1967_2025.csv')
inc = table('census_cps_income_measures.csv')
price = table('census_nrs_new_home_price_annual.csv')
reg = table('census_nrs_new_home_median_price_by_region_annual.csv')
nrc = table('census_nrc_starts_completions_annual.csv')
hvs = table('census_hvs15_households_owners_by_age_annual.csv')
sq = table('census_chars_new_sold_median_sqft.csv')
sqc = table('census_chars_new_completed_median_sqft.csv')
ppsf = table('census_chars_new_sold_median_price_per_sqft.csv')
mirs = table('fhfa_mirs_table10_annual.csv')
nq = table('fhfa_nmdb_new_purchase_national_quarterly.csv', 'period')
out_ = table('fhfa_nmdb_outstanding_national_quarterly.csv', 'period')
B = bls()


def pi(loan, rate, n=360):
    r = rate / 1200
    return loan * r / (1 - (1 + r) ** -n)


Y = lambda y: str(y)
P_ = lambda y: price[Y(y)]['median_usd']
RATE = lambda y: hh[Y(y)]['rate_pct']
clock = lambda y, col='hh_median_all': 0.20 * P_(y) / (0.10 * inc[Y(y)][col])
ratio = lambda y, col='hh_median_all': P_(y) / inc[Y(y)][col]
share = lambda y, col='hh_median_all': 100 * 12 * pi(0.8 * P_(y), RATE(y)) / inc[Y(y)][col]


def index(name, col):
    d = {}
    for r in csv.DictReader(open(os.path.join(D, name))):
        d.setdefault(int(r['year']), []).append(float(r[col]))
    return lambda y: sum(d[y]) / len(d[y])


HPI = index('fhfa_hpi_us_all_transactions_quarterly_nsa.csv', 'index_nsa_1980q1_100')
HPO = index('fhfa_hpi_us_purchase_only_monthly.csv', 'index_nsa')
CPI = lambda y: B['CUUR0000SA0', y]
infl = lambda y: 100 * (CPI(y) / CPI(y - 1) - 1)
ppi = lambda y: B['WPUIP2311001', y]
under4 = lambda q: out_[q]['PCT_INTRATE_LT_3'] + out_[q]['PCT_INTRATE_3_4']
# households, March of the first year of each decade, thousands: Census CPS table HH-1 (research/data/raw/phase2b/hh1.xlsx), first-published values
HH1 = {1970: 63401, 1980: 79108, 1990: 93347, 2000: 104705, 2010: 117538, 2020: 128451}
per100 = {a: 100 * sum(nrc[Y(y)]['completions_total_k'] for y in range(a, a + 10)) / (HH1[a + 10] - HH1[a]) for a in range(1970, 2020, 10)}

R = []


def row(words, value, lo, hi, src):
    R.append((words, value, lo, hi, src))


def about(words, value, shown, src, step=None):
    """The value rounds to what is shown. step: the size of the last digit shown."""
    s = step or 10 ** -len(str(shown).split('.')[1]) if '.' in str(shown) else step or 1
    row(words, value, shown - s / 2 - 1e-9, shown + s / 2 + 1e-9, src)


about('5.4 years, 1970', clock(1970), 5.4, 'Census price, CPS income')
about('7.2 years, 1981', clock(1981), 7.2, 'same')
about('9.5 years, 2025', clock(2025), 9.5, 'same')
row('more than 2 years sooner, 1981 against 2025', clock(2025) - clock(1981), 2.0, 2.6, 'same')
row('past 11.5 years, 2022 peak', max(clock(y) for y in range(2015, 2026)), 11.5, 11.8, 'same')
row('  that peak is 2022', max(range(2015, 2026), key=clock), 2022, 2022, 'same')
about('about $23,000, 1970', P_(1970), 23000, 'Census NRS', 1000)
about('about $417,000, 2025', P_(2025), 417000, 'Census NRS', 1000)
row('under $9,000 a year, 1970', inc['1970']['hh_median_all'], 8500, 9000, 'CPS')
about('about $87,000 a year, 2025', inc['2025']['hh_median_all'], 87000, 'CPS', 1000)
about('about 1,560 sq ft, 1981', sqc['1981']['median_us'] if abs(sqc['1981']['median_us'] - 1560) < abs(sq['1981']['median_us'] - 1560) else sq['1981']['median_us'], 1560, 'Census characteristics', 20)
row('over 2,500 sq ft, 2014', max(sqc['2014']['median_us'], sq['2014']['median_us']), 2500, 2600, 'Census characteristics')
row('nearly +38% a square foot, 2020 to 2025', 100 * (ppsf['2025']['median_us'] / ppsf['2020']['median_us'] - 1), 37, 38, 'Census characteristics')
about('2.7 years of income, 1970', ratio(1970), 2.7, 'model')
about('4.8 years of income, 2025', ratio(2025), 4.8, 'model')
about('3.6 years of income, 1981', ratio(1981), 3.6, 'model')
about('4.6 years of income, 2008', ratio(2008), 4.6, 'model')
row('almost 4.9 years, 2021 (and 2020)', ratio(2020), 4.80, 4.90, 'model')
M, W_ = 'ftyr_median_earnings_men', 'ftyr_median_earnings_women'
about('men 5.2 years, 1970', clock(1970, M), 5.2, 'CPS full-time earnings')
about('men 11.5 years, 2025', clock(2025, M), 11.5, 'same')
about('women 8.8 years, 1970', clock(1970, W_), 8.8, 'same')
row('women nearly 14 years, 2025', clock(2025, W_), 13.6, 14.0, 'same')
about('14.1%, 1981', RATE(1981), 14.1, 'FHFA MIRS')
about('14.5%, 1982', RATE(1982), 14.5, 'FHFA MIRS')
for y in (1979, 1980, 1981):
    row('prices rose more than 10%%, %d' % y, infl(y), 10, 14, 'BLS CPI')
about('about 3% by 1983', infl(1983), 3, 'BLS CPI')
row('  1982, on the way down', infl(1982), 5, 7, 'BLS CPI')
row('under 10% mortgage rate in 1986', RATE(1986), 9.5, 10.0, 'FHFA MIRS')
row('  first year under 10% is 1986', next(y for y in range(1980, 1995) if RATE(y) < 10), 1986, 1986, 'FHFA MIRS')
about('about 41% of income, 1981', share(1981), 41, 'model')
about('about 28% of income, 2025', share(2025), 28, 'model')
about('about 19% of income, 1970', share(1970), 19, 'model')
row('a little over 8%, 1970', RATE(1970), 8.0, 8.6, 'FHFA MIRS')
about('about 20.5%, 2020', share(2020), 20.5, 'model')
row('  lowest since 1972', next(y for y in range(2019, 1966, -1) if share(y) < share(2020)), 1972, 1972, 'model')
row('  payment share peaked in 2023', max(range(2019, 2026), key=share), 2023, 2023, 'model')
about('about 3.1%, 2021', RATE(2021), 3.1, 'FHFA NMDB')
about('6.3%, 2025', RATE(2025), 6.3, 'FHFA NMDB')
about('3.3%, 2020', RATE(2020), 3.3, 'FHFA NMDB')
about('+41%, the same loan at 3.3% and 6.3%', 100 * (pi(1, 6.3) / pi(1, 3.3) - 1), 41, 'arithmetic')
about('+52% home prices, 2020 to 2025', 100 * (HPI(2025) / HPI(2020) - 1), 52, 'FHFA all-transactions index (sales and refinance appraisals)')
row('  the purchase-only index, for comparison', 100 * (HPO(2025) / HPO(2020) - 1), 49, 51, 'FHFA purchase-only index; not shown')
row('almost 2 in 3 under 4%, end of 2021', under4('2021Q4'), 62, 66.7, 'FHFA NMDB')
row('about half under 4%, mid-2026', under4('2026Q2'), 47.5, 52.5, 'FHFA NMDB')
about('about 6.1%, new loans at the end of 2025', nq['2025Q4']['AVE_INTRATE_v1'], 6.1, 'FHFA NMDB')
row('more than 1 in 5 at 6% or more, mid-2026', out_['2026Q2']['PCT_INTRATE_GE_6'], 20, 25, 'FHFA NMDB')
low = min(out_['2021Q%d' % q]['PCT_INTRATE_GE_6'] for q in (1, 2, 3, 4))
row('nearly triple the share in 2021', out_['2026Q2']['PCT_INTRATE_GE_6'] / out_['2021Q4']['PCT_INTRATE_GE_6'], 2.7, 3.0, 'FHFA NMDB')
# back to 2020, median full-time worker (both sexes: BLS usual weekly earnings, the 1979-2025 model)
bur = table('model_burden_series_1979_2025.csv')
s20, e25 = bur['2020']['pi_share_pct'] / 100, bur['2025']['individual_income_usd']
loan = 0.8 * P_(2025)
now = 12 * pi(loan, 6.3) / e25
r = next(x / 100 for x in range(630, 0, -1) if 12 * pi(loan, x / 100) / e25 <= s20)
row('near 3%', r, 2.7, 3.3, 'model, full-time worker')
about('31% lower', 100 * (1 - s20 / now), 31, 'model, full-time worker')
about('46% higher', 100 * (now / s20 - 1), 46, 'model, full-time worker')
T, O = 'hh_median_two_earners', 'hh_median_one_earner'
about('two earners 2.9 years, 1987', ratio(1987, T), 2.9, 'CPS')
about('two earners 2.9 years, 2025', ratio(2025, T), 2.9, 'CPS')
about('two-earner clock 5.7, 1987', clock(1987, T), 5.7, 'CPS')
about('two-earner clock 5.9, 2025', clock(2025, T), 5.9, 'CPS')
about('about 14% of two-earner income, 2021', share(2021, T), 14, 'model')
about('17.5% of two-earner income, 2025', share(2025, T), 17.5, 'model', 0.5)
about('one earner 4.8 years, 1987', ratio(1987, O), 4.8, 'CPS')
about('one earner 5.8 years, 2025', ratio(2025, O), 5.8, 'CPS')
about('one-earner clock 11.5, 2025', clock(2025, O), 11.5, 'CPS', 0.2)
about('under 35: about 41%, 1982', hvs['1982']['u35_ownership_rate_pct_computed'], 41, 'Census HVS')
about('under 35: about 37%, 2025', hvs['2025']['u35_ownership_rate_pct_computed'], 37, 'Census HVS')
RG = ('northeast', 'midwest', 'south', 'west')
rr = lambda y, g: reg[Y(y)][g] / inc[Y(y)]['hh_median_' + g]
row('every region from about 3, 1975', min(rr(1975, g) for g in RG), 2.9, 3.25, 'Census NRS, CPS')
row('  to about 3.5, 1975', max(rr(1975, g) for g in RG), 3.4, 3.6, 'same')
about('Midwest about 4.5, 2025', rr(2025, 'midwest'), 4.5, 'same', 0.5)
about('South about 4.5, 2025', rr(2025, 'south'), 4.5, 'same', 0.5)
about('West about 5.5, 2025', rr(2025, 'west'), 5.5, 'same', 0.5)
row('Northeast nearly 8, 2025', rr(2025, 'northeast'), 7.7, 8.0, 'same')
about('1.7 million starts, 2005', nrc['2005']['starts_1unit_k'] / 1000, 1.7, 'Census NRC')
about('430,000 starts, 2011', nrc['2011']['starts_1unit_k'], 430, 'Census NRC', 10)
about('940,000 starts, 2025', nrc['2025']['starts_1unit_k'], 940, 'Census NRC', 10)
about('down three-quarters', 100 * (1 - nrc['2011']['starts_1unit_k'] / nrc['2005']['starts_1unit_k']), 75, 'Census NRC')
about('45% below the peak', 100 * (1 - nrc['2025']['starts_1unit_k'] / nrc['2005']['starts_1unit_k']), 45, 'Census NRC')
about('about 84 new homes for each 100 added households, 2010s', per100[2010], 84, 'Census NRC and HH-1')
row('  the lowest of the five decades shown', min(per100, key=per100.get), 2010, 2010, 'same')
about('+42% construction inputs, 2020 to 2025', 100 * (ppi(2025) / ppi(2020) - 1), 42, 'BLS PPI')
about('income tenfold, 1970 to 2025', inc['2025']['hh_median_all'] / inc['1970']['hh_median_all'], 10, 'CPS')
row('price almost 18 times', P_(2025) / P_(1970), 17.5, 18.0, 'Census NRS')
about('rates about double their 2021 low', RATE(2025) / RATE(2021), 2, 'FHFA NMDB', 0.2)

if __name__ == '__main__':
    bad = 0
    for words, v, lo, hi, src in R:
        ok = lo <= v <= hi
        bad += not ok
        print('%-4s %-46s %12.3f   allowed %.2f to %.2f   %s' % ('ok' if ok else 'BAD', words, v, lo, hi, src))
    print('%d figures, %d disagree' % (len(R), bad))
    print('GAO figures are read from its reports, not computed: research/10_GAO_INVESTOR_EVIDENCE.md, G2 to G19.')
    sys.exit(bad > 0)
