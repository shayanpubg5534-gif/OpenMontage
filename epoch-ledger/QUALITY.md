# The Epoch Ledger — approval checklist

The rules live in **[`STANDARD.md`](STANDARD.md)**, the authoritative production standard. This file is the
checklist to run before asking for approval. It adds no creative rules of its own.

## Before planning
- [ ] Read §0A of the production retrospective, STANDARD §3I and `presets/README.md`; the episode notes name the preset
      revisions used and any departure with its reason.
- [ ] The treatment names the ending: the image or question it returns to, the last action, the spoken sign-off and the end
      screen, all inside the planned length (§3I.6).
- [ ] A pilot passage (narration, one effect, one cut, movement, a dense caption or figure) is approved at phone width and
      normal speed before the chapters are built.

## Before building
- [ ] `treatment.json` written (STANDARD §3A) and `python -m kit.treatment episodes/<slug>/treatment.json` reports no
      errors: thesis, through-line, worlds, and per sequence at least two concepts (one the literal baseline) with the
      choice and its reason, accuracy notes for metaphors, a human anchor and motivated transitions.
- [ ] Hero storyboard key frames (stills made with the production tools) approved in one batch before animation
      (`python -m kit.treatment … --gate motion`).
- [ ] Brief written for each passage: `meaning` (what / why / consequence), key moments, and shot ideas with reasons
      (STANDARD §2.7, §5).
- [ ] `python -m kit.scene_plan PLAN.json` reports no errors. Warnings are answered with a reason or accepted
      knowingly.
- [ ] One `kit/finstate.Ledger` holds the sequence's figures (STANDARD §2.1).
- [ ] Each sequence's `pace` and `steps` are in the treatment, and the narration is long enough for them (no
      "too compressed" warnings left unanswered; STANDARD §3B.10).
- [ ] Before the script: the treatment's `explanation` block names the core ideas, the likely misconception, the
      approaches considered with the chosen one, and the planned payoffs (STANDARD §3D). The narration is written from
      it.
- [ ] Each sequence's `beats` (what must land, the chosen method, alternatives considered) are in the treatment; for
      a revision, `carry_forward` lists the predecessor's effective decisions (STANDARD §3C).
- [ ] `python -m kit.pacing plan MAP.json` reviewed: compositions, reading time with captions, competing focal
      points and load per 10 s. Warnings are answered or accepted with a reason (§3B).

## Before asking for approval
- [ ] Facts are sourced; illustrative figures and fictional companies are labelled (§2.1–2.2).
- [ ] Key figures are big enough and on screen long enough to read (§2.3); frames are not overcrowded (§3).
- [ ] Captions match `presets/captions.json` (compare with the reference frame in `presets/`), the caption band is clear,
      and `scripts/layout_check.mjs` is clean (§2.4). Source labels fit on one or two short lines and touch nothing (§3I.2).
      The whole low-resolution film was read at 640 px a frame, one frame every two seconds (`tools/read_sheets.py`, §3I.2).
- [ ] Every figure on screen was recomputed from the source tables by a script, and its words fit it: "nearly", "over",
      "about", combined or average, which year, which group (§3I.3).
- [ ] Continuity of characters, objects and indicators (§2.5).
- [ ] `node epoch-ledger/scripts/qc.mjs WS/index.html --video OUT.mp4` passes: determinism, no
      black/flash/frozen frames, loudness in range (§2.6).
- [ ] `python epoch-ledger/scripts/quality_gates.py epoch-ledger/episodes/<slug>/gates/gates.json --out DIR` passes
      (finance model and figures, figure timing and legibility, chart proportions, layout, contacts, frame scan), and
      the review page's contact sheets were checked against its checklist (grips, orientation, posture,
      intersections, foot sliding, continuity). Automated gates are necessary, not sufficient.
- [ ] Watched the render with sound and muted. The story is followable, and key moments land on their words
      (§3).

