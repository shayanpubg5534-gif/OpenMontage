# Assets and licences: creative showcase

Everything on screen is drawn by the code in this folder, and everything heard except the narrator is synthesized by `sound.py`. The film uses no photographs, footage, stock material, sampled sounds or music recordings. No paid service or generative media tool was used.

## Fonts

| Family | Files | Licence | Source | SHA-256 |
|---|---|---|---|---|
| Big Shoulders Stencil (variable, weights 600 and 800 used) | `fonts/BigShouldersStencil-VF.ttf` | SIL Open Font License 1.1, `fonts/BigShouldersStencil-OFL.txt` | google/fonts on GitHub, fetched through cdn.jsdelivr.net | `758ec880296a8bdaf736a31fc57e90fa16673d8c357efc3c36bdb6582d625f0a` |
| Inter Medium | `fonts/Inter-Medium.otf` | SIL Open Font License 1.1, `fonts/Inter-COPYRIGHT.txt` | The container's `fonts-inter` package, the same files the creative challenge used | `1e65171fccd6f445b7742728454620ec2867356c849af78e71bf2c4f0e3d97ba` |
| Inter SemiBold | `fonts/Inter-SemiBold.otf` | SIL Open Font License 1.1, `fonts/Inter-COPYRIGHT.txt` | Same | `bd68706b7bf8b3c580ae57685a2116bb1704b3a9998309ccfec7cd486f8a593e` |

Big Shoulders Stencil letters the world (placards, flags, numerals, the year sign, the for-sale board). Inter sets the disclosure line at the foot of the frame. The OFL allows commercial use and embedding in video.

## Narration

The locked Revision 5.2 recording, read only, cut to 350.40 to 370.40 seconds and left at its own level:
`projects/american-housing-affordability/phase7/hyperframes_r52/narration.wav` (SHA-256 beginning `4422df67`). The file was not changed.

## Software

| Tool | Version | Licence | Use |
|---|---|---|---|
| skia-python | 144.1 | BSD 3-Clause | Draws every sheet of paper and every lamp as vector shapes |
| NumPy | 2.5.3 | BSD 3-Clause | The light itself: transmission, lamps, shafts, bloom, film curve, grain, and all sound synthesis |
| Pillow | 13.0.0 | HPND | Image resizing inside the renderer, contact sheets |
| soundfile | 0.14.0 | BSD 3-Clause | Writes the WAV files |
| FFmpeg | 6.1.1 | LGPL/GPL build from Ubuntu | H.264 and AAC encoding, loudness measurement (EBU R 128) |
| Python | 3.13 | PSF | Everything else |

skia-python is installed outside the repositories, in `/home/user/el_lab/showcase_lib/`, together with a small stub for `libEGL.so.1` that the wheel asks for at import time on a machine with no graphics driver. The stub exports nothing and is never called, because all drawing is done on the CPU. The production engines were not touched.

## Figures shown

| On screen | Value | Year | Meaning |
|---|---|---|---|
| Entry wall | 7.2 years | 1981 | Years of saving for the down payment |
| Entry wall | 9.5 years | 2025 | Same |
| Payment wall | 41% of income | 1981 | Share of household income for the monthly payment |
| Payment wall | 28% of income | 2025 | Same |

These are the verified figures from the episode's ledger, the same four the locked narration and the approved Act 2 use. The foot of the frame carries the tags ILLUSTRATION and MODEL and the line "Each wall drawn to its own scale · Model: 20% down, 30-year loan, median household income · Census, FHFA". It fades in from 0.9 seconds, is fully on by 1.6 seconds and stays to the end.

The numerals cut into the courses (1 to 9 on the entry wall, 10% to 40% on the payment wall) are each wall's scale. The film labels no other value.

During the time-lapse the walls move between their two verified heights while a counter runs from 1981 to 2025. That movement is animation: no figure for any year in between was calculated or looked up. A second line says so on screen from 15.7 seconds to the end: "Figures are for 1981 and 2025 only. The years between are animated, not plotted."

The house, the street and the people are illustrations and stand for no real place or person.
