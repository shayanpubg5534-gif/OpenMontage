# Proposal: storytelling through action, and a targeted refinement of P13R

Status: **proposal for your approval.**
- Nothing is adopted or rendered.
- P12, P13 and P13R, and all their assets, are unchanged.

## 1. What went wrong with the signing (the cause, not only the symptom)

- **P13:** on "signs", a cut on action from his lean to the agreement from above. The pen writes the whole signature
  on "a mortgage" (2.6 s). You liked this.
- **P13R:**
  - I rebuilt the opening around fewer compositions. The insert moved three seconds later, to the payment sentence
    (5.0 s).
  - The pen now only *finishes* a half-written signature in 0.6 s. The narrated action became a remnant, out of sync
    with its word.
- **Why nothing caught it:**
  - The narration-to-visual checker accepted his lean as "depicting" the concept *they sign a mortgage*. A weaker
    image satisfied the rule.
  - Nothing in the workflow carried forward an approved decision from the previous version.
  - Both gaps are mine, and both are fixable in the workflow, not only in this pilot.

## 2. Permanent principles (proposed text: STANDARD §3C, beside §3A direction and §3B pacing)

### 3C. Storytelling through action and meaning
1. **Show the narrated action being performed.** When the narration says someone does something (signs, sells,
   buys, pays, stops paying, files), show it being done: by a character, by a hand, by an object being acted on.
   Showing the setting where it happens is not enough. Where the art cannot perform it, use film language:
   - a cut on action;
   - an insert with the hand or tool entering from the frame edge;
   - an object carried along its journey;
   - a reaction;
   - a consequence.
2. **Reducing load never removes meaningful action.** Pacing edits remove clutter: extra labels, redundant cuts and
   decorative motion. They do not remove story actions, reactions or consequences. If something must go, the story
   action is the last to go.
3. **Slow is not static.** A held composition develops through meaningful actions, reactions, gestures, object
   interactions and consequences. Movement that carries meaning keeps it alive.
4. **Every visual communicates, not only illustrates.**
   - Ask what this image adds beyond the sentence: who acts, what it costs, what connects it to the story.
   - Prefer the image that carries meaning forward (an object the viewer will meet again, a consequence seen on a
     face) over one that only repeats the words.
5. **Craft the reveal.** Work deliberately on:
   - metaphor;
   - framing and composition;
   - transitions that connect ideas (a match on shape, following the object);
   - the order in which a complex idea is revealed.
6. **Refinements preserve what worked.** A new version starts from the previous version's effective decisions. Each
   one is kept, improved, or dropped with a stated reason.
7. **Effectiveness over checks.**
   - Automated checks are diagnostics. A film can pass them and still tell its story weakly.
   - The director's storytelling review on the watched film decides, as §3A.13 and §3B.11 already say.

These apply to every Epoch Ledger documentary and subject. The mortgage pilot is only the example that revealed them.

## 3. Workflow changes (additive; earlier episodes unaffected)

| Where | Change |
|---|---|
| `STANDARD.md` | New §3C (above). §3B.2 gains one line: semantic coverage of a narrated **action** needs a picture of the action, not of its setting. |
| Treatment (`kit/treatment.py`) | 1. Each sequence lists its **narrated actions**, e.g. `{"verb": "signs", "who": "husband", "shown_by": "insert: pen signs, cut on action"}`. The checker warns when a sequence with a human anchor names no actions. 2. A refined version names its predecessor (`"from": "p13"`) and a short **carry-forward list** of that version's effective decisions, each marked keep, improve or drop (with a reason). A decision dropped without a reason is an error. A ten-line list, not paperwork. |
| Narration-to-visual map (`visual_map.py`) | A concept can be marked an **action**. It must then be depicted by a `character-action`, `insert` or `prop` event (someone or something doing it), not only by a graphic, a camera move or a held setting. Today a lean satisfied "signs"; under this rule it would be flagged. |
| `QUALITY.md`, director's review | A new "Storytelling" pass, answered on the watched film. Is every narrated action that can be shown performed? Does each composition add meaning beyond the sentence? Is any hold static rather than developing? Did the refinement keep the predecessor's effective decisions? |
| Director's guide | A short section with the techniques that carry action within our art's range (cut on action, inserts with the tool entering from frame, objects carried through the story, reaction shots, consequence shots), and "slow is not static". |
| Tests | The P13R map as delivered must be flagged: "signs" covered only by a lean. A synthetic treatment that drops a carried-forward decision without a reason must fail. |

**Overhead:** a few lines per sequence in the treatment (actions), and a ten-line carry-forward list when refining. The
checks run in seconds.

## 4. The P13R refinement ("P13R2"): targeted, not a redesign

**Kept exactly:**
- the 78 s narration and its timing;
- the ten-composition structure and the pacing;
- the characters, the gold house, the map, the world map and both building compositions;
- the senior-payment example and its caveat;
- the ending.

**Proposed changes**, each a story action added inside an existing composition. None adds a new composition.

| # | Where | Now | Proposed |
|---|---|---|---|
| A (required) | Opening, 0–9.9 s | Two-shot until 5.0 s; the insert begins on the payment sentence; the signature only "finishes" | **The signing restored.** On "signs" (2.2 s), a cut on action from his lean to the agreement from above. The pen writes the full signature on "a mortgage", the hand out of frame (P13's approved insert, restored). On "their first home", a **photo of their house, clipped to the agreement**, comes into view: the gold house enters the story as an object. On "takes almost everything they earn", the single budget bar fills. Then the camera rises and **the house in the photo matches the gold house on the map**. Still two compositions in the first 10 s: the two-shot is a short hook (2.2 s), and the insert one longer, developing composition. |
| B (recommended) | The map, "it sells it on" | A gold line runs from the lender to the pool | **The loan itself travels.** Their gold loan folder leaves the lender's building and is carried along the line to the pool, where it lands as one tile among the others. Selling becomes an object changing hands, not only a line. |
| C (recommended) | Building, "the families' payments flow in" | Drops climb the pipe; the gold drop leads | **Their payment starts at their house.** A gold drop leaves their gold house in the foundation and enters the pipe: the family paying, seen inside the mechanism. This needs an opt-in event in a copy of the building scene; P13's scene is unchanged. |
| D (optional) | World map, "buy these layers" | Routes draw, buyers appear, payments flow | **The purchase as an exchange.** A small certificate in the floor's colour travels to each buyer as it arrives, then the green payments flow back. Shows what buying means. Optional because it adds motion to a stretch that is already near its budget. |

I recommend A, B and C, and leave D for your choice.

**Pacing:**
- **A:** the opening's compositions change from 5.0 + 4.9 s to 2.2 + 7.7 s. The two-shot becomes a declared hook and
  the insert develops through three meaningful beats.
- **B and C:** each adds one purposeful moving object inside an existing hold.
- I'll run the same checks and keep any new findings visible.

**Accuracy:** unchanged. The folder moving to the pool is the loan sale (origination → sale → pooling); the gold drop
is the borrower's payment entering the servicer's pipe.

**Rendering:**
- re-render the opening's 2.5D shot and insert (about 1 min);
- re-render building B1 only if C is approved (about 8 min);
- re-render the HyperFrames film (about 6 min).

P13R stays unchanged; this becomes **P13R2**.

## 5. Decisions for you

1. Approve the principles (§2) and the workflow changes (§3).
2. Approve A (the signing restored), and choose B, C and D.
3. After approval, I'll:
   - implement §2–3 and their tests;
   - confirm the new checks flag P13R's opening;
   - build P13R2;
   - review it as before, including a storytelling pass;
   - send it to you to watch. It won't be promoted until you approve it.
