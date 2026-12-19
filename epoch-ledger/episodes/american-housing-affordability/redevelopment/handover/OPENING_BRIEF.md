# Brief: the revised opening (film 0 to about 88 seconds)

For the production session that builds the first piece of the redeveloped film. Read `HANDOVER.md` first (rules in section 2, the assessment and recommendations in sections 6 to 8, tools in section 9). This brief turns the approved recommendations into a plan for the opening. It is a starting point: change anything that a better idea, a test still or an honest look at a frame tells you to change, and say why in the review note.

## 1. The user's approval (December 19, 2026), verbatim

> I've reviewed your complete assessment, handover and caption prototypes. I approve your proposed creative direction and recommendations.
>
> I particularly appreciate your independent thinking about viewer understanding, retention, character identity, visual storytelling and the problems you identified in the existing pilots.
>
> My decisions are as follows.
>
> 1. Approve your creative recommendations, including recasting the characters, chapter questions, visual explanations, storytelling improvements and cinematic direction.
>
> 2. Approve 52 px synchronized narration captions with the premium styling, individual spoken-word highlighting and underline.
>
> 3. Approve moving the evidence and source labels to the top-left, keeping the caption area clear.
>
> 4. Approve an original locally composed cinematic score, starting with a sample. The narration must remain clear and emotionally engaging.
>
> 5. Approve restaging the paper sheet from a lower cinematic angle when we reach that production stage.
>
> 6. Approve starting with the revised 90-second opening in a fresh session.
>
> You have complete creative freedom, just as Fable did. Do not restrict yourself to the existing proposal, my suggestions or even your own current recommendations.
>
> If you discover a stronger creative approach during production, use your independent judgment. If you believe something already works beautifully, keep it. There is no obligation to change something simply because it was mentioned in a review.
>
> Our highest priorities are viewer engagement, understanding, storytelling, emotional connection, factual integrity and exceptional production quality.
>
> I want someone with absolutely no financial background to understand the documentary, enjoy watching it and feel genuinely curious about what happens next.
>
> Think carefully about what the viewer is seeing, hearing, feeling and understanding at every moment.
>
> Avoid making the documentary feel like a presentation, a sequence of charts or a repetitive educational lecture. Give it life, personality, cinematic depth and a distinctive identity worthy of The Epoch Ledger.
>
> Preserve the locked narration, verified facts, existing work, backups and all established protection rules.
>
> Use resources efficiently without sacrificing quality. Save and back up completed work progressively so that interruptions never require unnecessary re-rendering.
>
> Prepare everything necessary for seamless continuation in a fresh session.
>
> Complete the revised 90-second opening with animation, synchronized captions, sound design and original music. Deliver it for my review before proceeding with the remaining documentary.
>
> You have my trust. Surprise me with your best work.

The gate after this piece: deliver it, report honestly, and stop. The rest of the film waits for the user's review.

## 2. Scope and format

- Film time 0.0 to about 88 s: the whole cold open (chapter 0, 0.10 to 60.20), the title and the first chapter question in the pause (60.20 to 63.51), and the first five lines of chapter 1 (63.51 to 84.06). Narration ends at 84.06 ("...while you save."); the next line starts at 84.87, so the narration track is cut at 84.5 s with a short fade and the music carries the last 3 to 4 seconds to a clean ending.
- 1920 x 1080, 30 fps, like both pilots. Stereo, 48 kHz. Do not change voice, narration timing, resolution or runtime beyond this.
- Narration: the locked Rev 5.2 WAV (restore with `check_continuation.py --restore`). Word times: `phase8/narration_r52/data/timing.json`; caption pages: `data/caps.json`.

These are the lines, with their times:

