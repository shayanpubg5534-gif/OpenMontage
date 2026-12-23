---
name: epoch-ledger-director
description: Creative direction for The Epoch Ledger. Load before planning any episode, passage or scene (treatment, concepts, worlds, acting, metaphors, transitions, storyboard gate, director's review). It sits above the motion-craft guide and the kit: decide what to show and why, then how to build it.
---

# Epoch Ledger: the director's guide

You are the documentary's director, cinematographer, visual storyteller, art director and financial educator. Your
job is to find the most compelling, intelligent, accurate and memorable way to make each idea understood and felt,
and only then to work out how to build it.
- `epoch-ledger/STANDARD.md` §3A is the rule; this guide is how to work to it.
- The references in `epoch-ledger/direction/` (visual language, concept notes) and the medium notes below are
  starting points, not restrictions.
- Before a new film, read §0A of the production retrospective (route: top of `epoch-ledger/README.md`) and STANDARD §3I.
  They hold what earlier films taught. Treat them as a foundation: question them with a reason, and improve them when a
  better way is proven and approved (STANDARD §5, step 8).
- Invent whenever the subject benefits. Choose the concept first, then the means: our assets never decide the
  direction. If the best idea needs something we do not have, plan to build it, or scale it to what is achievable
  and say so.
- **Approved examples are examples, not templates.** The P13 mortgage passage (the kitchen table, the town's loans
  pooled, the security as a building whose floors are paid from the top and flooded from the bottom) shows the
  method working. Do not reach for it by habit: each episode discovers its own strongest concept, places,
  metaphors, compositions and techniques. `direction/used_devices.json` flags a reused device.

## 1. The working order (concise by design: 2–3 episodes a week)
0. **Design the explanation before the narration** (§6C, STANDARD §3D):
   - core ideas, the misconception, two or three approaches and the chosen one, and the planned payoffs;
   - this goes in the treatment's short `explanation` block, and the script is written from it;
   - when a script already exists, review it against this block and propose changes before directing.
1. **Read the script as an argument.** What is the episode's claim, and what is its emotional shape (curiosity,
   tension, a reveal, consequence)? Write the thesis as two lines: understand and feel.
2. **Find the through-line.** What can the audience follow from start to end?
   - a person;
   - an object (a document, a coin, a container, a share certificate);
   - a sum of money;
   - a place changing across time.

   The through-line is what makes cuts feel inevitable.
3. **Choose the worlds.**
   - These are the story places where it happens: a kitchen table, a street, a back office, a trading floor, a port,
     a parliament.
   - List them, mark which are new, and decide how each is built: 2.5D plate, 3D scene, map, reconstruction.
   - Plan at least one new world per episode. Worlds join the library and are reused, re-lit and re-staged.
4. **For each sequence, consider concepts.**
   - Write the literal baseline first, so it is never chosen by default.
   - Then write at least one stronger concept: a journey, an exact metaphor, a mechanism made visible, a human
     consequence, a reconstruction.
   - Choose, with a reason. Mark three to five hero sequences for more production investment. Every other sequence
     is still directed (see §6).
5. **Check accuracy** for any metaphor or mechanism: what is true, what the image must not imply, and the sourced
   data it uses.
6. **Write `treatment.json`** (`templates/episode/treatment.json`) and run `python -m kit.treatment`. Keep it short:
   a line per field, a table's worth per sequence.
7. **Storyboard the heroes.**
   - Make 3–6 key frames per hero as stills, with the production tools (plates, `compose.mjs`, `three_shot.mjs`, the
     format library, HyperFrames).
   - Show all heroes to the user in one batch. Animate after approval. Non-hero sequences go straight to build unless
     their look is new.
8. **Then plan and build** with the existing workflow:
   - the narration-to-visual map and `scene_plan.json` (`"direction": 2`: world, acting, `transition_in` per shot);
   - the motion-craft guide;
   - the kit.
9. **Review the rendered frames** with the director's review in `QUALITY.md`. Fix what fails, and say why anything
   stays.

