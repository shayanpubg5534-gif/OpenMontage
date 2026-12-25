# Episode 006, Phase 3B: premium thumbnail redesign (for review; nothing locked)

**Status: at the Phase 3B approval gate.**
- No title or thumbnail is locked.
- No scriptwriting or documentary production has been done.

---

## What changed in method

V1 was flat 2D vector illustration. V2 is rendered 3D.
- Each scene is built in **Three.js r186**, the copy already in `.runtime/`, and rendered headless in Chromium.
- **Geometry and textures are procedural.** The house, cash bundles, hourglass, coins, key, bell jar, plinth and ropes are all built in code.
- **Materials:** physically based, with environment reflections.
- **Glass:** transmissive glass for the hourglass and the bell jar.
- **Lighting:** soft shadows, fog for atmospheric depth, and bloom on light sources.
- **Text:** the headline type is composited in the same page.

What was not used:
- No downloaded models, stock images or AI-generated images.
- No engine or configuration changes.
- No purchases.
- The pinned production engines were not touched. Only the local Three.js copy was read.

**Files** (`packaging/`):
- `v2/common.js`: shared 3D setup, the American colonial house and the cash-bundle materials.
- `v2/a.js`, `v2/b.js`, `v2/c.js`: one scene per thumbnail.
- `v2/page.html`, `v2/shot.mjs`: the page and the screenshot tool.
- `render_v2.sh`: renders all three thumbnails.
- `build_mobile_v2.py`: the mobile sheets and the V1-vs-V2 comparison.
- **V1 is preserved** in `build_thumbs_v1.py`, `build_mobile_v1.py` and `previews/v1/`.

**Rendered previews** are in `previews/v2/`. They are not committed here, because media goes only to the private renders repository.
- `thumb_*_2560x1440.png`: full-resolution masters.
- `thumb_*_1280x720.jpg`: upload size.
- `mobile_feed_android360.png`, `mobile_feed_iphone390.png`: phone-feed mock-ups.
- `small_sizes_actual_pixels.png`: 246, 168 and 120 px at actual size.
- `compare_v1_v2.jpg`: V1 and V2 side by side.

---

## Titles

### vidIQ scores (supporting evidence only)
- A. Why Your Parents Could Afford a House and You Can't: **99** (earlier score)
- B. How the American Dream Became Unaffordable: **86** (earlier score)
- C. Why Buying a House on One Income Got So Hard: **96** (new)
- D. Why Buying a House in America Got So Hard: **96** (new)

**Credits:** 10 used of the 10 authorised (two scores at 5 credits each). The balance is now **100**, down from 110.

### D: Why Buying a House in America Got So Hard (new)
- **Length:** 41 characters, the shortest of the shortlist except B.
- **Strengths:**
  - Broad.
  - Explicitly American.
  - In the documentary voice.
  - Accurate as a framing: price ÷ income and the modelled deposit time are both worse in 2025 than in 1970.
- **Risks:**
  - "Got so hard" doesn't say compared with when. Payments in 1981–82 were heavier than in 2025, so the film must date its comparisons, which the approved structure already does.
  - It is less emotionally pointed than A.

### C: Why Buying a House on One Income Got So Hard
- **Strength:** the most precise match to our sharpest finding. One-earner households' price ÷ income rose (4.84 → 5.77, 1987–2025), while two-earner households' stayed flat (2.86 → 2.94).
- **Risks:**
  - It narrows the audience.
  - Some viewers may read it as nostalgia for single breadwinners.
  - The down-payment clock uses household income, so the film must label the income measure each time.

### A: Why Your Parents Could Afford a House and You Can't
- **Strength:** the highest score and the most emotional pull.
- **Risks:** the largest accuracy debt.
  - Most viewers' parents bought in the 1980s–90s.
  - 1981–82 payments took more of income than 2025's.
  - "You can't" is absolute.
  - It remains flagged.

### B: How the American Dream Became Unaffordable
- **Strength:** safe.
- **Weaknesses:** the lowest score, and a cliché.

**My title view, before your review:**
- **D** is now the best balance of reach, accuracy and documentary identity.
- **A** remains the strongest test alternative for click pull.

---

## Thumbnail A V2: OUT OF REACH

**What it is:** a low, ground-level camera looks up at a tower of dimensional cash bundles at dusk. A detailed two-storey American colonial sits on top, with siding, shingled roof, shutters, a lit interior and a portico. A short wooden ladder leans on the tower and stops a third of the way up. A young person seen from behind, rim-lit by the sky, looks up at the house. In the fogged distance there are a suburban street and trees.

