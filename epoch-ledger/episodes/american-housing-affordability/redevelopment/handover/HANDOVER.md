# Production handover: Episode 006, "Why Buying a House in America Got So Hard"

The light-table redevelopment, after the two pilots. Written on December 19, 2026, at the point where the user asked for creative improvements before approving full production. Read this first, then `../pilot/PILOT_ASSESSMENT.md`, then the proposal (`../01_CREATIVE_VISION.md` to `../05_HONEST_ASSESSMENT.md`).

Everything here is a foundation. The production director has the same complete creative freedom the user gave before, and is expected to challenge any of it. The facts, the locked narration and the protection rules are the only fixed points.

## 1. Where things stand

| Item | State |
|---|---|
| Creative direction ("The Light Table") | Approved, with the recommendations in sections 6 to 8 (December 19, 2026). |
| Pilot A, the opening (0 to 63.3 s) | Finished with sound, checked, delivered, backed up. Superseded by the revised opening. |
| Pilot B, the sheet of one hundred (film 274.3 to 294.3 s) | Finished with sound, checked, delivered, backed up. To be restaged from a low angle when production reaches it. |
| Captions | Approved at 52 px with the prototype's styling, word highlight and underline (`captions.py`). |
| Current task | The revised opening, film 0 to about 88 s, with animation, captions, sound and an original score sample, built in a fresh session from `OPENING_BRIEF.md`. |
| Next gate | Deliver the revised opening and stop. The rest of the film waits for the user's review of it. |

Beyond the revised opening, do not begin production until the user approves. Do not restart finished renders.

## 2. Rules that bind every session

These come from the user, verbatim where quoted. They are not suggestions.

- Locked: the narration (Rev 5.2, `phase8/narration_r52/`), its timing, the verified figures and their qualifiers. "Preserve the locked narration, verified financial figures and factual qualifications."
- On screen, only figures that are spoken in the locked narration or listed in the verified claims register (`research/`). No derived numbers. Every model, illustration and record carries its tag. Editorial neutrality.
- Archival material only where it strengthens the narration. "No stock footage. No arbitrary visual-type quotas. No unnecessary repetition." The 1979 Federal Reserve press release may be shown only as a typeset quotation, never as a scan.
- "Avoid low-poly humans, plastic-looking miniature neighborhoods, game-like environments, generic charts, repetitive camera movements and decorative animation."
- Assets: CC0 or commercially usable only, registered with their licenses (`../pilot/ASSETS.md`, `../ASSETS.md`).
- "No additional paid services or unapproved deletions." No `rm` of anything, including scratch files; overwrite your own previews in place. No `git gc`. "Do not delete repository history, Git objects or remote backups."
- Locked work that must never change: Episode 005 and its trailer, Act 1 R2 (`phase8/ACT1_R2_LOCK.sha256`, 220 files), the Act 2 render and `phase9` sources, all `phase7c`, `phase8`, `phase9` modules, the delivered `creative_challenge/` and `creative_showcase/`, and the delivered proposal files in `redevelopment/` (import or copy them, never edit). PR #7 is left alone.
- Accounts: never upload to YouTube, never connect the user's primary YouTube account, never publish. VideoDB and vidIQ: no uploads, no paid credits, no generation tools. FRED and Freddie Mac suspended; Census API deferred (Census PDFs are fine). Network stays limited; ask before any new host. User-Agent `OpenMontage-asset-check/1.0`. The user's email stays private. Never expose credentials.
- Git: commit and push only to `claude/pensive-darwin-9kc9yq` in both repositories. No pull requests. Media goes only to the private renders repository, split under 95 MB.
- Audio: "-16.2 LUFS and true peak of -4.2 dBTP are acceptable. Final subjective audio approval remains with me."
- Check disk space before rendering, keep checksums, back up each finished piece at once.

## 3. The film

Locked narration Rev 5.2: 125 lines, 966.5 seconds, 421 caption pages with word times. Seven chapters, each separated by a pause of about 3.3 seconds.

