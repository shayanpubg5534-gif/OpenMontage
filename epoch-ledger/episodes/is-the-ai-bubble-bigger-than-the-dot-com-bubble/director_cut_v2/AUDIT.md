# Director's cut V2: creative audit and improvement plan (for approval)

*Is the AI Bubble Bigger Than the Dot-Com Bubble?* · V1 = `epoch_ledger_ai_bubble_full_v1_1440p.mp4`
(23:14.75, 2560×1440, 30 fps, sha256 79b76a2f…). Planning only: no production code, assets or renders were changed.

**V1 stays untouched.** V1 and its verified backups (`openmontage-renders/ep1/*`, the SHA256SUMS all verified on
4 Dec 2026) are not modified. V2 is built as new files: new act modules or new shot functions, `…_v2` render names
and a new `ep1/v2/` backup folder. Unchanged shots keep their cached V1 chunks, so their frames stay byte-identical.

**Method.** I extracted 193 frames from the delivered film: one per shot, or two for shots longer than 10 s.
I reviewed them in shot order next to the locked narration (word timings from `ep1/timing/narration_timing.json`).
I also used the shot docstrings, the motion audits and my build notes for all five parts.

---

## 1. Findings

### What works, and should be kept

- **Opening (0–74 s).**
  - The period recreations (1999 brokerage page, *Evening Ledger*, dial-up) and the sourced charts are distinctive.
  - **s02b (28.6–41.0 s), the 3D data hall with the crane-up, is the most cinematic shot in the film.** It is the
    reference for the V2 look.
- **Act 1's financial explanations (120–338 s)** are clear and well paced, and diagrams are the right tool there:
  - the analyst's report re-marked (s04a);
  - the −$5 order (s04d);
  - orders, losses and valuation (s04f);
  - cost-per-order futures (s04g);
  - the cash tank (s05c, s06b);
  - the Nasdaq drawdown (s06d);
  - the $10,000 notes (s06e);
  - use against index (s07a);
  - e-commerce (s07b);
  - the bubble pop (s07c).
- **Act 2's evidence shots:**
  - ECB card and $5.5T forecast-not-receipt (s09b, s09c);
  - IMF 14 deals with proportional columns (s12b);
  - "not revenue yet" (s12c);
  - Lucent and Winstar in sepia (s13c, s13d), which already has its own world.
- **Act 3's charts:**
  - cash-flow bridge (s14b–s14d);
  - ECB gauge (s14e);
  - bond waffles (s14f);
  - lifespans ruler and depreciation schedule (s16d, s16e);
  - GDP-share bars (s17b, s17c);
  - unemployment (s17e);
  - hidden commitments (s17f).
- **Act 4 already moves through palettes and worlds:**
  - the fibre cross-section (s19g, s19h);
  - dusk ripples (s20d);
  - the 2002 newspaper (s21a);
  - the kite (s21i).

### Weaknesses, most serious first

1. **The AI economy chain repeats one composition for about 2 min 45 s.**
   - It's the same layout throughout: four isometric plates in a row (or three in a triangle), centred on navy, with
     small labels and gold dots between them.
   - Where it appears:
     - s10a–s10d (448.0–518.4 s);
     - s11a–s11f (518.4–578.2 s);
     - s13a (627.4–639.1 s);
     - s13e–s13f (674.1–694.8 s).
   - About 165 s of narration plays over one camera angle and one lighting setup. Only the dots and the ledger cards
     change.
   - **This is the clearest place viewers will drift:** something is always moving, but nothing *new* happens to the
     image.
2. **Navy void plus floating isolated objects is the film's default.**
   - I count roughly 90 of 125 shots on the same radial navy gradient.
   - Typically one to four 3D plates fill about 15–25% of the frame. There's no ground, horizon, light source,
     atmosphere or scale reference.
   - The plates are well made, but they sit like icons on a slide, not objects in a place.
3. **Presentation grammar.**
   - Almost every shot opens with the same kicker and serif headline in the top-left, then reveals labelled elements
     in reading order.
   - It's clear, but it's the grammar of an animated explainer deck.
   - It hurts most at the emotional peaks, where a documentary would let the image speak:
     - the verdict (s18b–s18e, 1062.7–1099.2 s) is three dashboard cards;
     - "losses spread" (s15a–s15d) is rows of plates and circles.
