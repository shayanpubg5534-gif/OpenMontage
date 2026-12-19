# The light table: design system

Working rules for every styleframe and, later, every shot. Constants live in `rd.py`.

## The premise

A house is bought on paper: a price on a listing, a rate on a sheet, a pay stub, a deed, a statute, a census table, a blueprint, a plat. The film is made from that paper, on one light table, by one camera. The year is carried by light.

## How an image says what kind of claim it is

| What the viewer sees | What it means |
|---|---|
| A photograph or printed document lying on the table | A record: measured, dated and sourced |
| Paper that has been cut, folded, stacked or stood up | A model or an illustration |
| A clean cut edge | A precise figure |
| A torn or deckled edge | A figure the source calls imprecise or cautions about |
| A shadow with no object | Inferred, not measured, or left out of the count |
| Tracing paper | An estimate that did not clear the checks |
| A pin through the paper | An assumption that holds the model still |

## Units the viewer can count

- One year: one paving stone on the front walk, or one sheet in a stack.
- One percent of income: one coupon in a perforated sheet of 100 (10 rows of 10).
- One household: one lit window or one paper figure.
- One home: one paper house. When a house stands for many, the frame says how many.

## Light is the year

1970 is olive gold. 1981 is amber evening. The 2020 to 2021 window is white glare. 2025 is a teal morning. A figure is printed or lit in the color of its year, so its year can be read before its label. Undated explanations sit in the table's own warm white.

## Type

- Fraunces 600: figures printed on paper.
- Inter Medium and SemiBold: labels, credits and the footer, in capitals with open tracking when small.
- Crimson Pro: document text.
- Big Shoulders Stencil: lettering cut out of card, and signage. A stencil face can really be cut from a sheet.

## The frame

- 2560 × 1440. Nothing important within 64 px of an edge, or within the bottom 150 px, which belongs to the footer.
- One footer line (`rd.footer`) names the kind of image (MODEL, ILLUSTRATION, RECORD), the qualifier and the source. No floating chips, no source boxes.
- Labels are printed on the paper inside the scene. At 412 px wide, the main figure and its year must still read.
- Only figures from the locked narration or the claims register appear. No derived numbers.

## What to avoid

Low-poly people, plastic miniatures, game-like environments, chart furniture, camera moves over nothing, decoration that explains nothing, stock imagery, and anything that looks like an interface.
