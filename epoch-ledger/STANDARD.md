# The Epoch Ledger — production standard (authoritative)

This is the single source of creative and quality rules for every Epoch Ledger episode. Other documents point here.
Approved by the user on 2026-11-25; captions, sound, delivery and §3I revised after Episode 006 (2026-12-23). Before
starting a film, also read §0A of the production retrospective in the private repository (route: `README.md`, top). It
supersedes the creative rules previously spread across `QUALITY.md`, the
skill guides, `/epoch-ledger`, `AGENT_GUIDE.md` and `config/production.json`. Those files now only point here, keep
the craft techniques, or hold machine settings.

**Precedence:**
1. §2, the hard requirements.
2. The user's direction for the episode.
3. §3, the creative principles, §3A, creative direction, §3B, viewer comprehension and pacing, §3C, storytelling
   through action and meaning, and §3D, explanatory intelligence.
4. Direction guidance in `skills/creative/epoch-ledger-director.md` (skill `epoch-ledger-director`) and its references in
   `epoch-ledger/direction/`; craft guidance in `skills/creative/epoch-ledger-motion-craft.md`. Both are references,
   not templates.
5. Machine settings in `config/production.json` (voice, captions, render, palette, motion tokens), which are
   defaults rather than creative rules.

**A foundation, not a ceiling** (user's direction, 2026-12-23). Keep the series identity, the approved decisions and what
these documents teach. Inside that, bring your own judgment: question the brief when there is a reason, look for better
techniques and new capabilities, and design each film for its own subject. When something proves better in an approved
film and would help on another subject, change the rule or the kit here (§5, step 8). An episode's metaphors, characters,
effect counts and pause lengths belong to that episode.

## 1. What we make

Professional animated financial documentaries: cinematic visual storytelling combined with financial clarity.
Viewers should understand what is happening, why, and what follows, and should be able to follow most of the story
with the sound off. The standard sets principles and supplies capabilities. It does not prescribe a formula for
every scene.

## 2. Hard requirements (a scene fails without these)

1. **Facts and figures.**
   - Sourced facts are correct.
   - Illustrative figures (fictional companies, hypotheticals) are labelled illustrative on screen.
   - Every number in a sequence comes from one `kit/finstate.Ledger`, so counters, piles, charts and documents
     agree.
2. **Disclosure.** Fictional companies and people are labelled fictional at their first appearance in a sequence.
3. **Readable figures.** Important financial objects and numbers get enough screen space and reading time:
   - Key figures are at least about 48 px tall at 1080p, and at least 34 px for any text that must be read.
   - They stay on screen for at least about 1 s plus 0.3 s per word, at rest (not moving) for most of that time.
4. **Captions.**
   - The approved caption look is `presets/captions.json` (Inter Bold at 52 px for 1080p, 69 px at 1440p, dark plate,
     gold spoken word with an underline, bright upcoming words), drawn by `kit/captions.py` or `kit/plate_captions.py`.
     Change contrast or framing before size.
   - Captions stay readable, and nothing important sits in the caption band (y ≥ 880 at 1080p; keep faces, hands and
     figures above y ≈ 850).
   - No text collisions (`scripts/layout_check.mjs`).
5. **Continuity.** Within a sequence, a character keeps one look, an object one design, and an indicator one meaning,
   scale and geometry.
6. **Technical quality.**
   - Every frame is a pure function of time: the determinism check passes.
   - No error-caused black, flashing or frozen frames.
   - Audio is clean, around −16 LUFS for narration with sound effects well below.
   - The approved Kokoro voice is used and leads the mix. Original or cleared music and ambience may support it
     (§3I.1, `presets/sound.json`); a film may also have none.
   - Delivery is native 2560×1440 at 30 fps, BT.709 with the matrix named in every conversion (`kit/encode.py`).
     1080p is for drafts and review copies.
   - All tools and assets are free and local: no paid APIs, and every asset licence is recorded.
7. **Meaning before design.** Each passage has a written brief (`meaning`: what, why, consequence) before any scene
   code.

## 3. Creative principles (guidance; the director decides)

- **Concepts and key moments.**
  - Group the narration into concept beats.
  - Within a beat, choose the few key moments whose timing carries meaning (a reveal, a decision, a figure, a
    consequence) and land those on the words that name them.
  - Other motion may anticipate the words, follow them, or carry across a passage.
  - Word-level locking is a tool for emphasis, not a rule.
- **Cinematic storytelling plus financial clarity.**
  - Show people and objects acting when the idea is an action: paying, signing, installing, money arriving.
  - Use an animated chart when a chart explains the financial mechanism better: comparisons, shortfalls, runways,
    growth, losses. Give it room and time to be read, and connect it to the story world: the same figures, the same
    colours, and a cut or move that motivates it.
  - Use a metaphor only when it clarifies something a literal image cannot, and do not reuse it by habit.
- **Composition and hierarchy.**
  - One focal point at a time.
  - Avoid overcrowded frames and unnecessary simultaneous movement: one primary action, with supporting motion that
    stays subordinate.
  - Vary shot sizes because the story needs it.
- **Pacing serves comprehension.**
  - Hold a composition while it still tells the viewer something, and change it when the idea changes.
  - Montage is fine when the content is a montage, and deliberate stillness is fine when the viewer must read or
    feel something.
  - There are no fixed shot lengths or cut quotas. The plan checker's pacing numbers are warnings that ask for a
    reason.
- **Camera.** Moves have a motive (reveal, follow, emphasise, connect two things). Otherwise the camera is steady.
- **Characters act like people.**
  - Intent shows through posture and weight, eyes leading the head, overlapping action, contact with objects and
    reactions to each other.
  - Narration is an independent voice-over, not character dialogue. Characters never lip-sync to the narrator.
    Mouths move only when the character has an explicit scripted line with an assigned speaking voice, and only for
    that line. Lip sync is off by default and opt-in per line (Rig v4 `say()`; the lab's `speech` track).
  - In narrated scenes the acting carries the moment: body language, subtle breathing, blinks, eye movements,
    expressions, meaningful gestures and interaction with the environment.
- **Depth of treatment by importance.** Spend operation and transaction detail only where understanding depends on
  it; there is no fixed treatment per company or machine.
- **Life on screen.** Ambient movement is welcome when it supports the world, but it never substitutes for
  meaningful action, and constant motion is not a goal.

## 3A. Creative direction (permanent; approved 2026-11-27)

We do not merely show what the narration says. For every idea we look for the most compelling, intelligent, accurate
and memorable way to make the audience understand it and feel it, then work out how to make it with our tools.

1. **Concept before implementation.**
   - Every passage starts from two questions: what must the audience *understand*, and what must they *feel*?
   - Then consider at least two concepts, one of them the literal baseline (written down so it is never chosen by
     default), and choose the strongest with a reason. The concept is chosen first and the means second.
2. **A through-line.**
   - Each sequence follows something: a person, an object, a sum of money, a place across time.
   - Transitions are motivated by that thread (match cuts, following the object, a move that connects two worlds),
     never by "next shot".
3. **Story places, not empty rooms.**
   - Scenes happen where the story happens: a kitchen table, a street, a servicing floor, a trading room, a port.
   - An abstract or empty space needs a reason, such as an isolated mechanism.
4. **Characters act with intent.**
   - Every character beat says what the person wants, does and feels.
   - The acting is physical and story-relevant: hand gestures, posture changes, object interactions, eye direction,
     weight shifts and emotional reactions. It does not rely mainly on head turns, blinks or mouths.
   - When the artwork cannot perform an action convincingly, framing tells it: an insert of the hands and the object,
     a reaction shot, or an off-screen cause with an on-screen effect.
   - Objects never move by themselves when a person should be moving them.
5. **Metaphors are exact.**
   - Use a metaphor when it explains what a literal image cannot. It must be accurate: it may not imply anything
     false about the mechanism.
   - Once introduced, it keeps its rules for the sequence, and it is not reused by habit across episodes
     (`direction/CONCEPT_NOTES.md` logs uses).
6. **Human consequence.**
   - Systems are connected to people. Every act ties the mechanism to someone it happens to, and data alone never
     ends an emotional beat.
7. **The right medium for each idea.** Choose by what the idea needs, not by what is available:
   - 2.5D illustration for people;
   - 3D for scale, space and physical state;
   - maps for geography;
   - charts for quantities;
   - diagrams for mechanisms;
   - documents for evidence;
   - reconstructions for period and place.

   Combine media, invent new ones, and build what is missing.
8. **Cinematic language.**
   - Composition has one focal point.
   - Light is motivated (the series' light language: `direction/VISUAL_LANGUAGE.md`).
   - Depth comes in layers.
   - Camera moves have reasons.
   - Continuity holds across cuts.
9. **Every element serves the story.** No spectacle for its own sake, no decorative motion, no filler. Ask of each
   element: what does this make the viewer understand or feel? If the answer is nothing, it goes.
10. **Every sequence is directed.**
    - Three to five hero sequences per episode may receive more production investment.
    - Every other sequence is still deliberately directed: no generic layouts, repeated two-shots or low-effort
      cards because a sequence is "not a hero".
11. **Rejected by default** (allowed only with a written reason):
    - the literal object in a void;
    - floating information cards as the main visual;
    - repeated two-shots;
    - decorative motion;
    - unmotivated cuts;
    - data with no human anchor;
    - repeating a previous episode's signature device.
12. **Creative freedom.**
    - The visual language, concept notes and medium guidance are references, not restrictions.
    - Invent new techniques, environments, compositions, transitions and metaphors whenever the subject benefits.
13. **Judged on the output.**
    - Creative quality is judged on the rendered frames and the watched film: the director's review in `QUALITY.md`.
    - Completed schema fields and passing tests show the thinking was written down, not that it is good.

## 3B. Viewer comprehension and visual pacing (permanent; approved 2026-11-28)

A viewer must understand the film comfortably on the **first viewing, at normal speed, without pausing**, while
listening to the narration and reading the captions. The goal is not the most visual change per second; it is the
most understanding, engagement and emotional connection. These are a director's principles, not a stopwatch: the
numbers below are guidelines adapted to each sequence, and checks of them are diagnostics, not proof.

1. **Comprehension over density.** A shot succeeds when its idea is understood, not when it changes on every
   keyword.
2. **Semantic coverage, not a new event per phrase.**
   - Every clause must be *shown*. But it can be served by the composition already on screen (a held composition) or
     by a change within it.
   - Synchronisation still matters for meaningful changes: what changes must change on its word.
3. **Develop, don't replace.**
   - Prefer progressive development within one composition (a line draws, a layer lights, a label arrives, the
     camera moves to the next detail) over a new scene.
   - Replace the whole picture when the place, time or idea changes.
4. **Cognitive load is the whole picture.**
   - Load comes from everything that asks for attention at once: new compositions, new elements, labels and captions
     to read, and motion.
   - Camera moves, rapid zooms, simultaneous animations, competing focal points and frequent internal changes all add
     load. Motion inside a scene is cheaper than a cut, but it is not free.
   - Calm the motion where the viewer must read or think.
5. **One step, one focal point at a time.**
   - Complex ideas are built in steps, each readable before the next.
   - New elements are staggered, so the eye knows where to look. Camera, light and colour lead it.
6. **Reading time includes the subtitles.**
   - Important text stays on screen at least `0.5 s + words ÷ 3` after it is fully revealed. This is a minimum
     estimate, not proof of understanding.
   - Supporting text is concise.
   - Mobile first: key text is at least 40 px at 1080p, labels are seven words or fewer, and normally no more than four
     lines of text are on screen besides the caption.
7. **Pacing adapts to the sequence.** Each sequence declares its pace, and the director adapts:

| Pace | Character | Typical duration of a composition |
|---|---|---|
| `hook` | opening energy: faster cutting allowed if nothing essential must be read | 1.5–4 s |
| `character` | natural, cinematic, room for performance | 5–8 s |
| `illustration` | a simple picture of one idea | 3–5 s |
| `diagram` | a financial diagram, developed progressively | 6–12 s |
| `mechanism` | a complex mechanism, step by step | 10–20 s when necessary |
| `emotional` | a cinematic moment that breathes | 5–10 s |
| `transition` | brief, nothing essential to read | 1–2 s |

   Films should not share one editing rhythm. Energy comes from motivated motion, performance and progressive
   reveals, not from replacing pictures.
8. **Preserve visual richness.**
   - The standard is not a reason to simplify into slides. Keep cinematic camera direction, detailed environments,
     expressive acting, meaningful 2D, 2.5D and 3D animation, animated charts, maps and mechanisms, motivated
     transitions, metaphors and human consequence.
   - Keep a format (a world map, say) when it adds real understanding. Do not drop it only to pass a count.
9. **Let moments breathe.** Emotional beats and reveals hold, kept alive by quiet motion: a slow push, breath, light.
10. **Script for comprehension.**
    - At the treatment stage, each sequence's load is estimated against its narration.
    - When the narration is too short for what must be understood, lengthen or simplify the script (see the concept
      notes for accuracy). Never cram the pictures to fit.
11. **Judged at normal speed.**
    - The automated pacing report (`kit/pacing.py`) is a diagnostic.
    - Comprehension is judged by watching the film at 1×, start to finish, without pausing. The director does this
      first, then the user (QUALITY.md, "First viewing").

12. **Adaptive, narration-driven pacing (approved 2026-12-03).** There is no rigid cut interval: the narration drives
    the picture.
    - **Every new narration idea gets a visual response:** a new composition, purposeful animation, a data reveal, an
      archival image, a UI interaction or a motivated camera move. It lands on its words.
    - **Opening hook:** a meaningful visual development about every 2–4 seconds.
    - **Longer scenes** are allowed when comprehension needs them, provided the visual information keeps developing.
    - **Not developments:** repeated zooms, idle characters, decorative motion, blinking lights and arbitrary camera
      moves. A camera move counts only when it carries a stated motivation (`"motivated"` in the visual map).
    - **Checked by** `python -m kit.pacing plan MAP.json`:
      - the longest gap without a development, per pace (hook and transition ≈ 4 s, illustration ≈ 6 s, character
        and diagram ≈ 8 s, emotional and mechanism ≈ 10 s);
      - the hook's mean interval (2–4 s);
      - a timely response to every narration idea (`concepts` with `depicts`).
      These are diagnostics, judged with a first viewing at 1×.

## 3C. Storytelling through action and meaning (permanent; approved 2026-11-28)

The aim is visual storytelling that works: each important beat communicated as intelligently, naturally and
effectively as the director can find. It is not the largest number of visible actions or animations.

1. **Communicate the beat; choose the method.**
   - When the narration says something happens (someone signs, sells, buys, pays, stops paying, files), the viewer
     must *see it happen or see what it means*.
   - The director chooses the most effective way: direct action, character interaction, an object moving or changing
     hands, a cut on action, an insert, a visual metaphor, environmental storytelling, composition and framing, an
     emotional reaction, a diagram or a consequence.
   - Showing only the setting where it happens is not enough.
   - Not every narrated verb needs its own animation. The beat must land; how it lands is a creative decision.
2. **Look for the stronger idea.** For each important beat, ask how it could communicate its meaning better before
   settling for the first technically acceptable picture. Consider at least one alternative, and choose with a
   reason (the treatment's `beats`). Original thinking is expected, not optional.
3. **Reducing load never removes storytelling value.**
   - Pacing and technical optimisation remove clutter: extra labels, redundant cuts, decorative motion.
   - They do not remove meaningful actions, reactions or consequences. When something must go, the story beat is the
     last to go.
4. **Slow is not static.** A held composition develops through meaningful actions, reactions, gestures, object
   interactions and consequences. Motion that carries meaning keeps it alive; motion added for its own sake is
   clutter (§3B.4).
5. **Every visual communicates.** Each image should add something beyond the sentence: who acts, what it costs, what
   connects it to the story. Prefer the image that carries meaning forward (an object the viewer will meet again, a
   consequence seen on a face) over one that only repeats the words.
6. **Craft the reveal:** metaphors, framing and composition, transitions that connect ideas (a match on shape,
   following the object), and the order in which a complex idea unfolds.
7. **Revisions preserve what worked.**
   - A new version starts from its predecessor's effective decisions. Each is kept, improved, or dropped with a reason
     (the treatment's `carry_forward`).
   - Nothing that worked disappears by accident.
8. **Checks assist judgement.**
   - The treatment, narration-to-visual and pacing checks flag what may be missing. They cannot tell whether a beat
     works.
   - The director's storytelling review of the watched film decides (QUALITY.md).
   - A film that passes every check can still tell its story weakly, and fixing that comes first.

## 3D. Explanatory intelligence (permanent; approved 2026-11-28)

Beautiful visuals and good storytelling are necessary but not sufficient. The Epoch Ledger also aims for brilliant
explanation: the moment a viewer thinks "I never understood it that way before". Work as director, educator,
researcher and visual storyteller at once, not as a system that converts narration into synchronised animation.

1. **Understand it before explaining it.**
   - Before narration or visuals, find the episode's core mechanisms: what causes what, through which links, and why
     it mattered.
   - Name the misconception the audience probably holds.
   - Research supplies the raw material for insight (concrete cases, real numbers for scale, chains of consequence,
     surprising facts), not only sourced data points.
2. **Consider several explanations, choose the strongest.**
   - For each core idea, weigh two or three explanatory approaches: a concrete example, an analogy, a mechanism made
     visible, a story, a comparison of scale, data.
   - Choose the one that makes the mechanism clearest and most memorable, with a reason.
   - Avoid the obvious or generic explanation when a more insightful one exists. Choose simplicity when it is
     genuinely the strongest.
3. **Analogies and metaphors must share the mechanism, not the surface.**
   - A good analogy has the same causal structure as the real thing, so that reasoning inside it gives true answers.
   - Know where it breaks, and say so when that matters (e.g. "in this simplified example").
   - An analogy that makes the viewer conclude something false is rejected, however vivid.
4. **Explain cause and effect, not sentences.** Show what drives what: the link from one step to the next, the
   condition that makes it happen, the feedback that amplifies it. A sequence of illustrated sentences is not an
   explanation.
5. **Make consequences, scale and connections visible.**
   - Demonstrate how big (scale against something familiar), how far it spreads (relationships, networks, chains of
     consequence) and to whom it happens (the human anchor, §3A.6).
   - An event's significance is part of the event. Show *why* it mattered, not only *that* it happened.
6. **Set up and pay off.**
   - Plant early what will matter later (an object, a person, a number, a place), and return to it changed when the
     consequence arrives.
   - Major events, revelations and conclusions get a payoff worthy of them: the moment the explanation comes together.
7. **Combine media when it serves understanding.** Character storytelling, cinematic illustration, 3D environments,
   diagrams, maps and animated data can hand an idea to one another (a person's loss becomes a map of losses becomes a
   chart). Combine them when the combination explains more than any one alone, never for variety's sake.
8. **No quotas.**
   - Not every sentence needs an extraordinary visual, and no metaphor is mandatory.
   - Aim for a few genuinely insightful moments per episode, placed where the understanding turns, with clear,
     well-paced storytelling between them (§3B, §3C).
   - These principles shape thinking. They add no approval stage.

## 3E. External assets (permanent; approved 2026-12-03)

Archival photographs, footage, documents and other third-party media are used only when they add truth or context that
an illustration cannot. §3G (authentic imagery and provenance) governs which material is eligible; generic stock is
never eligible.

1. **Several legitimate sources.** Search more than one source through their public APIs, for example Wikimedia
   Commons, the Library of Congress, NARA, Openverse, the Internet Archive and NASA. Keyed services are used only when
   their free key is configured. Use `python3 epoch-ledger/scripts/source_assets.py search "…"`.
2. **Verify before use**, with `source_assets.py verify EP/assets.json`. Each entry must pass all of these:
   - **commercial use is permitted:** public domain, CC0, PDM, CC BY or CC BY-SA, or a named free licence. NC, ND,
     rights reserved and unknown licences are refused, and so are stock-library licences (§3G);
   - **attribution** is recorded when the licence requires it, and is shown in the credits;
   - **historical accuracy:** what the asset depicts and its date are confirmed against an independent source;
   - **download integrity:** an HTTP success, a real media file rather than a landing page, a file that decodes, the
     minimum resolution, and a recorded SHA-256.
3. **Switch, don't stall.** When a source is inaccessible (blocked, rate-limited, failing), move to an appropriate
   alternative source or to an original illustration. Never retry it in a loop, and never silently insert a
   low-quality placeholder.
4. **Storage.** Downloaded third-party files go only to the private renders repository. The public repository keeps the
   register and the verification report.

## 3F. Environmental art direction (permanent; approved and mandatory 2026-12-10)

The series' identity comes from cinematic quality, sophisticated typography, intelligent visual storytelling,
historical accuracy and purposeful art direction. It does not come from a recurring background.

1. **Chosen per scene.**
   - Every scene, still and thumbnail chooses its own environment, background, lighting scheme, colour palette,
     composition and camera direction.
   - Each choice follows from the scene's narrative purpose and is written down in the treatment or shot plan.
2. **Purpose decides the world.**
   - Historical scenes feel historically grounded in their period's places, materials and light.
   - Financial explanations sit in environments suited to their subject: a kitchen table, a bank floor, a street, a
     port or a ledger.
   - Emotional scenes use intentional atmosphere.
3. **No automatic default.**
   - Dark backgrounds, navy gradients and golden lighting are not part of the brand.
   - They remain allowed when they genuinely serve a scene, with the reason stated. They are never the starting
     point.
   - Daylight, bright interiors, pale stone, natural colour and neutral palettes are as much "Epoch Ledger" as night.
4. **Continuity without monotony.**
   - Continuity comes from craft, type, the ledger line, colour meaning and the through-line.
   - It does not come from the same backdrop. Do not confuse consistency with repetition.
   - Within an episode, vary environment, palette and light from sequence to sequence. A contact sheet of the film
     should show visibly different worlds.
5. **Type follows the environment.**
   - Headline and caption colours are chosen for contrast against the actual image.
   - White and gold are not mandatory.
   - Use dark ink, deep colour, panels or outlines wherever a bright environment calls for them.

6. **Mandatory for every scene.** In every storyboard and production phase, each scene makes a purposeful,
   written choice of:
   - environment and historical setting;
   - colour palette;
   - lighting and atmosphere;
   - composition and camera perspective;
   - visual depth and spatial relationships;
   - animation and transition language.
7. **Variety must be meaningful, not cosmetic.**
   - **Avoid:**
     - repetitive backgrounds;
     - interchangeable environments;
     - repetitive camera movements;
     - over-reliance on navy, black and gold.
   - **Build worlds, not gradients:**
     - Do not merely replace dark gradients with light ones.
     - Build actual visual worlds appropriate to the narration.
   - **Continuity without monotony:**
     - Related scenes keep continuity.
     - Nothing becomes monotonous.

Applied first in Episode 006 packaging, Phase 3D (`episodes/american-housing-affordability/packaging/PHASE3D_PACKAGING.md`).

## 3G. Authentic imagery and archival provenance (permanent; approved 2026-12-11)

The Epoch Ledger combines historical authenticity, original cinematic animation, financial visualization and documentary
storytelling. This section applies to Episode 006 and every later episode, and it overrides anything older that
allows stock media.

1. **No generic stock, ever.**
   - Stock libraries (Pexels, Pixabay, Unsplash, Mixkit, Coverr, Videvo, Dareful, Storyblocks, Shutterstock, Getty
     creative and similar) are never a source, whatever their licence says.
   - Footage or photographs chosen because they look generally suitable ("a family", "a city", "money") are stock in
     practice even when they come from an archive. They are refused.
2. **Only authentic, documented material.** Allowed: archival photographs, original historical film, genuine
   newspaper pages, official documents and records, and documented real-world photographs of named places. Each one
   needs:
   - a **clear connection** to the narration it plays under, to its historical period and to its subject;
   - **verified provenance:** archive, item identifier, creator, date and place, recorded from the item's own catalogue
     record;
   - **verified permissions** for commercial use, modification (crop, grade, grain, motion, overlays), attribution and
     any AI-processing restriction, quoted from the item record. A government or archive website is not proof of
     public domain: check the individual item.
   - no copyrighted news photography or footage without written permission.
3. **No disguised AI history.** AI-generated or AI-altered imagery is never presented as archival. AI upscaling,
   inpainting, colourization and face restoration are not applied to archival assets. Original animation and labelled
   recreations stay allowed and always look and read as ours.
4. **Honest labels.** Every archival asset on screen carries a source label: what it is, place, real date and archive
   (for example "Archival photograph · Lincoln, Nebraska · May 1973 · NARA"). A photograph from a nearby year is labelled
   with its own year and never passed off as the narrated year. Model, data and illustration labels stay as before.
5. **Real people are not misrepresented.** A named or identifiable person in a photograph is never presented as the
   model's earner, buyer or household, or as holding views or finances they did not have. Use a factual caption and,
   where the photograph illustrates a general point, the tag "illustrative".
6. **Original animation is the fallback.** When suitable material cannot be found or cleared, build an original
   cinematic animation (or a clearly labelled recreation). Never fall back to stock, and never insert a placeholder.
7. **Animation where it explains better.** Custom 2D and 3D animation stays wherever it shows an economic mechanism
   more clearly than an archival image. Archival and animated material are joined with motivated transitions (the
   photograph becomes an object in the animated world, a match cut on shape or light, a push through a doorway), so the
   film reads as one directed documentary rather than photographs inserted between animations.
8. **No quotas.** The medium of every passage is chosen by the narration under §3H. The percentage guide that stood
   here (approved 2026-12-11) was withdrawn on 2026-12-12: there is no target share for archival, animation, charts
   or type.
9. **Asset-level register.** Each episode keeps `assets_register.json` and a readable `ASSETS_REGISTER.md`: source URL,
   archive identifier, creator, date, place, the verbatim rights statement, commercial use, modification, attribution
   or credit line, AI-processing restrictions, what was verified and against what, resolution, SHA-256 and where the
   asset is used. `scripts/source_assets.py verify` refuses stock sources and entries without provenance fields.
10. **Storage and access** follow §3E: files go only to the private renders repository, blocked or rate-limited sources
    are switched rather than retried in loops, and nothing is purchased or subscribed without approval.

## 3H. The narration chooses the medium (permanent; approved 2026-12-12)

Applies to Episode 006 and every later episode, with §3F (environment) and §3G (authenticity). Each passage gets the
treatment that best communicates that specific narration; nothing is used because it exists, is available or was used
before.

1. **Decide per passage, in writing.** For every passage the shot plan states what the viewer must understand or feel,
   then picks among authentic moving footage, authentic photography, historical documents, original cinematic
   animation (2D or 3D), editorial data visualization, typography and visual metaphor, with the reason. There are no
   visual-type quotas.
2. **Archival material is selective.** Use authentic footage, photographs and documents only where they strengthen the
   narration, historical authenticity, emotional impact or credibility.
   - Never insert archival material because it is available. A picture of the right period that adds nothing is filler.
   - The film is never a photographic slideshow: no run of photographs with slow pans standing in for direction. A still
     earns its time with a reason to look at it and a motivated move, or it cuts.
   - Prefer real moving footage where the point is real life in motion; prefer a photograph where one frozen moment
     carries the point.
   - Documents are evidence moments: brief, legible, and never the dominant visual experience of a sequence.
3. **No repeated mechanisms.** A visual device (an hourglass, a miniature house, a highlighter on a page, a
   photograph-becomes-print move, a time front, a slow pan on a still) appears where it earns its place. It recurs within
   an episode only as a deliberate motif with a stated reason, never as filler. Each shot plan carries a repetition
   check, and the contact sheet of a finished sequence must not show the same mechanism doing the same job twice.
4. **Rejected looks.** Rigid cartoon characters where real people (or no people) would serve better; toy or miniature
   environments; generic 3D rooms; classroom slides; repetitive infographics; generic explainer staging; decorative
   animation used as filler.
5. **First principles for every explanatory sequence.** Before building, develop at least three genuinely different
   visual storytelling concepts (original metaphors, archival integration, physical objects, architectural
   visualization, editorial composition, camera choreography, transitions). Challenge each one: does it reveal the
   mechanism, is it original, does it avoid §3H.4, does it connect emotionally, does it read on a phone, does it keep
   every figure and qualifier? Record the chosen concept and the rejected ones with reasons. An existing concept is
   never the default; it competes like any other.
6. **Benchmark.** Creative ambition meets or exceeds Episode 005 without copying its environments or repeating its
   signature transitions and metaphors (`direction/used_devices.json`).
7. **Disclosures survive redesign.** Replacing a visual never shortens, hides or weakens a figure, qualifier or model
   assumption. Sophistication does not mean dark backgrounds, gold light or complexity; every artistic decision serves
   the story.
8. **No register becomes a formula.** An approved approach (drafting, paper, instruments, archival prints, charts) is a
   vocabulary, not a template. Each sequence still needs its own creative identity: its own place, light, camera
   language and central transformation, chosen for its narrative purpose. If two neighbouring sequences would look
   interchangeable on a contact sheet, redesign one.
9. **The viewer discovers something.** Visuals go beyond illustrating the narrator's words. Each explanatory sequence
   has at least one moment where the picture reveals the mechanism, a proportion or a consequence the viewer could not
   have pictured from the words alone, through a meaningful transformation, a motivated transition or a composition
   that changes meaning. Numbers on screen are never the whole idea.
10. **Concepts that need explaining are reconsidered.** A metaphor that a first-time viewer on a phone cannot read in
    about two seconds, or that feels like a gimmick once rendered, is replaced rather than forced (approved 2026-12-12).

## 3I. Sound, captions, figures, people and endings (permanent; approved 2026-12-23 after Episode 006)

The rules. The reasons and the starting checklist are in §0A of the retrospective; the values are in `presets/`.

1. **Sound serves the voice.**
   - Start from `presets/sound.json`: voice near −16 LUFS, music and effects about 26 dB under it while it speaks, music
     rising gently where nobody does.
   - Give a sound to an action that means something. Leave routine movement silent: no step sound for every footfall, no
     swish for every card.
   - Match the sound to the weight. A house, a wall or a crowd glides and settles (`kit/soft_sound.py`); paper and whoosh
     sounds belong to paper and wind.
   - Measure with `scripts/audit_effects.py`, then have the flagged moments heard by a person in the finished mix, with
     the voice, at phone volume. Fix the effect before touching the voice or the score.
2. **Labels work on a phone.**
   - Every figure and archival image keeps a short source label on its own dark plate (`presets/source_tags.json`): what
     kind of evidence, what is measured, for whom, the period, the source. About 60 characters; the long form goes in the
     description.
   - Labels, boards and captions never touch each other, a face, a hand or the action. Check the busiest and the brightest
     shots at 360 to 412 px wide.
   - A hanging sign stays off the house and its door as well.
   - Paper is never narrower than its words: let the code size the card from the measured lettering plus a margin, and
     measure every label in the film by script (example: the Episode 006 `tools/check_labels.py`). A card that carries a
     number stands whole inside the frame, dark ink on a lit card.
   - Where a camera comes to rest, no half sign or cut number stays at the edge of the frame. Contact sheets of the exported
     film show this best: read all four edges and the strip above the caption on every sheet, one frame every two seconds.
   - After a sign grows or moves, look again at the source label above it and the caption below it.
   - Read every sign in the film before the native render, on sheets of frames 640 px wide or more, one every two seconds, with
     captions and tags in place (example: the Episode 006 `tools/read_sheets.py`). Look for a rule or an arm through letters, an
     object over letters, a bar or number that leaves the frame while the narrator compares it, and a person or sign cut in half
     where the camera rests. Small contact sheets passed four such faults that these sheets showed at once.
   - Between two cuts, nothing appears, vanishes or jumps from one frame to the next. A sign leaves the way it came, a plate
     fades in ahead of its lamps, a person dissolves or walks off, a loop of motion ends where it begins. Two faults hide this:
     a drawing that ignores its own fade value, and an `if t < X` that ends a drawing while its fade is still running. Scan every
     export for such steps and look at each mark as a pair of frames (example: the Episode 006 `tools/check_step.py`); boards that
     light up, lamps, laid cards and cuts are intended.
   - An object that changes in two steps (its light goes out, then it folds away) can vanish for one frame between them. Sheets
     every two seconds miss it. Scan the finished parts for frames unlike both neighbors and look at every group it marks,
     before, during and after, cropped to the change (example: the Episode 006 `tools/check_pop.py`). A fault that an earlier
     approved version also had is still a fault: a comparison with that version cannot clear it.
   - A number stays on one caption page with its unit and its fraction. Scan the final pages by script, commas included: a
     transcript's "17, and a half" once got past the rule and read "to 17," for three seconds.
   - No caption page stays for less than about 0.7 s: a shorter one joins the page it belongs to in the sentence, and every word
     keeps its locked times. Compare the finished captions with the locked narration and the last approved files word for word
     (example: the Episode 006 `tools/audit_captions.py`), and say which words each count includes: the spoken sign-off is not
     part of the narration list.
3. **A figure says exactly what it counts.**
   - The picture shows the unit, the group and the period, and whether the figure is a total, an average or a share.
   - When the year or the group changes, the old value leaves on the same beat as the new one arrives, or both are labelled.
   - A figure leaves with its year (Episode 006, December 25). The display is blank while the picture changes; the new year
     lights first, and its figure comes in as it is spoken. A figure tied to a year or a group never counts through the values
     in between: 9.5 becomes 11.5 on the frame the change lands, because 10.3 was never true of anyone. The year, the group, the
     number and the object that shows it change together.
   - A board names what it measures and when from the moment it arrives, and a fact lies under the board of its own year.
   - Read every such change frame by frame, not only before and after it.
   - The words match the arithmetic: "nearly" is below, "over" is above, "about" rounds to the digits shown. Recompute every
     figure from the source tables with one script before the final render (example: the Episode 006 `audit_figures.py`).
   - An indicator is never worded as a cause or a shortage unless the source says so.
   - The narration is judged alone, without the picture, before it is locked (Episode 006, December 25). Many people listen
     while doing something else, and a sign cannot repair a sentence they misheard. "The 32 with more than a thousand homes
     each held nearly 450,000 homes" passed the script review, the source check and four picture reviews; the producer heard
     450,000 homes for every one of the 32. The sign said "combined", the voice did not.
   - What each one has and what all of them have together go in two sentences, and the total opens with the word that says
     so: "32 investors each owned more than a thousand homes. Together, nearly 450,000." The same care goes to a share of
     what, a rate per whom, and a change since when.
   - Run `scripts/ear_check.py` on the script and on the finished captions, then read or play the whole narration without
     the picture and ask after every number: how many, of what, for one or for all? A person decides about what it marks.
4. **People carry the consequences.**
   - A recurring person keeps one design, wardrobe and proportion from the first scene to the last. If a better version of a
     character is approved late, every earlier scene gets it.
   - Feet stay planted, weight shifts before a step, the eyes lead the head, hands meet what they hold. Check these frame by
     frame and at normal speed.
   - Prefer one clear gesture at the turn of the argument to constant small movement.
   - The supporting cast is built on the same skeleton as the leads, with its own faces, builds and clothes (Episode 006
     `street/cast.py`). A second, simpler kind of figure beside them looks like an error. Crowds, silhouettes and people used as
     units of a chart may stay simple.
   - A held thing sits between the fingers and the thumb, in the same hand through a turn; the arm on the far side of a face
     lifts it, so nothing crosses the eyes. A tool meets the surface it works on, on the frame of its sound.
   - Steps fall on a beat that is set first, so picture and sound agree. Someone who leaves is out of the frame before the
     scene changes; someone who enters never walks through the people already there. Let the first group leave, or bring the
     newcomer from the other side.
   - Meet a new person close, then pull back to the comparison they stand in.
5. **Places and cuts.**
   - Neighbouring passages change place, scale or light when the argument moves on (§3F).
   - Plan the variety of devices over the whole film. In Episode 006 a sign hanging on two threads carries most years and
     figures, and Chapter 2 explains at one table for almost three minutes: each scene works alone, and together they repeat.
     In the treatment, list the device that carries each figure and the place of each passage, use the same device for no
     more than two passages in a row, and give a long explanation a new place, a person or an action about every 40 seconds.
   - A cut happens between two frames. The outgoing shot holds its camera, objects, light and labels to its last frame and
     the incoming shot is complete on its first; no blended or half-moved frame in between. Put the cut time on the frame
     grid. `scripts/check_frames.py` finds violations.
6. **The ending is planned before the narration is locked.**
   - It returns to a question or image from the opening, gives its last action room without words, and then the sign-off,
     spoken: "This is The Epoch Ledger. Understanding the past. Decoding the present." All of it is readable on screen.
   - The end screen ("Next on The Epoch Ledger") is part of the planned length, quiet, with nothing striking in the sound.
7. **Render, check, keep.**
   - Preview at low resolution until picture, words and sound are approved; then render natively once, in pieces of about
     200 frames, only the pieces a change touches.
   - Each finished piece is scanned, backed up and verified by checksum before anything depends on it
     (`scripts/vault.py`); assembly reads the pieces, so it can start while later scenes render.
   - Before assembly, compare free memory and disk with what the pass needs. A temporary local copy may go only when its
     backup is verified and recorded.
   - Everything that runs at once shares one memory limit: renders, the assembly's two encoders, pieces held in a memory
     disk and the backup of the last segment. Queue renders by free memory, let the assembly wait for room, fetch pieces
     two ahead at most, and never let git compress video (`scripts/vault.py` turns that off).
   - Before a redraw, let the code say what changed: draw every fifteenth frame of the whole film small with the old and the
     new version and compare (example: the Episode 006 `tools/changed.py`). What must change is on the list, and nothing that
     should have stayed is. Source lines and captions are laid over the scene, so compare them as well (`tools/changed.py text`,
     `textdiff`): in Episode 006 a corrected source line reached the pieces drawn again for other reasons and not their
     neighbors, and went back to its old wording in mid-sentence.
   - In the export, look at the frame at every year the narration speaks and at the frame a second later (`tools/look_years.py`).
     A figure on screen either belongs to that year or carries its own year beside it; if neither is true it leaves first.
   - Before the native render, look at one still every three seconds of the whole film, with captions and signs drawn, one
     frame at a time at 1280 x 720 or larger. Contact sheets hide small faults: holes in tree trunks and labels wider than
     their paper went through six approved previews of Episode 006 and were seen only at full size.
   - Shapes that overlap inside one path are wound the same way or drawn one by one. Limbs one way and joints the other
     cancel where they meet and leave holes.
   - Look at the main characters' close views at phone size before the native render, with the head turned and tipped up:
     dark hair needs a lighter ground or one shade of light on it.
   - The exported file itself is checked: frame count, cuts, freezes, sync, captions, ending, loudness of the decoded AAC,
     colors against a drawn frame (`scripts/check_color.py`), and a master restored from backup and compared byte for byte.
   - A late correction touches only its own seconds. Copy every compressed frame that did not change and encode only the
     stretch around the change (`scripts/replace_span.py`): the rest stays the approved film bit for bit, which proves more
     than any comparison, and it takes a minute or two in place of hours. The tool refuses a result with a missing frame, a frame off
     its time, other decoder settings or one changed packet outside the stretch. On December 25 these checks caught a join that
     was one frame late and would have played almost correctly.
   - One line of narration can be voiced again without the listener noticing if three things are shown first: the old line voiced
     again gives the recording in the film (same narrator, same settings), the old line sent through the level chain gives the
     film's track (same loudness and tone), and the new line fits its time at the narrator's own speed. If it does not fit, change the
     words, never the speed. Every sample outside the line stays as it was; music and effects are changed only where they
     follow the voice. Example: Episode 006 `narration_r53/CHANGE.md`.
   - Prove a check by giving it the fault: a damaged part, a shifted frame, the old sentence. A check that has never failed has
     shown nothing yet.
   - Say plainly what was measured, what was looked at and what nobody has yet watched or heard.

## 4. Capabilities

`epoch-ledger/COMPONENTS.md` indexes the kit and the presets:
- scene3d sets and cached plates (`kit/plates.py`);
- people: Open Peeps 2.5D (`kit/peeps.py`) or the jointed paper people of Episode 006; rigs v1 to v4 are legacy;
- `money`, `explain` (charts), `finmech`, `diegetic`, `lightfx`, `motion.js`, `finmotion.js` and the Ledger.

Use what serves the scene, and build new parts when nothing fits (then index them).

## 5. Process

0. **Research and explanation design** (§3D), before the script:
   - The research brief collects sourced facts *and* explanatory material: concrete cases, numbers that convey scale,
     chains of consequence, misconceptions.
   - The treatment's short `explanation` block (core ideas, the misconception, the approaches considered and the one
     chosen, the planned payoffs) is written first, and the narration is written from it.
1. **Treatment** (§3A). One concise `treatment.json` per episode:
   - thesis (understand, feel), emotional arc, through-line, worlds, motifs and signature device;
   - per sequence: the concepts considered (including the literal baseline), the chosen concept and why, the
     accuracy notes for any metaphor, the human anchor and the motivated transitions.

   Checked by `python -m kit.treatment`, which also writes `treatment.md` for reading. Each sequence also names its
   `pace` (§3B) and the `steps` it must teach; the checker warns when the narration is too compressed for them. With
   `"storytelling": 1` (new episodes), each sequence lists its `beats`: what must be communicated, the chosen method
   and the alternatives considered (§3C). A revision names its predecessor (`from`) and a `carry_forward` list.
2. **Storyboard gate.** Key frames of the hero sequences, as stills made with the production tools, are approved in
   one batch before animation. Directed sequences that are not heroes need no storyboard gate unless the look
   changes.
3. **Brief.** For each passage, write the meaning, the key moments, and the shot ideas with a reason for each.
   Shot plans live in a `scene_plan.json` checked by `kit/scene_plan.py`, which reports errors for objective
   problems and warnings for pacing. With `"direction": 2`, shots also carry `world`, `acting` and `transition_in`.
4. **Build** with the kit and render previews (`scripts/render.py range` / `render`).
5. **Check:**
   - Automated, by `scripts/qc.mjs`: determinism, frame scan (black, flash, frozen), loudness and timing study
     (information only), plus `scripts/layout_check.mjs` for text.
   - Pacing (§3B): `python -m kit.pacing plan MAP.json` before building and `python -m kit.pacing film MAP.json OUT.mp4`
     after rendering. These are diagnostics of load and reading time, not proof of comprehension.
   - **Not evidence of creative quality:** motion frequency, cut counts, camera drift, blinking or particles.
6. **Watch** the render at normal speed from start to finish, with sound and muted. Run the first-viewing review, the
   storytelling and explanation reviews and the director's review (`QUALITY.md`), then ask for approval. Whoever cannot
   watch or listen at normal speed says so, and names the moments the reviewer should judge.
7. **Deliver** (§3I.7): the native master with lossless sound, one upload-ready MP4, a phone copy, captions (SRT, VTT), the
   checks and the recovery index. Choose the delivery route and its size limits before rendering (one chat file: at most
   400 MiB on 2026-12-24; limits change, so test the route before the last encode). A larger file goes as numbered pieces of its own
   bytes with one checksum for the whole and a way to join them on a phone (`scripts/parts.py`). Where finished media is
   kept, what it costs and how it is recovered: `STORAGE.md`.
8. **Learn.** After the user approves a finished film, review it against these documents, with their feedback.
   - Add or change a rule only when it would prevent a recurring problem or raise quality on a different subject. Replace the
     old rule instead of adding a second one beside it.
   - Put reusable code in `kit/` or `scripts/` and values in `presets/`, and index them in `COMPONENTS.md`.
   - Log the film's signature images in `direction/used_devices.json`. Keep its own timings and scene fixes in its notes.
   - Update §0A of the retrospective and its checksum, back up both repositories, and tell the user what changed.
