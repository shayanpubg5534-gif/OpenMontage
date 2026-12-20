# The opening and chapter 1 (section A), revision 2: review note

Episode 006, "Why Buying a House in America Got So Hard". Film 0:00 to 3:40.87 (220.87 s, 6,626 frames), native
2560 x 1440, 30 fps, stereo 48 kHz. The locked narration (Rev 5.2) is unchanged and sample-identical to the recording.
Revision 2 answers your polishing brief of December 20 (`USER_NOTES_2026-12-20_polish.md`); the plan is
`SECTION_A_R2_PLAN.md`.

| File | What it is |
|---|---|
| `EP006_sectionA_r2_review_1080p.mp4` | 84.5 MB, the phone review copy. Drawn straight from the 56 verified 1440p chunks: tags and captions burned in at 1440p, then scaled to 1920 x 1080 (Lanczos), H.264 two-pass 2,850 kbps, AAC 192k. Same settings as r1's copy, one compression step fewer (r1's was scaled from the master). Sent here. |
| `EP006_sectionA_r2_contact_sheet.jpg` | 40 moments, the caption band marked in red. |
| `EP006_sectionA_r2_changes_sheet.jpg` | 22 moments of what changed, each labeled with its time. |
| `EP006_sectionA_r2_phone_1..3.png` | 18 moments at 412 px wide, the size of the video on a phone held upright. |
| `EP006_sectionA_r2_native1440_t*.jpg` | Full 2560 x 1440 frames, decoded from the chunks with tags and captions drawn as the master draws them. |
| 1440p r2 master | Not built yet. See "What is not done". |

## What changed

1. Opening, 0:09 to 0:19. On "income" the middle household's bottom tenth lights gold and a card comes down under it:
   10% OF INCOME, saved each year. On "a year" the tenth tears off into the card, which rides down with the camera.
   Under the median new home, the bottom fifth of its price strip is cut free in teal on "down": 20% OF THE PRICE, the
   down payment. The two cards differ in color, size of portion and place, and each is named. LOWER PRICE and HIGHER
   PRICE are gone (the households already teach the order); the yard's labels hang in one column, clear of the clock.
   The source tag no longer passes over a card (0:12.6), and no labels cross at 0:15 to 0:16. The hook, photograph,
   scissors, MODEL stamp and household ordering are unchanged.
2. Payment wall, 0:25 to 0:54. MONTHLY PAYMENT and AS A SHARE OF HOUSEHOLD INCOME are in dark ink with the year's light
   behind them, the subline larger. The crane over the 1981 wall is unchanged.
3. TWO EARNERS, 0:55 to 1:00. I planned to move the label to the porch post; in the end I kept the mailbox and changed
   the framing. The wide shot (0:54.6 to 0:56.5) shows the whole board, and the shot cuts in on the couple's turn at
   0:56.6, so the board is never cropped. Both people, their envelopes, the lit windows and DOOR IN 1987 and DOOR IN 2025
   above the one door are kept.
4. 2025 light table, 1:41 to 1:56. The dip cuts straight to the 2025 house standing on the glass: no empty table, and
   the house never leaves the glass. The receipt ($417,000) and the pay strip ($87,000) start from one brass start bar,
   at the same scale, side by side. At 1:51 a wide view shows both whole; the price strip is about 4.6 times as long on
   screen (4.8 at true scale; perspective shortens the far end). Then the cut to the clock.
5. Blueprint, 1:56 to 2:22. Picture unchanged. Only its tags moved: the floor-area tag ends before the FLOOR PLAN title
   block passes under it, and the price-per-square-foot tag starts after.
6. Construction, land, buyers, 2:25 to 2:37. A closer, lower camera; each factor stands on its own index tab (COST TO
   BUILD, LAND, BUYERS) in letters large enough for a phone; the buyers are five larger dark-ink figures in a queue,
   with clear shadows. A cut to the price post and its tag replaces the fast swoop through the queue.
7. Years of income, 2:38 to 2:51 and 3:23 to 3:41. The house and its price post stay on the glass, and the first bundle
   lands straight after the cut, on "of pay" (2:37.9). At 2:38.3 a heading card stands up behind the stacks and stays to
   the end: HOME PRICE IN YEARS OF HOUSEHOLD INCOME, with a key: one bundle = ONE YEAR OF MEDIAN HOUSEHOLD INCOME. The
   down-payment clock keeps its dial and its name, DOWN-PAYMENT CLOCK, wherever it appears, now including the street
   sign (item 8).
