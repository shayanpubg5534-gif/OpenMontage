# Coordinated revision, December 22: what changed and what is still open

The user's direction is in `USER_NOTES_2026-12-22_coordinated_revision.md`. The film master and every earlier file are
unchanged. The new scenes are code in `street/`; the preview is made from them at 1920 × 1080. The 1440p render waits for
the user's approval of the preview.

## New scenes (film frames at 30 fps)

| Part | Film time | Scene | Code |
|---|---|---|---|
| walls | 6:27 to 7:36 | Two brick walls: the monthly payment and the money to get in | `s_walls.py` |
| peak | 7:36 to 7:51 | The numbered walk reaches 11.5 stones, then 9.5 | `s_more.py peak` |
| night | 7:51 to 8:14 | Twenty houses at night: warm windows are mortgages under 4% | `s_more.py night` |
| lock | 8:14 to 8:37 | Lock-in: the moving box | `s_lock.py` |
| loose, three | 8:37 to 9:11 | The owner moves, and his new loan is at 6% or more; three separate what-ifs, one wall each | `s_more.py` |
| pay | 9:11 to 10:06 | Two earners, one earner | `s_pay.py` |
| young | 10:06 to 10:20 | Ten people for 100 households under 35; a key means they own | `s_more.py young` |
| region | 10:20 to 10:48 | Four Census regions on their map | `s_more.py region` |
| site | 10:48 to 11:24 | The building boom and the bust | `s_site.py` |
| ratio | 11:24 to 11:59 | Ten lots, five decades, one gate, what the count leaves out | `s_ratio.py` |
| cost | 11:59 to 12:37 | Lumber and the break-even mark; the lot, its rule and the wait | `s_cost.py` |
| town | 12:37 to 14:20 | Large investors: 100 houses, and which 100 | `s_town.py` |
| end | 14:20 to 16:30 | The couple, their kitchen, the walls, the two columns, the walk, the sign-off, the end screen | `s_end.py` |

`street/render.py W H OUT` renders all of it in resumable pieces. `street/sound/` holds the sound: `log_scene.py` reads
the action times from the scenes, `events.py` names the sounds, `coda.py` is the closing music, `mix.py` the mix.

The last two glass-table passages in Chapters 3 and 4 were replaced on my own judgment. They asked a phone viewer to
count 100 small squares, and the user had asked for fewer tabletops and nothing tiny to count.

## Checked while building

- `street/check_exits.py` lists signs that vanish or appear in one frame inside a shot. It found about a dozen; each now
  lifts away or slides out. What it still lists are cuts to another scene.
- `street/check_motion.py` lists single-frame jumps in the finished pieces.
- Every scene was looked at as stills at 824 px (a 412 px phone at two pixels to one). Keys, plates and price tags that
  were smaller than the captions were enlarged: the household and cord keys, "not a shortage count", the break-even and
  "buyers can pay" tags, the three wall plates, the numbers on the walk.
- Signs no longer hang blank before their number lights, apart from a third of a second as they drop.
- Chapter 5 now names the six metro areas GAO studied and the two at the ends of the 4% to 22% range (Seattle and
  Jacksonville), from `research/10_GAO_INVESTOR_EVIDENCE.md`, notes G13 and G15.

- The five-decade comparison (11:35) stays up for 5.5 seconds, up from 3.2, and a dashed outline marks the gap between
  the 2010s (84) and the cord at 100.
- The investors' lit houses fade as their sign leaves. They used to go dark in one frame at 13:21 and 13:36.
- The kitchen lamp at 15:01 flickered three times in half a second. It now dips twice, softly. `tools/check_flash.py`
  counts light changes per second against the usual limit for photosensitive viewers (more than three flashes a second,
  each a change of 0.10 in relative luminance, over a quarter of the picture). The old flicker was under that limit
  because its changes were small; the new one is easier on the eye. Chapters 1 and 2 pass (the most is three in one
  second, the lamp at 0:08.5). It is a screening test and no replacement for a certified analyzer.
- At 7:28 the two loan sheets now carry "monthly payment" in large letters and the wall's own plate gives way to them.
- Amber lettering on cream paper was too pale on a phone (7:52, 10:08). It is darker now.

- The sign-off title sits higher, on open sky, and its spoken line has the captions' dark plate.

## The preview's measurements

1920 x 1080, 30 fps, three files, 602.3 seconds. Every frame counted; 24 frames of each file match the pieces they were
made from; the sound has no offset from the mix at three places in each file. Loudness after compression is -16.1 to
-16.4 LUFS and the true peak -4.3 to -4.4 dBTP (ffmpeg's EBU R128 meter). No passage exceeds three flashes a second. No
person has listened to the mix or watched the preview at normal speed yet; those are the user's to judge.

The regional map uses Census Bureau state boundaries (public domain) as packaged in us-atlas 3.0.1 (ISC license, Michael
Bostock), grouped into the four Census regions and simplified: `street/data/us_regions.json`.

## Still to do in the final 1440p render

1. Chapter 2's cuts at 4:00, 4:35 and 5:30 and the Volcker photograph's (fixed in the scene code; `improve/c2_pass.py`).
   The cut at 15:03 is inside the new ending and no longer exists.
2. One frame at 6:15 (film 375.33) and, fainter, one at 5:50 (film 350.37): the light changes one frame before the cut.
   Neither was in the earlier list. Fixed in `b/c2.py` on December 22: at every cut the last frame now holds the objects
   and the light of its own shot. `tools/cut_edges.py` compares the frames beside each cut with their own shot; it was run
   on the delivered Chapters 1 and 2. What it lists in Chapter 1 is meant: the lamp stuttering out at 0:08.7, the stamp,
   lamps going out and camera sweeps.
3. The approved caption and source-label treatment on every chapter (`captions.READABLE`, `tags.READABLE`).
