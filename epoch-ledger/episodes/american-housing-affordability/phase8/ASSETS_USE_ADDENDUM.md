# Phase 8 asset use addendum (Treatment A+ opening)

The Phase 7B asset register (`phase7b/ASSETS_REGISTER.md`) is locked. This file records where the opening module
`phase8/anim/OPN.js` uses the registered photographs. No new archival asset was added. Crops are in pixels of the
working derivatives in `projects/american-housing-affordability/phase7b/work/use/`; the frame is 1920x1080 layout
pixels on a 2560x1440 master.

| Register entry | Working file | Used in OPN.js | Framing | Scale at the master |
|---|---|---|---|---|
| loc-highsm-70710 (Springville, Utah, 2022; Carol M. Highsmith; Library of Congress) | p_springville_2022.jpg (4200x2800) | 0 to 24.79 s (full frame, then right of the 1973 panel from 19.19 s); 43.2 to 49.6 s (right of 1455 px) | Frame 0 as built (x 29 to 71%, y 45 to 81%); pull-out to x 0 to 80%, y 10 to 77.5% by 3.95 s; drift to x 20 to 100% from 7.27 to 17.89 s, then held | 1.45x at frame 0 (as built) falling to native at 1.97 s; 0.76x from 3.95 s |
| nara-547211 (near the Potomac River, April 1973; John Neubauer; DOCUMERICA, EPA; National Archives) | p_clearing_1973.jpg (1920x2879) | 19.19 to 24.79 s, left panel 0 to 1091 px under the line | Full width inside the slide mount, x 22 to 1882; bottom edge at y 2745; height follows the line (about 1,230 px as the panel enters, 1,415 px once the line has risen) | 0.78x |
| loc-marg-04018 (Heritage Savings and Loan, Winchester, Va., 1982; John Margolies; Library of Congress) | p_heritage_1982.jpg (3132x4658) | 24.79 to 26.28 s lantern room; 26.28 to 27.6 s sign, then under the flap transition to 28.35 s | Lantern: x 350 to 2910, y 150 to 1257. Sign: x 350 to 2910, y 2897 to 4004 | 1:1 |

Credits on screen: as chips at the top right until 7.27 s, then as two-line paper tabs hanging from the line at the left
edge of each photograph, and in the band's top row for Springville from 43.2 s, where its strip is narrower than a tab.

## Opening A+ R2 (`phase8/anim/OPN2.js`, Dec 16, 2026)

OPN.js and the table above are unchanged. OPN2.js uses the same three register entries and no new archival asset. Two
new derivatives were cut from the Library of Congress original of loc-highsm-70710 (the 8530x5687 TIFF in
`projects/american-housing-affordability/phase7b/assets/raw/loc_highsm_70710u.tif`), so the closer compositions show the
photograph at 1:1 rather than enlarging the 4200 px working copy. Each is a plain crop, saved as JPEG quality 95 with
4:4:4 chroma, 2592x992 including a 16 px margin for the gate weave. The TIFF's embedded Adobe RGB profile is not applied,
so the values match the working copy (channel means 92.2/94.2/93.7 in the TIFF and 92.3/94.3/93.8 in the working copy).
Both are in `projects/american-housing-affordability/phase8/work/opn2/`. As the register allows: crop, reframe, grade,
grain, motion and overlays; no upscaling, inpainting or generated pixels.

| Derivative | TIFF window shown (x, y, w, h) | SHA-256 |
|---|---|---|
| p_spr22_facade.jpg (the blue house's gables under the Wasatch Range) | 3440, 2680, 2560, 960 | 0fb72c3e25f2ee23efdae083545c48e796c9adf4c9cc9b7cb79fea4d7ac8ecb9 |
| p_spr22_entrance.jpg (the same house's porch and front door) | 3480, 3330, 2560, 960 | ad7f60a9d26b23a8379843a5bf1adff60e4f2fb518b22a2587ec708c2993b94c |

| Time (s) | Picture | Framing | Scale at the master |
|---|---|---|---|
| 0 to 3.95 | p_springville_2022.jpg | Pull-out from x 19.5 to 80.5%, y 37.3 to 88.7% to x 0 to 80%, y 10 to 77.5% | 1.0x (native) at frame 0, falling to 0.76x |
| 3.95 to 9.85 | p_springville_2022.jpg | Held at x 0 to 80%, y 10 to 77.5% | 0.76x |
| 9.85 to 12.39 ("A tenth of median household income") | p_spr22_facade.jpg | The whole window below the line (layout y 360 to 1080) | 1:1 of the TIFF |
| 12.39 to 16.09 ("put toward 20% down on the median new home") | p_spr22_entrance.jpg | The whole window below the line | 1:1 of the TIFF |
| 16.09 to 24.79, and 42.6 to 49.6 right of the brochure | p_springville_2022.jpg | Held at x 20 to 100%, y 10 to 77.5% (R1's resting framing); right of the 1973 panel from 19.19 s | 0.76x |

The 1973 and 1982 photographs are used exactly as in OPN.js. Credits: the Springville chips move to the paper tab at
6.85 s (OPN.js: 7.27 s) so that the Census source can print in their place by 7.3 s; the tab stays on through all three
compositions. In the closing band the Springville credit prints at 42.6 s, when the photograph returns, instead of 43.2 s.

## Task #98: privacy softening of a house number (Dec 16, 2026)

At the request of the series producer, the house number on the porch column of p_spr22_entrance.jpg (readable at 1:1 in
the 12.39 to 16.09 s composition) is softened. `phase8/anim/redact_ent.py` writes a 27x146 px RGBA patch from the
column's own pixels (file x 1168 to 1194, y 318 to 463): a Gaussian blur (sigma 3 px across the column, 9 px along it)
that samples only the light column face, edge-clamped so the trim does not bleed in, feathered to transparent at every
edge. OPN2.js draws it over the same spot at render time, with the same grade, weave and grain. The digits read as a soft
smudge; nothing is painted in or generated, the framing is unchanged, and the derivative JPEG itself is not modified
(its SHA-256 above still holds).

| File | SHA-256 |
|---|---|
| p_spr22_entrance_redact.png (in `projects/american-housing-affordability/phase8/work/opn2/`) | c27a1bd65b284223cf217e5b2e0b165ea5bf6bdbbf19437f7a93de82ece08347 |