8. One paycheck, 2:51 to 3:13. The sign reads DOWN-PAYMENT CLOCK with ONE PAYCHECK under it. At 3:02 the man sighs,
   turns head first, steps round and walks off with a tired bob and a swinging arm; the woman enters once he has gone.
   5.2 · 1970 and 11.5 · 2025 land on the same words as before, and her path still runs out of the top of the frame.
9. Into chapter 2, 3:23 to 3:41. The camera travels toward the gap between the stacks. On "early eighties" (3:24.7)
   amber light starts there, over an empty place for 1981 (a dashed footprint and a blank tab); the amber takes the
   table on "In 1981", and the 3.6 bundles land on "3.6" (3:34.9). The chapter two card and its move are unchanged.
10. Captions. $9,000 and $87,000 with their dollar signs. Numbers stay with their units and years: "11 and a half",
    "nine and a half years" and "fifteen hundred and sixty square feet" each stay on one caption page. Word timing and
    the highlighted design are unchanged.
11. Sound. Every footstep and the two door landings are now real recordings: Kenney "RPG Audio", CC0, copied unchanged
    with its license and checksums and registered in ASSETS.md. The map card's slide at 1:59.5 is 7 dB softer than in
    r1. The new picture events have their own quiet paper sounds. The music is not raised (-34.1 LUFS, as in r1).
12. Production. 36 of the 56 chunks were rendered again, natively at 2560 x 1440 (three of them again after the final
    checks below); the other 20 are r1's, byte-identical. Every chunk is verified against its backup by SHA-256. r1's
    master and every remote backup are untouched.

## Found and fixed in my final check

- Two one-frame flashes at table cuts. At 1:41.1, one frame sat between two camera positions and the next showed the
  new view with the old row of houses (both were also in r1); at 2:37.57, one frame sat between the factors table and
  the stacks. Both cuts are now clean. Chunks 25 and 39 were rendered again; frame by frame, only those three frames
  changed.
- Three black blocks across the factor tabs. On "comes back to each" (2:35.7, 2:36.05, 2:36.45) a binder clip snaps
  onto each index tab. Each clip fell from high above and, for two or three frames, was drawn in front of its tab, so a
  black block crossed COST TO BUILD, LAND and BUYERS in turn (also in the first r2 render). The clips now stay behind
  their tabs and drop a short way, so only their lower edge snaps into view under each tab, on the same sound. Chunks 38
  and 39 were rendered again.
- Two tag collisions. The floor-area tag lay over the FLOOR PLAN block for about a second at 2:12.8 (also in r1), and the
  stacks tag's last word touched the heading card at 2:38.5 to 2:41. Both are fixed by the tag timing and a shorter note.
- Two sounds at the voice's level. In the first r2 mix, two paper sounds reached the voice's own level in the 1 to
  4 kHz band, where consonants are, for 100 ms each: the map slide on the start of "New" (1:59.87) and the five buyers
  standing up on "buyers" (2:29.6). The slide is 3 dB softer again and the buyers 4 dB softer. No effect now reaches the
  voice in that band; the closest is 1.8 dB under, at 1:59.8 (r1: 1.5 dB over).

## What I think works now

- 0:09 to 0:17 now shows two different pieces of paper with two different names: a gold tenth of a pay strip that is
  saved, and a teal fifth of a price strip that is needed. A viewer can see that one small piece a year has to fill a
  larger one, which is the clock's whole idea.
- The 2025 table makes its point by length: two strips from one line, one about four and a half times the other.
- The stacks can no longer be read as the clock: they have a heading, a key, the house beside them, and a different
  object (bundles of pay against a dial of years).
- 3:23 to 3:41 builds instead of waiting: the empty, warming place says "something goes here" before the narration
  names 1981.

## What is still not right, honestly

1. 2:28 to 2:31.3: COST TO BUILD is partly cut by the left edge while the camera tracks along the factors. All three
   tabs are whole from 2:31.4 to 2:32.8, before the cut to the price post, and again from 2:35.2 to 2:37.5.
2. The source tag sits over busy picture in four places. It stays readable, but it is busier than elsewhere: the
   blueprint's grid and wall lines at 2:14.3 to 2:22 (busiest in the first second, over the kitchen wall), the house
   gable at 0:42 to 0:54, a blurred roof at 2:29 to 2:31, and a light wall at 3:02 to 3:10.
3. 1:45 to 1:49: the receipt runs toward the lens through the caption band, behind the caption box. It carries no
   text, but it draws the eye there.
4. The stacks' tabs (2.7 · 1970) use the same black split-flap plate as the clock (5.4 · 1970). The heading, the
   bundles and the key separate the two measures; if you want them further apart, the stack tabs could take another
   style, at the cost of rendering about ten chunks again.