4. **The camera is almost always a locked-off, eye-level isometric frame.**
   - A slow push or a fade-up is the only camera language in most shots.
   - Real camera changes (crane, tracking, low angle, overhead, rack focus) appear in a handful of shots, mainly
     s02b, s19e and s21d.
5. **Transitions are nearly all hard cuts or dissolves at sentence boundaries.**
   - That serves clarity, but the film rarely carries one image into the next with a match cut, a continuous camera
     move or an object passing between scenes.
6. **Scale moments are under-delivered.**
   - The narration says "the sheer scale of the expansion" (s09d, 427.9–431.9 s), but the shot is a hatched bar
     beside a tiny campus in the bottom-right corner.
   - The two-railways analogy (s18a, 1046.2–1062.7 s) is two thin diagonal lines with small plates in a void.
7. **The ending has the right idea but empty framing.**
   - The dawn (s21k, s21l, 1378.9–1394.8 s) places small silhouettes along the bottom edge under a large blank sky.
   - The final title reads as a card over a backdrop rather than the last image of a film.

### Where viewers are most likely to lose interest, despite continuous motion

| Time | Shots | Why |
|---|---|---|
| 448–578 s | s10, s11 | One composition, abstract tokens, 130 s |
| 767–814 s | s15 | Four similar plate-row layouts explaining contagion, the film's most emotional mechanism |
| 911–936 s | s17a | Four boxed dials, a dashboard |
| 1062–1099 s | s18b–e | The verdict as cards; the film's climax lands as a summary slide |

---

## 2. The V2 rule: one world per sequence, and the camera works in it

These are not decorative additions. Each redesigned sequence gets:

- **One physical environment**, with a ground plane or surface, a horizon or ceiling, a motivated light source,
  atmospheric depth (haze, fog, depth of field) and foreground, midground and background layers.
- **Several composed camera setups inside that world**, changing on the narration's ideas: establishing, tracking,
  overhead for the diagram moment, low angle for weight, close-up for the detail.
- **In-world labels** instead of a top-left headline: signs, stencils, ledger entries, map labels. Plus the existing
  labelling badge (ILLUSTRATION, DATA and so on), which stays.
- **Motivated transitions**: match cuts, a continuous camera move, or an object carried between scenes.

**Where a diagram explains best, the diagram stays.** It's staged as an overlay in the world (the Act 2 ledger cards
stay as they are) or kept unchanged.

**Distinct worlds:**

| Sequence | World |
|---|---|
| Act 2 | Night valley of industry (sodium gold and cyan) |
| Act 3, losses | Aerial night map (cool, satellite-like) |
| Act 3, verdict | A lamp-lit ledger on a desk (warm; the first warm interior of the modern acts) |
| Finale | Open dawn landscape |

The ledger desk ties the film's identity — *The Epoch Ledger* — to its central verdict and links it to the paper
recreations of Acts 1 and 4.

---

## 3. Proposed improvements, in priority order

Complexity counts authoring and review iterations, which is what spends weekly usage. Render cost is CPU wall time,
which spends very little usage. Usage figures are rough shares of the **remaining** weekly allowance.

### A. ESSENTIAL — "The Valley": the AI economy as one place (Act 2)

**1. Timestamps**
- Main sequence: **448.02–578.15 s** (s10a–s11f, 130.1 s).
- Callbacks in the same world: **627.44–639.06 s** (s13a) and **674.09–694.77 s** (s13e–s13f), 32.3 s.
- Total: 162.4 s.

**2. Current treatment and weakness**
- The row or triangle of plates on navy, with gold dots and ledger cards. It's described under weakness 1.
- **The concept is excellent; the staging is static.**

**3. Proposed treatment**
- The simplified AI economy becomes a night-time industrial valley, built once as a real 3D scene from the plate
  studio's existing models:
  - the chip fab upstream;
  - the cloud company's halls midstream;
  - the AI developer's tower;
  - the customers' town at the valley mouth.
