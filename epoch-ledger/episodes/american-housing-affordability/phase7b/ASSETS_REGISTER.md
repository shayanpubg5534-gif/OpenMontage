# Phase 7B asset register

Machine-readable register: `assets_register.json`. Checked with `python3 epoch-ledger/scripts/source_assets.py verify assets_register.json` on 2026-12-11: **8 verified, 0 refused** (output `assets_register.verified.json`). Every entry passed the STANDARD §3G checks: provenance (archive, item id, creator, date, place), permissions (commercial use, modification, attribution, AI processing), a verbatim rights statement, a stated connection to the narration, a non-stock licence class, and a file that decodes at usable resolution.

Files are stored only in the private renders repo (`ep006-housing/phase7b/assets/`), never in OpenMontage. No asset was upscaled, inpainted, colourised, face-restored or otherwise processed by AI. Treatment is limited to crop, reframe, tone grade, film grain, gate weave, camera motion and overlaid labels.

## Assets in use

| id | what | creator, date, place | archive and item | rights (item level) | used in | SHA-256 (original) | size |
|---|---|---|---|---|---|---|---|
| loc-highsm-70710 | a street in one of the new subdivisions of Springville, Utah, below the Wasatch Range | Carol M. Highsmith; 2022; Springville, Utah | Library of Congress, Carol M. Highsmith Archive (America Project); 2023697343 · LC-DIG-highsm-70710 | No known restrictions on publication. | T1 0.0-5.1 s full frame, then the print on the 2025 kitchen counter (3.6-23 s) | `b97a3eb12348612d…` | 8530×5687 |
| nara-547211 | aerial view of a new suburban development, a street of two-storey houses in woodland | John Neubauer, photographer, for the EPA DOCUMERICA project; 1973-04; near the Potomac River (NARA place: Washington, D.C.) | National Archives at College Park, RG 412 (EPA), DOCUMERICA series (ARC 542493); ARC 547211 · 412-DA-4724 | Public domain (PD-USGov-EPA): U.S. federal government work | T1 20.6-25.3 s: the print on the 1970 counter, then full frame | `fe445ff7796695f6…` | 1920×2879 |
| loc-marg-04018 | Heritage Savings and Loan office (lighthouse-shaped building and sign) | John Margolies; 1982; Weems Lane, Winchester, Virginia | Library of Congress, John Margolies Roadside America photograph archive (1972-2008); 2017706125 · LC-MA05-4018 | No known restrictions on publication. | T1 24.7-27.9 s: full frame from the sign up to the lighthouse, dissolving into the 1981 desk | `d429042a0515745a…` | 3593×5196 |
| loc-usnwr-50433 | two sanitation workers emptying cans into a garbage truck | Marion S. Trikosko (U.S. News & World Report staff photographer); 1971; not stated in the record (not labelled with a place on screen) | Library of Congress, U.S. News & World Report Magazine Photograph Collection; 2017646309 · LC-U9-24414-8A | No known restrictions on publication. | T7 170.0-182.2 s: full frame, then a print beside the men's time card | `aedd2a7d4af8dbbb…` | 5335×3667 |
| nara-556470 | portrait of a young woman, a secretary in the UMW field office | Jack Corn, photographer, for the EPA DOCUMERICA project; 1974-04; Charleston, West Virginia | National Archives at College Park, RG 412 (EPA), DOCUMERICA series (ARC 542493); ARC 556470 · 412-DA-14018 | Public domain (PD-USGov-EPA): U.S. federal government work | T7 181.6-193.3 s: full frame on the face, then a print beside the women's time card | `5a846febdb948ac6…` | 1920×2866 |
| census-nrc-200512 | New Residential Construction release for December 2005, table of housing units started | U.S. Census Bureau and U.S. Department of Housing and Urban Development (joint release); released Thursday, January 19, 2006; Washington, D.C. (federal statistical release) | U.S. Census Bureau, New Residential Construction releases; New Residential Construction, 2005-12 release | Public domain: work of the United States government (17 U.S.C. §105) | T4 document shot, page 4, figure 1,714.3 (2005 p, 1 unit) highlighted | `a5f0fd9d7dad5828…` | 2550×3300 |
| census-nrc-201112 | New Residential Construction release for December 2011, table of housing units started | U.S. Census Bureau and U.S. Department of Housing and Urban Development (joint release); released Thursday, January 19, 2012; Washington, D.C. (federal statistical release) | U.S. Census Bureau, New Residential Construction releases; New Residential Construction, 2011-12 release | Public domain: work of the United States government (17 U.S.C. §105) | T4 document shot, page 4, figure 428.6 (2011 (p), 1 unit) highlighted | `38a8b223243e2e74…` | 2550×3300 |
| census-nrc-202512 | New Residential Construction release for December 2025, table of housing units started | U.S. Census Bureau and U.S. Department of Housing and Urban Development (joint release); released Wednesday, February 18, 2026; Washington, D.C. (federal statistical release) | U.S. Census Bureau, New Residential Construction releases; New Residential Construction, 2025-12 release | Public domain: work of the United States government (17 U.S.C. §105) | T4 document shot, page 5, figure 943.0 (2025 Annual (p), 1 unit) highlighted | `c9c050bd6a334c87…` | 2550×3300 |