| Line | Time (s) | Words |
|---|---|---|
| c0_01.1 | 0.10 to 1.48 | Nine and a half years. |
| c0_01.2 | 2.34 to 3.66 | Not to pay off a house. |
| c0_01.3 | 4.45 to 6.37 | Just to save the down payment. |
| c0_02.1 | 7.27 to 17.89 | That's a model, not real savings: a tenth of median household income a year, put toward twenty percent down on the median new home, in 2025. |
| c0_03.1 | 19.19 to 24.03 | For 1970, the same model gives five point four years. |
| c0_04.1 | 24.79 to 34.51 | Yet the math for 1981 gives a heavier monthly payment than in 2025, as a share of household income. |
| c0_04.2 | 35.31 to 38.43 | Mortgage rates averaged more than fourteen percent. |
| c0_05.1 | 39.23 to 46.97 | But the house itself cost those buyers less of their income, and in the model, their down payment came more than two years sooner. |
| c0_06.1 | 47.73 to 54.55 | Since then, the barrier has shifted, from the monthly payment toward the door itself: the money it takes to get in. |
| c0_07.1 | 55.24 to 60.20 | And for one kind of household, that door has hardly moved in nearly forty years. |
| (pause) | 60.20 to 63.51 | Title, then the first chapter question |
| c1_01.1 | 63.51 to 65.17 | Call it the down-payment clock. |
| c1_01.2 | 65.91 to 68.93 | It doesn't measure how long people actually saved. |
| c1_01.3 | 69.76 to 73.46 | It asks how long the saving would take if nothing else changed. |
| c1_02.1 | 74.33 to 78.29 | Household income here means everyone in the household combined. |
| c1_02.2 | 79.20 to 84.06 | The savings earn no interest, and prices and pay hold still while you save. |

## 3. What the viewer should understand and feel by the end

Understand, with no financial background:

1. In this model it takes 9.5 years to save the money to get into the typical new home in 2025, and 5.4 years in 1970.
2. A down payment is the share of the price you pay up front to get in. Twenty percent is a slice of the price tag.
3. "Median" means the household in the middle.
4. This is a model: a fixed rule applied to every year, not anyone's real savings.
5. In 1981 the monthly payment was the harder wall, while getting in was quicker. Two different walls.
6. Since then the barrier has moved from the payment to the door.
7. One kind of household is an exception, and the viewer does not yet know which. This is the first open question, answered at 3:20 ("It has two.").
8. The clock's rules: everyone's income in the household counts, savings earn nothing, and prices and pay are frozen while you save.

Feel: recognition first (nine and a half years of a life), then wonder at a world made of light and paper, trust because the film shows its own rules, and curiosity at the end: which household, and what will the clock show next?

## 4. A beat plan (the approved recommendations applied)

This is one way to stage it. The times are the narration's; the pictures are proposals.

| Film time | Picture | Sound and music | On screen besides the caption |
|---|---|---|---|
| 0.0 to 2.3 | Darkness, then the lamp under the glass flickers on. The first thing the light finds is the Springville, Utah, 2022 photograph (real new homes). "Nine and a half years" lands on the real place. | Lamp click, glass hum. No music yet. | RECORD tag and photo credit, top left |
| 2.3 to 7.2 | The camera drifts across the photograph to one house. A paper price tag is laid beside it. On "down payment" a hand (cut paper, seen only as a hand and its shadow) cuts a slice from the tag with scissors. The slice is the down payment: the money to get in. | Paper, a single scissor snip timed to "down payment". | none |
| 7.2 to 17.9 | "That's a model": the hand stamps a small card, and the MODEL tag appears top left. The table opens into the paper street, in teal 2025 light. A row of paper homes; the middle one lights up on "median". From its window comes a long strip of a year's pay; a tenth is torn off and becomes the first stone of a path toward a house whose doorway is the cut slice ("twenty percent down"). | Stamp; tear; the first notes of the score enter under "in 2025" (the clock motif, very quiet). | MODEL tag |
| 17.9 to 19.2 | The stones run out to the door, one per year, the seasons passing over the street as they go (snow, leaves, rain on paper). The path stops at 9.5. | The clock motif counts the years. | 9.5 years (the anchor; held) |
| 19.2 to 24.0 | Light turns gold: 1970. The path shortens to 5.4 stones; the street becomes a 1970 street (cars, trees, fences change shape). | Motif in a warmer key. | 1970, 5.4 years |
| 24.8 to 34.5 | Amber: 1981. The path is in between, and a wall rises across it: the monthly payment. A teal dashed line marks where the 2025 wall would stand, lower. The viewer sees "heavier payment" as height. | The wall motif: a low sustained tone rising with the wall. | "monthly payment" on the wall; 1981 |
| 35.3 to 38.4 | The Heritage Savings and Loan photograph, Winchester, Virginia, 1982, on the glass (grade the lamp so the photograph keeps its true color). Its rate sign is the evidence for "more than fourteen percent". | Room tone of the table; the wall tone held underneath. | RECORD tag and credit; FHFA as the rate source |
| 39.2 to 47.0 | The pilot's best shot, refined: the camera rises over the 1981 wall and finds the path behind it shorter than 2025's ghost path. The two-plus years between the path ends light up. | The score opens up here for the first time. | 7.2 against 9.5 (only if the frame stays simple) |
| 47.7 to 54.6 | "The barrier has shifted": the wall itself slides along the path, sinking as it goes, and rises again as a high step at the door. The payment barrier becomes the entry barrier in one continuous movement. | The wall tone glides up into the door register. | none |
| 55.2 to 60.2 | Next door: a house with two lit windows. A couple on the porch, side by side, one glancing at the other. Behind their doorframe, faint frames of earlier decades stand almost exactly where it stands now. The film does not say who they are. | The door motif: one chord, left open. | none |
| 60.2 to 63.5 | The lamp dims; the title is laid on the glass. Then the first chapter card: a plain question, no figures. A suggestion: "How do you measure 'harder'?" | Title sting from the score; card set down. | Title; chapter question |
| 63.5 to 73.5 | Back on the table, the hand builds the down-payment clock as a real object: a paper dial marked in years, one hand. "How long people actually saved" is drawn as a dashed, empty frame (nobody measured it). "If nothing else changed": the clock gets its MODEL stamp. | The clock motif becomes the rhythm of the section. | dashed frame; MODEL tag |
| 74.3 to 78.3 | Three pay slips from one home slide together into one strip: income means everyone combined. | Paper slides, one soft click as they join. | none |
| 79.2 to 84.1 | "No interest": a sliver of interest is offered and taken away. "Prices and pay hold still": the hand presses pins into the price tag and the pay strip. On the pins, the paper world freezes (flutter stops, light steadies). | Two pin presses, then near silence. | none |
| 84.1 to about 88 | The clock's hand gives its first tick. Hold, then dark. | The score resolves on the tick. | none |

