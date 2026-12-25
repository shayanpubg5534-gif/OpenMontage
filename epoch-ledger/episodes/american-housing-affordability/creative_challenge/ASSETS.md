# Creative challenge: asset and licence register

Everything used in the three styleframes and the motion demonstration is listed here. Nothing was purchased. No stock footage, no stock photographs and no AI-generated imagery are used. The experiment's 3D assets are stored outside both repositories in `/home/user/el_lab/assets/`, each folder with a `SOURCE.json` written at download time. They are not committed.

## 1. Narration

| Item | Use | Status |
|---|---|---|
| Locked narration, Revision 5.2 (`projects/american-housing-affordability/phase7/hyperframes_r52/narration.wav`) | 350.40 to 370.40 s, read through ffmpeg and mixed at its original level | Read only. The file is unchanged. |
| Word timings (`phase8/narration_r52/artifacts/words.json`) | Cue times for every visual event | Read only |

## 2. Archival photograph (direction B only)

| Field | Record |
|---|---|
| Register ID | `loc-highsm-70710`, already registered in `phase7b/ASSETS_REGISTER.md` |
| Subject | A street in a newer subdivision of Springville, Utah, below the Wasatch Range |
| Creator and date | Carol M. Highsmith, 2022 |
| Holder | Library of Congress, Carol M. Highsmith Archive (America Project), item 2023697343, LC-DIG-highsm-70710 |
| Rights statement as recorded | "No known restrictions on publication." |
| Working file | `phase7b/work/use/p_springville_2022.jpg`, 4200×2800, sha256 `c2f03fb582e7ed8fb10ec814868c3ea0aec64d2abfd778f255c4f6b5eded7c8d` |
| Treatment | Cropped and tone graded. The house number on the porch column is softened by blurring its own pixels, the privacy treatment the series producer approved for this photograph in Act 1 (`phase8/ASSETS_USE_ADDENDUM.md`). Nothing is painted in, removed or generated. |
| On-screen labels | "Photograph + illustration", "Model", the scale qualifier, the credit "Springville, Utah, 2022 / Photograph: Carol M. Highsmith, Library of Congress" and the line "The walls are drawn over the photograph" |

## 3. Poly Haven assets used in direction A (all CC0 1.0)