## Connection to the narration and on-screen labels

### loc-highsm-70710

- Narration link: c0_01 'Nine and a half years... just to save the down payment': a street of newly built homes; labelled 2022, a contemporary photograph, not the model year 2025.
- On-screen credit: Carol M. Highsmith · Library of Congress
- Rights statement as recorded: rights_advisory: "No known restrictions on publication." Notes: "Purchase; Carol M. Highsmith Photography, Inc.; 2021; (DLC/PP-2021:107)." "Credit line: Photographs in Carol M. Highsmith's America Project in the Carol M. Highsmith Archive, Library of Congress, Prints and Photographs Division." rights: The Library of Congress does not own rights to material in its collections... it is the researcher's obligation to assess copyright or other use restrictions (item 'rights' field, verbatim excerpt). Collection rights page (482_high) could not be read: it redirects to hdl.loc.gov, which this environment does not allow.
- Permissions: commercial use yes: no known restrictions on publication (item-level LoC rights advisory); modification yes: no restriction stated; we crop, reframe, grade, add grain and motion, and overlay labels; pixels are not retouched; attribution not required by the item record; we credit the photographer and archive on screen and in the credits; AI processing no restriction stated; none applied (no upscaling, inpainting, colourisation or generative processing; STANDARD §3G.3).
- Working derivative: `work/use/p_springville_2022.jpg`
- Source URL: https://tile.loc.gov/storage-services/master/pnp/highsm/70700/70710u.tif · catalogue page: https://www.loc.gov/item/2023697343/

### nara-547211

- Narration link: c0_03 'For 1970, the same model gives 5.4 years': a new suburban street of the early 1970s; labelled April 1973, its real date.
- On-screen credit: John Neubauer · DOCUMERICA (EPA) · National Archives
- Rights statement as recorded: Commons licence section: {{NARA-cooperation}} {{PD-USGov-EPA}}. NARA title: "THE CLEARING IS A NEW SUBURBAN DEVELOPMENT NEAR THE POTOMAC RIVER". The NARA catalogue's own use-restriction field was not read: its API needs a key that is not configured in this environment.
- Permissions: commercial use yes: public domain, U.S. federal government work (EPA DOCUMERICA), per the Commons PD-USGov-EPA classification of the NARA upload; modification yes: public domain; crop, grade, grain, motion and overlays only; attribution not legally required; credited on screen as photographer · DOCUMERICA (EPA) · National Archives; AI processing no restriction stated; none applied.
- Working derivative: `work/use/p_clearing_1973.jpg (byte-identical to the download)`
- Source URL: https://upload.wikimedia.org/wikipedia/commons/thumb/ (1920 px standard thumbnail of the NARA upload) · catalogue page: https://commons.wikimedia.org/wiki/File:THE_CLEARING_IS_A_NEW_SUBURBAN_DEVELOPMENT_NEAR_THE_POTOMAC_RIVER_-_NARA_-_547211.jpg

### loc-marg-04018

