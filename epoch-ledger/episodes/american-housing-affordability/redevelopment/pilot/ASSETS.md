# Pilot assets and licenses

This register covers everything in the two pilots that is not code written for them. Nothing was downloaded for the pilots and no paid service, stock library, sample library or image generator was used. The proposal's register (`../ASSETS.md`) is unchanged and still covers the styleframes.

## Authentic photographs

Two photographs appear, both in the opening and both on the light table. Their full records and rights statements are in `phase7b/ASSETS_REGISTER.md`. The files were read and never modified.

| Where | Item | Source and rights | Working file | SHA-256 |
|---|---|---|---|---|
| 0.1 to 4.4 s and 60.4 to 63.3 s | A street of new homes in Springville, Utah, 2022. Photograph by Carol M. Highsmith | Library of Congress, Carol M. Highsmith Archive, LC-DIG-highsm-70710. Rights advisory: "No known restrictions on publication." | `phase7b/work/use/p_springville_2022.jpg` | `c2f03fb582e7ed8fb10ec814868c3ea0aec64d2abfd778f255c4f6b5eded7c8d` |
| 35.2 to 38.6 s | Heritage Savings and Loan, Winchester, Virginia, 1982. Photograph by John Margolies | Library of Congress, John Margolies Roadside America photograph archive, LC-MA05-4018. Rights advisory: "No known restrictions on publication." | `phase7b/work/use/p_heritage_1982.jpg` | `4f61d8095dfa10115ce5e5a6f41d1ba210ac75fed86f6f3aa6fb8c2bf749132e` |

How they are shown: each lies on the lamp as a transparency with its own date, place, photographer and archive in the footer and on an archive slip. The Springville photograph is seen through letters cut in a black card. Neither is ever enlarged past its own pixels: the largest scale in any frame is 0.92 screen pixels per source pixel for Springville and 0.31 for Heritage. The treatment is crop, reframe, the lamp's color, grain and camera movement. Nothing is painted in, upscaled or generated.

The Springville photograph was taken in 2022 and is labeled 2022. The figure cut through the card over it is the model's figure for 2025, and the footer reads MODEL, 2025 while the card lies over the lamp.

The Heritage photograph is dated 1982 on its slip. The narration at that moment speaks of 1981, and the rate slip beside it is labeled as the 1981 average.

### House number softened

One detail of the Springville photograph is softened when it is shown: the house number on a porch post. This follows the privacy treatment approved for the same photograph in Act 1 (Task 98, recorded in `phase8/ASSETS_USE_ADDENDUM.md`). The softening is applied in memory when the frame is drawn (`opening/table_shots.py`, `SV_SOFTEN_NUMBER`). The JPEG on disk is unchanged and its checksum above still holds.

## Typefaces

The four families in `../fonts/` are used, all under the SIL Open Font License 1.1: Big Shoulders Stencil for cut letters and placards, Fraunces for figures and years, Inter for labels and the footer, and Crimson Pro Italic for the credit lines on the archive slips. Checksums and license texts are in `../ASSETS.md` and `../fonts/`.

## Pictures, models and light

Everything else in the picture is made by the pilot's code when a frame is drawn. In the opening that is the street, the houses, the trees, the couple, the stepping stones, the coupon wall, the placards and the light of each year (`opening/street.py`, `opening/theater.py`), and the table, card, slips and lamp of the light-table shots (`opening/table_shots.py`). In the sheet of one hundred it is the perforated sheets, the coupons, the paper, the print on them and the lamps (`sheet/`). No texture, model or light probe comes from outside.

## Sound

The narration is the locked recording (Rev 5.2), copied without change into each mix. Every other sound is synthesized by `sound/synth.py` from noise and sine waves: the lamp hum, paper, taps, tears, the notes on the stepping stones, the chords. No recording, sample or music library is used.

## Software

| Software | Version | License | Used for |
|---|---|---|---|
| Skia, through skia-python | 144.1 | BSD 3-Clause | The opening: street and light-table shots |
| Blender with Cycles, as the `bpy` Python module | 4.2.23 LTS | GPL | The sheet of one hundred |
| NumPy | 2.5.3 | BSD 3-Clause | Light, grading, compositing, sound synthesis |
| Pillow | 13.0.0 | MIT-CMU | Image reading and the footer line |
| python-soundfile | 0.14.0 | BSD 3-Clause | Reading and writing sound files |
| FFmpeg with libx264 | 6.1.1 | GPL | Encoding, loudness measurement |

The images and sound these programs produce belong to you. Their licenses place no condition on their output.

## Figures on screen

Each one is in the locked narration (Rev 5.2), the verified claims register (`research/04_CLAIMS_REGISTER.md`) or the comparison table it rests on (`research/02_COMPARISON_TABLE.md`). No figure was derived for the pilots.

| Pilot | On screen | Where it comes from |
|---|---|---|
| Opening | 9.5 years (2025), 5.4 years (1970) | Narration, cold open |
| Opening | 7.2 years (1981) | Comparison table, 1981, household; the narration's "more than two years sooner" |
| Opening | "More than 2 years sooner" | Narration, cold open |
| Opening | "More than 14%", labeled the 1981 average | Narration ("more than fourteen percent"); claim 6, FHFA: 14.13% in 1981 |
| Opening | "20% down", "one year of median household income", a tenth of income a year | The model's stated terms, in the narration |
| Opening | The payment wall: 41 rows for 1981, 28 for 2025, with no number printed | Claim 8 |
| Opening | The house next door: two door frames tabbed 1987 and 2025, with no number printed | Narration, chapter 4, the two-earner household model: positions 5.7 and 5.9 |
| Sheet | "About 41%" (1981), "about 28%" (2025), 41 and 28 coupons of 100 | Narration, chapter 2; claim 8 |

Every model image carries the tag MODEL and every illustration the tag ILLUSTRATION in the footer, with the terms and the source. The photographs carry RECORD.