| Chapter | Film time | What the narration does | The viewer's own question |
|---|---|---|---|
| 0 Cold open | 0.1 to 60.2 | 9.5 years to save a down payment in 2025, 5.4 in 1970; 1981 had a heavier payment but a faster down payment; the barrier moved to the door; one kind of household barely moved. | "Is it really that much worse now?" |
| 1 The clock | 63.5 to 217.6 | Defines the down-payment clock and its assumptions; 1970 vs 2025 prices and incomes; the house changed size; price ingredients; years of pay; the single paycheck (man 5.2 to 11.5, woman 8.8 to nearly 14); two paychecks; 1981 cheaper on price. | "What exactly is being measured?" |
| 2 The money | 220.9 to 383.9 | 1981 rates of 14.1%; inflation and the 1979 Fed change; the sheet illustration (41% vs 28%); your parents in 1981 or 1970; unequal access; two walls; one caution about two rate series. | "Did my parents have it easier?" |
| 3 The 2020 window | 387.2 to 547.5 | The payment wall dropped, then came back; prices +52%, rates doubled; lock-in; what it would take to get back to 2020. | "What happened after 2020?" |
| 4 Paychecks and place | 550.7 to 644.8 | Two-earner households held at 2.9 years of income; one-earner households worsened; under-35 ownership; regions. | "Who has it hardest?" |
| 5 Why prices pulled away | 648.2 to 856.7 | No single cause; the building bust; 84 homes per 100 households; construction costs; zoning (unmeasured); large investors and their real share. | "Whose fault is it?" |
| 6 The door | 860.0 to 965.5 | The clock again; the monthly cost after you get in; the barrier moved; prices did not wait; 18 against 10. | "So what does it all add up to?" |

The full narration is in `phase8/narration_r52/script.json`; word times in `data/timing.json`; caption pages in `data/caps.json`. The per-sequence plan (34 sequences) is `../02_SEQUENCE_PLAN.md`.

## 4. The creative foundation in brief

The film is set on a light table in a dark room: evidence lies on the glass, lit from below, and the camera works over it like a cinematographer over a desk. From the table, passages open into second worlds when a picture explains better than a document: a paper-theater street (the model acted out), a night town, blueprint drawings, a family album, path-traced paper that bends and tears. Real photographs and records are shown on the glass as what they are, with date, place and source. Light carries the eras: 2025 teal, 1970 gold, 1981 amber. Every image is made in code or comes from a public-domain archive; nothing is generated by AI or bought.

Design system: `../DESIGN_SYSTEM.md`. Styleframes: `../03_STYLEFRAMES.md` (S1 the walk, S2 night town, S3 blueprint, S4 who they were, T1 sheet of one hundred, T2 pop-up bust, T3 record under glass, T4 eighteen against ten).

## 5. What the pilots proved, and what they did not

Proved:

- The paper-theater street can carry the model's logic in one picture: path length is the down-payment clock, the wall's height is the monthly payment. The rise over the 1981 wall to a shorter path is the strongest moment in either pilot.
- Light as era works: the year reads before its label.
- Path-traced paper reads as real paper. The close shot of the perforation parting is the best single image.
- Synthesized sound can sit cleanly under the voice (effects a median 16 to 20 dB below it while it speaks).
- Cost: the paper theater renders at 1.6 s a frame on the whole machine; path-traced paper at about 63 s a picture on two threads, animated on twos. One pass of the whole film is roughly 25 to 35 machine hours; plan for double.

Not proved, or weak (full lists in `../pilot/PILOT_ASSESSMENT.md`):

- The characters stand still with their backs to us. They watch the explanation instead of living it.
- The two overhead views of the sheet read as a graphic, not as an object.
- The opening's last beat (the door that "hardly moved") is too quiet to register.
- The screen often carries four labels at once (clock, placard, card grid, footer). With captions restored, that becomes too much.
- No music. The emotional range is narrow.
- No captions, and the compositions put important things in the caption band.

## 6. Independent assessment, from the viewer's seat

I watched the pilots and read the whole locked narration as four people: a viewer who knows nothing about mortgages, an editor counting attention, a teacher checking understanding, and a director looking for the images people will remember.

### What will hold an audience

