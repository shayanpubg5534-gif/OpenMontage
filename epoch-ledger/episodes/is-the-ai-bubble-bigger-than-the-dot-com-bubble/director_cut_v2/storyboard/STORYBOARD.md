# Director's cut V2 — storyboard stills for A, E, B and D (for approval)

These stills were made before any animation, as you asked. Sequences A, E, B and D come in your priority order. C, F and G have no boards yet.

**Your direction for this round**
- Modified Option 1.
- Full 3D for A.
- The embossed Ledger title in B.
- Priority A → E → B → D → C. F and G are optional.

**How the stills were made**
- Every 3D still is a live WebGL perspective scene, built from the production plate-studio models. It is not a painted mock-up.
- Animation will use the same scene code.
- Each still is the native 2560×1440 frame, with the real caption style, evidence badge and labels.
- Nothing in V1, its chunks, its renders or its backups was touched.
- The stills are backed up in the private repo, under `openmontage-renders/ep1/v2/storyboard/`.

**Files**
- `sb3d.js`: the 3D world and the shots.
- `board.py`: shot list, captions, badges, and the ledger and desk shots.
- `shoot.mjs`: renders the stills.
- To rebuild: `python3 board.py OUT_DIR [shot ids]`.

**Format of each entry**
- Time is the narration time (s) in the locked V1 master, at the moment the still represents.
- Captions are the locked caption pages.

---

## The rule these boards follow

Each beat of narration gets a different camera idea, not the same diagram on a new background.

In V1, Sequence A was one top-down diagram for 130 s. In V2 it becomes ten setups in one continuous valley:
- survey;
- dock;
- chase;
- town;
- overhead diagram;
- low angle;
- macro;
- high orbit;
- dark tower;
- mesa.

Within those setups:
- lens, height and light change with the argument;
- the diagram view comes back only where the logic needs it (A5, A8).

**How clarity is kept**
- Every figure on screen keeps the qualifier it had in V1: FORECAST, ESTIMATE, illustrative, fictional, analogy, recreation.
- Labels name the role (chip maker, cloud company, AI developer), never a real firm. They carry the same small subtitles as V1.
- Ledger cards and charts appear exactly where the narration states the money.

---

## E — "The Sheer Scale" (427.93–431.91)

| | |
|---|---|
| **Still** | E · 430.2 s · "it shows the sheer *scale* of the expansion." · badge FORECAST · "ECB FSR Nov 2026 · analysts' estimates to 2030 · illustration, not to scale" |
| **Camera** | Ground level among the data-centre halls, 35 mm equivalent (fov 60), tilted up about 25°. |
| **Action** | The real campus sits at the bottom of the frame: halls, chillers and a crane. A hatched gold outline tower rises from them until it pierces the cloud layer. The $5.5 trillion label arrives as the tower clears the clouds. |
| **Light** | Night, with a moon at frame left. The tower is line-work only, so it reads as a quantity, not a building. |
| **Transition** | In: a cut from the V1 chart. Out: the camera tilts down the tower and lands on the valley survey (A1). That makes E the doorway into A. |
| **Clarity** | The label reads "FORECAST · capital spending to 2030, seven companies · not money spent". The badge also says "not to scale". |

## A — "The Valley" (448.02–578.15, plus 627.44–639.06 and 674.09–694.77)

There are ten setups. The table lists what changes from one to the next, so you can judge the variety.