- Narration link: c0_04 'Yet the math for 1981 gives a heavier monthly payment': a savings and loan office of the period, the kind of lender that wrote those mortgages; labelled 1982, its real date.
- On-screen credit: John Margolies · Library of Congress
- Rights statement as recorded: rights_advisory: "No known restrictions on publication. For more information, see 'John Margolies Roadside America Photograph Archive - Rights and Restrictions Information' https://www.loc.gov/rr/print/res/723_marg.html" Notes: "Purchase; John Margolies 2015 (DLC/PP-2015:142)." "Credit line: John Margolies Roadside America photograph archive (1972-2008), Library of Congress, Prints and Photographs Division." The linked rights page returned 403 to this environment.
- Permissions: commercial use yes: no known restrictions on publication (item-level LoC rights advisory); modification yes: no restriction stated; we crop, reframe, grade, add grain and motion, and overlay labels; pixels are not retouched; attribution not required by the item record; we credit the photographer and archive on screen and in the credits; AI processing no restriction stated; none applied (no upscaling, inpainting, colourisation or generative processing; STANDARD §3G.3).
- Working derivative: `work/use/p_heritage_1982.jpg (slide mount cropped)`
- Source URL: https://tile.loc.gov/storage-services/master/pnp/mrg/04000/04018u.tif · catalogue page: https://www.loc.gov/item/2017706125/

### loc-usnwr-50433

- Narration link: c1_08 'On a single paycheck... for a man earning the median full-time pay': men at full-time work in the early 1970s; tagged 'Illustrative · not the earner in the model'.
- On-screen credit: Marion S. Trikosko · U.S. News & World Report Collection, Library of Congress
- Rights statement as recorded: rights_advisory: "No known restrictions on publication." Notes: "Title and date from log book." "Contact sheet available for reference purposes: USN&WR COLL - Job no. 24414, frame 8A." "Forms part of: U.S. News & World Report Magazine Photograph Collection."
- Permissions: commercial use yes: no known restrictions on publication (item-level LoC rights advisory); modification yes: no restriction stated; we crop, reframe, grade, add grain and motion, and overlay labels; pixels are not retouched; attribution not required by the item record; we credit the photographer and archive on screen and in the credits; AI processing no restriction stated; none applied (no upscaling, inpainting, colourisation or generative processing; STANDARD §3G.3).
- Working derivative: `work/use/p_sanitation_1971.jpg (grayscale, downscaled)`
- Source URL: https://tile.loc.gov/storage-services/master/pnp/ppmsca/50400/50433u.tif · catalogue page: https://www.loc.gov/item/2017646309/

### nara-556470

- Narration link: c1_08.3 'For a woman on her own full-time pay': a woman at full-time office work in the 1970s; tagged 'Illustrative · not the earner in the model'. Her name is not shown and no figure is attached to her (STANDARD §3G.5).
- On-screen credit: Jack Corn · DOCUMERICA (EPA) · National Archives
- Rights statement as recorded: Commons licence section: {{NARA-cooperation}} {{PD-USGov-EPA}}. NARA title names the sitter (a 19-year-old secretary in the United Mine Workers field office). The NARA catalogue's own use-restriction field was not read (API key not configured).
- Permissions: commercial use yes: public domain, U.S. federal government work (EPA DOCUMERICA), per the Commons PD-USGov-EPA classification of the NARA upload; modification yes: public domain; crop, grade, grain, motion and overlays only; attribution not legally required; credited on screen as photographer · DOCUMERICA (EPA) · National Archives; AI processing no restriction stated; none applied.
- Working derivative: `work/use/p_secretary_1974.jpg (byte-identical to the download)`
- Source URL: https://upload.wikimedia.org/wikipedia/commons/thumb/ (1920 px standard thumbnail of the NARA upload) · catalogue page: https://commons.wikimedia.org/wiki/File:Clarice_Brown,_19,_is_a_secretary_in_the_United_Mine_Workers_Field_Service_office_in_Charleston,_West_Virginia_-_NARA_-_556470.jpg

### census-nrc-200512