- The premise is personal and shareable: "nine and a half years just to save the down payment", and "did your parents have it easier?" (the narration says "your parents" outright in chapter 2). That generational question is what people argue about and send to each other.
- The film's honesty is unusual. It names what is measured, what is a model, what is inferred, and what nobody can measure. Made visible, that becomes the channel's signature and a reason to trust it.
- The light-table world is original. No other channel looks like this.

### Where viewers will get lost

1. Too many numbers, all treated alike. The narration carries close to a hundred figures in sixteen minutes. A viewer will remember five. Today every spoken figure tends to get its own label, so nothing stands out. Captions will now carry every spoken number, which frees the pictures to show only the few that matter.
2. Words nobody defines. "Down payment", "median", "household income", "principal and interest", "mortgage rate", "inflation", "an index that follows the same homes", "starts" and "completions", "lock-in". The narration defines only the clock and household income. A newcomer meets "twenty percent down on the median new home" in the first fifteen seconds without knowing what twenty percent of what is paid when.
3. The opening's paradox. In 25 seconds it says 1981 had a heavier monthly payment, but the house cost less of income, and the down payment came two years sooner. These are two different measures of difficulty, and the film only names them ("two walls") at 5:40. The pilot shows both in one image, which helps; the payment line inside the wall is still hard to read.
4. Who the people on screen are. The opening's couple stands in front of the median household's 9.5-year path. Then the narration says "for one kind of household, that door has hardly moved" and, at 3:20, "that is where the household from the opening comes in. It has two." Two adults read as two paychecks, but the two-paycheck household's clock is 5.9 years, not 9.5. Viewers will conflate them. This is the single biggest clarity risk in the pilots, and it is a casting problem, so it is cheap to fix now and expensive later.
5. The connective tissue. Each chapter answers a question the viewer never heard asked. Without it, chapters 3 and 5 feel like lists.

### Where viewers will get bored or leave

- 1:03 to 1:45, the clock's assumptions. Necessary rules, abstract delivery. Risk of the first big drop.
- 3:40 to 4:34, inflation and the Fed. History told as facts. Needs a world and a pace change.
- 6:27 to 9:08, the 2020 window and lock-in. 160 seconds of percentages. Lock-in itself is a human story (people who will not trade a 3% loan for a 6% one) and should be told as one.
- 10:48 to 14:17, the causes. The longest chapter (208 seconds) and the most qualified. The investor section alone is 84 seconds of careful caveats. The best retention tool here is the surprise the narration already contains: the popular villain turns out to hold about three percent nationally. The picture should set that up as an open question early in the chapter and pay it off.
- Overhead views held for more than a few seconds, and characters that never move.

### What competing channels do that this film does not yet do

They state the question before the answer, they repeat a small set of visual anchors until the viewer owns them, they move the camera with purpose, they use music to mark turns and payoffs, and they make every abstract quantity physical. The light-table direction can do all of this. The pilots did the last one well and the others not yet.

## 7. Recommendations

In order of impact on understanding and retention. Costs are in render time on this machine (four cores, no GPU).

### 7.1 One question per chapter, asked on screen

Use the 3.3-second pauses between chapters for a chapter card that asks the viewer's question in plain words (section 3's right column, refined). It sets up the open loop the chapter closes. The cards carry no figures, so they add nothing to verify. A physical card on the light table, set down by the same lamp each time, keeps them in the world. Cost: negligible.

### 7.2 Recast the people

