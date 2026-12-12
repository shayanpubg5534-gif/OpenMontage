#!/usr/bin/env bash
# Phase 7B vs Phase 7: a side-by-side review clip (Phase 7 left, 7B right, 7B sound) and paired stills.
#   ./compare.sh TEST        (after ./finish.sh TEST ...)
set -euo pipefail
T=$1; HERE=$(cd "$(dirname "$0")" && pwd)
P7=/home/user/OpenMontage/projects/american-housing-affordability/phase7/renders/$T/${T}_final.mp4
P=/home/user/OpenMontage/projects/american-housing-affordability/phase7b; B=$P/renders/$T/${T}_7B_final.mp4
O=$P/compare/$T; mkdir -p "$O"
F=/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf
lab(){ echo "drawtext=fontfile=$F:text='$1':fontsize=30:fontcolor=white@0.92:x=28:y=24:box=1:boxcolor=black@0.55:boxborderw=12"; }
ffmpeg -y -v error -i "$P7" -i "$B" -filter_complex \
 "[0:v]scale=1280:720:flags=lanczos,$(lab 'Phase 7')[a];[1:v]scale=1280:720:flags=lanczos,$(lab 'Phase 7B')[b];[a][b]hstack=inputs=2[v]" \
 -map "[v]" -map 1:a -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart "$O/${T}_7_vs_7B.mp4"
python3 "$HERE/pairs.py" "$P7" "$B" "$O/${T}_pairs.jpg" "$T"
echo "compared $T"
