# Style direction reset: six style frames (2026-12)

Status: **awaiting the user's approval.** The opening is not rebuilt until these frames are approved.

## 1. What we have to work with

- Container: 4 CPUs, no GPU. WebGL runs on the CPU (SwiftShader).
- Approved tools:
  - HyperFrames (Chromium, GSAP timeline, scene cache, native 2560×1440 at 30 fps);
  - Open Peeps characters (`kit/peeps.js`: rigs, faces, held props, gear, lighting tints);
  - `kit/camera3d` perspective camera;
  - Three.js r160 (vendored).
- No paid services. invideo, image generators and stock libraries are not used.
- Every pixel in the six frames comes from original code in this repository and the approved Open Peeps library (CC0).

## 2. Why the rejected opening looked the way it did

| Weakness the user saw | Cause in the old approach |
|---|---|
| Warehouse looks like an unfinished low-poly game | Environments were raster plates of flat-shaded Three.js boxes, each kind of object repeated. There was no art direction of light, materials or set dressing. |
| Characters look pasted into unrelated 3D | Flat ink-line Peeps sat over CPU-lit 3D renders. Two drawing languages with no shared light, perspective or contact shadow. |
| Tiny figures, empty space, central vanishing points | Cameras framed the *set*, not the *person*. Wide symmetrical framing was the default for every shot. |
| Collapse = "darken the warehouse" | Story beats were tied to lighting changes rather than to visible consequences. |
| Industry graphics read as elementary icons | Pictogram icons were used where an editorial composition was needed. |
| Underground cable read too literally | Each narration clause was turned into a literal physical scene. |
| Label clipped at the right edge | `layout_check` measures HTML overlay boxes only. SVG text inside scene art, moved by the camera, was never measured. |

## 3. The new approach (shown in the frames)

1. **One drawing language.** Environments are drawn as editorial ink-line illustration in the same line weight (`#1e1b19`) and flat-fill style as the Peeps. They are built in SVG by `production/editorial.py`.
2. **Real perspective, art-directed.**
   - Architecture is laid out through a real perspective camera, with near-plane clipping.
   - Vanishing points are placed off-centre and characters are framed large.
   - Signs, screens and paper are mapped onto their planes with `on_plane`, so text sits in perspective.
3. **Designed light.**
   - Light pools and shafts, colour grades (dusk, fluorescent, abandoned, kitchen lamp), fog, and paper grain.
   - Characters take the scene's light: tint, rim light and a contact shadow.
4. **Layered 2.5D.** Background, mid, character and foreground layers drift at different rates (parallax), so the frame breathes without fake 3D.
5. **Consequence-led storytelling.**
   - Collapse: halted conveyor, closure and auction notices, a LOT 88 tag, emptied racks, ORDERS TODAY at 0, and an employee leaving with a box of belongings.
   - Loss: a dated statement (−77%), the newspaper, the TV, a PAST DUE envelope, and the man's face.
6. **Three.js only where it explains.** The accelerator (frame 6) is a real-time lit 3D exploded view with leader-line callouts. 3D is reserved for technical systems and spatial relationships.
7. **Financial charts and diagrams stay as they were.** They are not rebuilt.

## 4. The six frames

| # | Frame | Still time |
|---|---|---|
| 1 | 1999 boom: a discount brokerage at dusk, full of traders; a passer-by stops to look | 2.6 s |
| 2 | A working dot-com: a fulfilment floor; a packer hands a carton across | 6.6 s |
| 3 | The same store in 2001: auction notices; the packer leaves carrying his belongings | 10.6 s |
| 4 | The investor, October 2002: kitchen at night; statement, newspaper, TV | 14.6 s |
| 5 | AI campus under construction, 2026: cranes, steel frame, power, server crates | 18.6 s |
| 6 | Inside an AI accelerator: exploded 3D view (generic design) | 22.6 s |

Facts on screen:
- Nasdaq Composite: 1,114.11 close on 2002-10-09, −78% from the 5,048.62 peak.
- Nasdaq rose +86% in 1999 (2,192.69 → 4,069.31).
- Everything else (people, the store, the account, the newspaper, the ticker symbols) is fictional and labelled as illustrative.

## 5. How the frames were made and checked

- **Build and render:**
  - Built by `styleframes_build.py`, which runs the same preparation and mandatory preflight as `build.py`.
  - Rendered with `scripts/render.py range … --quality delivery` at native 2560×1440, 30 fps.
  - Each still is a frame taken from that render.
- **Checks:**
  - `layout_check.mjs`: 0 issues.
  - New `scripts/text_bounds.mjs`: measures every visible SVG and HTML text run against the frame edge at 0.5 s steps through each camera drift. Result: 0 crossings, after moving the statement so its axis label no longer clipped.
  - Hand–object contact (carton on the palm in frame 2, box in frame 3) was checked by eye on the rendered frames. It is not yet covered by an automated test.

## 6. Honest limits

- This is a stylised editorial look (flat fills, ink lines, grain). It is not painterly or photoreal, and it cannot become so without image-generation services, which we are not using.
- Crowds and distant figures are silhouettes. Only hero characters are full Peeps.
- Peeps poses come from the library's poses plus our rigs. Fine finger articulation is limited, so hand contact is staged with props held on the palm or against the body.
- Building each environment by hand in code is slow. One rich scene takes hours, so the opening rebuild reuses these worlds (warehouse open/closed, street, kitchen, campus, chip) instead of creating a new set per clause.
- Rendering is CPU-only. The Three.js chip frame is the slowest to render.

## 7. After approval

1. Rebuild the opening (q01–q02) on these worlds against the locked narration, with adaptive, narration-driven pacing
   (STANDARD §3B.12):
   - a meaningful development about every 2–4 s in the hook;
   - a visual response to every narration idea;
   - no zooms, idle motion or blinking lights counted as developments.

   Any archival material is sourced and verified under §3E. Keep the financial charts, captions and narration exactly as they are.
2. Complete the on-screen figure timing manifest (`figures.json`).
3. Run `text_bounds.mjs` on the whole episode, including the s02e label.
4. Review hand contacts on rendered frames.
5. Render a 1440p preview for review. No full documentary render until that preview is approved.