- The median household (the clock's 9.5, 7.2, 5.4) is not a pair of people. Show it as a home: a lit window, a savings envelope that moves one stone each year, a house that changes with the era. This keeps the model honest, since the median household has no fixed number of earners.
- The two-paycheck couple appears first at the opening's last line ("for one kind of household..."), at their own door with two lit windows, and returns at 3:20 ("It has two.") and in chapter 4. Their door frames tabbed 1987 and 2025 stand almost in the same place. The opening's quiet last beat becomes a person and a promise.
- The single earners (a man and a woman on one full-time paycheck, chapter 1) are individuals, each alone, each with one lit window. Their clocks (11.5, nearly 14) are the harshest in the film and deserve faces.
- "Your parents" (chapter 2): the album register (styleframe S4) with paper figures of a young couple in 1970 and in 1981, as the viewer's parents at the viewer's age. The line about unequal access to credit (c2_07.2) is handled with restraint: a page of the album that the model cannot fill, no stereotypes, no invented history.
- Lock-in (chapter 3): an owner on a porch holding a key tagged 3%, a door across the street tagged 6%. They stay.

All people are labeled for what they are (illustrative; never "the model's earner" with invented finances). This follows the channel standard on depicting modeled households.

### 7.3 Two home bases and one rhythm

The table is where evidence is shown. The street is where its consequence is felt. Most passages can follow one rhythm: the question, the evidence on the table, the consequence on the street. The street works as the film's scoreboard: every chapter returns to it briefly to update the two measures the whole film is about, path length (the clock, the money to get in) and wall height (the payment to stay in). By the end the viewer can read the street at a glance. This answers the user's earlier worry about repetition: each return to the street changes something the viewer has learned to read.

### 7.4 A hierarchy of figures

- Anchors (built as physical objects, repeated, held long enough to own): the clock at 5.4, 7.2 and 9.5; the two walls; 41% against 28%; the two-paycheck household's 2.9 years, unchanged; 18 against 10.
- Supporting figures: a label on the object the narration is talking about, for as long as it is spoken, then gone.
- Everything else: the captions carry it. No separate graphic.

Rule of thumb: no more than two figure labels on screen besides the caption, and none in the caption band.

### 7.5 Define each term once, in a picture

The first time a word appears, the picture explains it without stopping the film. Down payment: a slice cut from the house's price tag, carried to the door. Median: a row of paper households, the middle one lit. Principal and interest: the coupon book (the sheet pilot's coupons already are this). Mortgage rate: the price of borrowing, shown as extra coupons attached to every coupon. Index of repeat sales: the same house photographed at each sale. Starts and completions: a frame going up and a key handed over. Lock-in: section 7.2. Each definition is about two seconds of picture under the existing narration.

### 7.6 Make the honesty visible

The narration grades its own evidence. Give the grades one consistent visual language, moved from the footer to a small tag at the top left of the frame so the caption owns the bottom: RECORD (a document or photograph), MEASURED (an official statistic), MODEL (the clock), ILLUSTRATION (the payment math), and for "inferred" and "no national measure" an outline drawn dashed and left unfilled. When the narration says "we won't put a size on them", the picture shows a frame with no size in it. This becomes the channel's mark of trust.

### 7.7 Characters that act

Paper puppets, so acting is in posture and timing, never lip sync. Rules: every person on screen has an intention in each shot (looking at the price, counting, hesitating at a door). Weight shifts and breathing on long holds; heads turn to each other on turns of the argument; a step forward when the path shortens, a step back when the wall rises. In 1970 the couple walk the path and reach the door; in 2025 they walk and the door moves (section 7.10). Characters face three-quarters toward camera more often than away; backs are for moments of looking at something we also see.

### 7.8 Cinematography

- On the table, work low and close: raking light across paper, shallow focus, the camera a few centimeters above the glass. Looking straight down is a short establishing view of no more than three seconds.
- Every camera move has a reason (follow an action, reveal a comparison, change scale). The sideways travel used in the pilot is a floor against dead frames, not a style; vary it from shot to shot.
- Vary shot length with meaning: quick cuts through a list, long holds on an anchor.
- Compose for captions from the start: nothing important below y = 880 at 1080p.

### 7.9 Visual variety without repetition

Plan the registers across the whole film so no two adjacent passages share one, and no register runs longer than about 40 seconds without a scale or world change. A suggested map, open to change: chapter 0 street and table; chapter 1 table (the clock as a built object), blueprint (house size, price ingredients), single-earner portraits; chapter 2 records under glass (rates, inflation, the typeset Fed quotation), the sheet, the album, the two walls on the street; chapter 3 the street at night (payment wall dropping and rising), the porch (lock-in), a three-dial machine for "how far away 2020 is"; chapter 4 the couple's house, a map of four regions as paper cutouts; chapter 5 a table of causes with evidence grades, the frame-to-key building cycle, the investor map with a scale reveal; chapter 6 the street, then the ending.

