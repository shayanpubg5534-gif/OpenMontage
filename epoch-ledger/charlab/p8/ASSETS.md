# P8 asset provenance and licensing

Raw third-party files are kept in `.runtime/charlab/p8/src/` (git-ignored) and are **not committed**. Only our own code,
our derived renders and the notes below are in the repository.

| Asset | Supplied as | SHA-256 (first 16) | Source / author | Licence | Notes |
|---|---|---|---|---|---|
| Businessman | `businessman.blend` (Blender 4.0) | `7d545daf5ad3e5ba` | Daydreams Creative Studios, Fab (free listing) | **Fab Standard License**: rendered video allowed; the asset itself may not be redistributed | Built with MPFB/MakeHuman: MakeHuman body, skin, `toigo_male_suit_3`, `afro01`, `shoes04`, eyebrows, lashes, teeth and tongue are MakeHuman system assets (CC0 upstream). Rigify rig |
| Businessman | `businessman.glb` | `a4c4d845f46950f9` | same (generator "fab-model-conversion") | same | 8 skins, no morph targets, no animations; contains a stray 2 m "Icosphere" helper mesh |
| Businessman | `businessman.fbx` (FBX 7400) | `ab2fd8a366126919` | same | same | Subdivision baked (suit about 65k triangles); FBX import adds leaf bones (1,667) |
| Open Peeps (multicolour) | `open-peeps.fig` (Figma "fig-kiwi") | `d32f1937a6a8e7ab` | Pablo Stanley, openpeeps.com | **CC0** | Decoded by `figdecode.py` / `peeps_extract.py` (no Figma needed) |
| Open Peeps Flat Assets | `Flat Assets.zip` | `2e0a4e79c868ae71` | Pablo Stanley | **CC0** | 358 SVG + 185 PNG, monochrome (ink and white, one blue accent): "Separate Atoms" (parts) and "Templates" (bust, sitting, standing) |
| Bank set | `motion/sets/bank_office.json` | — | ours (P4) | ours | |

Renders of the Fab asset are images, which the Fab Standard License permits. Open Peeps derivatives are CC0 (no
attribution required; we credit the artist anyway).

## Restoring the Open Peeps originals in a new session

The originals are kept in the **private** repository `shayanpubg5534-gif/openmontage-renders` (`sources/open-peeps/`,
branch `claude/pensive-darwin-9kc9yq`), never in this public repository. CC0 permits storing and redistributing them;
they stay private only to keep this repository small and consistent with the asset rules.

| File | Bytes | SHA-256 |
|---|---|---|
| `open-peeps.fig` | 7,057,755 | `d32f1937a6a8e7ab54c1acbb1fbedb008ff8a565d5461701c1f0362e6b437dd9` |
| `Flat Assets.zip` | 43,935,130 | `2e0a4e79c868ae71f7d1b010ecd111c5015103e097d712955964636cad89ceb5` |

1. Attach the private repository to the session (Claude Code on the web: `add_repo` owner `shayanpubg5534-gif`,
   repo `openmontage-renders`, or select it when starting the session).
2. `python3 epoch-ledger/scripts/restore_assets.py` — clones or pulls it beside this checkout, verifies size and SHA-256
   and installs into `.runtime/charlab/p8/src/` (git-ignored). `--check` only reports; `--from DIR` installs from an
   uploaded copy instead.
3. Verify the pipeline: `python3 epoch-ledger/charlab/p12/cast.py .runtime/charlab/p8/src/open-peeps.fig OUT`
   (expects `"mismatches": {}`) and `pytest tests/epoch_ledger/test_charlab_p8.py test_charlab_p9.py test_charlab_p10.py`.

Restored and verified 2026-12-03 (both checksums match the P8 register; P8 cast and P12 continuity reproduced).