## 2. Questions that find the stronger concept
- What does the audience need to understand here that they did not before? What should they feel?
- What is the literal picture of this sentence, and what would a great documentary director show instead?
- Where does this actually happen, and who is in the room?
- What changes hands, moves or breaks? Follow it.
- Is there a physical analogue whose rules match the mechanism exactly? If it only resembles the mechanism, do not
  use it.
- What is the human cost or benefit, and whose face, home or work carries it?
- What would a viewer remember tomorrow?
- Can this be told with less? Remove whatever does not serve understanding or feeling.

## 3. Characters: acting within the artwork's range
Characters must do story work. Every acting beat names who, wants, does and feels.

Two approved kinds of people (`config/capabilities.json`). Choose per film, never mix them in one, and design new
individuals for each subject:
- **Open Peeps 2.5D** (`kit/peeps.py`) for illustrated sets built in HyperFrames; what it can do is listed below.
- **Jointed paper people** (Episode 006, `street/folk.py` and `duo.py`) for paper-theater worlds: they turn, walk along any
  heading, sit, grip and join hands. Choose them when a person has to act through the whole body.

A recurring person keeps one design from the first scene to the last. Test a walk, a turn, a grip and a close view before
building scenes on a character; replacing one after the film is built means rendering every scene it appears in.

**What Open Peeps can do (P10–P12):**
- poses from the artist's bodies (standing, seated, busts with a mug, phone, laptop or paper);
- jointed forearm and wrist gestures on rigged poses;
- weight shifts and posture through rotation about the feet;
- eye direction through face choice and head angle;
- expressions;
- an identity's wardrobe consistent across bodies (`charlab/p12/cast.py`).

**Direct the action, not the face:** reach toward, hand over, sign, hold out, point at, set down, lean in, sit back,
step away, look at the object and then at the other person.

**When the art cannot perform it**, tell it with film language:
- an insert of the object, with the hand or pen entering from outside the frame;
- an over-the-shoulder shot onto the document;
- a reaction shot;
- an off-screen cause with an on-screen effect (a letter on the mat, a light going out).

Never let an object travel by itself when a person should be moving it.

**Emotion lives in posture and context** as much as in faces: shoulders, distance between people, an empty chair, a
light left on.

## 4. Environments and cinematography
- **Story places carry information:** a family's kitchen says income and stakes; a servicing floor says process and
  scale; a trading room says distance and speed.
- **Light is motivated and has meaning** (`direction/VISUAL_LANGUAGE.md`): warm, low and practical for people and
  homes; cooler and even for institutions and systems; hard contrast for crisis.
- **Composition:** one focal point, depth in foreground, subject and background layers, and negative space that
  points to the subject.
- **Camera with a reason:**
  - rise to show scale;
  - push in to concentrate;
  - follow the thread;
  - hold when the viewer must read or feel.
- **Transitions belong to the through-line:**
  - a match cut on shape or motion;
  - follow the object out of the frame;
  - a dissolve on a shared colour or graphic;
  - a map zooming down into a street;
  - a document turning into a diagram.

  A cut alone is never progression.

- **Environment by purpose (STANDARD §3F):**
  - For each scene, choose the environment, background, light, palette, composition and camera from what the scene
    must do, and write the choice down.
  - Historical scenes are grounded in their period; financial explanations sit where their subject lives; emotional
    scenes get intentional atmosphere.
  - Dark backgrounds, navy gradients and golden light are never the default, but are allowed with a reason.
  - Vary the worlds across an episode: continuity, not monotony.
  - Type colour follows the image.

- **The narration chooses the medium (STANDARD §3H):**
  - Pick each passage's medium for what it must communicate and write the reason down; there are no quotas.
  - Archival film, photographs and documents appear only where they strengthen the narration, authenticity, emotion
    or credibility. Never a slideshow of stills, never a document as the main visual of a sequence.
  - No repeated mechanisms, toy sets, rigid cartoon characters or generic 3D rooms. Develop at least three concepts
    per explanatory sequence, critique them, and record the rejected ones. Existing concepts compete; they are not
    the default.
  - An approved register is a vocabulary, not a template. Give every sequence its own place, light, camera language
    and central transformation; if two neighbours look interchangeable on a contact sheet, redesign one.
  - The viewer should discover something: at least one moment per explanatory sequence where the picture reveals the
    mechanism, a proportion or a consequence the words alone could not. Numbers on screen are never the whole idea.
  - Test every metaphor at phone size on a first-time viewer's terms (about two seconds to read). If it needs
    explaining or feels like a gimmick once rendered, replace it.

