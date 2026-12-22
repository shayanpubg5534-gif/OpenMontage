# Coordinated revision, December 22: what changed and what is still open

The user's direction is in `USER_NOTES_2026-12-22_coordinated_revision.md`. The film master and every earlier file are
unchanged. The new scenes are code in `street/`; the preview is made from them at 1920 × 1080. The 1440p render waits for
the user's approval of the preview.

## New scenes (film frames at 30 fps)

| Part | Film time | Scene | Code |
|---|---|---|---|
| walls | 6:27 to 7:36 | Two brick walls: the monthly payment and the money to get in | `s_walls.py` |
| peak | 7:36 to 7:51 | The numbered walk reaches 11.5 stones, then 9.5 | `s_more.py peak` |
| (kept) | 7:52 to 8:14 | The sheet of 100 mortgages, on the glass table | film pieces |
| lock | 8:14 to 8:37 | Lock-in: the moving box | `s_lock.py` |
| loose, three | 8:37 to 9:11 | One mortgage in five; three separate what-ifs, one wall each | `s_more.py` |
| pay | 9:11 to 10:06 | Two earners, one earner | `s_pay.py` |
| (kept) | 10:06 to 10:20 | Under 35: the keys, on the glass table | film pieces |
| region | 10:20 to 10:48 | Four Census regions on their map | `s_more.py region` |
| site | 10:48 to 11:24 | The building boom and the bust | `s_site.py` |
| ratio | 11:24 to 11:59 | Ten lots, five decades, one gate, what the count leaves out | `s_ratio.py` |
| cost | 11:59 to 12:37 | Lumber and the break-even mark; the lot, its rule and the wait | `s_cost.py` |
| town | 12:37 to 14:20 | Large investors: 100 houses, and which 100 | `s_town.py` |
| end | 14:20 to 16:30 | The couple, their kitchen, the walls, the two columns, the walk, the sign-off, the end screen | `s_end.py` |

`street/render.py W H OUT` renders all of it in resumable pieces. `street/sound/` holds the sound: `log_scene.py` reads
the action times from the scenes, `events.py` names the sounds, `coda.py` is the closing music, `mix.py` the mix.

The regional map uses Census Bureau state boundaries (public domain) as packaged in us-atlas 3.0.1 (ISC license, Michael
Bostock), grouped into the four Census regions and simplified: `street/data/us_regions.json`.

## Still to do in the final 1440p render

1. Chapter 2's cuts at 4:00, 4:35 and 5:30 and the Volcker photograph's (fixed in the scene code; `improve/c2_pass.py`).
   The cut at 15:03 is inside the new ending and no longer exists.
2. One frame at 6:15 (film 375.33): the lamp changes color one frame before the cut. Found by `street/check_motion.py`
   on December 22. Not in the earlier list.
3. The approved caption and source-label treatment on every chapter (`captions.READABLE`, `tags.READABLE`).