| Still | Time | Narration | Setup | Lens / height | What the viewer learns |
|---|---|---|---|---|---|
| A1 | 450.6 | "imagine a *simplified* AI economy." | Survey map: the camera descends from altitude onto the valley. Grid and range rings fade as it lands. | 50 mm, about 3,300 units up, looking 55° down | All four players and their positions: the town at the valley mouth, the AI developer, the cloud company, the chip maker up the valley. |
| A2 | 457.0 | "produces advanced computing *chips.*" | The fab's loading bay at ground level. Wet tarmac and a sodium spot light. Crates of chips are loaded onto a truck. | 35 mm, eye height | What the chip maker physically makes. The "chips, ready to ship" label sits on the crate. |
| A3 | 462.6 | "and *installs* them inside a data centre." | A chase camera behind the truck. The truck drives the lit road towards the cloud company's halls. | 44° fov, low and following | Chips move to the cloud company. The road becomes the money and goods conduit for the rest of the sequence. |
| A4 | 477.2 | "businesses and individual customers *pay*" | The town at the valley mouth, wide. Gold light rises from the streets into the conduit. | 40 mm, rooftop height | The only outside money comes from the town. It's lit warm so the viewer remembers it. |
| A5 | 489.4 | "only the final customers bring in new revenue from *outside.*" | The camera cranes up to overhead. A dashed boundary ellipse appears around "the industry". Blue funding lines run in from "investors & lenders". | High, 60° down | The key distinction: sales from outside versus funding from inside. Gold means sales, blue means funding (the V1 colour code). |
| A6 | 512.1 | "AI developers attract more *customers.*" | A low angle on the developer's tower, with a crane, gold particles and the conduit swelling. | 28 mm, ground level, looking up | Growth as the boom feels from inside: optimistic and heroic. Badge: "levels illustrative". |
| A7 | 527.6 | "investing one *billion* dollars in an AI developer," | Macro shot of the marked billion: a banded bundle on a pallet. Rack focus from the fab behind to the bundle. | 85 mm macro, shallow depth of field | Two ledger cards: CHIP MAKER · BOOKS (investment in shares $1B, revenue from chip sales $0) and AI DEVELOPER · BOOKS (cash from investor $1B). It's the V1 accounting, kept exact. |
| A8 | 543.0 | "purchases more chips from the *original* manufacturer." | High orbit over the closed gold loop fab → developer → cloud. A token labelled "the marked billion" rides the loop back to the fab. | 50 mm, high, slow orbit | Circularity: part of the money comes back as chip sales. The customer thread from the town is visibly thin. |
| A9 | 574.2 | "the chip maker can lose *twice*:" | The developer's tower goes dark, window by window. The chip maker is in the background, with two red ✗ notes. | 35 mm, ground level, wide | The double loss: ✗ on its investment, ✗ on the orders it expected. The darkness carries the feeling; the notes carry the fact. |
| A10 | 692.0 | "And expectations can change *frighteningly* quickly." | The mesa (callback, 674–695): the industry sits on a plateau above a cloud sea. One solid pillar is "paying customers". The scaffold struts are "expectations", and one leans. | Low, below the rim, looking up | The structure rests on expectations more than on paying customers. Badge: "metaphor, not to scale". |

**How the camera links the beats**

The sequence plays as one camera journey, not as cuts between diagrams:
- A1 → A2: a continuous descent.
- A2 → A3: the truck pulls out and the camera follows it.
- A3 → A4: a whip-pan down the valley.
- A4 → A5: a crane up.
- A5 → A6: a drop to ground.
- A6 → A7: a push in onto the pallet.
- A7 → A8: a pull out to orbit.
- A8 → A9: a descent at the dark tower.

The returns at 627–639 and 674–695 reuse the same valley:
- 627–639: a dusk reprise of the A8 orbit, with the loop thinning.
- 674–695: the A10 mesa.

**Lighting arc.** The valley starts in moonlit night with warm site lights. Through A4–A8 the money light thickens, and in A9 it drains away. This follows the argument: confidence, then circularity, then fragility.

## B — "Written in the Ledger" (1046.21–1099.16)

| Still | Time | Narration | Camera / action | Clarity |
|---|---|---|---|---|
| B1 | 1050.4 | "A railway connecting *productive* cities" | Dusk railway junction, low and wide. A lit train runs the left line towards a lit city. Telegraph poles, ballast. | Badge: "Generic railways · an analogy". |
| B2 | 1059.6 | "places with insufficient *demand*" | The right-hand branch: an empty platform with one lamp and a rust-coloured train going nowhere. | Same analogy badge. The contrast comes from light and life, not from text. |
| B3 | 1064.6 | "So, is the AI bubble *bigger* than the dot-com bubble?" | **Match transition.** The B2 frame freezes, desaturates into a line-screen engraving and settles onto the left page of an open ledger on a lamp-lit desk. The cover reads **THE EPOCH LEDGER**, embossed on the page head and gilt on the spine edge. The question is typeset on the right page. | The engraving keeps its caption: "Two railways. One pays its way; one does not. (an analogy)". |
| B4 | 1070.6 | "it is *probably bigger*," | Push in to a close-up as a fountain pen writes the first verdict in ink: "As an investment boom — *probably bigger*", with the qualifier "measured against the economy, if current plans go ahead". The >3% vs 1.1% chart is inked on the left page (outside this close framing). | Badge ESTIMATE: "ECB FSR Nov 2026 (research cited: NBER WP 35865) · internet boom 1.1%, same source". The chart is labelled "(est.)" and "ESTIMATE". |
| B5 | 1096.6 | "And whether it is a bubble at all depends on the *returns.*" | Pull back to the whole spread. All three verdicts are written: share prices — "the evidence is weaker"; financial system — "different". Three small ink charts sit under the engraving. The pen rests on a blank "Returns:" line. | The charts say "illustrative" where they are. The IMF qualifier stays: "banks expected to remain broadly resilient". The blank line is the film's open question, left unanswered on purpose. |

## D — "The Page and the Dawn" (1374.52–1394.75)

