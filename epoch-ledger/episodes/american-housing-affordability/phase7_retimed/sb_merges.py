"""Phase 6A pacing review (2026-12-10): pairs of shots in one place that now play as one developing composition.

kit.pacing flagged 21 windows for too many new compositions and 36 for cognitive load. Before narration exists the
load is mostly cuts (3 points per new composition, 1 per text item's ≈5 words), so the remedy is the one STANDARD
§3B asks for: develop one composition instead of replacing it. Each pair below shares a set and a subject; the cut
becomes a camera move or an action inside the shot. The source scenes in sb_scenes_*.py are left as written; the
builder applies these merges, so each decision stays visible and reversible.

Format: absorbed shot id -> (kept shot id, how the former cut now develops, overrides for the merged shot).
'drop' lists on-screen text removed because the merged frame already says it another way (never a figure, a
disclosure, a qualifier or a source credit)."""

MERGES = {
    "s05d": ("s05c", ("camera", "lateral slide to the next two rule cards"),
             dict(cam="push to the first card, then a lateral slide along the board to the next two",
                  hold="three rule cards pin in on their words along one board: one camera path, no cut")),
    "s06e": ("s06d", ("graphic", "each overlay gets its chapter tab"),
             dict(join={"can push the price up": "can push the price up ¶ more in chapters 3 and 5"},
                  drop=["returns in chapters 3 and 5"],
                  hold="three overlays stack, then their chapter tabs: one light table, one tilt")),
    "s07c": ("s07b", ("character-action", "the worker takes the envelope; push in as the glass fills"),
             dict(sz="medium", pace="illustration", cam="through the grille, then a push in on the envelope and its glass",
                  hold="one continuous take: envelope slides, the worker takes it, reads the stub, the glass fills 5.2 → 11.5")),
    "s10e": ("s10d", ("graphic", "bracket compares the seam with the drop"),
             dict(hold="the line draws, the 2019 seam marks, then the bracket: one chart developing")),
    "s13c": ("s13b", ("prop", "two small hourglasses set on the printer"),
             dict(hold="two stacks at 2.9, then the two glasses 5.7 and 5.9 on the same printer")),
    "s17b": ("s17a", ("camera", "tilt down from the reader to the dated strip on the table"),
             dict(sz="medium", pace="illustration", hold="the reader opens the report, then the camera settles on the strip; its two entries land on their sentences")),
    "s17f": ("s17e", ("graphic", "down arrows on every ring"),
             dict(join={"owners of ≥5,000 homes, in ≥5 metros": "owners of ≥5,000 homes, in ≥5 metros ¶ six selected metros · 2024 · not national"},
                  drop=["six selected metros · 2024 · not national"],
                  hold="definition and scope first; outer rings, inner rings, then the arrows: one map developing")),
    "s17h": ("s17g", ("prop", "grey stamp beneath both columns"),
             dict(hold="two columns write in turn, then the stamp under both")),
    "s18d": ("s18c", ("data", "household income bar fills to 35% behind the envelopes"),
             dict(drop=["Estimate"],   # the Estimate badge stays on screen; the duplicate label goes
                  hold="four envelopes, the total, then the income bar and its qualifier: one counter")),
    "s11h": ("s11g", ("camera", "tilt from the rate sheet down to the calculator tape"),
             dict(sz="medium", pace="mechanism", cam="locked on the rate sheet, then a tilt down onto the calculator tape",
                  hold="the rate sheet reads 6.3%, then the tape prints the same-loan comparison: one closing table")),
    "s12c": ("s12b", ("data", "flags flip from 19 teal to 15"),
             dict(join={"new loans: 6.1%": "new purchase loans: 6.1% (Q4 2025) ¶ average outstanding: 4.4% (mid-2026)"},
                  drop=["average outstanding: 4.4%"],
                  hold="crane up to the 30-house street, then the flags flip and the corner board fills: one street")),
    "s16b": ("s16a", ("camera", "push into the yard's clipboard"),
             dict(pace="mechanism", hold="loading and the rewritten price board, then the push into the clipboard's cost stack")),
    "s18j": ("s18i", ("reveal", "on 'didn't' the door slides back down a lengthening hallway; the camera does not move"),
             dict(sz="wide", pace="emotional", cam="locked and symmetrical; only the set moves",
                  hold="the ending is one unbroken image: sand falls, the door recedes on 'didn't', the two ribbons unroll on their figures")),
    "s18l": ("s18i", ("camera", "a very slow push toward the door begins on 'That gap'"),
             dict(cam="locked and symmetrical while the door recedes; then a very slow push toward the door",
                  hold="one unbroken image from 'prices wait for you' to 'nine and a half': recede, ribbons, slow push, 5.4 → 9.5 on the glass")),
    "s01b": ("s01a", ("character-action", "the same hand pushes the folded mortgage statement off the counter edge"),
             dict(cam="locked close-up with a 2% push; then a 15% pull back, motivated: reveal the jar",
                  hold="the hook is one take: flip, figure, the statement pushed away, then the pull back to the jar; the tag is in frame throughout")),
    "s01c": ("s01a", ("camera", "pull back 15% to reveal the jar beside the hourglass"),
             dict(sz="close-up", pace="hook")),
}