- Goods (chips, then compute) travel *down* the valley on a lit road. Money travels *up* as gold light along a
  second lit route.
- The valley has an edge: a surveyed boundary line. Customers' money enters only through the town; investors' and
  lenders' funding enters by a separate, differently coloured route labelled "funding, not sales".
- **The marked billion becomes a physical object:** a bound gold bundle with the stripe. The camera *follows it* on
  its round trip, so the circularity is felt, not just diagrammed.
- The existing ledger "books" cards stay as overlays: they are the explanation.

Alternatives I considered:
- **(a)** Keep the composition and add detail. Rejected: it's the same frame.
- **(b)** A river of money. Rejected: it clashes with Act 4's water and basin (s20a, s20d).
- **(c)** 2.5D parallax of the existing isometric plates. Kept as the fallback "A-lite": cheaper, but it can't change
  camera angle, which is the main problem.

**4. Choreography, on the narration**

| Time | Narration | What happens |
|---|---|---|
| 448.27 | "imagine a simplified … economy" | Overhead survey map of a dark valley with four survey pegs. The camera tilts from 90° to a 35° oblique as the terrain and buildings extrude and their lights come on. In-world label: "A simplified AI economy · fictional companies". |
| 455.10 | "A semiconductor manufacturer produces advanced computing chips." | Low dolly past the fab's loading bay. Chip crates slide out under work lights; glints on wet tarmac. |
| 460.13 | "…cloud computing company purchases those chips and installs them…" | Side-on tracking shot alongside the truck to the hall. Cut to a cutaway roof: rack rows light one by one. |
| 466.78 | "An AI developer rents computing capacity…" | Crane up from the hall roof along a fibre line of light to the developer's tower. Its floors light as training runs. |
| 474.82 | "…businesses and individual customers pay…" | Wide reveal of the town at the valley mouth. Window lights come on; the first gold rises from the homes. |
| 481.31 | "Money moves through the system…" | High wide. Gold flows up the valley; each site's diegetic revenue gauge (a lit sign on the building) fills. |
| 486.15 | "…only the final customers bring in new revenue from outside… funding, not sales." | Return to the overhead map angle for the one diagram moment. The boundary line draws around the valley; gold enters only at the town gate; a blue funding pipe enters elsewhere, labelled. |
| 498.41 | "When customer demand expands…" | Time-lapse: the town grows outward and the flows thicken. |
| 503.31 / 506.91 / 510.95 / 514.52 | Four short sentences | A four-angle montage, one setup per sentence: close on the fab night shift; medium on a crane adding a hall bay; low angle on the tower adding floors; a wide with a price ticker projected onto low cloud above the valley ("investors anticipate…"). |
| 518.61 | "But what happens when businesses … finance one another?" | The town's lights settle back. The camera rises to a high oblique; depth of field softens the town road, isolating the three upstream sites. |
| 524.79 | "…investing one billion dollars … for shares." | Close-up: the striped gold bundle is loaded at the fab. Ledger card: "investment, not a sale". The camera *follows* the bundle up the valley to the tower. |
| 535.38 | "…uses part of its funding to purchase computing services." | The bundle splits; part travels on to the hall. Follow-cam continues. |
| 540.74 | "…purchases more chips from the original manufacturer." | The part returns to the fab. The camera completes a full orbit of the loop: the circle is felt. |
| 546.45 | "Each of these sales is genuine revenue. But part … began as the chip maker's own investment." | Macro on the bundle arriving at the fab. The stripe glows; the ledger card highlights. |
| 555.49 | "Each company may benefit…" | Wide: all three sites brighten. |
| 559.57 | "…how much demand is ultimately supported by paying customers…" | Slow pull-back to include the town again. The internal loop glows bright; the road from the town is a thin thread. In-world question sign. |
| 570.58 | "…if the developer struggles, the chip maker can lose twice…" | Low angle on the tower: floors go dark top-down. Two red marks land on the fab sign ("investment", "orders"). |
| 627.69–639.06 | Callback: "…not automatically … fraud…" / "Strategic partnerships can help…" | Same valley, lighter pre-dawn grade. A searchlight inspects the loop; then a new hall is built through partnership. |
| 674.34–694.77 | Callback: "…enough external economic value…" → "…frighteningly quickly." | **The payoff.** The camera rises past the valley rim: the whole valley sits on a mesa held up by pillars. One solid pillar is lit from the town: "external value: paying customers". The others are scaffold outlines: "expectations". On "frighteningly quickly" one scaffold buckles, the mesa tilts a few degrees and the lights flicker. Hard cut to Act 3. |

