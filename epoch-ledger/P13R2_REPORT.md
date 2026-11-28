# P13R2: the story told through action (for your review; not promoted)

**Status:** P13R2 is rendered and awaiting your review at normal speed. It is not the production baseline. P12, P13 and
P13R are unchanged.

- **Film:** `projects/charlab_p13r2/p13r2_pilot.mp4`: 1080p30, 78.0 s, the same narration as P13R.
- **Evidence:**
  - `charlab/evidence/p13r2/opening_p13r_vs_p13r2.jpg`: the first 9 s, P13R on the left and P13R2 on the right.
  - `p13r2_new_beats.jpg`
  - `pacing_strip_p13r2.png`

## 1. What changed (A, B, C as approved; D skipped)

| | P13R | P13R2 |
|---|---|---|
| **A. The signing** | His lean in a 5 s two-shot; the insert began 3 s later and the pen only finished a half-written signature | On "signs", a **cut on action** from his reach to the agreement from above: the pen writes the whole signature on "a mortgage" (2.27 s). On "first home" the camera finds the **photograph of their house** clipped to the agreement. On "the monthly payment" it returns to the single budget bar. On "lender" it **pushes into the photograph, whose house dissolves into their gold house on the map**. |
| **B. Sold on** | A gold line to the pool | **Their gold loan folder** waits at their lender, then is carried along the thread into the pool as the camera pulls back with it, and lands as their tile. |
| **C. Payments** | Drops already climbing the pipe | **Their payment leaves their gold house** (its light pulsing), crosses the foundation to the servicer's pipe and climbs it. The others follow. |

Everything else is P13R's, unchanged and reused:
- the 78 s narration and timing;
- ten compositions;
- the 17 s and 14.6 s building compositions;
- the world map, buyers on their words;
- FOR SALE on their house;
- the senior example and the real-crisis caveat;
- the night kitchen and the ending.

**The one decision dropped** (recorded in the treatment's `carry_forward`, with its reason): her warm look around the
kitchen on "first home". The signing insert now takes that moment, and the photograph carries "their first home" as an
object the viewer then follows onto the map. One label went too: "their loan" on the map. The photograph-to-house match
already says whose loan it is.

## 2. Checks

- **Technical QC:** passed (−16.1 LUFS; no black, flash or freeze; 5 hard cuts).
- **Sync:**
  - The new beats land on their words: the cut on action 2.20 s; the pen 2.27 s; the photograph 3.83 s; the return to
    the bar 5.27 s; the push into the photograph 8.87 s; their payment 27.13 s.
  - The dissolve to the map reads 0.30 s late, because a dissolve's measured onset trails its start.
  - The folder's departure reads 0.24 s early, because the camera begins on "sells".
  - Overall: 39 of 55 events within ±0.2 s, 5 held, and 2 not measurable (the bank route and the payment dots, as in
    P13R).
- **Storytelling checks (new):**
  - Every narrated action in the plan has an event that communicates it.
  - Run on P13R as delivered, the same check flags "they sign a mortgage". That is the regression the change was
    for.
- **Treatment:** 0 errors. The storyboard gate is open, and every carried-forward decision is kept, improved, or
  dropped with a reason.
- **Pacing (diagnostic; thresholds unchanged):**
  - **Film:** 2.4 picture changes per 10 s (P13R 2.1); median hold 3.5 s (P13R 4.9); 0 high findings.
  - **Film, medium:** the opening's three motivated camera moves (signature → photograph → bar → into the photograph)
    add medium findings at 0–18 s, for picture changes and busy motion.
  - **Plan, high** (all three also present in P13R):
    - the FOR SALE sign is readable for 0.5 s before the dissolve;
    - the load-budget windows, which still await calibration from your viewing.
- **Tests:** 172 pass, including the new `tests/epoch_ledger/test_storytelling.py`.

## 3. Render cost (only the affected shots)

| Step | Time |
|---|---|
| Opening 2.5D shots (two-shot and table) | 2.2 min (run alongside the building; about 0.5 min alone) |
| Building B1 with the family's payment | 8.5 min |
| HyperFrames film, first render | 6.0 min |
| Two revision renders after the frame review (cache: changed scenes only) | 0.9 min + 0.6 min |
| **Total** | **≈ 18 min**, against ≈ 26 min for P13R from scratch |
| Reused unchanged from P13R | plates, the night kitchen shots, the newspaper insert, the losses building |

## 4. Limitations

- **The pen moves, the hand doesn't appear:** as approved in P13, the pen signs with the hand out of frame, because
  our art has no hands on papers. The cut on action from his reach carries the gesture.
- **The photograph** is a painted image of their street, from the same backdrop seen through their kitchen window.
  It is an illustration, not a photograph of a real house.
- **The opening's camera moves** are motivated, each landing on its word, but they make the first 10 s busier than
  P13R's. If the opening feels quick on first viewing, the return to the bar can become a cut.
- **The FOR SALE sign** is still brief before the dissolve, as in P13R.
- **Review:** I cannot watch in real time. My review used continuous measurements of the whole film, contact sheets,
  and frames at every new beat (this is how I caught the folder leaving the frame before it reached the pool, and
  fixed it). Your normal-speed viewing decides.

## 5. Workflow now in place (permanent)

- **Standard and checklist:** STANDARD §3C, "Storytelling through action and meaning". Each beat must land, and the
  method is a directorial choice, not an animation per verb. Look for the stronger idea. Reducing load never removes
  storytelling value. Slow is not static. Revisions preserve what worked. Checks assist judgement. QUALITY.md gains a
  "Storytelling" review, answered on the watched film.
- **Director's guide §6B:** the means within our art's range, and the beats and carry-forward practice.
- **Treatment:** new episodes (`"storytelling": 1` in the template) list each sequence's beats (the method and the
  alternatives considered). A revision (`"from"`) lists `carry_forward`; a drop or an improvement needs a reason.
- **Narration-to-visual checker:** a narrated action (`"action": true`) with no event marked `shows_action` gets a
  reminder, not a verdict. Earlier episodes and maps are unaffected.

Please watch P13R2 once at normal speed. It is not promoted until you approve it.