## The exported file (STANDARD §3I.7: run on the file that will be delivered)
- [ ] `scripts/check_frames.py`: no stray or frozen frames that are not intended, and the cuts match the edit list. Look at
      the frames on both sides of every cut and join. Look at every frame it marks as unlike both neighbours.
- [ ] Frame count, length, 2560×1440, 30 fps, BT.709; `scripts/check_color.py` against a drawn frame.
- [ ] Effects measured with `scripts/audit_effects.py`; the flagged moments heard in the mix. Loudness and true peak
      measured on the decoded AAC as well as on the master.
- [ ] Captions follow the voice at the start, middle and end; the last frames and the end screen are there.
- [ ] Backups verified by checksum; the master restored from backup and identical byte for byte.
- [ ] The report separates what was measured, what was looked at, and what still needs a person to watch or hear.

## First viewing (STANDARD §3B: watch at normal speed, start to finish, without pausing)
`python -m kit.pacing film MAP.json OUT.mp4` reports picture changes, holds, motion and reading time. It is a
diagnostic; these questions are answered by watching.
- [ ] Could a first-time viewer follow every sequence without pausing or rewinding?
- [ ] Was every important label readable while the caption ran, and did any picture vanish before it was understood?
- [ ] Did one thing at a time ask for attention, or did camera moves, animations and labels compete?
- [ ] Did complex ideas build one step at a time, with time to see the relationship before the next step?
- [ ] Did the pace suit each sequence (hook, character, diagram, mechanism, emotional moment, transition)?
- [ ] Did emotional moments breathe, and did the film stay alive and engaging (not a slideshow)?
- [ ] Is the narration long enough for what it explains, or was anything crammed?

## First hearing (STANDARD §3I.3: the narration alone, without the picture; before it is locked and again on the final film)
- [ ] After every number: how many, of what, for one or for all together? Is a total opened by "together", "combined" or "in all"?
- [ ] `scripts/ear_check.py` was run on the script and on the finished captions, and every mark was decided by a person.
- [ ] Does any sentence need the screen to be understood correctly? If so, is the sentence fixed and not only the sign?

## Storytelling (STANDARD §3C: answered by watching, not by the checks)
- [ ] Does every important narrative beat land? Is what happens shown or felt, not only the place where it happens?
- [ ] Was each method chosen because it communicates best (action, reaction, object, metaphor, composition,
      consequence), not because it was the first acceptable picture, or added to satisfy a check?
- [ ] Does each composition add meaning beyond its sentence? Is any hold static rather than developing?
- [ ] Do the new actions feel natural and purposeful, not like inserted animation?
- [ ] For a revision: were the predecessor's effective decisions kept or improved (`carry_forward`), and does
      every drop have a reason that holds up on the watched film?
- [ ] Did pacing or technical changes remove any storytelling value?

## Explanation (STANDARD §3D: answered by watching, as a curious viewer who did not know the subject)
- [ ] After watching, could the viewer explain *why* and *how*, not only *what* happened?
- [ ] Where the understanding turns, is there a moment of real insight (an example, analogy, demonstration or
      payoff that makes it click), or only an illustration of the sentence?
- [ ] Does every analogy or metaphor share the mechanism's causal structure? Would reasoning inside it lead to a true
      conclusion, and is any place where it breaks acknowledged?
- [ ] Are cause and effect shown (what drives what, and why), not just events in sequence?
- [ ] Are scale, connections and consequences made visible where they matter?
- [ ] Do major events, revelations and the conclusion pay off what was set up, including *why* they mattered?
- [ ] Was anything explained in a generic or obvious way where a sharper approach was available? Was simplicity
      kept where it was the strongest choice?

## Director's review (judged on the rendered frames, not on fields or tests)
Review a contact sheet of the actual frames (and watch the film) against the treatment, then write a short answer to
each question in the report. A "no" needs a fix or a stated reason.
- [ ] **Concept:** does each sequence read as its chosen concept, and is the idea clear with the sound off?
- [ ] **Literal or meaningful:** is any sequence the literal baseline by default, an object in a void or a floating
      card standing in for a story?