5. The puppets move better but remain paper puppets; head turns are small.
6. The number-sync audit flags the same 4 of 27 events as in r1. Three are real and were accepted in r1: the 0:24.2
   placard follows its flip, the teal 2025 thread at 0:29.65 comes 0.6 s before "2025", and NEARLY 14 lands on
   "nearly", 0.27 s before "14". The fourth is the audit's mistake: the blueprint's ABOUT 1,560 SQ FT card lands on
   "fifteen" (2:01.5), and the audit pairs it with "1981", said 2.9 s later.
7. Sound I cannot hear. The new footsteps are game-library recordings on concrete and wood, leveled to r1's steps and
   varied in speed and level; whether they suit a paper world is for your ears. The score is unchanged.

## Technical checks

| Check | Result |
|---|---|
| Chunks | 56 of 56 verified against their backups by SHA-256 (36 r2, three of them rendered again after the final checks; 20 r1), each 2560 x 1440, 30 fps, 120 frames (the last 26) |
| Review copy | 1920 x 1080, 30 fps, 6,626 frames, 3:40.87; H.264 High, 2,853 kbps; AAC 48 kHz stereo, 192 kbps; 84.5 MB |
| Motion audit (review copy) | No identical or near-identical frame pairs. Black frames only 0 to 2 (the lamp stuttering on, as designed). Held picture 12.3 s in total (5.6% of the running time; r1's review copy 11.4 s, 5.2%), longest 1.87 s (2:04.0 to 2:05.9, the 1981 blueprint under its size card). Hard changes only at planned cuts and the lamp changes. Five cuts are new in r2 and planned: the cut-in on the couple (0:56.6), the clock (1:52.5), the price post (2:32.8), back to the three factors (2:35.2) and the stacks (2:37.6, no in-between frame now). At 1:41.0 to 1:41.1 the lamp goes out over three frames before the cut to 2025. A scan for objects that appear for only one or two frames flagged only fast motion (the scissors, the clock hands in camera moves, the lumber landing) |
| Number flips | 27 numeric events checked against the narration's word times: 23 land within 0.25 s of their word; the 4 flagged are item 6 above |
| Loudness | Mix -16.2 LUFS integrated, LRA 1.5 LU, true peak -4.5 dBTP. Review copy (AAC as exported) -16.2 LUFS, true peak -4.3 dBTP. Limit -4.2 dBTP. |
| Narration | Narration stem byte-identical to the first r2 mix's, which is sample-identical to the locked Rev 5.2 recording |
| Music and effects under the voice | Music: never closer than 20.0 dB to the voice in any 100 ms speech window (median 31.3 dB), as in r1. Effects: never closer than 12.0 dB overall (median 21.9 dB); in the 1 to 4 kHz band never closer than 1.8 dB (median 22.9 dB) |
| What changed in the sound since the first r2 mix | Only 1:59.4 to 2:00.3 and 2:29.4 to 2:31.4 (plus a reverb tail 62 dB down); everywhere else the mix is within 1 LSB of the first r2 mix; music stem byte-identical |
| Caption band | Captions 52 px, scaled to 69 px at 1440p; tags and sources top left. On the contact sheet, the changes sheet and the phone strips, no lettering that must be read sits in the caption band (the receipt passes through it at 1:45 to 1:49, item 3 above) |
| Backups | All 56 chunks, the review copy, the sound_r2b mix and stems, the QC images and reports: each verified by checksum and size in the private renders repository and listed in the recovery manifest. The review copy was then downloaded back in full and matched byte for byte (SHA-256 80c2bd86...). The master: below |

What I could not verify: how it sounds, and real-time playback on a phone. I reviewed motion through the audit, the
sheets, frame strips, frame-by-frame checks at every cut I changed and the transient scan; that does not replace
watching it. The scan is too coarse to prove there are no other small one-frame defects: it would not have ranked the
binder clips near the top.

## What is not done

The 1440p r2 master. Memory here is limited to 13.35 GiB, and files in /dev/shm count against it. The first r2 master,
assembled before my final check, is still on disk (about 2.65 GB, never backed up, superseded by the fixes above), and
the limit cannot hold it and the rebuilt master at once. Removing it needs your approval, which the app asks for at the
end of this turn. Once it is removed, `tools/master_a_r2.sh` builds the master from the same 56 chunks and the same mix
as this review copy, verifies it is native 2560 x 1440 at 30 fps, runs the motion audit and loudness, backs it up in
parts and downloads it back in full to check it byte for byte (about 70 minutes). Until then, everything the master is
made from is backed up and verified: the 56 chunks, the mix, the code and the tag and caption files.

Chapter 2 has not been started, as you asked.