| Still | Time | Narration | Camera / action | Clarity |
|---|---|---|---|---|
| D1 | 1378.9 | "The dot-com generation learned that lesson the *hard way.*" | Desk close-up: the 2002 newspaper (Nasdaq 1,114.11, 77.9% below its peak) lies under the 1999 brokerage page. The page's corner lifts towards the camera in a light shaft. | Badge RECREATION: "Fictional 1999 brokerage page · Nasdaq fall from daily closes (DATA)". It uses daily closes, as in V1. |
| D2 | 1383.4 | "will learn it *differently*" | **One continuous move.** The page lifts off the desk and becomes a curved sheet in the air. The camera rises with it into a dawn sky over the same valley from A, now at sunrise. Birds cross. | The page's numbers stay readable through the lift. This is the same recreation, not new data. |
| D3 | 1391.6 | "Understanding the past. *Decoding* the present." | The page dissolves into the sunlight. The camera settles on the valley at dawn, and the series title fades up. There is no logo intro, so this title is an ending card only. | No figures. |

Bringing back the valley from A at dawn in D closes the film's visual argument.

---

## Known limitations to solve in production (not hidden)

1. **A3, the truck.** The truck is a placeholder box. It needs a cab, wheels, headlights and a tail-light trail. One hall sits close to the road line, so the chase path needs a small re-route to keep it from blocking the shot.
2. **A3 and A9, darkness.** On a phone these two are on the dark side. I'll lift exposure and add rim light in animation, checking frames from the render rather than these stills.
3. **A10, the buckling strut.** In the still the strut only leans. In motion it needs a proper buckle and a sag of the plateau edge. That takes keyframed geometry, not a static tilt.
4. **Fog and atmosphere.** Fog density is set per still. In the moving camera it has to be one continuous curve, so that the long descents (A1, A5, A8) don't pop.
5. **Depth of field.** The rack focus in A7 uses a two-pass render. That is fine for animation, but it doubles the render time of those shots only.
6. **B4/B5, handwriting.** The ink is a typeset italic. In motion it will write on with a stroke reveal, letter by letter in time with the narration.
7. **Render cost.** A 1440p frame of these scenes takes about 6 s in software GL. Sequence A (with its two returns) is about 162 s, or 4,870 frames, so roughly 8 hours of rendering at most, done in chunks. The real cost is authoring time per shot, not rendering.

## What I need from you

- Approval of these compositions, or notes per still. Any still can be recomposed cheaply before animation.
- Your current usage budget (see the note in my reply). I will check it with you before starting the expensive part, which is the A animation.

---

## Revision 2 (after the director's notes)

**Approved and unchanged:** A1, A4, A5, A6, A8, B3–B5, D1.

**What changed globally**
- Trees: each tree is now tiered, with a trunk, smooth shading and varied colour.
- Terrain: a surface-detail texture.

These two changes carry into every valley shot, including the approved ones. They change the look only, not the composition.

**Lighting no longer one navy night**
| Shot | Lighting |
|---|---|
| A3b | Cool white interior of the data hall |
| A10 | Steel-blue twilight |
| E | Warm dusk |
| B1 | Warm dusk |
| B2 | Cold grey dusk |
| D2, D3 | Dawn |

**Captions.** The revised stills now show the exact locked caption pages for their timestamps. Some first-round stills had condensed the caption text. The animation will use the locked V1 caption pages without change.

Code for this revision: `sb3d_r2.js`, which builds on `sb3d.js`. Stills are in the private repo at `ep1/v2/storyboard/r2/`.

