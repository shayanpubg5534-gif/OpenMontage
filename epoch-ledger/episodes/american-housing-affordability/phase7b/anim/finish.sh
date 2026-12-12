#!/usr/bin/env bash
# Phase 7B: after a test's chunks exist, join them by stream copy, mux the 7B mix (AAC 48 kHz), run the Phase 7 motion
# and mobile QC (../../phase7/anim/qc.py, read-only) and measure loudness.
#   ./finish.sh TEST F0 F1
set -euo pipefail
T=$1; F0=$2; F1=$3; HERE=$(cd "$(dirname "$0")" && pwd)
P=/home/user/OpenMontage/projects/american-housing-affordability/phase7b; R=$P/renders/$T; Q=$P/qc/$T; mkdir -p "$Q"
: > "$R/list.txt"
for ((a=F0; a<F1; a+=150)); do b=$((a+150 < F1 ? a+150 : F1)); c=$(printf "%s/c_%05d_%05d.mp4" "$R" $a $b)
  [ -s "$c" ] || { echo "missing chunk $a"; exit 3; }; echo "file '$c'" >> "$R/list.txt"; done
ffmpeg -y -loglevel error -f concat -safe 0 -i "$R/list.txt" -c copy -movflags +faststart "$R/${T}_video.mp4"
ffmpeg -y -v error -i "$R/${T}_video.mp4" -i "$P/audio/${T}_mix.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -ar 48000 -movflags +faststart "$R/${T}_7B_final.mp4"
ffprobe -v error -show_entries format=duration:stream=codec_name,width,height,r_frame_rate,nb_frames,sample_rate -of compact "$R/${T}_7B_final.mp4" > "$Q/probe.txt"
python3 "$HERE/../../phase7/anim/qc.py" "$T" "$R/${T}_7B_final.mp4" --strips "$Q/strips" --mobile "$Q/mobile" > "$Q/motion.json"
ffmpeg -hide_banner -nostats -i "$R/${T}_7B_final.mp4" -map 0:a -af ebur128=peak=true -f null - 2>&1 | sed -n '/Summary/,$p' > "$Q/loudness.txt"
echo "finished $T"