**5. Camera, composition and lighting**
- Eight to ten distinct setups, never the same twice in a row: overhead, oblique, tracking, crane, macro, low angle,
  extreme wide.
- Moonlit blue fill with warm sodium practicals at each site, light ground fog, and a horizon ridge silhouette.
- Depth of field on close-ups. The valley floor is never empty space: roads, fields of panels, transmission lines.

**6. Sync and transitions**
- Cuts and camera moves are tied to the word timings above.
- The four short sentences become a rhythmic montage.
- Act 2 opens on the map and ends on the mesa (bookends).
- s11f → s12a: cut from the dark tower to the ECB card (the real-world evidence), so the evidence shots stay
  unchanged.

**7. Benefit**
- Removes the film's largest repetition.
- The circular-financing idea becomes physical and memorable.
- Act 2 gets an ending image (the mesa) that viewers will remember.

**8. Complexity and cost**
- **High:** one three.js scene with about 11 camera setups; models reused from the plate studio; existing ledger
  cards reused.
- Render: about 162 s of WebGL at 1440p, the longest render of V2 (several hours of wall time).
- Usage: about 35–40% of the remaining weekly allowance, the largest item.
- A-lite (2.5D parallax fallback): about 20%.

**9. Priority: ESSENTIAL.**

---

### B. ESSENTIAL — "Written in the Ledger": the railways and the verdict (Act 3 climax)

**1. Timestamps:** **1046.21–1099.16 s** (s18a–s18e, 52.95 s).

**2. Current treatment and weakness**
- s18a: two thin diagonal railways in a void.
- s18b–e: three verdict cards that fill in like a summary slide.
- **The film's central answer arrives with the least cinematic staging in the film.**

**3. Proposed treatment**
- **Part 1, the railways (s18a): a full-frame perspective railway at dusk.**
  - One junction splits into two lines.
  - Left: to a lit, busy city, with frequent trains and warm light.
  - Right: across an empty plain to a dark, closed station, with one rust-streaked train and empty carriages.
- **Part 2, the verdict (s18b–e): a match cut.**
  - The camera pulls back and the railway becomes an engraving on a page: a large open ledger on a desk, lit by one
    lamp. The book is *The Epoch Ledger* (our own title, embossed; no real brand).
  - The question is typeset on the page.
  - Each verdict is written as a ledger entry in ink, with a small ink chart in the margin, so the data stays.
  - The last line, "Returns:", is left blank.

Alternatives I considered:
- **(a)** A courtroom or scales. Rejected: there's already a balance in s20h and s11e.
- **(b)** Three monuments in a landscape. Rejected: it's grand but less clear.

The ledger is the series' own identity and carries the verdict's nuance.

**4. Choreography**

| Time | Narration | What happens |
|---|---|---|
| 1046.46 | "A railway connecting productive cities…" | Track-level dolly toward the junction. The camera drifts left as a lit train passes towards the city; warm windows. |
| 1055.57 | "An expensive railway … insufficient demand…" | Whip-pan right, then a slow push along the empty line to the dark station. One train stands with empty lit carriages; a lamp flickers off. |
| 1062.95 | "So, is the AI bubble bigger…?" | Crane up and back: the landscape flattens into an engraving on the ledger page. The question is set in type above it. Lamp light warms the frame. |
| 1067.17 | "As an investment boom … probably bigger, if current plans go ahead." | Push in. The pen-stroke writes "As an investment boom — probably bigger". The margin chart draws in ink: >3% (ESTIMATE, hatched) beside 1.1%. Small note: "if current plans go ahead". |
| 1074.28 | "As a bubble in share prices, the evidence is weaker…" | Slide down the page: the second entry writes; ink bars show earnings rising with prices. |
| 1081.21 | "As a risk to the financial system, it is different… IMF expects banks…" | Tilt down: the third entry writes, with a hatched "borrowing, some hard to see" box and a marginal note "IMF: banks expected to remain broadly resilient". |
| 1094.01 | "…whether it is a bubble at all depends on the returns." | Wide on the whole page. The ruled line "Returns: ________" stays empty; the nib hovers. The lamp flickers once. |
| Cut to 1099.16 | | The 1999 brokerage page that opens Act 4 (paper to paper, a motivated transition). |