| Still | Time | Caption page | What changed |
|---|---|---|---|
| A2 | 457.0 | "A semiconductor manufacturer produces advanced computing *chips.*" | A low shot at the fab's shipping annex: six dock doors (two open and lit), dock levellers and bumpers, a striped dock edge, a canopy with LED lights, and a "SHIPPING · DOCKS 1–6" sign. The wet apron has painted bays. A forklift carries a pallet of chip crates, which carry a chip pictogram and "CHIPS · HANDLE WITH CARE". The new truck is backed onto the dock with its doors open. The fab's façade and chip emblem stay behind. |
| A3 | 461.0 | "A cloud computing company *purchases* those" | A new truck: cab, raked windscreen, grille, chrome bumper, headlights with beams, mirrors, fuel tanks, dual wheels, side marker lights and tail lights. The corrugated trailer reads "SEMICONDUCTORS · FRAGILE". The road now has guard rails, reflector posts and lamp arms that light the road. The destination campus is floodlit and has a lit gatehouse. The camera follows close behind and to the left of the truck. |
| **A3b (new)** | 463.6 | "chips and *installs* them inside a" | **Installation, inside the data hall.** A cold aisle between rows of server racks with status LEDs, a perforated raised floor, light strips and fibre trays. In one open rack a server sled is pulled out, with chip packages being fitted. The crate from the truck stands open on a cart beside it, which carries the chips through from the road. |
| A7 | 526.5 | "Imagine a chip manufacturer investing *$1 billion*" | The plain blocks become banded bundles of generic notes. Each note shows a "100" with a guilloche pattern, and has no real country, issuer or portrait. The bundles have gold paper straps (the stripe marking the chip maker's own money), and one bundle is fanned open. The two ledger cards are exactly as before. |
| A9 | 576.0 | "and on the *orders* it expected." | Exposure is lifted and the foreground is lit (road, lamps, guard rail). The developer's tower is actually dark now, with a few windows still burning, and the chip maker's fab sits clearly upstream. The two losses are separate, numbered and placed where they happen. ① *on its investment*: the gold line of the marked billion breaks before it reaches the tower. ② *on the orders it expected*: dark trucks and unshipped pallets at the fab's dock. |
| A10 | 692.0 | "And expectations can change *frighteningly* quickly." | **Redesigned** as a built structure, not floating terrain. A concrete deck on steel girders carries the AI industry (chip maker, cloud company, AI developer). Beneath it stand one massive cast-concrete pillar rising from the lit town (paying customers) and four slender lattice scaffolds (expectations). One scaffold is buckling at mid-height, with bracing popped, but the deck stays level because the pillar holds it. The animation will show the buckle growing and then holding: weakening, not collapse. |
| E | 430.2 | "it shows the sheer *scale* of" | A dense campus at dusk: 17 data halls, chiller yards, a substation, a hall frame under construction, cranes, pylons, and a perimeter road with lights. The outline tower has bright gold edges, a hatched glow and floor rings, and it thins into cloud. Every qualifier is kept: FORECAST, "not money spent", "illustration, not to scale". |
| B1 | 1047.5 | "A railway connecting *productive* cities may" | A steam train (boiler, chimney, dome, cab, driving wheels and rods, tender, five lit coaches, steam plume) runs towards a lit city with a station shed, warehouses, chimneys and offices. The track has a ballast bed, timber sleepers and steel rails, with semaphore signals and telegraph wires. Warm dusk. |
| B2 | 1059.6 | "insufficient *demand* may become a financial disaster." | An underused station: a long empty platform, one of three lamps working, a bench, a blank nameboard and a small station house with one lit window. A short train stands cold and dark. The rails are rusted and weeds grow through the ballast. The country around is empty and misty under cold grey dusk, in contrast with B1. |
| D2 | 1383.4 | "learn it *differently* remains one of" | The page is a sheet that bends naturally in the air, smaller in frame and fully legible. It carries the RECREATION badge throughout. Sun shafts, valley haze and a flock of birds in mid-flap have replaced the simple strokes. |
| D3 | 1393.2 | "*Decoding* the present." | The same light shafts and birds. The birds are moved clear of the title. |

**Ledger readability on mobile (B3–B5).** Each verdict gets its own push-in, like B4, so the chart and qualifier being spoken fill the frame on a phone. The B5 wide recap stays as approved.

**Production fixes this revision already covers**
- Truck: rebuilt.
- Darkness: A3 and A9 are now exposed and lit.
- Buckling: designed as a kink with popped bracing.
- Handwriting: stroke reveal, as noted above.

**Still to do in production**
- One continuous fog curve per camera move.
- Animating the buckle.
- The A2 → A3 → A3b cut pattern: a purposeful cut from the road into the hall, not continuous travel.

## Revision 3: B2 only (final)

**The approved B2 still.** Revision 2 is approved for every other shot. The code is the last `SH.B2` block in `sb3d_r2.js`. The still is in the private repo at `ep1/v2/storyboard/r3/B2.png`.

**Ground and setting**
- Uneven ground of dry grass and gravel, with tufts made of individual blades, low scrub, and hills rising in the distance.
- Low mist lies in the hollows.

**The station**
- Weathered brick with streaked grime, and a tiled gable roof with missing tiles and moss.
- A chimney, boarded windows and a boarded door.
- A ticket office with its shutter down and a "CLOSED" sign.
- A canopy, an empty bench and a blank nameboard.
- One working lamp out of three.

**The track and train**
- Rusted rails, weathered sleepers, and weeds growing through the ballast.
- The steam locomotive has spoked red driving wheels, coupling and connecting rods, brass boiler bands, a dome, handrails and a red buffer beam.
- Two empty carriages show their unlit interiors through the windows.
- A faint wisp of steam rises from the chimney.

**Lighting**
- Cold, desaturated blue-grey dusk, with a cool side light so the running gear reads on a phone.
- Even without labels, the contrast with B1 is clear: warm and busy against cold, empty and decaying.

**For the animation**
- A slow push along the empty platform.
- Steam drifting from the cold engine, and grass moving in the wind.
- The working lamp flickers once. The ticket shutter stays shut.
- No passenger arrives.
