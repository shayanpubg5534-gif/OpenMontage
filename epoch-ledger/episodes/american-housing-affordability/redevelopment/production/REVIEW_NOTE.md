# The revised opening: review note

Episode 006, "Why Buying a House in America Got So Hard". Film 0:00 to 1:28 (88 s), 1920 x 1080, 30 fps, stereo
48 kHz. File: `EP006_opening_r1.mp4` (132 MB). The locked narration (Rev 5.2) is unchanged and is cut at 84.5 s,
after "...while you save."; the score carries the last three and a half seconds.

## What you will see

| Time | What happens | Why |
|---|---|---|
| 0 to 2.3 | The lamp stutters on under the 9.5 card; the real Springville street shows through the cut numerals. | Kept from the pilot: "nine and a half years" lands on a real place. |
| 2.3 to 8.8 | The card is drawn off and the camera pushes to a front door. A paper price tag slides onto the photograph, ruled in fifths. On "down payment" a pair of scissors (a dark silhouette over the lit glass) cuts one fifth off; the slice is labelled DOWN PAYMENT. On "model" a rubber stamp marks the tag MODEL. | New. "Down payment" and "20%" are now defined in a picture before the street is ever shown, and the film says it is a model by stamping it. |
| 8.8 to 24.8 | The lamp goes out and the paper street comes up. On "median" the windows of the street come on from both ends of the row towards the middle; the blue house, the household in the middle, comes on last. The tenth of a year's income tears off and the slips land on the stones; the clock reads 9.5 on "2025"; gold light brings 1970 and 5.4. | "Median" is now a picture. No people stand on the median household's path: it is a house, with a shadow passing behind its curtain. |
| 24.8 to 35.2 | Amber 1981: the payment wall rises in the gate, the 2025 height marked on it. The camera leans slowly in towards the wall. | The pilot's couple is gone from here (the casting problem in the handover), so the lens itself moves. |
| 35.2 to 38.6 | Heritage Savings and Loan, 1982, with the rate slip. | Now lit with a warm white so the photograph keeps its own colour; the pilot's amber had tinted it. |
| 38.6 to 54.6 | The rise over the wall to the shorter path (kept and reframed), "more than 2 years sooner", then the wall comes down while the door slides back to 9.5. | Every setup was raised so the wall, the clock and the labels sit above the caption band. |
| 54.6 to 60.4 | Next door, low and close: two lit windows, the couple on their porch facing us. She turns to him as the second window comes on, he answers, both look at the door frames tabbed 1987 and 2025, then towards us. | The couple appears only here, at their own door. The film does not say who they are yet. |
| 60.4 to 63.5 | The title is laid on the glass; the camera tilts down to a chapter card: "How do you measure 'harder'?" | The first chapter question, no figures on it. |
| 63.5 to 88 | Chapter 1, filmed low over the light table in one moving take: the clock's dial is set down on "down-payment clock"; an empty chalk frame is drawn ("how long people actually saved: not what this clock measures"); the clock is stamped MODEL on "nothing else changed"; three pay slips slide together into one HOUSEHOLD INCOME on "combined"; a token marked INTEREST is offered to the savings envelope and taken away on "no"; pins go into the price tag on "prices" and into the pay strip on "pay", and the paper that was stirring in the draft goes still; the clock's hand gives its first tick and the lamp goes down. | Each rule of the clock is done by touch, on its word, instead of being listed. |

Tags (RECORD, MODEL, ILLUSTRATION) and sources are at the top left in every shot; captions are 52 px with the
spoken word in gold and a growing underline; nothing that matters sits below y = 880.

## What I think works

- The price tag cut on "down payment" is the clearest new idea: a viewer with no financial background learns what a down payment is, and that it is a fifth of the price, in three seconds, before any figure is spoken.
- "Median" as windows coming on from both ends of the street to the middle.
- The couple facing us at their own door is warmer and clearer than the pilot's couple seen from behind, and it no longer confuses them with the median household.
- The chapter-1 table is a real change of register (low, moving camera, shallow focus) and the pins that stop the paper are, I think, the moment that makes "prices and pay hold still" understandable.

## What does not work yet, honestly

- The stamp and the pins seen from the low camera are simple blocks and discs. They read, but they are the least crafted objects in the piece.
- The light table in chapter 1 reads more like a white desk than like glowing glass.
- The crane over the 1981 wall passes the wall's lettering through the caption band for about a second (around 40 to 41 s) while the camera is moving.
- The window lights on "median" go by quickly (under a second); a viewer may take it as atmosphere rather than as "the middle one".
- The people on the porch are small cut-paper puppets; their head turns are subtle at full-screen size and nearly invisible on a phone.

## Sound and the score sample

Effects are synthesized in code (lamp, paper on glass, the snip, the stamp, chalk, pins, the clock's tick, the street's air) and are kept unpitched so they never argue with the score.

The score is composed in code as notes (`sound/score.py`) and played by the FluidR3 General MIDI soundfont (MIT licence) through fluidsynth: felt-soft piano, strings, cello, pizzicato and celesta in a hall reverb. Three motifs: the clock (a small stepping piano figure that enters on "in 2025" and counts the years), the wall (a cello that climbs by half steps as the 1981 wall rises, and later glides up "toward the door"), and the door (one open chord on the couple, left unresolved). The strings open up once, on the rise over the wall. Chapter 1 runs on a quiet pizzicato pulse that stops dead when the pins go in; the first tick of the clock brings the only resolved chord.

Measured, not heard (nobody in production can listen):

| | |
|---|---|
| Mix | -16.2 LUFS integrated, true peak -4.5 dBTP |
| Narration | unchanged, -16.1 LUFS |
| Music under the voice while it speaks (100 ms windows) | never closer than 19.0 dB; median 33 dB |
| Effects under the voice while it speaks | never closer than 12 dB; median 24.8 dB |

Two things I would ask you to listen for:

1. Whether the music is present enough while the narrator speaks. To protect the voice I kept it well under the 18 dB floor (a median of 33 dB under), and it rises in the pauses. If it disappears for you, it can come up 4 to 6 dB under speech without breaking the rule.
2. Whether the General MIDI piano and strings sound like real instruments played with care, or like a demo. They are sampled instruments and softened, but they are not a recorded ensemble. If they do not convince you, the same notes can be rendered with a different free soundfont, or the instrumentation can be thinned to piano and cello.

## Checks

2,640 frames, 88.0 s; no identical neighbouring frames; no held picture (0.0 s below the threshold); the cut
detector finds the intended cuts (8.83, 24.77, 35.2, 38.6, 60.4, 63.5 s) and the lamp's flickers at the start; the
first three frames are black by design (the lamp is off). The stamp at 7.3 s first popped in from nothing; it now
slides in from beyond the frame and that chunk was rendered again. On the contact sheet the top-left tag covered the heading of the "one year of median household income" card (10 to 18 s); the card now hangs lower and those three chunks were rendered again. Figures on screen are only those in the locked
narration. Locked files: the Act 1 R2 lock list checks clean for every file present in this session (see the
delivery message). Nothing outside `production/` and the renders backup was changed; nothing was deleted.