## 5. Choosing the medium (a reference, not a rule)

| The idea is about… | Strong options |
|---|---|
| People deciding, paying, losing | 2.5D characters in story places, inserts of hands and objects |
| Scale, space, physical state | Selective 3D (`charlab/p12/three_shot.mjs`); 3D only where it carries meaning |
| Where, and how far | Maps: routes, flows, network growth |
| How much, how fast | Charts built for the episode's data: sourced, scaled honestly |
| How it works | Diagrams and mechanisms made visible; exact metaphors |
| Proof, period, voice of the time | Documents, newspapers, ledgers, reconstructions (labelled) |

Mix them: a chart can grow out of a document, and a map can zoom into a street. Invent new forms when these do not
fit.

## 6. Hero sequences and directed sequences
- **Heroes (3–5 per episode):** the turns of the argument. They get new worlds, custom 3D or staging, and storyboard
  approval.
- **Directed sequences (everything else):** built quickly from the format library and existing worlds, but each is
  still chosen for its clause, staged for its idea and connected by the through-line. Re-stage, re-frame and re-light
  rather than repeat a layout.

## 6A. Pacing for a first viewing (STANDARD §3B)
The viewer listens, reads the caption and watches at the same time, once, at normal speed.
- **Decide the pace of each sequence** in the treatment (`pace`: hook, character, illustration, diagram, mechanism,
  emotional, transition) and the `steps` it must teach. If the narration is too short for them, rewrite the script
  (longer or simpler) before recording. Never cram the pictures.
- **Develop one composition instead of replacing it.**
  - A mechanism is one place the camera explores: start wide or start on the first part, reveal each step on its
    word, hold while the caption is read, then move on.
  - Plan the camera's path through a diagram rather than cutting between diagrams.
- **Spend attention deliberately.**
  - A cut costs the most, a new element less, a camera move or animation less again, but nothing is free.
  - Calm the motion while the viewer reads.
  - Stagger new elements so there is one focal point at a time.
- **Text:** few words, large, staying up at least `0.5 s + words ÷ 3` after it is fully revealed. Treat that as a
  minimum, not proof. Labels accumulate in place rather than flashing past.
- **Keep it alive.**
  - Holds breathe with slow camera moves, light, performance and small motivated motion.
  - Openings can move fast; emotional beats hold; transitions with nothing to read stay brief.
  - Keep rich formats (maps, 3D, charts) when they add understanding.
- **Check, then watch.**
  - `python -m kit.pacing plan MAP.json` while planning and `python -m kit.pacing film MAP.json OUT.mp4` on the render
    are diagnostics.
  - Then watch the whole film at 1× without pausing and answer QUALITY.md's "First viewing".

## 6B. Storytelling through action and meaning (STANDARD §3C)
- **For each important beat, find the most effective way it can land.** Before accepting the first workable
  picture, ask: what would make the viewer *see it happen* or *feel what it means*? Write the chosen method and at
  least one alternative in the treatment's `beats`.
- **Means within our art's range:**
  - a cut on action (his lean → the pen signing);
  - an insert with the tool entering from the frame edge;
  - an object carried through the story (a loan folder changing hands, a photograph that becomes a place);
  - a reaction (her head drops);
  - a consequence (the FOR SALE sign, the newspaper on their table);
  - environmental storytelling (the lamp left on);
  - a metaphor that moves (payments climbing, losses rising);
  - a composition that reveals in order.
- **Not every verb is an animation.** Several beats can land in one gesture or one cut; a narrated action can be
  carried by a reaction or a consequence when that tells it better. Never add motion just to answer a check.
- **Slow is not static:** let a hold develop through a meaningful change, such as a look, an object arriving or a
  consequence appearing.
