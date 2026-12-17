# Act 2 assets register (proposed)

Episode 006, Act 2. Status: candidates for review. The Phase 7B register (`phase7b/ASSETS_REGISTER.md`) is locked and
is not changed; Act 2 assets are recorded here with checksums.

## Authentic photographs (Library of Congress, approved host)

Both come from the U.S. News & World Report Magazine Photograph Collection. The catalog records are saved in
`phase9/research/` exactly as the Library of Congress JSON service returned them.

### A2-P1. Shoppers at a discount food store, May 29, 1980

- Catalog title (devised by Library staff): "[Shoppers in check-out lines at a food store] / WKL."
- Photographer: Warren K. Leffler. Date: 05/29/1980. Log book caption: "Basic food store 05/29/1980 WKL."
- Call number LC-U9-39328- 24A/25 [P&P]; reproduction number LC-DIG-ppmsca-98247 (digital file from original).
- Record: https://www.loc.gov/item/2026162827/ (saved as `research/loc_2026162827.json`).
- Rights advisory, quoted: "No known restrictions on publication. For information see "U.S. News & World Report Magazine
  Collection," https://hdl.loc.gov/loc.pnp/res.078.usnw"
- What it shows: shoppers boxing groceries at the checkout of a discount store, with the store's signs ("At Last the Price
  is Right", "food at discount"). The location is not stated in the record.
- Use: G, c2_03.2 (246.3 to 251.4 s), full screen as a slow move across a 16:9 crop of the master, label "Shoppers at a discount food store · May 29, 1980 · Warren K.
  Leffler, U.S. News & World Report Collection, Library of Congress", tag "illustrative". Identifiable shoppers and a child:
  shown as a period record only, never as the model household, with no added text that characterizes them.

### A2-P2. Paul Volcker testifying, February 16, 1983

- Catalog title: "[Paul Volcker, chairman of the Federal Reserve, testifying at a hearing in front of the Senate Committee
  on Banking, Housing, and Urban Affairs, Washington, D.C.] / CWH."
- Photographer: Chick Harrity. Date: 02/16/1983. Log book caption: "Paul Volcker Senate Banking committee 02/16/1983 CWH."
- Call number LC-U9-41297- 29 [P&P]; reproduction number LC-DIG-ppmsca-87454 (digital file from original).
- Record: https://www.loc.gov/item/2024630612/ (saved as `research/loc_2024630612.json`).
- Rights advisory: same statement as A2-P1.
- Use: G, @Paul (256.27 s) to @bringing (260.51 s), full screen as a slow move across a 16:9 crop of the master, labeled with its own date: "Paul Volcker, chairman of the
  Federal Reserve, Senate Banking Committee · February 16, 1983 · Chick Harrity, U.S. News & World Report Collection,
  Library of Congress".

Masters downloaded from tile.loc.gov (uncompressed TIFF, the "digital file from original"), kept outside the code
repository and backed up to the private renders repository (`ep006-housing/phase9_act2/masters/`):

| Id | File | Pixels | Bytes | SHA-256 |
|---|---|---|---|---|
| A2-P1 | 98247u.tif | 3589 × 5296 | 19,029,015 | 04af9dbdba50360d5c57eae4d612a4735df5422b2e0313a6dd468f29b01f1164 |
| A2-P2 | 87454u.tif | 3658 × 5340 | 19,554,627 | b7a09eedc6d31d526e84eddbec488c49f91f5386700611831a4d5a2ea34ae48a |

The styleframes use 16:9 crops of the full masters (the widest crop is 3,300 px across, shown at 2,560: no upscaling).
Still to do before production: read the collection rights statement. The rights link (hdl.loc.gov/loc.pnp/res.078.usnw)
now leads to the Prints and Photographs rights guide on guides.loc.gov, and the collection statement did not load in a
plain request on December 17, 2026.

Considered and not proposed: "[Woman shopping in the produce section of a Giant Food store]" (Nov 12, 1981; brand name and
one identifiable woman in close view); "[Grocery store checkout showing a sign ... use of pennies]" (June 27, 1980; about a
coin shortage, not inflation); editorial cartoons returned by catalog searches for "inflation" and "interest rates" (rights
not cleared); the 1982 Heritage Savings and Loan photograph (already used in Act 1).

## Documents

| Id | Item | Source | Status |
|---|---|---|---|
| A2-D1 | Statutes at Large, vol. 82: Civil Rights Act of 1968, Title VIII (Fair Housing), opening page | Library of Congress Statutes at Large collection (approved host) | the item page returned HTTP 503 today; not retried. Fallback govinfo.gov needs your approval |
| A2-D2 | Statutes at Large, vol. 88: Equal Credit Opportunity Act (Pub. L. 93-495, Title V), opening page | same | same |
| A2-D3 (optional) | Federal Reserve Board press release, October 6, 1979 | fraser.stlouisfed.org or federalreserve.gov | host not approved; ask before any request |

Dates shown on screen for A2-D1 and A2-D2 will be read from the pages themselves.

## Fonts and engines

- Fraunces (SIL Open Font License), from `packaging/fonts/`; the 800 weight converted locally to a three.js typeface
  file for the cast and stamped numerals (`phase9/anim/fonts/`).
- Inter for labels and captions, as in Act 1.
- three.js r0.186.1 via the pinned runtime; no new engines.

## Data

All figures come from `research/data/derived/` (see ACT2_TREATMENT.md section 9). No new data sources.