### 7.10 One image per chapter that people remember

- Chapter 0: the camera rising over the 1981 wall to the shorter path (built in the pilot; keep and refine).
- Chapter 1: the clock built on the table, its assumptions switched off one by one ("no interest", "prices hold still").
- Chapter 2: the two coupon blocks side by side, 41 against 28, from a low angle.
- Chapter 3: the payment wall dropping in 2020 and the stones not moving.
- Chapter 4: the couple's two door frames, 1987 and 2025, almost touching.
- Chapter 5: the national map shrinking from "investors" to a thin three-percent band, then Atlanta zooming up.
- Chapter 6, the film's ending: "it assumes that while you save, prices wait for you. They didn't." The household walks the path at the pace of income (ten times), and the path extends ahead of them at the pace of prices (eighteen times). The door recedes. That is "eighteen against ten" as an experience, and it is the image to end on.

### 7.11 Sound and music

The effects design is sound and should continue. What is missing is music. Recommendation: a sparse original score made locally in code (licensing stays clean), built from three motifs tied to the anchors: the clock (a soft repeating figure that slows as years add up), the walls (a low sustained tone that rises with the payment share), and the door (a single resolving chord used only at payoffs). Music enters at chapter cards and payoffs and sits at least 18 dB under the voice while it speaks. Loudness target unchanged (about -16 LUFS, true peak no higher than about -4.2 dBTP). The user has not heard any of the sound yet; their ear is the final judge, so a short sound sketch for approval comes before scoring the film. The repository's music library (AGENT_GUIDE, "Music Library") may already hold usable tracks; check licenses before considering it.

### 7.12 Captions: the restored, premium version

Prototype: `captions.py` (this folder). Tested on pilot frames; review images are in the renders backup (`handover/captions_*.jpg`, `captions_phone_46_vs_52.png`).

- Data: the locked pages and word times in `phase8/narration_r52/data/caps.json` (421 pages, at most six or seven words, word times in ms of film time). Nothing is re-timed.
- Look: the channel's approved caption (STANDARD.md, Captions; `epoch-ledger/config/production.json`): Inter Bold, navy plate rgba(20,33,61,0.82), text #F8FAFC, the word being spoken in gold #f2c66d, spoken words at full brightness. Refinements in the prototype: upcoming words at 55%; a short gold underline grows under the spoken word so the highlight does not depend on color alone; a warm hairline and soft shadow make the plate sit on the picture like a label on the table; the plate fades only after a silence, and consecutive pages cut, so fast speech never flickers.
- Size: 46 px is the approved size. At phone width (412 px) it is small; 52 px reads clearly better in the test. Changing caption size needs the user's approval (production settings rule).
- Placement: centered, plate bottom 60 px above the frame edge. The tests show two problems with the pilots as rendered: in the street shots the plate covers the couple and the fence, and with the source line under it the bottom of the frame is crowded. Hence the rules in 7.6 and 7.8: tags move to the top left, compositions keep the caption band clear.
- Production method: render pictures caption-free, burn captions in a separate pass at assembly (about 0.1 s a frame with PIL; under an hour for the film on one core). This keeps a clean master for corrections and other languages. Also export the same pages as a `.vtt` file for YouTube's own captions.

### 7.13 Pacing

The narration's length is fixed, so pacing is made with pictures. Give each anchor at least a second and a half with no new information arriving beside it. After a dense passage, give the eye a breath: a moving image with no text for a beat. Change the picture idea every 6 to 12 seconds and never hold one composition past about 20 seconds without a camera change. Put a re-hook in the middle of each long chapter (an open question on screen, resolved later).

## 8. Chapter notes for production

