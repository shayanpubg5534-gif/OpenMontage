# EP006 on an Android phone

Current files: December 25, 2026, evening (narration corrected at 12:56). They replace `EP006_film_1440p_final_Dec25.mp4`, which stays backed
up under `finalD/`.

## To watch: one file

`EP006_film_1440p_android.mp4` (410.0 MB, 2560 x 1440, 30 fps, captions in the picture). Tap it in the conversation, choose download, open it from the
Download folder. Nothing has to be joined. SHA-256 `31b26706484f9e3e9fd7a1ab66bf7d75b7c5c0f9f13910e81553bf929b54956d`

## To upload to YouTube: five parts

`EP006_film_1440p_upload.mp4` (1,899,036,873 bytes) keeps more of the paper texture. One attachment here may have 400 MiB, so it comes as `EP006_film_1440p_upload.mp4.001`
to `.005`, cuts of the file itself. `JOIN_ON_ANDROID.md` says how to join them, `EP006_film_1440p_upload_join.html` does it without typing. The joined file is
the original: SHA-256 `9ed9391354f0f503dd40e52e6a674e74fb1ae3ad6ef0402fb205eb08bd8ce830`

Why this way: a file placed in a conversation is not compressed again; messengers and photo apps may do so. Release downloads, a public
page or a cloud drive would each need a new permission or account. The pieces are not stored separately in the backup, which holds the film whole:

    python3 epoch-ledger/scripts/parts.py EP006_film_1440p_upload.mp4 OUTDIR        makes the same five pieces again

YouTube asks for a verified account before it accepts videos longer than 15 minutes. Upload as private or unlisted first, and watch it at 1440p
once processing has finished.

## Captions

`EP006_captions.srt` or `EP006_captions.vtt`: one of them goes into YouTube Studio under Subtitles. The film already shows its captions in the picture, so viewers
who switch YouTube's on see both.

## The full-quality master

6.84 GB with lossless sound, 18 segments in the private renders repository, too large for a phone. On a computer, restore them
and run `finalE/delivery/join_master.sh` (`FILM_STATUS.md`).
