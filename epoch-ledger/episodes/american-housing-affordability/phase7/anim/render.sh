#!/usr/bin/env bash
# Render a test's frame range in 150-frame chunks (resumable: finished chunks are kept), then join by stream copy.
#   ./render.sh TEST F0 F1        → projects/american-housing-affordability/phase7/renders/TEST/{c_*.mp4, TEST_video.mp4}
set -euo pipefail
T=$1; F0=$2; F1=$3; HERE=$(cd "$(dirname "$0")" && pwd)
OUT=/home/user/OpenMontage/projects/american-housing-affordability/phase7/renders/$T; mkdir -p "$OUT"
: > "$OUT/list.txt"
for ((a=F0; a<F1; a+=150)); do b=$((a+150 < F1 ? a+150 : F1)); c=$(printf "%s/c_%05d_%05d.mp4" "$OUT" $a $b)
  if [ ! -s "$c" ]; then node "$HERE/rec.mjs" "$T" $a $b "$c.part.mp4" > "$c.log" 2>&1 && mv "$c.part.mp4" "$c"; fi
  echo "file '$c'" >> "$OUT/list.txt"; done
ffmpeg -y -loglevel error -f concat -safe 0 -i "$OUT/list.txt" -c copy -movflags +faststart "$OUT/${T}_video.mp4"
echo "joined $OUT/${T}_video.mp4"
