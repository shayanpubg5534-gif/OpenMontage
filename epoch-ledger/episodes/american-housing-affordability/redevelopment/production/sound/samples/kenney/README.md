# Kenney "RPG Audio" recordings used in section A (r2)

Source: Kenney Vleugels, "RPG Audio" pack, https://kenney.nl/assets/rpg-audio, downloaded Dec 20, 2026 as
`kenney_rpg-audio.zip` (SHA-256 6dbeaf8544da958d8f2adcb4a4a4b76c1ade34a05f8ab9edccd327da7375f38b). License: Creative Commons Zero (CC0 1.0), the pack's own
`License.txt`, copied here as `License_RPG_Audio.txt`: "You may use these assets in personal and commercial
projects. Credit (Kenney or www.kenney.nl) would be nice but is not mandatory."
(The repository stores the license text with Unix line endings; its wording is unchanged.)

The files are the pack's own `Audio/` files, unchanged (checksums in SHA256SUMS). `sound/fx_a.py` reads them
(`smp()`), converts them to mono 48 kHz, levels them, and varies speed by up to 4 % and level by up to 1.5 dB per use.

| File | Used for |
|---|---|
| footstep00, 01, 02, 04, 06, 08, 09 | the men's steps (the couple at 0:55, the one-paycheck man at 2:50 to 3:05) |
| footstep03, 05, 07, 08 | the women's steps (the couple, the woman on her own at 3:03 to 3:11) |
| doorClose_1, doorClose_3 (then 4, 2) | the 1970 door landing on stone 5.4 (0:22.4) and the 1981 door coming home (0:52.1) |
| doorOpen_1, doorOpen_2 | available to fx_a's door_open; not used in section A |
