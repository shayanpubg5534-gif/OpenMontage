# Episode 006 Act 1: approved version (R2), locked

Locked Dec 17, 2026, on your visual approval of Act 1 R2. Final subjective audio approval is still pending; until it is
given, the mix is locked as delivered and any audio change would be a new version.

This is the approved Act 1. It must not be edited, re-rendered over or re-encoded in place. A later change to any part of
Act 1 is made as a new version under a new filename, with this version kept as it is.

## The approved version

| File | SHA-256 |
|---|---|
| `projects/american-housing-affordability/phase8/renders/ACT1_r2/ACT1_r2_review.mp4` (2560x1440, 30 fps, 6,617 frames) | 88c97a11df7b5a8c253c1db7c4bfe95fc21bf3c9984bdc87f490f7834d38f054 |
| `projects/american-housing-affordability/phase8/renders/ACT1_r2/ACT1_r2_review_1080p.mp4` (review copy) | 5b59d182b9283e69a614c91e933e6d5eabd11797ff0a348fc636e7f0a1ace33a |
| `projects/american-housing-affordability/phase8/audio/ACT1_r2_mix.wav` | d4da021c3fad15dcbbb639e5d3ee9228c78a7394e7e49fa9365d1a78550455f4 |

The QC report is `phase8/REVIEW_ACT1_R2.md`. The earlier Act 1 master (`renders/ACT1/ACT1_review.mp4`, 0adb75ab...)
is kept unchanged as history.

## What it is made from

`ACT1_R2_LOCK.sha256` (beside this file) lists 220 files with their SHA-256, paths relative to the repository root:

- every tracked source the act imports: `phase8/anim` (OPN2.js, BRO.js, brochure.js, WIN2.js, WIN2R.js, LAY2.js, KD.js,
  page.html, rec.mjs, the sound, assembly and QC scripts, the event dumps in `data/sfx/`) and the shared libraries in
  `phase7/anim`, `phase7b/anim`, `phase7c/anim` and `phase6b/keyframes`. These are at commit d8baaa1 of this repository;
- the inputs that git ignores: the archival working images (`phase7b/work/use/`), the opening's Library of Congress
  crops and privacy patch (`phase8/work/opn2/`), the locked Revision 5.2 narration WAV and Act 1's earlier mix;
- the 42 render chunks the reel was joined from, the concat list and the plan.

Check it at any time from the repository root: `sha256sum -c epoch-ledger/episodes/american-housing-affordability/phase8/ACT1_R2_LOCK.sha256`.

## Backups (private renders repository, branch claude/pensive-darwin-9kc9yq)

- `ep006-housing/phase8/ACT1_r2/`: both reels in 95 MiB parts, the mix, the QC files, the report, the fix checks and
  SHA256SUMS (commit 63d0349). On Dec 17 every part was downloaded back from GitHub and reassembled to the SHA-256 above.
- Every gitignored input listed above is in the same repository byte for byte (the narration as two parts under
  `ep006-housing/phase8/narration/r52/`, which reassemble to its SHA-256).