| Chapter | Anchors | Main risk | Direction |
|---|---|---|---|
| 0 | 9.5, 5.4, 7.2; the walls | Definition overload in the first 18 s; the paradox; casting | One connected action: income card, a tenth torn off, carried to a stone; "20% down" cut from the price tag. Keep the rise over the wall. Couple arrives at the last line. |
| 1 | the clock | Abstract rules, number lists | Build the clock as an object and switch off its assumptions. House size as a chalk footprint growing and shrinking. Single earners as portraits with one lit window each. "It has two" returns to the couple. |
| 2 | 41% vs 28%; walls | History lecture; the caution aside | Records under glass for rates and inflation, typeset Fed quotation. Restage the sheet low and close, hands or hand shadows doing the tearing. Album for "your parents". The caution as a visible seam in a line, quickly. |
| 3 | the walls moving | Percentage fatigue | Night street: wall drops, stones stay. Lock-in as the porch story. "How far away 2020 is" as three dials, each turned until the wall reaches its 2020 height. |
| 4 | 2.9 years unchanged | Map clichés | The couple's house first, then four paper regions lit by their own clocks; the Northeast's figure drawn with the dashed "less precise" outline. |
| 5 | 84 per 100; about 3% | Length and caveats | A table of causes, each with its evidence grade. Investor question set aside early as an open loop, then the scale reveal. Unmeasured causes as dashed frames. |
| 6 | the clock; 18 against 10 | Recap fatigue | Return to the street, the door opens on the monthly bill, then the receding door to end. |

## 9. Technical workflow

### Repositories and folders

- Code: `/home/user/OpenMontage`, branch `claude/pensive-darwin-9kc9yq` (remote shayanpubg5534-gif/OpenMontage). Episode folder `epoch-ledger/episodes/american-housing-affordability/` (EP). This redevelopment: `EP/redevelopment/` (RD). Pilot code: `RD/pilot/`. This handover: `RD/handover/`.
- Renders (private): `/home/user/openmontage-renders`, same branch name (remote shayanpubg5534-gif/openmontage-renders). Sparse checkout excludes `*.mp4`, `*.wav`, `*.tif`, `*.flac`, `*.zip`, `*.tgz`, `*.m4a`; those are staged with `git hash-object -w --stdin`, `git update-index --cacheinfo` and `--skip-worktree` (see `RD/pilot/backup_pilot.py`). Never use `git add --sparse`. Never commit `AI_Bubble_Proposal_Review.zip`. Pilot backup: `ep006-housing/redevelopment/pilot/`; this handover: `ep006-housing/redevelopment/handover/`.
- Finished outputs (git-ignored): `/home/user/OpenMontage/projects/american-housing-affordability/redevelopment/pilot/` (the two MP4s, `qc/`, `work/sheet_chunks/`).
- In a fresh cloud session the renders repository has to be attached again (add_repo for shayanpubg5534-gif/openmontage-renders), and `projects/` and the tool installs below will not exist. The renders repository holds about 14 GB: clone it partially at `/home/user/openmontage-renders` (exact commands in `OPENING_BRIEF.md` section 10), run `bash RD/handover/env/setup_fresh_session.sh`, then `python3 RD/handover/check_continuation.py --restore --quick` to restore the narration, the two photographs and the pilot files, each checked against its SHA-256.

### Tools (installed outside the repositories)

| Tool | Where | Use | Rebuild in a fresh session (verify; recorded from the original install) |
|---|---|---|---|
| Blender bpy 4.2.23 LTS, Cycles CPU, Python 3.11 | `/home/user/el_lab/venv` | Path-traced paper (sheet) | `uv venv --python 3.11 /home/user/el_lab/venv` then `uv pip install --python /home/user/el_lab/venv/bin/python bpy==4.2.23` (about 330 MB) |
| skia-python 144.1, Python 3.13 | `/home/user/el_lab/showcase_lib` | Paper theater, table shots | `pip install --target /home/user/el_lab/showcase_lib skia-python==144.1`, then build the EGL stub: `gcc -shared -fPIC -o /home/user/el_lab/showcase_lib/eglshim/libEGL.so.1 RD/handover/env/egl_stub.c` |
| numpy, Pillow, soundfile, ffmpeg 6.1 | system | Everything else | System packages |
| Inter Bold | `/usr/share/fonts/opentype/inter/` | Captions | `apt-get install fonts-inter` if missing (SIL OFL 1.1) |