## 5. Casting and acting

- The median household (the clock's 9.5, 7.2 and 5.4) is shown as a home, never as a specific pair of people: a lit window, a shadow moving behind a curtain, a light that goes on and off as years pass. This keeps the model honest, since the median household has no fixed number of earners.
- The two-paycheck couple appears only at 55 to 60 s, at their own door. They return at 3:20 and in chapter 4.
- The hand at the light table is a recurring presence: the keeper of the ledger, seen only as a cut-paper hand and its shadow. It gives the table life and lets every definition be done by touch. It never points at labels and never explains by gesture what the picture already shows.
- Nobody stands still with their back to the camera. Everyone on screen has an intention in each shot (looking, hesitating, turning to each other). Use weight shifts and breathing on any hold over two seconds.

## 6. Visual rules for this piece

- Captions: 52 px Inter Bold, the approved plate, gold word highlight and growing underline (`captions.py`, size 52). At 52 px check line breaks against the 1500 px wrap limit; a page that wraps to two lines is acceptable if it reads well at phone width. Captions are burned in a separate pass over caption-free pictures; keep the caption-free master too.
- Keep everything that matters above y = 880. The caption band belongs to the caption.
- Tags and sources: top left, small caps style, one line each, at least about 28 px for the tag word so it survives a phone screen; credits may be smaller.
- On screen, only figures from the locked narration or the claims register. No derived numbers. At most two figure labels at once besides the caption.
- Light carries the era: 2025 teal, 1970 gold, 1981 amber. Era labels may be small; the light should tell the year before the label does.
- Camera: every move has a reason; vary direction and speed between shots. Overhead views of the table last three seconds at most; otherwise work low and close with raking light.
- Phone check: every key frame as a 412 px wide strip before rendering passes.

## 7. Music: the first sample of the score

The user approved an original score composed locally, starting with this sample. The narration must stay clear and emotionally engaging.

- Three motifs, introduced here and reused across the film: the clock (a quiet repeating figure that counts years), the wall (a low tone that rises with the payment share), and the door (one chord, open here, resolved only at payoffs later in the film).
- Restraint: music enters after the hook (around 15 to 18 s), opens up once at the rise over the wall (39 to 47 s), marks the title, and becomes the clock's rhythm in chapter 1. Silence is part of the score.
- Make it sound like real instruments played with care, never like a synthesizer demo. Two routes, both free: pure synthesis in code (modal or physical models for felt piano, celesta, bowed strings, with convolution reverb), or rendering your own MIDI composition with a freely licensed SoundFont (for example MuseScore General or FluidR3 GM, both MIT licensed and packaged for Ubuntu). Check the license of anything you use, register it in `../pilot/ASSETS.md` or a new register beside the new code, and do not use samples whose terms you cannot confirm. `music_library/` may be empty; check before assuming.
- Mix: while the voice speaks, music sits at least 18 dB under it (measure in 100 ms windows like `tools/mask_check.py`), with a gentle dip around 1 to 4 kHz under speech. Whole piece about -16 LUFS integrated, true peak no higher than about -4.2 dBTP.
- Nobody in production can hear. Measure everything, describe the score honestly in the review note, and ask the user to listen for one or two specific things.

## 8. Sound design

Carry over the pilots' synthesized effects (`../pilot/sound/synth.py`) and add what the new actions need: scissors, stamp, pins, paper slides, a lamp click, the street's ambience changing by era. Effects a median 16 dB or more under the voice while it speaks, as in the pilots.

## 9. Workflow and progressive backup

1. Set up (section 10). Copy what you reuse from `../pilot/` into a new folder, for example `RD/production/opening/`; do not edit the pilot code in place, so the pilots stay reproducible.
2. Key frames first: about 15 stills at the moments in the beat plan, at 1080p and as 412 px strips. Review them as a viewer who knows nothing about mortgages: what do I see, what do I think it means, where do I look, what do I want next? Fix, then go on.
3. Animatic: a low-resolution pass (for example 640 x 360, every second frame) with narration and captions, to judge timing and pacing before full rendering.
4. Full render in short passes or chunks written to disk. After each finished pass, back it up to the renders repository (`ep006-housing/redevelopment/opening_r1/`, media staged as in `../pilot/backup_pilot.py`, files over 95 MB split) and commit the code. An interruption should cost at most the pass in progress.
5. Music and sound, mix, assemble, burn captions.
6. QC: `../pilot/qc.py` (cuts, identical pairs, black frames, held picture under 1%, loudness, true peak), masking measured for music and effects, a contact sheet and a phone strip reviewed by eye, and the protection checks (lock list 220 of 220, both repositories clean and pushed).
7. Back up the delivery MP4, the caption-free master, the stems and the QC with a SHA256SUMS file; verify by reading back from the remote.
8. Deliver to the user: the MP4, a contact sheet, a phone strip, and a short honest review note (what changed from the pilot, what works, what does not yet, what to listen for). Then stop.

## 10. Setting up a fresh session

1. Attach the private renders repository (`add_repo`, owner shayanpubg5534-gif, repo openmontage-renders, push access). It holds about 14 GB, so clone it partially at `/home/user/openmontage-renders` (the backup scripts expect that path), using the URL from the clone command `add_repo` gives:
   - `git clone --filter=blob:none --sparse --branch claude/pensive-darwin-9kc9yq <url> /home/user/openmontage-renders`
   - `git -C /home/user/openmontage-renders sparse-checkout set ep006-housing/redevelopment`
   Then call `register_repo_root`. Files outside the sparse set are fetched on demand when read with `git show`.
2. `bash RD/handover/env/setup_fresh_session.sh` (Skia, Python libraries, caption font; add `--blender` only when the sheet is restaged).
3. `python3 RD/handover/check_continuation.py --restore --quick` restores the narration and photographs (checked against their SHA-256) and reports what is missing. The two pilots are restored too, for reference.
4. Run the lock check from the repository root: `sha256sum -c --quiet epoch-ledger/episodes/american-housing-affordability/phase8/ACT1_R2_LOCK.sha256`.
5. Check disk space before rendering.

## 11. Rules that matter most here

Locked narration and verified figures only; tags on every model, illustration and record; no stock footage and nothing generated by AI services; no paid services, purchases or vidIQ/invideo/VideoDB generation; no uploads or publishing; no deletions of existing files (overwrite only your own previews); commit and push only to `claude/pensive-darwin-9kc9yq` in both repositories; no pull requests; never commit credentials. Full list: `HANDOVER.md` section 2.