Poly Haven is an approved CC0 host in `epoch-ledger/kit/assets/LICENSES.md`. The checksum column is a sha256 over the sorted file list of each asset folder (relative path plus each file's sha256).

| Kind | Asset | Authors | Source | Res | Files | Bytes | Folder checksum |
|---|---|---|---|---|---|---|---|
| model | Tree Small 02 | Rico Cilliers | https://polyhaven.com/a/tree_small_02 | 1k | 12 | 101,238,854 | `a037ccbc46eb930b…` |
| model | Island Tree 02 | Rob Tuytel, Rico Cilliers | https://polyhaven.com/a/island_tree_02 | 1k | 12 | 46,229,844 | `315cb580c259347a…` |
| model | Shrub 02 | Rico Cilliers | https://polyhaven.com/a/shrub_02 | 1k | 6 | 2,058,166 | `500bde22d12d131a…` |
| model | Searsia Lucida | James Ray Cock, Jenelle van Heerden | https://polyhaven.com/a/searsia_lucida | 1k | 6 | 19,871,241 | `c27906502faa685e…` |
| model | Grass Medium 01 | Rob Tuytel, Rico Cilliers | https://polyhaven.com/a/grass_medium_01 | 1k | 6 | 3,713,817 | `6cfc4e29dcc94470…` |
| model | Grass Bermuda 01 | Rico Cilliers | https://polyhaven.com/a/grass_bermuda_01 | 1k | 6 | 1,510,094 | `1412d20d194889f8…` |
| model | Dandelion 01 | Rob Tuytel, Rico Cilliers | https://polyhaven.com/a/dandelion_01 | 1k | 6 | 3,230,906 | `72fa2ca9e86f2794…` |
| model | Flower Gazania | James Ray Cock, Jenelle van Heerden | https://polyhaven.com/a/flower_gazania | 1k | 6 | 2,959,066 | `531a563460ab0a3f…` |
| model | Potted Plant 02 | Rico Cilliers | https://polyhaven.com/a/potted_plant_02 | 1k | 9 | 2,735,521 | `c6000dc36467e6b3…` |
| model | Cement Bag | PierreB3D | https://polyhaven.com/a/cement_bag | 1k | 5 | 1,448,049 | `f78bf2744ec3908f…` |
| model | Fire Hydrant | Gonçalo Felício | https://polyhaven.com/a/fire_hydrant | 1k | 8 | 5,521,480 | `2c98e45d8f984699…` |
| model | Covered Car | MP | https://polyhaven.com/a/covered_car | 1k | 5 | 2,349,276 | `a314475da4316df4…` |
| model | Garden Hose Wall Mounted 01 | Kuutti Siitonen | https://polyhaven.com/a/garden_hose_wall_mounted_01 | 1k | 5 | 2,584,957 | `34ebbcdd40e1a807…` |
| texture | Asphalt 02 | Rob Tuytel | https://polyhaven.com/a/asphalt_02 | 1k | 6 | 3,700,910 | `c43dffab50b8014f…` |
| texture | Concrete Pavement | Charlotte Baglioni | https://polyhaven.com/a/concrete_pavement | 2k | 6 | 20,654,963 | `1e1f605164b95fe5…` |
| texture | Leafy Grass | Charlotte Baglioni | https://polyhaven.com/a/leafy_grass | 1k | 6 | 5,981,966 | `ffce1152706fa40d…` |
| texture | Rough Wood | Rob Tuytel | https://polyhaven.com/a/rough_wood | 1k | 6 | 2,216,993 | `8c351d2965484df1…` |

Downloaded during tests and not used in any delivered frame (all Poly Haven, CC0 1.0, still in the lab folder): Grass Medium 02, Metal Trash Can, Modular Electricity Poles, Planter Pot Clay, Shrub 03, Shrub 04, Street Lamp 01, Watering Can Metal 01, Weed Plant 02, Wild Rooibos Bush, and the textures Brick Wall 001, Grass Ground, Red Brick 03 and Wood Planks Grey.

Two honest notes on these assets. The plant scans come from Poly Haven's library, which is mostly South African and European flora, so the species are plausible garden plants and not a botanical record of any American region. The car is a covered car on purpose: no period-correct 1981 vehicle with a clean licence was available, and a tarp avoids showing a wrong one.

## 4. Original work made for this challenge

| Item | How it was made |
|---|---|
| The 1981 ranch house, garage, neighbor house, walls, story poles, plates, mason's lines, mailbox, sign, antenna, utility poles and wires (direction A) | Modeled in code (`blender/house.py`, `walls.py`, `yard.py`, `people.py`, `scene_a.py`). The house is illustrative and is labeled "Illustrative house and yard" on screen. It is not a record of a real property. |
| Brick, siding, shingle, enamel and painted lettering textures (direction A) | Generated in code (`blender/textures.py`) |
| The drafted walls, figures and labels on the photograph (direction B) | Drawn in code (`direction_b.py`) |
| The whole engraved plate, including the house, the couple, every brick, the border and the lettering (direction C) | Drawn in code as two ink layers (`direction_c.py`), rasterized with Chromium (`snap_c.js`) and printed onto generated paper. No traced or third-party artwork. |
| Sound effects in the motion demonstration | Synthesized from noise and sine partials (`sound_a.py`). No samples, no music. |

## 5. Fonts (in `fonts/`, each with its licence text)

| Family | Files | Licence | Source of the copy |
|---|---|---|---|
| Fraunces 600 | `Fraunces-600.ttf` (converted from the series' own `packaging/fonts/fraunces-latin-600-normal.woff2`) | SIL OFL 1.1, `Fraunces-OFL.txt` | Already used by the series |
| Inter | `Inter-Regular.otf`, `Inter-Medium.otf`, `Inter-SemiBold.otf` | SIL OFL 1.1, `Inter-COPYRIGHT.txt` | The container's `fonts-inter` package |
| Big Shoulders | `BigShoulders-Bold.ttf` | SIL OFL 1.1, `BigShoulders-OFL.txt` | Bundled design fonts in the session's skill library |
| Crimson Pro | `CrimsonPro-Regular.ttf`, `-Bold.ttf`, `-Italic.ttf` | SIL OFL 1.1, `CrimsonPro-OFL.txt` | Same |
| Gloock | `Gloock-Regular.ttf` | SIL OFL 1.1, `Gloock-OFL.txt` | Same |

## 6. Software

| Tool | Version | Licence | Where |
|---|---|---|---|
| Blender as a Python module (`bpy`), Cycles renderer, Open Image Denoise | 4.2.23 LTS | GPL (Blender), Apache 2.0 (Cycles, OIDN). Rendered images carry no licence obligation. | Installed from PyPI into `/home/user/el_lab/venv`, outside both repositories and outside the production pipeline |
| Chromium with Playwright | Pre-installed | BSD-style, Apache 2.0 | Rasterizes the plate's SVG |
| Pillow, NumPy, ffmpeg | System | HPND, BSD, LGPL/GPL | Finishing, compositing, encoding |

The pinned production engines (three r0.186.1, HyperFrames 0.9.88, Kokoro, Whisper) are untouched.
