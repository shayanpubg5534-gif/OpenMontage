# Act 2 assets register

Episode 006, Act 2. Status: approved for production (December 17, 2026), with the captions and rights checks below. The Phase 7B register (`phase7b/ASSETS_REGISTER.md`) is locked and
is not changed; Act 2 assets are recorded here with checksums.

## Authentic photographs (Library of Congress, approved host)

Both come from the U.S. News & World Report Magazine Photograph Collection. The catalog records are saved in
`phase9/research/` exactly as the Library of Congress JSON service returned them.

### A2-P1. Shoppers in check-out lines at a food store, May 29, 1980

- Catalog title (devised by Library staff): "[Shoppers in check-out lines at a food store] / WKL."
- Photographer: Warren K. Leffler. Date: 05/29/1980. Log book caption: "Basic food store 05/29/1980 WKL."
- Call number LC-U9-39328- 24A/25 [P&P]; reproduction number LC-DIG-ppmsca-98247 (digital file from original).
- Record: https://www.loc.gov/item/2026162827/ (saved as `research/loc_2026162827.json`).
- Rights advisory, quoted: "No known restrictions on publication. For information see "U.S. News & World Report Magazine
  Collection," https://hdl.loc.gov/loc.pnp/res.078.usnw"
- What it shows: shoppers boxing groceries at the checkout of a food store; signs in view read "At Last the Price
  is Right" and "food at discount". The location is not stated in the record.
- Use: G, c2_03.2 (246.3 to 251.4 s), full screen as a slow move across a 16:9 crop of the master. On-screen label, taken
  from the catalog record: "May 29, 1980 · shoppers in check-out lines at a food store", tag "illustrative", credit
  "Photo: Warren K. Leffler · Library of Congress, Prints & Photographs Division, U.S. News & World Report Magazine
  Collection, LC-U9-39328-24A/25". Identifiable shoppers and a child: shown as a period record only, never as the model
  household, with no added text that characterizes them.

### A2-P2. Paul Volcker testifying, February 16, 1983

- Catalog title: "[Paul Volcker, chairman of the Federal Reserve, testifying at a hearing in front of the Senate Committee
  on Banking, Housing, and Urban Affairs, Washington, D.C.] / CWH."
