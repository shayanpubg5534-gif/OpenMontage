# Episode 006: packaging lock (approved 2026-12-10, after independent review)

**No further thumbnail redesign is authorised.** All versions (V1–V4) and their backups are preserved unchanged.

## Locked title

**Why Buying a House in America Got So Hard**

The other titles stay in the register (`PHASE3B_PACKAGING.md`) but are not in the initial test.

## Thumbnail test set (YouTube Test & Compare, same title on all three)

| Order | Thumbnail | File |
|---|---|---|
| Primary | **C V3: HOW MANY YEARS?** | `previews/v3/thumb_C_how_many_years_1280x720.jpg` (master `_2560x1440.png`) |
| Alternative 1 | **A V4: OUT OF REACH** | `previews/v4/thumb_A_out_of_reach_1280x720.jpg` |
| Alternative 2 | **B V4: A LUXURY NOW?** | `previews/v4/thumb_B_a_luxury_now_1280x720.jpg` |
| Reserve | C V4: HOW MANY YEARS? (sunlit study) | `previews/v4/thumb_C_how_many_years_1280x720.jpg`, for possible later testing |

Copies are in the private renders repository under `ep006-housing/packaging/` (`phase3c_v3/`, `phase3d_v4/`), each with `SHA256SUMS`.

**Why C V3 leads:** its darker environment genuinely strengthens the hourglass's contrast. That is a scene-specific choice under STANDARD §3F, not a brand default.

**How to judge the test:**
- Use **watch time share**, YouTube Test & Compare's winning metric, not CTR alone.
- A thumbnail that wins clicks but loses viewers early is not the winner.

## Light-mode readability check (no redesign)

**Files:** `previews/final/feed_light_mode.png` and `feed_dark_mode.png`, made by `build_lightmode_check.py` with the locked title.

**On a white page:**
- **C V3 and C V4:** read cleanly. C V3's dark frame is the strongest stop in light mode.
- **A V4:** its saturated sky separates well from white.
- **B V4:** has the palest border, ivory stone. Its edge is soft against white but still defined by the masonry, the green niche and the dark headline.
- **Headlines:** all four read at feed size.

**Result:** pass. Nothing changed.