**5. Camera and lighting**
- Railway: low lens height, long-lens compression, sky gradient, haze, and the city glow as a practical.
- Ledger: a 3/4 overhead desk angle with slow pushes. Each verdict is framed differently (close entry, margin chart,
  tilt down to entry 3), ending wide.
- Warm tungsten key, deep shadows, visible paper grain and ruled lines.

**6. Sync and transitions:** ink writes on "probably bigger", "weaker", "different" and "returns". There are two
motivated transitions: landscape → engraving, and ledger → 1999 page.

**7. Benefit:** the climax finally feels like a documentary conclusion, and the series name becomes the visual
payoff.

**8. Complexity and cost**
- **Medium.**
  - Railway: a simple three.js perspective scene (rails, sleepers, ground, fog, box trains).
  - Ledger: HTML/SVG on paper texture (proven in s04a and s21a).
  - Charts: the V1 data, redrawn in ink style.
- Render: 53 s.
- Usage: about 15%.

**9. Priority: ESSENTIAL.**

---

### C. HIGH IMPACT — "The Night Map": how losses spread (Act 3)

**1. Timestamps:** **767.00–813.80 s** (s15a–s15d, 46.8 s).

**2. Current treatment and weakness**
- Four shots that share one layout: plates in rows, a loan card, circles and lines.
- The difference between share losses (diffuse) and debt losses (a chain reaction) is explained but not felt.

**3. Proposed treatment**
- An aerial, satellite-style night view of a fictional region: thousands of city lights along road networks,
  generated, with labelled districts:
  - a data-centre campus (the borrower);
  - a bank district (the lender);
  - neighbourhoods (households, pension funds);
  - shopping streets.
- **Shares** → gentle, diffuse dimming across the neighbourhoods.
- **Debt** → a sharp, travelling chain reaction.
- It's the only top-down map in the film, which keeps it distinct from Act 4's ground-level panorama (s20b) and its
  water (s20d).

**4. Choreography**

| Time | Narration | What happens |
|---|---|---|
| 767.25 | "…debt creates obligations that do not disappear…" | Tight on the campus. A "payment due" line to the bank district pulses quarterly. The campus's demand glow fades; the pulses keep their rhythm. |
| 775.67 / 778.58 | "Lenders still expect repayment." / "Interest payments must still be made." | A pulse lands on each sentence, like a metronome. |
| 781.64 | "Shares work differently…" | Pull up wide. Rings around scattered households shrink; their return lines to the company break and fade ("cannot demand their money back"). |
| 792.39 | "…pension funds and ordinary households … spend less…" | Shopping-street lights dim slightly across many districts. Soft, wide, slow. |
| 803.40 | "With debt, a borrower that cannot pay defaults…" | The campus goes dark. A red pulse runs to the bank district; then the bank's thin credit lines to businesses across the map retract one by one, and a wave of dimming spreads. On "That is how losses spread", hold the final wide aerial. |

**5. Camera and lighting**
- Overhead, with slow tilt and zoom changes between tight and region-wide.
- Light pollution glow, a river as a dark ribbon, a thin cloud layer drifting between camera and map for depth.

**6. Sync and transitions**
- Pulses land on the sentence beats.
- The final map's dark campus match-cuts to s16a's chip (unchanged).

**7. Benefit:** the film's most important mechanism becomes visceral, and a static stretch becomes a striking,
unique image.

**8. Complexity and cost**
- **Medium:** a deterministic 2D canvas or SVG generator driven by the existing driver clock.
- Render: 47 s, cheap (2D).
- Usage: about 10–12%.