- Photographer: Chick Harrity. Date: 02/16/1983. Log book caption: "Paul Volcker Senate Banking committee 02/16/1983 CWH."
- Call number LC-U9-41297- 29 [P&P]; reproduction number LC-DIG-ppmsca-87454 (digital file from original).
- Record: https://www.loc.gov/item/2024630612/ (saved as `research/loc_2024630612.json`).
- Rights advisory: same statement as A2-P1.
- Use: G, @Paul (256.27 s) to @bringing (260.51 s), full screen as a slow move across a 16:9 crop of the master,
  labeled with its own date (three years after the narration's October 1979): "February 16, 1983 · Paul Volcker,
  chairman of the Federal Reserve, testifying before the Senate Committee on Banking, Housing, and Urban Affairs,
  Washington, D.C.", credit "Photo: Chick Harrity · Library of Congress, Prints & Photographs Division, U.S. News & World
  Report Magazine Collection, LC-U9-41297-29".

Masters downloaded from tile.loc.gov (uncompressed TIFF, the "digital file from original"), kept outside the code
repository and backed up to the private renders repository (`ep006-housing/phase9_act2/masters/`):

| Id | File | Pixels | Bytes | SHA-256 |
|---|---|---|---|---|
| A2-P1 | 98247u.tif | 3589 × 5296 | 19,029,015 | 04af9dbdba50360d5c57eae4d612a4735df5422b2e0313a6dd468f29b01f1164 |
| A2-P2 | 87454u.tif | 3658 × 5340 | 19,554,627 | b7a09eedc6d31d526e84eddbec488c49f91f5386700611831a4d5a2ea34ae48a |

The styleframes use 16:9 crops of the full masters (the widest crop is 3,300 px across, shown at 2,560: no upscaling).
Rights checked against the collection statement you located (https://wwws.loc.gov/rr/print/res/078_usnw.html, saved
as `research/loc_rights_078_usnw.txt` with its checksum): "There are no known restrictions on work taken by staff
photographers", and the statement names Warren K. Leffler (WKL) and Chick Harrity (CWH) as staff photographers. Both
records carry those initials in their titles. The statement adds that "the rights of privacy and publicity may apply",
which is why the shoppers are shown only as a dated record. Credit lines follow the statement's format, with each
photograph's reproduction number.

Considered and not proposed: "[Woman shopping in the produce section of a Giant Food store]" (Nov 12, 1981; brand name and
one identifiable woman in close view); "[Grocery store checkout showing a sign ... use of pennies]" (June 27, 1980; about a
coin shortage, not inflation); editorial cartoons returned by catalog searches for "inflation" and "interest rates" (rights
not cleared); the 1982 Heritage Savings and Loan photograph (already used in Act 1).

## Documents

All three were downloaded on December 17, 2026 from the hosts you approved, with User-Agent OpenMontage-asset-check/1.0.
The two statute volumes are United States government works published by the Government Publishing Office on GovInfo.

| Id | Item | Source file | Bytes | SHA-256 |
|---|---|---|---|---|
| A2-D1 | Statutes at Large, vol. 82, pp. 73 to 92: Public Law 90-284, April 11, 1968 (Civil Rights Act of 1968; Title VIII, Fair Housing) | https://www.govinfo.gov/content/pkg/STATUTE-82/pdf/STATUTE-82-Pg73.pdf | 3,899,361 | cc088bd8eb3374f8f93ea1a0c0c2582ffde3a9b6736ff9bcb81d69ae9ec8f608 |
| A2-D2 | Statutes at Large, vol. 88, pp. 1500 to 1526: Public Law 93-495, October 28, 1974 (Title V, Equal Credit Opportunity Act) | https://www.govinfo.gov/content/pkg/STATUTE-88/pdf/STATUTE-88-Pg1500.pdf | 5,101,244 | b7c5e172f86f56d817ffdb23f333708a7765ac9624ab5925b81131fdcd7444c4 |
| A2-D3 | Federal Reserve press release, October 6, 1979, in the Paul A. Volcker Papers (Princeton), via FRASER | https://fraser.stlouisfed.org/files/docs/historical/volckerpapers/volckerpapers_s06_b29_c205.pdf (PDF p. 23) | 32,419,723 | c476360c7683598ceab847f43b911af608e28b967af2fc87fa060c25387db262 |

Pages used on screen (rendered from the PDFs with pdftoppm at 300 dpi, then saved as JPEG for the page textures; nothing
retouched or highlighted):

| Use | Page | File | Pixels | SHA-256 |
|---|---|---|---|---|
| I, i1 and i3 | 82 Stat. 83 (PDF p. 11): "Discrimination in the sale or rental of housing", Sec. 804 ("because of race, color, religion, or national origin"); "Discrimination in the financing of housing", Sec. 805 | stat82_p83.jpg | 1897 × 2839 | e1fd3a1bb45eeaad58dcace1c0b55db1cbc13122ea18c504dcac6fabab7efe16 |
| I, i2 and i3 | 88 Stat. 1521 (PDF p. 22): "Title V, Equal Credit Opportunity", § 501 short title, § 502 findings and purpose ("without discrimination on the basis of sex or marital status") | stat88_p1521.jpg | 1909 × 2847 | 6fbb7113b71303fd151ba010c530eaf1bc95b057328d27d29d137f3f67ecaf3c |

On-screen labels, read from the pages: "April 11, 1968 · Fair Housing Act: Title VIII of the Civil Rights Act of 1968 ·
Sec. 804, sale or rental of housing · Sec. 805, financing · Statutes at Large, vol. 82, p. 83 (Public Law 90-284) ·
GovInfo" and "October 28, 1974 · Equal Credit Opportunity Act: Title V of Public Law 93-495 · as enacted: discrimination
in credit on the basis of sex or marital status · Statutes at Large, vol. 88, p. 1521 · GovInfo". The 1974 label says
"as enacted" because later amendments widened the act's coverage; the episode shows only the 1974 text.

A2-D3 is not shown as a scan. Its cover page says the Volcker Papers files "can only be used for educational and research
purposes ("fair use")" and asks users to "request permission of the Princeton University Library ... if they plan to
publish, broadcast, or otherwise disseminate this material" (full text in `research/fraser_volcker_c205_terms.txt`).
G instead engraves the release's own words on its legend plate as typeset text: "October 6, 1979 · “A change in the
method used to conduct monetary policy” · Federal Reserve press release". The PDF is kept only as a local research copy
and is not copied to the backup repository. If Princeton grants permission, the scan can replace the typeset quote.

Backups: the two statute PDFs, the 300 dpi page renders (82 Stat. 81 to 83 and 88 Stat. 1521), the two textures and the
saved rights page are in the private renders repository under `ep006-housing/phase9_act2/docs/` with `SHA256SUMS`.

## Fonts and engines

- Fraunces (SIL Open Font License), from `packaging/fonts/`; the 800 weight converted locally to a three.js typeface
  file for the cast and stamped numerals (`phase9/anim/fonts/`).
- Inter for labels and captions, as in Act 1.
- three.js r0.186.1 via the pinned runtime; no new engines.

## Data

All figures come from `research/data/derived/` (see ACT2_TREATMENT.md section 9). No new data sources.