- Narration link: c5_02 single-family starts for 2005: the release that first published the narrated figure; on screen with 'first estimate' and the current revised value.
- On-screen credit: U.S. Census Bureau, New Residential Construction
- Rights statement as recorded: Federal government work; no copyright notice in the release.
- Permissions: commercial use yes: work of the U.S. Government, not subject to copyright (17 U.S.C. §105); modification yes: rendered to images, cropped, graded; a highlighter layer is drawn over one figure; the document text is not changed; attribution not required; credited on screen as U.S. Census Bureau, New Residential Construction; AI processing no restriction stated; none applied.
- Working derivative: `work/use/doc_2005.jpg (page 4 at 500 dpi)`
- Source URL: https://www.census.gov/construction/nrc/pdf/newresconst_200512.pdf (as downloaded) · catalogue page: https://www.census.gov/construction/nrc/

### census-nrc-201112

- Narration link: c5_02 single-family starts for 2011: the release that first published the narrated figure; on screen with 'first estimate' and the current revised value.
- On-screen credit: U.S. Census Bureau, New Residential Construction
- Rights statement as recorded: Federal government work; no copyright notice in the release.
- Permissions: commercial use yes: work of the U.S. Government, not subject to copyright (17 U.S.C. §105); modification yes: rendered to images, cropped, graded; a highlighter layer is drawn over one figure; the document text is not changed; attribution not required; credited on screen as U.S. Census Bureau, New Residential Construction; AI processing no restriction stated; none applied.
- Working derivative: `work/use/doc_2011.jpg (page 4 at 500 dpi)`
- Source URL: https://www.census.gov/construction/nrc/pdf/newresconst_201112.pdf (as downloaded) · catalogue page: https://www.census.gov/construction/nrc/

### census-nrc-202512

- Narration link: c5_02 single-family starts for 2025: the release that first published the narrated figure; on screen with 'first estimate' and the current revised value.
- On-screen credit: U.S. Census Bureau, New Residential Construction
- Rights statement as recorded: Federal government work; no copyright notice in the release.
- Permissions: commercial use yes: work of the U.S. Government, not subject to copyright (17 U.S.C. §105); modification yes: rendered to images, cropped, graded; a highlighter layer is drawn over one figure; the document text is not changed; attribution not required; credited on screen as U.S. Census Bureau, New Residential Construction; AI processing no restriction stated; none applied.
- Working derivative: `work/use/doc_2025.jpg (page 5 at 500 dpi)`
- Source URL: https://www.census.gov/construction/nrc/pdf/newresconst_202512.pdf (as downloaded) · catalogue page: https://www.census.gov/construction/nrc/

## Assets downloaded but not used, or held

| id | what | status | reason |
|---|---|---|---|
| loc-gtfy-08566 | Bernard Gotfryd, GM assembly line, LoC 2020738107, dated "[between 1970 and 1980]" | **held, not used** | The record notes "Photo agency: Newsweek." The item advisory says no known restrictions, but the collection rights page (hdl.loc.gov) could not be read here, so a news-agency claim cannot be ruled out. Also the car looks about 1980, which is uncertain for a 1970 scene. |
| loc-highsm-58421 | Carol M. Highsmith, Franklin Park aerial, 2019 | not used | Date and place do not match any narrated line in T1, T4 or T7. |
| loc-highsm-43352 | Carol M. Highsmith, Charlotte excavation, 2017 (50% JPEG) | not used | A 2017 site would be shown against 2005, 2011 and 2025 figures; the date mismatch would mislead. |
| nara-547435 | Charles O'Rear, DOCUMERICA, May 1973 | not used | Weaker match than nara-547211 for the 1970 line. |
| nara-551975 | DOCUMERICA, Inland Steel worker | not obtained | Wikimedia stopped serving files to this environment (robot-policy 429). |
| loc-marg-2017702814, loc-marg-2017706480 | John Margolies, Time Realty and Birm Realty signs | metadata only | Not downloaded; reserve candidates for later acts. |

## Census releases

The three New Residential Construction releases are U.S. government works. On screen each is labelled with its release date and table, the narrated figure is highlighted as the release's first estimate, and a note gives the current revised value from `research/data/derived/census_nrc_starts_completions_annual.csv`. The highlighter is a separate layer; the document pixels are not altered.
