# Narration Revision 5.3

Revision 5.3 is Revision 5.2 with one line changed, authorized by the producer on December 25, 2026 ("I authorize unlocking only
this specific narration passage for this correction"). Nothing else in the narration was voiced again or edited.

| | |
|---|---|
| line | c5_06.4 (chapter 5, film 12:56.7 to 13:09.6) |
| Revision 5.2 | "By June 2022, the thirty-two with more than a thousand homes each held nearly four hundred fifty thousand homes: about three percent of single-family rentals nationally." |
| Revision 5.3 | "By June 2022, thirty-two investors each owned more than a thousand homes. Together, nearly four hundred fifty thousand: about three percent of single-family rentals nationally." |
| why | "each held nearly 450,000" can be heard as 450,000 homes for every one of the 32. The sign said "combined"; the voice did not. A listener who is not looking had no way to know. |
| source | GAO-24-106643, p. 13 and note 31 (Urban Institute data as reported by GAO): 32 investors, each with more than 1,000 single-family homes, nearly 450,000 homes in total, about 3% of all single-family rental homes nationally, June 2022. `research/10_GAO_INVESTOR_EVIDENCE.md`, claim 33c. |

## Why not the suggested wording word for word

The suggested line ("By June 2022, 32 investors each owned more than a thousand homes. Together, they owned nearly 450,000 homes, about
3% of single-family rentals nationally.") says the right thing. In the narrator's voice at the film's own speed it lasts 14.3 s. The room
between the line before and the line after is 14.0 s including both pauses, and the old line took 12.9 s. It would have needed faster
speech, no pauses, or a longer film. The chosen line keeps its structure and its two key words, "each" and "Together", and leaves out only
words the sentence before has just said ("they owned", "homes").

## How it was made

- Voice: Kokoro `bm_george`, speed 0.95, the settings of the whole film, on this machine at no cost. The old line voiced again came out as
  the same file, byte for byte, as the recording used in the film: this is the same narrator.
- Four pauses inside the new line were shortened in the silence itself (`artifacts/voice.json`), to lengths the narrator uses
  elsewhere. The speech is not sped up: 4.6 syllables a second, where the film's lines run from 3.7 to 4.9.
- The level chain of the 5.2 track (gain 1.3683, peaks held at 0.595) was found by making the old line again and comparing: the
  remainder is 39.6 dB below the voice, the level within 0.02 dB, on this line and its five neighbors.
- The line starts at the same sample as before (776.672 s) and ends at 789.621 s, 0.48 s before "But they cluster." (it was 0.55 s).

## Checks

| check | result |
|---|---|
| samples outside the line | bit-identical to Revision 5.2 (first change 776.671 s, last 789.621 s); same length, 966.50 s |
| level | -18.0 dBFS while speaking; the lines around it -17.1 to -18.3 |
| Whisper on the new line | every word as written, no mismatch |
| word times of the other 124 lines | identical |
| caption pages before and after the line | identical; five pages for the line, one thought to a page |

"By June 2022," keeps its approved highlight times (the new ones differ by 20 ms, less than a frame), so the picture is unchanged up to
film frame 23366.

    .venv/bin/python narration_r53/build_r53.py voice | track OUT_DIR | data