Run anything that imports skia with `LD_LIBRARY_PATH=/home/user/el_lab/showcase_lib/eglshim PYTHONPATH=/home/user/el_lab/showcase_lib`, set in the same shell as the command (an `export` inside a backgrounded subshell is lost). The system Python has no scipy; Blender's Python has no PIL.

### How each part is made

| Part | Command (from `RD/pilot/`) | Notes |
|---|---|---|
| Street stills | `opening/street.py still T1,T2,... OUT_%.jpg [W H]` | `%` becomes the time; 4 to 5 s a still; use for every composition check |
| Street passes | `opening/render_street.py FIRST_FRAME LAST_FRAME OUT.mp4 [W H CRF PRESET]` | Defaults 1920x1080, CRF 14, slow. Five passes in parallel fill the machine: 1,577 frames in 43 min |
| Table shots | `opening/render_table.py lamp\|heritage\|title OUT.mp4 [W H CRF PRESET]`; stills with `render_table.py still T OUT.jpg` | 0.4 to 0.7 s a frame; shot times in `opening/table_shots.py` SHOTS |
| Sheet (path traced) | `/home/user/el_lab/venv/bin/python sheet/scene.py still --pic N` for tests; `scene.py final --chunks 0 1 ... --threads 2` for the film, pinned with `taskset` | Writes each finished 2-second chunk to `work/sheet_chunks/` and skips chunks that exist, so it resumes after a crash |
| Sound | `sound/opening_sound.py OUT_DIR`, `sound/sheet_sound.py OUT_DIR` | Synth in `sound/synth.py`; cues come from picture events; the pilots used `/dev/shm/pl_snd/<name>/` |
| Assembly | `assemble.py opening\|sheet [MBIT]` | Opening re-encodes in two passes at 13.5 Mbit/s; sheet joins chunks by stream copy and checks every decoded picture |
| QC | `qc.py FILE OUTDIR --cuts T1,T2,... [--twos] [--sheet-every S]` | Frames, identical pairs, cut positions, black frames, held picture (threshold 0.30), loudness, true peak, contact sheets |
| Phone check | `sheet/fin.py phone IN.png OUT.png` | 412 px wide copy of any frame |
| Captions | `../handover/captions.py page FILM_T`, `still VIDEO CLIP_T FILM_T OUT [SIZE]`, `demo OUTDIR` | See 7.12 |
| Backup | `backup_pilot.py`, then commit and push the renders repo, then `backup_pilot.py --verify` | Model for production backups |
| Continuation check | `../handover/check_continuation.py [--restore]` | Files, tools, backups, disk |
| Review tools | `../handover/tools/review_open.py FILE OUTDIR PREFIX T1,T2,...`; `held_probe.py`; `mask_check.py` and `mask_detail.py` (read the mixes in `/dev/shm/pl_snd/`) | Contact sheets and phone strips; held-picture calibration; how far effects sit under the voice |

### Rendering discipline learned in the pilots

- Persist finished work to disk as it is made. The machine restarted during a pause and everything in `/dev/shm` was lost; both pilots had to be rendered again.
- Intermediates may live in `/dev/shm`, but anything that took more than a few minutes goes to disk and to the backup as soon as it is final.
- Process priority: each Bash call is its own scheduler group, so `nice` does not rank processes across calls. Use `echo N > /proc/<pid>/autogroup` (and restore to 0 afterward).
- Motion blur: never let the shutter straddle a cut (fixed in `street.py`; carry the rule into new code).
- Foreground commands stay under 10 minutes; long renders run in the background (up to 2 hours) and are polled with long sleeps.
- Every composition is checked as stills first (1080p and a 412 px phone strip) before any pass is rendered.
- The held-picture measure in `qc.py` catches dead frames that every other check passes. Run it on every finished passage.

### Disk

This machine has about 70 MB free. Production cannot run here. Start production in a fresh session, restore with `check_continuation.py --restore`, and back up each chapter to the renders repository as it is finished, splitting files over 95 MB.

## 10. Assets and what can be reused

