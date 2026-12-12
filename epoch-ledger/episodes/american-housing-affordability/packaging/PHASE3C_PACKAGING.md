# Episode 006, Phase 3C: final thumbnail polish (V3, for approval; nothing locked)

This was a focused refinement pass, not a redesign.

- **V1 and V2 are unchanged:**
  - V1: `previews/v1/`, `build_*_v1.py`.
  - V2: `v2/`, `previews/v2/`, `build_mobile_v2.py`.
- **V3 is new:**
  - Scene code: `v3/` (copied from `v2/`, then edited).
  - Render script: `v3/render_v3.sh`.
  - Review-sheet script: `build_mobile_v3.py`.
  - Output: `previews/v3/`.
- **Spend and scope:**
  - No vidIQ credits were spent; the balance stays at 100.
  - No purchases, connectors, engine changes or configuration changes.
  - No script or documentary animation work.

## Files (in `previews/v3/`)

| File | What it is |
|---|---|
| `thumb_{A,B,C}_*_2560x1440.png` | Masters |
| `thumb_{A,B,C}_*_1280x720.jpg` | Upload-ready (JPEG q92, all under 160 KB) |
| `compare_v2_v3.jpg` | V2 and V3 side by side |
| `mobile_feed_iphone390.png`, `mobile_feed_android360.png` | Phone feeds. All three use the leading title, **Why Buying a House in America Got So Hard**, with a duration badge |
| `small_sizes_actual_pixels.png` | 246, 168 and 120 px wide, at actual pixels |
| `overlay_safe_zones.jpg` | The zones YouTube can cover, drawn on each frame |

The duration badge is a placeholder. It reads 00:00 in the feeds and 1:00:00 in the safe-zone sheet, the widest case. The runtime isn't known yet and none is implied.

## Changes made

### A: OUT OF REACH
- **Glow:**
  - Window glow is about half of V2's.
  - The porch lamp and its light are down by about 60%.
  - Bloom is lower, with its threshold raised from .90 to .95.
  - The entrance and windows now show their detail instead of a white bloom.
- **Architecture:**
  - Added fascia and rake boards, window head trim, a panelled door and door pilasters. This is shared house code, so the houses in B and C gain the same detail.
- **Cash:** every bundle now differs slightly in height (93–100%), thickness (86–112%), position and tilt. The odd bundle is pushed in or out. The tower reads as stacked by hand, not tiled.
- **Figure:**
  - Now stands on a foreground rise with a rim-lit grass edge.
  - Has a tight contact shadow and a long shadow cast toward the camera, matching the low back light.
  - Is slightly smaller (scale .63 → .60), for perspective.
- **Ladder:** lighter wood, thicker rails and its own small spot. It is visible but still the thing that falls short, not the subject.
- **Kept:** the tower's scale, the headline and the layout.

### B: A LUXURY NOW?
- **Key:**
  - New house-shaped head with overhanging eaves, a chimney, a door and a window cut-out.
  - The shaft and blade are 30% wider and the metal is 67% thicker (extrusion .12 → .20). Overall scale is up 8%.
  - The head now reads as a house even at 168 px.
- **Plaque:** reads **HOMEOWNERSHIP**.
- **Lighting:**
  - A warm back-rim spot and a soft front key spot replace V2's point light.
  - The key separates from the wall, and the wall halo is slightly stronger behind it.
- **Glass:**
  - Reflections reduced: environment reflection 2.4 → 1.0, clearcoat 1 → .2, specular .6.
  - The sparkle field that crossed the key in V2 is gone.
- **Kept:** the museum exhibit, the velvet rope, the dark gallery and the headline.

### C: HOW MANY YEARS? (the leading concept)
- **Framing:**
  - The lens is slightly wider (30° → 33°) and the camera slightly higher and further back.
  - The **whole hourglass, including the top walnut plate**, is now in frame.
- **House:**
  - Scale is raised (.45 → .50) to offset the wider lens. On screen it is about 3% narrower than in V2 and still reads clearly at 120 px.
- **Bloom:**
  - House glow, the interior and porch lights and the coin fill light are all lower. Bloom is lower, with its threshold at .95.
  - The doorway keeps a small warm light; the porch, columns and windows stay visible.
