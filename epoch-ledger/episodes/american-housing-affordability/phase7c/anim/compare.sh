#!/usr/bin/env bash
# Phase 7C vs Phase 7B: a side-by-side review clip (7B left, 7C right, 7C sound) and paired stills.
# The 7B T4 test ended at 683.8 s; for the extended 7C T4 the left side holds its last frame, labelled, to 720 s.
#   ./compare.sh TEST        (after ./finish.sh TEST ...)
set -euo pipefail
T=$1; HERE=$(cd "$(dirname "$0")" && pwd)
R=/home/user/OpenMontage/projects/american-housing-affordability
B=$R/phase7b/renders/$T/${T}_7B_final.mp4; C=$R/phase7c/renders/$T/${T}_7C_final.mp4
O=$R/phase7c/compare/$T; mkdir -p "$O"
F=/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf
lab(){ echo "drawtext=fontfile=$F:text='$1':fontsize=30:fontcolor=white@0.92:x=28:y=24:box=1:boxcolor=black@0.55:boxborderw=12"; }
DB=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$B"); DC=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$C")
PAD=$(python3 -c "print(max(0, $DC - $DB + .1))")
END="drawtext=fontfile=$F:text='7B test ended here':fontsize=34:fontcolor=white:x=(w-tw)/2:y=h-90:box=1:boxcolor=black@0.7:boxborderw=14:enable='gte(t,$DB)'"
ffmpeg -y -v error -i "$B" -i "$C" -filter_complex \
 "[0:v]scale=1280:720:flags=lanczos,tpad=stop_mode=clone:stop_duration=$PAD,$(lab 'Phase 7B'),$END[a];[1:v]scale=1280:720:flags=lanczos,$(lab 'Phase 7C')[b];[a][b]hstack=inputs=2:shortest=1[v]" \
 -map "[v]" -map 1:a -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart "$O/${T}_7B_vs_7C.mp4"
python3 "$HERE/pairs7c.py" "$B" "$C" "$O/${T}_pairs.jpg" "$T"
echo "compared $T"