| Asset | Where | Reuse |
|---|---|---|
| Locked narration WAV (177 MB, sha256 4422df67...) | `projects/.../phase7/hyperframes_r52/narration.wav`; backup `ep006-housing/phase8/narration/r52/` | As is |
| Word timings and caption pages | `EP/phase8/narration_r52/data/` | As is |
| Springville 2022 and Heritage 1982 photographs (LOC, no known restrictions) | `projects/american-housing-affordability/phase7b/work/use/` (git-ignored); backup `ep006-housing/phase7b/assets/derived/` | As is; house number softened in memory per the approved privacy treatment |
| Fonts (OFL) | `RD/fonts/`, system Inter | As is |
| Pilot code (street, theater renderer, table shots, sheet scene, sound synth, QC, assembly, backup) | `RD/pilot/` | Foundation for production |
| Pilot A and B MP4s | `projects/.../redevelopment/pilot/`; backup `ep006-housing/redevelopment/pilot/` | Reference. Their pixels carry the old footer and put content in the caption band, so production shots in the same places will be re-rendered (street about 45 minutes; table shots minutes). The sheet's camera and labels sit clear of the caption band in its wide shot; whether to keep its frames depends on the decision about restaging (7.8) and the tag position (7.6). |
| Sheet chunks | `projects/.../pilot/work/sheet_chunks/` (34 MB) | Identical to the backed-up sheet MP4, frame for frame |
| Effects stems and cue lists | backup `pilot_A_effects.flac`, `pilot_B_effects.flac`, `pilot_*_cues.json` | Re-mixable |
| Styleframes and proposal | backup `ep006-housing/redevelopment/` | Reference |

## 11. Cost and optimization

Measured: paper theater 1.6 s a frame on the whole machine with every frame drawn afresh; table shots 0.4 to 0.7 s a frame; path-traced paper 63 s a picture on two threads (B4 45 s, the macro shot 81 s), animated on twos, with 191 pictures rendered for 300. One pass of the film: roughly 25 to 35 machine hours; plan for double because shots get revised.

Savings that keep quality: animate path-traced paper on twos; reuse identical pictures; cut on the action so paper is traced only while it moves; render holds once and move pieces in compositing; keep captions and tags as a separate pass; draft every shot as stills and half-size previews before full passes.

## 12. Known weaknesses to carry forward

From the pilots: the high view hides stones 1 and 2; the light turns teal three seconds before the clock flips to 2025; the black card rests for a second before moving; three bare frames before the title card; the Heritage photograph is tinted by the amber lamp; small labels are fine print at phone width; the sheet's torn edges are too clean, strips have no flutter and no hand moves them; sideways lettering and an off-screen first strip in the macro shot; a "1%" in focus while "twenty percent down" is spoken; card flips in four pictures; empty lower quarter of the wide shot. From the caption test: street compositions occupy the caption band; footer and caption crowd the bottom.

## 13. Decisions made by the user (December 19, 2026)

1. The creative recommendations in section 7 are approved, including the recasting, chapter questions, visual explanations, storytelling and cinematic direction.
2. Captions at 52 px with the prototype's styling, spoken-word highlight and underline.
3. Evidence and source labels move to the top left; the caption area stays clear.
4. An original, locally composed cinematic score, starting with a sample. The narration must stay clear and emotionally engaging.
5. The paper sheet is restaged from a lower cinematic angle when production reaches it.
6. Production starts with the revised 90-second opening in a fresh session.

The user also gave the production session complete creative freedom, including freedom to depart from these recommendations when something better appears, and to keep what already works. Their full message is quoted in `OPENING_BRIEF.md`.

## 14. Order of production

1. Fresh session; attach the renders repo (partial clone); `env/setup_fresh_session.sh`; `check_continuation.py --restore --quick`; check passes.
2. The revised opening (`OPENING_BRIEF.md`) before anything else: the revised opening with captions, the recast couple, tags at the top, and a music sketch, so the user can judge the whole new grammar at once. Cost: under an hour of rendering.
3. Animatic of the whole film at low resolution (stills on the narration, captions burned) to judge pacing and the chapter questions.
4. Chapters in order, each delivered, checked (`qc.py`, held picture, phone strip, loudness) and backed up before the next.
5. Final assembly, full QC, protection checks, delivery, then stop at the user's gate.
