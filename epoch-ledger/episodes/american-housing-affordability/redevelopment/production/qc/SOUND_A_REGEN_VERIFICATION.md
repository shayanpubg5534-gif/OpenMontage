# Section A sound after the restart: regeneration and verification (Dec 19, 20:23 to 20:50 UTC)

The container restart at 20:05 UTC erased the mix made at 13:32 (SHA-256 f3d1fa29...9d98c). It had not been backed up.
The mix was regenerated from the committed scripts (score_a.py, fx_a.py with events_a.py, mix_a.py; picture modules
unchanged since 34a2b5e) and is now in the vault, verified: `ep006-housing/redevelopment/finalA/sound/` (mix, music,
effects, AAC check copy, report, score.wav, effects_raw.wav, all MIDI and per-instrument recordings, cue lists).
New mix SHA-256: e33cad7bd9a0363bb5fabb602a308a6779670188b1e8113663fec09b88fa24f2.

## What was verified

| Check | Result |
|---|---|
| All measurements against the pre-restart report (qc/sound_a_report.json), full precision | 2,312 of 2,313 values identical: loudness, true peaks, every 100 ms speech window for music and effects under the voice, the 1 to 4 kHz holds, flip levels, pause levels |
| The one difference | AAC encode error against the mix: -34.3 dB (was -34.0); it describes the AAC check copy, not the mix |
| Integrated loudness, true peak | -16.2 LUFS; mix -4.5 dBTP; AAC 192k -16.2 LUFS, -4.3 dBTP (limit -4.2) |
| Narration synchronization | the narration stem is sample-identical to the locked recording from 0 to 220.70 s (max difference 0); cross-correlation lag 0 samples at 16.71, 98.62 and 189.87 s |
| Effects timing | the 367 placed effects (time, sound, gain, pan, duration) are identical to the pre-restart list; split-flap last flaps land on their listed frames (events_a.py check: 371 events, 24 beds) |
| Music | 38 picture cues (as before); six instruments with the committed calibration gains: piano 161 notes, strings 207, cello 63, pizzicato 162, celesta 20, harp 15 |
| Mix structure | mix minus the three stems: -56.3 dBFS RMS, the bed held under the ceiling at about 2% of samples (the approved rule) |
| Determinism | a second full regeneration gave byte-identical mix, music, effects and narration stems and identical MIDI and dry instrument recordings; score.wav and effects_raw.wav differ only in 2 header bytes (a time stamp libsndfile writes into float WAV files), their audio is identical |

## What cannot be verified

- Byte identity with the pre-restart mix: that file no longer exists. Every measurement agrees to the reported precision
  (0.1 dB, 0.1 LU, per window), and the chain is deterministic here, so the difference is below anything audible and
  most likely floating-point rounding from a different build of the maths libraries or the new machine's instruction
  set after the restart (now an Intel Xeon with AVX-512); the earlier versions were not recorded, so this cannot be proved.
- Listening: no automated check replaces your listening approval, which remains yours.
