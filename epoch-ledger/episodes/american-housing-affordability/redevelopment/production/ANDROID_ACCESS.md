# EP006 on an Android phone

## Watch it

Open the six phone parts in order (each plays on its own, 1920 x 1080 with sound and burned-in captions):
`EP006_review_1080p_a.mp4` (opening and chapter 1), then `_c2` to `_c6`. For a player's own captions, keep
`EP006_captions.srt` beside the video (same name before the extension) or load it in VLC.

## Get one complete, continuous 1440p video (upload-ready)

The upload edition `EP006_film_1440p_upload.mp4` (2560 x 1440, 30 fps, the full film with sound) arrives as numbered
parts, `EP006_film_1440p_upload.mp4.part01`, `.part02` and so on, each under 90 MB. They are pieces of one file,
cut by size, so they join into the original byte for byte.

1. Download every part from this conversation into the phone's Download folder.
2. Install Termux (free, from F-Droid or Google Play) and open it.
3. Run these three commands. The first asks for storage permission once.

       termux-setup-storage
       cd ~/storage/downloads && cat EP006_film_1440p_upload.mp4.part* > EP006_film_1440p_upload.mp4
       sha256sum EP006_film_1440p_upload.mp4

4. The checksum printed must equal the `sha256` in `UPLOAD_EDITION.json` (and in the QC report). If it differs, a part
   is missing or incomplete: download that part again and repeat step 3.
5. The joined file plays in the phone's gallery and uploads as it is (YouTube, YouTube Studio or any other app).
   After checking it, the parts can be deleted from the phone.

## The full-quality master

The master (about 4.8 GB, x264 CRF 16, FLAC sound) is the archival original and too large for a phone. It is in the
private renders repository as 18 segments; on a computer, restore them and run `join_master.sh` (`FILM_STATUS.md`).
