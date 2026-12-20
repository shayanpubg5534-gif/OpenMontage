# Recovery index, Episode 006 (all chapters)

Where every finished piece of "Why Buying a House in America Got So Hard" is kept, and how to get it back. Updated at
each delivery. Chapter 2 and later add their rows here, whether they go to the renders repository below or to a second
private renders repository.

## Repositories

| What | Where |
|---|---|
| Code, plans, notes, sound scripts | GitHub `shayanpubg5534-gif/OpenMontage`, branch `claude/pensive-darwin-9kc9yq`, folder `epoch-ledger/episodes/american-housing-affordability/` |
| Renders, masters, mixes, backups | GitHub `shayanpubg5534-gif/openmontage-renders` (private), branch `claude/pensive-darwin-9kc9yq`, folder `ep006-housing/` |
| Recovery manifest, native 1440p production | `ep006-housing/redevelopment/finalA/MANIFEST.json` in the renders repository: per file its SHA-256, its parts (path, bytes, git blob SHA-1), the commit and when it was verified |
| Chapter 2 and later | Not started (the user's instruction of Dec 20: no Chapter 2 rendering until section A r2 is evaluated). A second private renders repository, if Chapter 2 needs one, is listed here with its branch and manifest. |

## Section A, 0:00 to 3:41 (native 2560 x 1440, 30 fps)

Paths are in the renders repository under `ep006-housing/redevelopment/finalA/`.

| Item | r2 (Dec 20, for review) | r1 (Dec 20, kept) |
|---|---|---|
| Captioned master | Pending: built with `production/tools/master_a_r2.sh` once the user approves removing the superseded first r2 master (memory cannot hold both). Backup path: `1440p_r2/EP006_sectionA_r2_1440p_master.mkv` | `1440p/EP006_sectionA_1440p_master.mkv`, 2,731,176,584 bytes, SHA-256 15496f4e...8717 |
| Phone review copy (1080p) | `1440p_r2/EP006_sectionA_r2_review_1080p.mp4` (84.5 MB, SHA-256 80c2bd863363e161..., downloaded back and matched byte for byte) | `1440p/EP006_sectionA_review_1080p.mp4` |
| 1440p chunks (56) | 36 re-rendered: 33 in `1440p_r2/chunks/`; chunk 25 (`chunk_3000.mp4`) in `1440p_r2/chunks_fix/`; chunks 38 and 39 (`chunk_4560.mp4`, `chunk_4680.mp4`) in `1440p_r2/chunks_fix2/`, rendered again after the final checks (earlier versions stay in `1440p_r2/chunks/` and `1440p_r2/chunks_fix/`). The other 20 are r1's, byte-identical (list: `production/qc/chunks_r2_plan.json`; `production/tools/chunks_r2.py check` checks all 56) | 56 in `1440p/chunks/` |
| Mix | `sound_r2b/mix/mix.wav`, SHA-256 3a234fba...c8d9 (with its stems, effects, AAC check copy and report; the score is `sound_r2/score/`). The first r2 mix stays in `sound_r2/` | `sound/mix/mix.wav`, SHA-256 f3d1fa29...d98c |
| Picture code | b6a903b. Its changes after the first r2 render touch only frames 3033, 3034 and 4727 (308bfc8: the cuts at 1:41.1 and 2:37.57), frames 4671 to 4674, 4682 to 4685 and 4694 to 4697 (b6a903b: the binder clips), so chunks 25, 38 and 39 were rendered again, and the tags, which are drawn at assembly; the other 33 r2 chunks were rendered at 0b582ac | f23c201 (same picture code as the render commits 63296f3 and 5e2fe2c) |
| Review images and QC reports | `1440p_r2/qc/` | `1440p/qc/` |

The 1080p Section A master of Dec 19 is obsolete and was not recreated (user's instruction).

## Earlier work in the renders repository (`ep006-housing/`)

Every folder carries a `SHA256SUMS` (several also a `README.md`); check a download with `sha256sum -c SHA256SUMS`.

| Folder | Files | Holds |
|---|---|---|
| `phase8/` | 217 | Act 1 R2 (locked, `ACT1_r2/`), the narration recordings (Rev 5.1 and 5.2), the opening A+ r1 and r2, prototypes r2 and r3, styleframes r2 |
| `phase9_act2/` | 130 | The Act 2 render (`ACT2/`) and its documents |
| `redevelopment/` | 276 | The light table proposal and styleframes, `pilot/`, `opening_r1/`, `animatic_r1/`, `handover/`, `finalA/` (section A, above) |
| `creative_challenge/`, `creative_showcase/` | 15, 20 | The creative challenge and showcase pieces |
| `packaging/` | 70 | Thumbnail and packaging rounds, the packaging lock |
| `phase4/` to `phase7d/` | 8 to 122 each | Phase deliverables from the proposal to the test scenes |

## How to restore

- Section A files: `python3 production/tools/vault.py restore REMOTE_PATH DEST` downloads the parts, checks each part's
  blob SHA-1 and the whole file's SHA-256 against the manifest. `vault.py status` lists what is verified.
- Anything else: a blob-less sparse clone of the renders repository, `git sparse-checkout set <folder>`, then
  `sha256sum -c SHA256SUMS` in that folder.
- Caution: in a blob-less clone, any git command that needs file sizes or contents (`ls-tree -l`, `log -p`, `show`)
  downloads them. List with `GIT_NO_LAZY_FETCH=1 git ls-tree -r --name-only`. On Dec 20 an `ls-tree -l` in the local
  vault clone fetched about 2 GB before it was stopped; nothing remote changed, and automatic `git gc` is now off in
  the local clones.
