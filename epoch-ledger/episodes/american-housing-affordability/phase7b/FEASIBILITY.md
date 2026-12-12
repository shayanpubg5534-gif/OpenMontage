# Phase 7B feasibility and asset availability

Episode 006, "Why Buying a House in America Got So Hard". Assessed 2026-12-11 under the new permanent rule in `epoch-ledger/STANDARD.md` §3G (authentic imagery only, no generic stock, original animation as the fallback). The asset-level register is `ASSETS_REGISTER.md` / `assets_register.json`.

## Where cleared material exists

The Library of Congress Prints and Photographs Division is the strongest source for this episode. Its items carry an item-level rights advisory, and three collections fit the narration well. Carol M. Highsmith's archive covers contemporary American subdivisions (2000s to 2020s). John Margolies photographed roadside commercial buildings from 1972 to 2008, including savings and loan offices, realty signs and model-home lots. The U.S. News & World Report collection holds staff photographs of working Americans from the 1950s to the 1980s. Masters download as TIFF from tile.loc.gov, which is allowed here.

The EPA DOCUMERICA project (National Archives RG 412, 1971 to 1977) is federal work and public domain. It documents new suburbs, commuters, offices and factories, all close to the 1970 benchmark. DOCUMERICA photographs are dated 1972 to 1977, never 1970, so every one we use is labelled with its real month and year.

Census Bureau releases are U.S. government works. For the construction sequence they are also the most exact authentic record available: the original page that first printed each narrated number.

## What is blocked or unavailable

- Wikimedia Commons and upload.wikimedia.org began answering 429 under their robot policy after a few requests. Per the session rule we did not retry or look for the same files on another host. Three DOCUMERICA images were already downloaded as 1920 px thumbnails; one more (an Inland Steel worker) was not obtained.
- The National Archives catalogue API needs a key that is not configured. NARA rights were read from the Commons NARA-cooperation record, which mirrors the catalogue fields.
- The Library of Congress collection rights pages either redirect to hdl.loc.gov (not on the allowlist) or return 403. Item-level advisories are recorded verbatim instead. Where an advisory points to an unreadable page and the record raises a doubt, the asset is held (see Gotfryd below).
- archive.org metadata is reachable but its file hosts are not, so period film (Prelinger, newsreels) could not be downloaded. Openverse answered 429.
- No cleared moving footage was found for any of the three tests. Network news footage of the 2008 to 2011 foreclosure period is rights-reserved and was excluded without searching further.
- Cleared photographs of 2005 boom construction and 2011 stalled lots are scarce. The Highsmith aerials we found are dated 2017 and 2019; showing them against 2005 or 2011 figures would mislead, so they were not used.

## Held asset

Bernard Gotfryd's photograph of a General Motors assembly line (LoC 2020738107) carries "No known restrictions on publication", but the record also says "Photo agency: Newsweek" and dates it only "[between 1970 and 1980]". We cannot read the collection rights page to settle a possible agency claim, and the car on the line looks closer to 1980 than 1970. It stays out of the film until both questions are answered.

## What this means for each test

| test | authentic layer | approx. share on screen | original animation kept for |
|---|---|---|---|
| T1 cold open (47.6 s) | Highsmith Springville 2022, DOCUMERICA "The Clearing" 1973, Margolies Heritage Savings and Loan 1982 | about 19% full frame, plus about 38% where the photograph is a print inside the 3D kitchen | the saving-time model: kitchen, receding doorway, desk, hourglass |
| T7 paycheck (33.1 s) | U.S. News sanitation workers 1971, DOCUMERICA secretary 1974 | about 70%, full frame and then as prints beside the time cards | the time cards, the roof drawn across both cards, the 2025 kitchen |
| T4 construction (26.3 s) | Census NRC releases for 2005, 2011 and 2025 | about 57% (the documents) | the lot and the build board, now without cartoon workers |

Across the three tests the authentic share is close to the suggested 45%. The remaining time is original animation and charts, as the narration calls for.

## Conclusion

The hybrid direction is feasible for Episode 006 at the quality §3G asks for, with two limits. Period moving footage is out of reach in this environment, so the film's motion comes from camera work on stills, documents and our own animation. Boom-era and foreclosure-era construction photographs are thin, so those passages lean on official documents and the original lot animation. Full production would need the Wikimedia block lifted or a NARA API key to widen the DOCUMERICA selection, and a readable route to the LoC collection rights pages to clear held items.
