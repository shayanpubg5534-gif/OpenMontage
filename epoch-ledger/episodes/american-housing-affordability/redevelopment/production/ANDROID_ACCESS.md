# EP006 on an Android phone

## The complete film, one file

`EP006_film_1440p_final_Dec25.mp4` (410.0 MB, 2560 x 1440, 30 fps, sound and captions in the picture) is the whole film. Tap it in the
conversation, choose download, and open it from the Download folder in the gallery or VLC. It can be uploaded to YouTube as
it is. Nothing has to be joined. In the backup the same file is called `EP006_film_1440p_single_410MB.mp4`.

SHA-256: `6b0d09591a3a73fae5aefe1505c44bee402d60018e3082e10d9fcd232c720079`

It replaces the December 24 file (`EP006_film_1440p_single_410MB.mp4`, SHA-256 beginning 228bac18), which stays backed up under `finalC/`.

## Captions

`EP006_captions.srt` and `EP006_captions.vtt`: upload one of them in YouTube Studio under Subtitles. The film already shows its
captions in the picture, so viewers who switch YouTube's on will see both.

## The richer upload edition

`EP006_film_1440p_upload.mp4` (1.90 GB) keeps more of the paper texture and is the better source for YouTube, but it is too large
to send here as one file. It is backed up whole in the private renders repository. On a computer:

    python3 tools/vault.py restore ep006-housing/redevelopment/finalD/upload_1440p/EP006_film_1440p_upload.mp4 EP006_film_1440p_upload.mp4

SHA-256: `a7982a1f6525b274fe13230437604547106dac786cfe3b758ca63c2becfa84b2`

If the single file ever fails to download, `tools/upload_edition.py --parts` cuts the edition into pieces under 90 MB. In Termux (a free
app) `cat EP006_film_1440p_upload.mp4.part* > EP006_film_1440p_upload.mp4` joins them again.

## The full-quality master

6.84 GB with lossless sound, 18 segments in the private renders repository, too large for a phone. On a computer, restore them
and run `join_master.sh` (`FILM_STATUS.md`).
