# EP006 on an Android phone

## The complete film, one file

`EP006_film_1440p_single_410MB.mp4` (410.0 MB, 2560 x 1440, 30 fps, sound and captions in the picture) is the whole film. Tap it in the
conversation, choose download, and open it from the Download folder in the gallery or VLC. It can be uploaded to YouTube as
it is. Nothing has to be joined.

SHA-256: `228bac18061e1b4559a0b7e33ff446c0304f8df29f04015155b7242d8c6a3652`

## Smaller parts for a quick look

Six 1080p parts, each a video of its own: `EP006_review_1080p_a.mp4` (opening and Chapter 1), then `_c2` to `_c6`.

## Captions

`EP006_captions.srt` and `EP006_captions.vtt`: upload one of them in YouTube Studio under Subtitles. The film already shows its
captions in the picture, so viewers who switch YouTube's on will see both.

## The richer upload edition

`EP006_film_1440p_upload.mp4` (1.90 GB) keeps more of the paper texture and is the better source for YouTube, but it is too large
to send here as one file. It is backed up whole in the private renders repository. On a computer:

    python3 tools/vault.py restore ep006-housing/redevelopment/finalC/upload_1440p_b/EP006_film_1440p_upload.mp4 EP006_film_1440p_upload.mp4

SHA-256: `474077c34628911fa3453e4dcc70a7cf05e2401f21bb48b53a8eada9bae1a797`

If the single file ever fails to download, `tools/upload_edition.py --parts` cuts the edition into pieces under 90 MB. In Termux (a free
app) `cat EP006_film_1440p_upload.mp4.part* > EP006_film_1440p_upload.mp4` joins them again.

## The full-quality master

6.85 GB with lossless sound, 18 segments in the private renders repository, too large for a phone. On a computer, restore them
and run `join_master.sh` (`FILM_STATUS.md`).