- **Glass:**
  - Roughness .04 → .015 (clearer).
  - Clearcoat 1 → .2; specular 1 → .4; environment reflection 1.6 → 1.15.
  - Fewer and smaller highlights cross the house.
- **Coins:**
  - The top heap's coins lie flatter, with about 15% tipped.
  - The stream through the neck falls more evenly.
  - The lower mound is built as seven settled layers that thin toward the top, instead of a random scatter.
- **Kept:** the two-line headline, the walnut and brass, and the cinematic grade.

## Checks

- **Mobile feeds (360 and 390 pt) with the same title:**
  - All three headlines read at first glance.
  - The badge sits only over:
    - A: the tower base and the tree line;
    - B: the plinth foot and the floor;
    - C: the walnut base and a few lower coins.
- **Small sizes:**
  - **At 120 px:**
    - A: the house, tower and figure read.
    - B: the house-head key now reads; in V2 it was a thin stick.
    - C: the house and both bulbs read.
  - **At 168 px and up:** all elements read.
  - The bundle variation and the plaque text are not legible at small sizes, as expected. Neither carries the message.
- **Safe zones:**
  - **Duration badge, progress bar:** no headline, figure, key or house falls inside them.
  - **Desktop hover icons (top right):**
    - A and B: sky or wall.
    - C: the right corner of the top plate. This is decorative, and the icons appear only on hover.

## Critical evaluation (my own ratings, 1–10, V2 → V3)

These use the same categories as `PHASE3B_PACKAGING.md`.

| | Comprehension | Click appeal | Originality | Emotion | Sophistication | Accuracy |
|---|---|---|---|---|---|---|
| A: OUT OF REACH | 9 → 9 | 8 → 8 | 6 → 6 | 7.5 → 8 | 8 → 8.5 | 9 → 9 |
| B: A LUXURY NOW? | 7 → 8 | 8 → 8 | 9 → 9 | 7.5 → 7.5 | 9 → 9 | 7 → 7 |
| C: HOW MANY YEARS? | 8.5 → 9 | 9 → 9 | 8.5 → 8.5 | 7.5 → 7.5 | 9 → 9.5 | 10 → 10 |

**What moved:**
- A's emotion is up because the grounded figure reads as a person standing somewhere, not a cut-out.
- B's comprehension is up because the key reads at 120 px.
- C is up because the full object is now visible and the finish is cleaner.
- B's accuracy is unchanged. The plaque change does not affect the "luxury" framing risk noted in Phase 3B.

**Remaining weaknesses:**
- **A:**
  - The figure is still a flat 2D overlay on a 3D scene. The grounding fixes help, but a close viewer can tell.
  - With less glow, the dusk scene is slightly less warm.
- **B:**
  - The concept still needs a beat to decode, because irony is slower than a literal image.
  - The key is the smallest hero of the three.
  - The plaque only adds anything at large sizes.
- **C:**
  - The frame is now full height, so the top plate sits close to the top edge.
  - The house is marginally smaller than in V2.
  - There is a faint warm point in the doorway. It is deliberate (the house is "lit") but could be removed entirely if preferred.
- **All three:** these are my judgements, not audience data. Only a live A/B test (YouTube Test & Compare) can show which wins on CTR.

## Titles

**Leading title:** **Why Buying a House in America Got So Hard** (vidIQ 96, scored in Phase 3B).

The other titles stay in the register unchanged:
- Why Your Parents Could Afford a House and You Can't (99);
- Why Buying a House on One Income Got So Hard (96);
- How the American Dream Became Unaffordable (86).

The scores are supporting evidence only. The editorial caveats in `PHASE3B_PACKAGING.md` still apply: date every comparison, because 1981–82 payments were heavier than 2025's, and do not present investors as the primary national cause.

## Recommendation (for approval, not a lock)

- **Lead pairing:** thumbnail **C V3** with **Why Buying a House in America Got So Hard**.
- **Test & Compare set:** C V3, A V3 and B V3, all with the same title, so the thumbnails are the only variable.

**Approval gate:** stopping here for final packaging approval.

## Licensing

Unchanged from Phase 3B:
- All 3D geometry, textures and lighting are original, procedural code.
- Three.js is MIT-licensed.
- Inter Display and Fraunces are SIL OFL.
- There is no third-party imagery. The stylised banknotes and coins reproduce no real currency.