**Recommended title:** A (Why Your Parents Could Afford a House and You Can't). D also works.

### What improved over V1
- The house is a recognisable American home, not a clip-art box.
- The bundles read as money in 3D. The notes are stylised green guilloche with paper bands, and carry no portraits, seals, serials or denominations.
- Fog, rim light and depth separate the foreground, the tower and the background.
- The figure now faces the house rather than the camera.

### Ratings (my own, 1–10)
- Immediate comprehension: **9**
- Click appeal: **8**
- Originality: **6**. A house on a pile of money is still a familiar metaphor.
- Emotional impact: **7.5**
- Visual sophistication: **8**
- Factual accuracy: **9**. No numbers. Money as the barrier is consistent with price ÷ income and deposit evidence.

### Honest weaknesses
- The figure is a stylised 2D silhouette composited over the 3D render. It is the least realistic element and looks slightly graphic next to the rendered tower. A real 3D character would need a model we don't have under a clear licence.
- From this angle the tower is straight-sided, so the perspective is dramatic but not vertiginous.
- The portico light makes a small bright spot by the door.
- The concept is still the least ownable of the three.

---

## Thumbnail B V2 (new concept): A LUXURY NOW?

**What it is:** a dark museum gallery. A brass house key, its bow shaped like a house with a window, stands on display under a glass bell jar. Below it are a velvet cushion, a black stone plinth with a brass plaque reading "THE STARTER HOME", a single overhead museum spotlight, and a brass stanchion with red velvet rope in front.

**Emotional approach:** unlike A (struggle) and C (time), this tests **exclusion and aspiration**. Ordinary homeownership is presented as a guarded luxury exhibit.

**Recommended title:** D (Why Buying a House in America Got So Hard). It works with B too. Avoid A: "parents" plus "luxury" overstates.

### Ratings
- Immediate comprehension: **7**. A precious key under glass is clear at full size, but the key gets thin at 120 px.
- Click appeal: **8**. The question and the luxury framing create intrigue.
- Originality: **9**. It is unlike typical housing thumbnails.
- Emotional impact: **7.5**. Cool and ironic rather than personal.
- Visual sophistication: **9**. It is the most premium-looking of the three.
- Factual accuracy: **7**. See risks.

### Risks
- **"Luxury" is rhetorical.** Many people still buy: first-time buyers made up 54.5% of purchase mortgages in 2025. The question mark keeps it a question, not a claim.
- **"THE STARTER HOME" plaque:** our measures use the median new home, which has grown larger, not starter homes specifically. If you want strict alignment, the plaque can say "HOMEOWNERSHIP" instead. It is only legible at full size either way.
- **Weaknesses:**
  - The scene is the darkest of the three, so it is the most at risk on a dark-mode feed.
  - The key could be thicker for small sizes.

---

## Thumbnail C V2: HOW MANY YEARS?

**What it is:** a rendered glass hourglass, with transmission, reflections and specular highlights, in a walnut and brass frame. Hundreds of metallic coins, with reeded edges and raised rims, pile in the top bulb and fall through the neck. In the lit lower chamber a two-storey American colonial with a red-brown roof and glowing windows stands on a mound of coins. Two-line headline. No seated character.

**Recommended title:** D or C. It is the natural pair for the approved down-payment-clock opening.

### Changes you asked for
- **Hourglass rebuilt:** physically based glass with reflections and dimensional light.
- **Coins:** metallic and detailed, no longer flat discs.
- **House about 55% larger** than V1: roughly 430 px vs 280 px wide at 1920. It reads as a house at 120 px because of the red roof against white walls.
- **Lower chamber lit:** warm light glints off the coin mound.
- **Two-line headline:** "HOW MANY / YEARS?"
- **Seated character removed.** It added clutter without emotion.

### Ratings
- Immediate comprehension: **8.5**
- Click appeal: **9**. An open question, plus an object worth looking at.
- Originality: **8.5**
- Emotional impact: **7.5**
- Visual sophistication: **9**
- Factual accuracy: **10**. It carries no figure, so it cannot be read as a measured saving time.

### Honest weaknesses
- The top bulb is cropped by the frame edge. That is deliberate, to enlarge the house, but the "hourglass" read relies on the neck and lower bulb.
- The coin heap is dense and a little busy up close.
- The window glow still blooms slightly at the door.

---

## V1 → V2 summary

- **A:** from flat illustration (V1, reviewer 7.5) to a rendered dusk scene with a real house, money and depth. Same metaphor, much richer execution.
- **B:** V1's split-screen (reviewer 6.5) is replaced by a different concept: the key as a museum exhibit. It is the most original and premium-looking, and the least certain at tiny sizes.
- **C:** from flat icon (V1, reviewer 7.8) to the most complete artwork of the three, and the strongest match to our opening.

## Recommendation for review (not a lock)

- **Lead pairing:** thumbnail **C** with title **D** (Why Buying a House in America Got So Hard).
- **A/B-test alternative:** thumbnail **A** with title **A**.
- **Third option:** keep **B** as a test thumbnail if we want to try an ironic, premium register.

**Before final, I would:**
- B: thicken the key, and decide the plaque wording.
- A: soften the porch glow, and consider whether a less graphic figure is achievable.
- C: test a slightly wider frame that shows the top of the hourglass.

## Licensing

- **3D scenes:** all geometry, textures and lighting are original, procedural code.
- **Three.js:** MIT-licensed, the local copy already used by the project.
- **Fonts:** Inter Display and Fraunces (SIL OFL), with licence files in `fonts/`.
- **Imagery:** no third-party imagery. The stylised banknotes do not reproduce U.S. currency.
- **V1:** used Open Peeps (CC0). V2 uses no third-party characters.