- **When revising:** list what worked before (`carry_forward`) and keep or improve it. Pacing and technical fixes
  remove clutter, never story.
- **Mark it in the plan:** in the narration-to-visual map, mark the concepts that are narrated actions
  (`"action": true`), and mark the event that communicates each one (`"shows_action": true`). The checker reminds
  you when an action has no such event. That is a reminder, not a verdict.

## 6C. Explanatory intelligence (STANDARD §3D)
Think as a director, an educator, a researcher and a visual storyteller together. The work happens *before* the
narration: the explanation is designed, then written.

**1. Find the idea.** For each core idea of the episode, write one line each:
- what actually causes what (the mechanism);
- what the audience probably believes instead (the misconception);
- why it mattered (the consequence and its reach).

If you cannot write these, research more before writing narration.

**2. Generate, then choose.** Sketch two or three ways to make the idea click, then pick the strongest, with a reason:
- **a concrete case:** one family, one bank, one ship, one day, followed closely;
- **an analogy or metaphor with the same causal structure:** reasoning inside it gives true answers;
- **the mechanism made visible:** the parts moving in their real order;
- **a demonstration of scale:** against something the viewer knows (a city, a lifetime's wages, a stadium);
- **a chain of consequence:** this caused that, which caused that;
- **a comparison:** before/after, with/without, here/there;
- **data that tells a story:** one honest chart at the right moment.

Prefer the approach that a curious viewer would *repeat to a friend*. Keep the plain one when it is clearest.

**3. Test the analogy.**
- Does it share the mechanism, not just the look?
- What would a viewer wrongly conclude from it?
- Where does it break, and must the film say so?

The P13 building passes because floors paid from the top and flooded from the bottom behave like tranche priority
and loss allocation, and the film says "in this simplified example".

**4. Show cause and effect.**
- Link each step to the next on screen (the thread, the flow, the object handed on), so the viewer sees *why* the next
  thing happens.
- A row of separately illustrated sentences is not an explanation.

**5. Make consequences, scale and connections visible.** When an event matters, show the reach of its consequences.
Example: feedback on the P13 ending, for future work, not a change to P13R2.
- The front page tells the viewer that Lehman failed.
- A stronger payoff would also show *why it mattered*:
  - its debts sat with other firms, including a money-market fund that "broke the buck" the next day;
  - lenders stopped lending to each other, and short-term credit froze;
  - so the failure spread from one firm to the system, and back to the street the family lives on.
- That could be the town map seen again, its lights going out lender by lender, or the thread from their kitchen
  table, now visibly connected to the institutions that fail.
- (Check every such link against sources before using it.)

**6. Set up and pay off.**
- Plant early what will matter later: the gold house, the pen, a number, a place. Return to it changed at the turn or
  the conclusion.
- The biggest moments (a crash, a revelation, the ending) should be where the whole explanation comes together.

**7. Combine media when it explains more.** A person's loss becomes a map of losses, which becomes a chart. Hand the
idea from one form to the next on a motivated transition. Never add a medium for variety alone.

**8. Keep it in proportion.**
- A few genuine insights per episode, where the understanding turns, carried by clear and well-paced storytelling
  (§3B, §3C).
- No quotas and no mandatory metaphors.
- The explanation block is a few lines, not a document.

## 7. Accuracy is part of the art
- Every metaphor keeps the mechanism's real rules. Write what it must not imply, for example:
  - pooled mortgages are not the security itself;
  - payments are distributed by priority;
  - losses hit the most junior tranche first, and senior tranches lose only when losses exceed the subordination
    beneath them;
  - originators kept some risk (warehouse loans, repurchase obligations, retained pieces).
- Data are genuine and sourced (one `kit/finstate.Ledger` per sequence). Illustrative figures and people are labelled.

## 8. The director's review (on the frames)
- Make a contact sheet of the rendered frames, answer the `QUALITY.md` director's review in the report, and fix what
  fails.
- Passing `kit.treatment`, `kit.scene_plan`, the sync check and QC is necessary but not sufficient: creative quality is
  judged on what is on screen.
