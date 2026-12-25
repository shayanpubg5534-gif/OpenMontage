# Presets: the approved values, in one place

Approved by the user with Episode 006 on 2026-12-23. The rules that go with them are in `STANDARD.md` §2.4, §2.6 and §3I;
the reasons are in §0A of the production retrospective. Change a value here, not in an episode or a document.

| Preset | Holds | Drawn or read by | Reference |
|---|---|---|---|
| `captions.json` | Inter Bold 52 px at 1080p (69 px at 1440p), colors, underline, plate, place, timing, page rules | `kit/captions.py` (HyperFrames), `kit/plate_captions.py` (finished frames) | `reference_captions_labels.jpg` |
| `source_tags.json` | the evidence and source label: Inter SemiBold 31 and 34 px, plate, colors by kind, wording length | `kit/plate_captions.py` (`draw_tag`) | the same frame |
| `sound.json` | loudness, peak, how far music and effects sit under the voice, limits for effects | `scripts/audit_effects.py`, `kit/soft_sound.py` | `standards/reference/` in the private repository: a short mix sample and frames of the film |

## Use

1. Name the preset revisions (`ep006-r1`) in the episode's notes.
2. Check the font first: `python3 kit/plate_captions.py sample OUT.jpg 1920` must look like the reference frame. It stops with
   a message if Inter is missing. Never let another font stand in.
3. Judge captions and labels at 360 to 412 px wide on the busiest and the brightest shot. If something is hard to read, change
   the framing or the contrast of the picture before the size of the text.
4. Treat `sound.json` as a starting point. The numbers find what may be too loud or too sharp; a person decides by listening.

## Changing a preset

A new film may need other settings; keep them in that film and say why. If they prove better there and would be better
elsewhere, change the preset after the film is approved, raise the revision, make the reference frame again and add a line below.

| Revision | Date | Change |
|---|---|---|
| ep006-r1 | 2026-12-23 | first shared version: captions grew from 46 to 52 px, the plate became darker (94 percent), upcoming words brighter; source labels got their own plate; music and effects allowed under the voice |
