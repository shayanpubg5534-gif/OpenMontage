# Section A, revision 2: plan

The user's polishing brief of December 20 (USER_NOTES_2026-12-20_polish.md) approved the direction and asked for one
final pass. This plan comes from watching the r1 master again at the times below, with captions and tags burned in as
the master has them (`section_a.py still T OUT_%.jpg W H --cap`). Locked: the narration and its timing, the figures,
native 2560 x 1440 at 30 fps, the 52 px caption design, the r1 master and every remote backup.

## What I found, beyond the brief

- 0:09 to 0:17. The torn tenth is about 44 x 16 px at 1080p, smaller than a caption letter. Nothing names it. It then
  lands on the bottom fifth of the price strip, a piece of about the same size, which suggests that one year of saving
  fills the whole 20% down. In the model it fills about a tenth of it (9.5 years). r2 keeps the two pieces apart and
  names each one.
- 0:13 to 0:16. LOWER PRICE crosses the tag's source line twice (as it drops in, and at rest it sits right under it).
  At 15.3 three cards share the top row with the tag. The yard then hangs four labels in a diagonal chain where each one
  overlaps the next (PRICE, 20% DOWN, MEDIAN NEW HOME, the clock's arm), and at 18.5 the chain is lifted out through the
  tag.
- Two more captions split a number: "nine and a / half years" (112.7) and "about fifteen / hundred and sixty square
  feet" (119.9). Both are fixed with "11 and / a half".
- 1:42 to 1:52. The pay strip in 2025 starts 120 mm behind the receipt, so the two strips are not measured from the same
  line, and the side view never shows the house they belong to.
- 2:25 to 2:32. The three factors are small in a wide, high view with the lower half of the frame empty glass; the
  buyers are mid-grey on white.
- 2:38 to 2:49. The stacks have no heading, no house and no unit: a viewer can read 2.7 and 4.8 as the same measure as
  the 9.5 on the clock. The tallest stack also touches the top of the frame.

## Changes, by passage (chunk = frame // 120; 56 chunks of 120 frames)

| # | Passage | Change | Chunks |
|---|---|---|---|
| 1 | 0:09 to 0:19 median and yard | On "income" (11.33) the middle household's bottom tenth lights gold and a card comes down under it: 10% OF INCOME / saved each year. On "a year" the tenth tears and drops into the card's sleeve; the card is lowered on its threads while the camera cranes down, so it stays readable through the crane. On the floor it hangs left of the median home. On "down" the bottom fifth of the median home's price strip is cut free (teal edge) and its card reads 20% OF THE PRICE / the down payment. LOWER PRICE and HIGHER PRICE are removed (the households already taught the order; they crowded the top row and crossed the tag). In the yard the price group hangs as one column over the house and MEDIAN NEW HOME moves to the empty left side, clear of the clock. | 2, 3, 4 (and 13 for the reprise card at 52 s) |
| 2 | tags | Tag text never crosses a moving card: the household tag ends before the crane (12.25), the new-home tag starts after the floor settles, and the long model tag starts after the yard's cards have gone up (18.95). Tags are drawn at assembly, so this costs no chunk. | none |
| 3 | 0:25 to 0:54 wall | MONTHLY PAYMENT and AS A SHARE OF HOUSEHOLD INCOME in dark ink with a lighter painted band behind them; the subline larger. The crane over the 1981 wall is unchanged. | 6 to 13 |
| 4 | 0:55 to 0:60 two earners | TWO EARNERS moves from the mailbox at the frame edge to a nameplate on the porch post beside the door, inside the push-in; both people, envelopes, windows and the two year cards above the door stay. | 13, 14, 15 |
| 5 | 1:41 to 1:56 2025 table | The empty glass goes: the camera is already moving in on the 2025 house as the lamp comes back, and the receipt starts to unroll on "the median new home" instead of a second before the price. The house never leaves the glass. Receipt and pay strip start from one brass start bar in front of the house, at the same scale (1 mm = $100), side by side, each with its tab at its end. | 25 to 28 |
| 6 | 2:25 to 2:37 three factors | A closer, lower camera on the three factors; the buyers become larger dark-ink figures with a warm rim and clear shadows. | 35 to 39 |
| 7 | 2:37 to 2:51 stacks | The house and its price post stay on the glass; the first bundle lands on "In years of pay". A heading card lies on the glass behind the stacks: HOME PRICE IN YEARS OF HOUSEHOLD INCOME / median new home, median household income. Each bundle carries a band: 1 YEAR OF INCOME. The camera frames the tallest stack with room above it. | 39 to 42 |
| 8 | 2:50 to 3:13 one paycheck | The sign reads DOWN-PAYMENT CLOCK on top (as the street's clock does) with ONE PAYCHECK on a plate under it, so it cannot be read as years of income. The man's exit becomes a paper-puppet walk with a weight shift before the turn, a bob, a swinging arm and ease-in; the woman's path, the house's slide and the values (5.2 · 1970, 11.5 · 2025) are unchanged. | 42 to 48 |
| 9 | 3:23 to 3:41 build to 1981 | The camera travels instead of holding. On "early eighties" a warm amber pool starts between the two stacks and an empty 1981 place (blank tab, dashed footprint) waits there; the amber takes the table on "In 1981"; the 3.6 bundles still land on "3.6". The heading stays. The CHAPTER TWO card and its move are unchanged. | 50 to 55 |
| 10 | captions | $9,000 and $87,000. Pages regrouped (word times untouched) so "11 and a half", "nine and a half years" and "fifteen hundred and sixty" each stay on one page. Drawn at assembly. | none |
| 11 | sound | Kenney CC0 footsteps (concrete, wood) and doors replace the synthesized ones; the map slide at 1:59.8 down 4 dB; events re-timed to the new picture; mix regenerated with the same targets (-16.2 LUFS, AAC true peak at or under -4.2 dBTP), narration sample-identical. | none |

About 37 chunks of 56 are re-rendered. The other 19 are restored from the vault (r1 paths, checked by SHA-256). New
chunks go to new vault paths (`.../finalA/1440p_r2/chunks/`), so nothing of r1 is overwritten.

## What stays

The hook, the photograph, the scissors, the MODEL stamp, the household ordering, the crane over the wall, the blueprint,
the 5.2 · 1970 and 11.5 · 2025 sync with the woman's path running out of frame, the CHAPTER TWO card, the caption look,
the music level.