**9. Priority: HIGH IMPACT.**

---

### D. HIGH IMPACT — "The Page and the Dawn": one continuous final shot

**1. Timestamps:** **1374.52–1394.75 s** (s21j–s21l, 20.2 s).

**2. Current treatment and weakness**
- The page yellows (good). Then the dawn shows small silhouettes on the bottom edge under a large empty sky, and the
  title reads as a card.

**3. Proposed treatment:** a single unbroken camera move. The 1999 page, stamped −77.9%, is lifted by the wind and
carried out over a fully built 2026 dawn landscape. The past literally flies over the present. The camera passes the
page and rises to a high wide as the sun clears the horizon, and *The Epoch Ledger* resolves in the sky.

**4. Choreography**

| Time | Narration | What happens |
|---|---|---|
| 1374.77 | "The dot-com generation learned that lesson the hard way." | The page on the 2002 newspaper (callback to s21a); the −77.9% stamp lands as in V1. |
| 1378.9 | | Wind lifts the page's corner. It rises, the camera follows, and they pass out through dawn haze. |
| 1379.19 | "Whether the artificial intelligence generation will learn it differently…" | The page flies over the campus in a long crane: data halls with steam from the cooling towers, pylons, a town waking, a river reflecting the sky, low mist, long shadows, birds (V1 flock). |
| ≈1385 | "…most important financial questions of our time." | The camera overtakes the page, which drifts down towards the campus. The camera keeps rising. |
| 1388.48 | "This is The Epoch Ledger." | The sun clears the horizon; the title resolves in the sky. |
| 1391.12 | "Understanding the past. Decoding the present." | Tagline. Hold, then fade to black at 1394.75. |

**5. Camera and lighting**
- Continuous: page close-up → follow → crane → high wide.
- The sky is filled with clouds lit from below; foreground grass silhouettes; layered haze. No empty bands.

**6. Sync and transitions:** the page is the transition; the past carries the image into the present.

**7. Benefit:** a memorable, emotional final image that ties the film's two eras together, which is the professional
documentary ending you asked for.

**8. Complexity and cost**
- **Medium:** a 2.5D multiplane landscape with the page as a CSS-3D-transformed element. Cheaper than full 3D and
  still a convincing crane.
- Render: 20 s.
- Usage: about 10%.

**9. Priority: HIGH IMPACT.**

---

### E. HIGH IMPACT — "The Sheer Scale": a true scale shot (Act 2)

**1. Timestamps:** **427.93–431.91 s** (s09d, 3.98 s). It optionally takes over the last 2 s of s09c, from 425.9 s.

**2. Current treatment and weakness:** a hatched bar beside a tiny campus in the corner. The words say "sheer scale";
the image says "small".

**3. Proposed treatment**
- Reuse the s02b data-hall 3D scene, the film's strongest look.
- The camera stands at ground level between the halls. A translucent hatched wireframe tower labelled "$5.5T ·
  FORECAST, not money spent" rises out of the ground beside them.
- **The camera tilts up and up**; low cloud drifts across the tower's upper floors; the halls end up tiny at the
  bottom of the frame.

**4. Choreography:** the rise begins on "Even so" (428.18 s). The tilt peaks on "sheer scale" (about 430 s); a slow
settle follows into s09e.

**5. Camera and lighting:** a low wide lens and the s02b lighting rig (night, rim light, haze). The outline glows
faintly gold.

**6. Sync and transitions:** cut out on "expansion." into s09e (unchanged).

**7. Benefit:** a 4-second "wow" that makes the $5.5T forecast felt, with its forecast label kept prominent.

**8. Complexity and cost**
- **Low to medium:** reuses a proven scene.
- Render: 4–6 s.
- Usage: about 4–5%.

**9. Priority: HIGH IMPACT** (best value per unit of effort).

---

### F. OPTIONAL — "Four Instruments, One Landscape" (Act 3)

**1. Timestamps:** **911.05–936.04 s** (s17a, 25.0 s).

**2. Current treatment and weakness:** four boxed dials, a dashboard.