- [ ] **Places:** are the environments story places, and does an empty space have a reason?
- [ ] **Acting:** do the characters do something story-relevant (hands, posture, objects, eyes, weight, reactions),
      or mostly turn heads and blink? Where the art cannot act, do inserts and reactions tell it? Does any object move
      by itself where a person should be moving it?
- [ ] **Through-line and transitions:** can the viewer follow the thread across cuts, and is every transition
      motivated?
- [ ] **Human consequence:** does each act connect the system to people?
- [ ] **Accuracy:** does each metaphor stay true to the mechanism (for example, pooling, issuance, payment
      distribution and loss allocation are not confused)? Are the data genuine and sourced?
- [ ] **Craft:** is there one focal point, motivated light, depth, readable figures and captions, and continuity?
- [ ] **Distinctness:** could this frame belong to last week's episode? Does it reuse a logged signature device?
- [ ] **Environment (STANDARD §3F):**
      - Was each scene's environment, light and palette chosen for its purpose?
      - Does the contact sheet show visibly different worlds, rather than one dark or navy-and-gold backdrop
        repeated?
      - Is each dark background there for a stated reason?
      - Is the variety meaningful, not cosmetic: real places, not swapped gradients?
      - Do camera movements and transitions vary with purpose?
- [ ] **Authentic imagery (STANDARD §3G):**
      - Is there no stock media of any kind, and no archival image chosen only because it looks generally suitable?
      - Is every archival asset tied to its narration, period and subject, and present in the episode's asset
        register with its verbatim rights statement and a passing `source_assets.py verify`?
      - Does each one carry an honest on-screen label (type, place, real date, archive)?
      - Is no identifiable person presented as the model's earner, buyer or household?
      - Is no AI-generated or AI-altered image presented as archival?
      - Do archival and animated material join through motivated transitions, so the film reads as one documentary?
- [ ] **Medium chosen by the passage (STANDARD §3H):**
      - Does the shot plan state, for every passage, what it must communicate and why its medium was chosen?
      - Is each archival photograph, film clip or document there because it strengthens the narration, authenticity,
        emotion or credibility, and not merely because it was available? Does any run of stills read as a slideshow?
      - Does any mechanism (hourglass, miniature house, highlighter, print move, slow pan, time front) do the same job
        twice without a stated motif reason? Check the contact sheet.
      - Is anything a rigid cartoon character, toy set, generic 3D room, classroom slide or filler decoration?
      - For each explanatory sequence, were at least three concepts considered and the rejected ones recorded?
      - Is every figure, qualifier and model assumption still fully present after the redesign?
      - Has any approved register (drafting, paper, instruments, archival prints, charts) hardened into a formula?
        Would two neighbouring sequences look interchangeable on a contact sheet?
      - Does each explanatory sequence have a moment where the picture shows something the words alone could not
        (a mechanism, a proportion, a consequence), through a transformation, a motivated transition or a composition?
      - Can a first-time viewer on a phone read each metaphor in about two seconds? Does any concept feel like a gimmick
        once rendered? If so, it is replaced, not forced.
- [ ] **Economy:** does every element serve the story? Is anything spectacle or filler?

## Asset policy (unchanged)
- Free local tools only, with no paid APIs. Music is original, made with free tools, or cleared; its source is recorded.
- CC0 or public-domain assets come from the approved hosts: Poly Haven, ambientCG, Kenney, Quaternius and
  Wikimedia Commons (PD/CC0 checked per file).
- Every downloaded asset gets its own row in `kit/assets/LICENSES.md` in the same commit. A test checks the register.
- No engine migration without approval. OpenMontage + HyperFrames is the production backbone; OpenFilm techniques
  are adopted selectively, with attribution.