**3. Proposed treatment:** one wide of the AI campus with four physical instruments placed in it:
- a surveyor's staff beside the halls (infrastructure);
- a price ticker on a building façade (market value);
- an anchor chain under the campus (debt);
- a ghost outline over a building (price against value).

**4. Choreography:**
- The camera moves to each instrument on its question (915.71, 919.88, 923.46 and 926.60 s).
- On "These measurements can produce very different answers" (932.59 s) it pulls back to show all four reading
  differently.

**5–6. Camera and transitions:** 2.5D plates on a ground plane with a horizon; parallax moves between stations. The
pull-back cuts to s17b's chart (unchanged).

**7. Benefit:** replaces a dashboard with a place and sets up Act 3's comparison.

**8. Complexity and cost:** **medium**, 25 s, usage about 8%.

**9. Priority: OPTIONAL.**

---

### G. OPTIONAL — "The High Street at Dusk" (Act 1)

**1. Timestamps:** **93.20–120.82 s** (s03c–s03e, 27.6 s).

**2. Current treatment and weakness:**
- s03c is a "www.you" card in an empty frame.
- s03e is investors and jars.
- Both are thin compared with the strong recreations around them.

**3–6. Proposed treatment:**
- A 1990s high street at dusk.
- On "Entire industries … vulnerable" the shop signs flip to CLOSED while browser windows glow in the flats above.
- On "Entrepreneurs…" a garage door rolls up on a lit desk.
- On "Money began flowing…" (s03e) the camera tracks down the street as capital, shown as falling light, pours into
  the new ".com" frontages.
- 2.5D multiplane with a lateral tracking shot.

**7. Benefit:** gives Act 1 one environmental sequence before its run of charts.

**8. Complexity and cost:** **medium**, 28 s, usage about 8–10%.

**9. Priority: OPTIONAL.**

---

## 4. Recommendation and sequencing

The full list (A–G) does not fit in 29% of the weekly allowance. **Recommended V2 package, in this order:**

| Order | Item | Duration | Usage (rough) | Running total |
|---|---|---|---|---|
| 1 | E · scale shot (fast win; proves the 3D look reuses cleanly) | 4–6 s | ~5% | 5% |
| 2 | B · railways and the ledger verdict | 53 s | ~15% | 20% |
| 3 | A-lite · the valley as 2.5D parallax, with the marked-billion follow and the mesa payoff | 162 s | ~20% | ~40% |

That still exceeds 29%. **Two options:**

- **Option 1 — the strongest film, over two weeks.**
  - This week: E, then B, then the start of A (storyboard stills for A, approved before animation).
  - Next week: full 3D A, then D, then C.
- **Option 2 — this week only (~29%).** E + B + D (about 30%). Act 2's valley moves to the next allowance.
  - This fixes the climax and the ending but leaves the largest repetition (Act 2) for later.

**My recommendation is Option 1.** Act 2's repetition is the main weakness you named, and it deserves the full 3D
treatment rather than the A-lite compromise.

### Process for each item (unchanged standards)

1. Each sequence gets **one or two storyboard stills** for your approval before any animation (cheap, and it catches
   direction early).
2. Then: build, draft render, review, delivery render, then the **motion audit** (`QUALITY_CHECKLIST.md`): 0 dead
   stretches, and pops only when deliberate.
3. The planning and treatment gates still apply:
   - pacing: no HIGH warnings;
   - visual map: no errors;
   - treatment and motion gates: no errors.
4. Locked narration and captions throughout; labels kept (ILLUSTRATION, DATA, ESTIMATE, FORECAST); no real logos;
   companies named only where the narration names them.
5. V2 assembly:
   - unchanged shots reuse V1 chunks by stream copy, verified by framemd5;
   - changed shots render as new chunks;
   - output is `epoch_ledger_ai_bubble_full_v2_1440p.mp4`;
   - backups go to a new `ep1/v2/`;
   - **V1 files and backups are never touched.**

### Decisions needed from you

1. Approve the package: **Option 1** (recommended) or **Option 2**. Add or remove any of A–G.
2. For A: **full 3D** (recommended) or **A-lite**.
3. For B: confirm that the ledger can carry the series name as an embossed title (our own name, not a brand).
