#!/usr/bin/env bash
# After a test's chunks exist: join (render.sh skips finished chunks), mux the mix (AAC 48 kHz), run QC + film pacing.
#   ./finish.sh TEST F0 F1
set -euo pipefail
T=$1; F0=$2; F1=$3; HERE=$(cd "$(dirname "$0")" && pwd)
P=/home/user/OpenMontage/projects/american-housing-affordability/phase7; R=$P/renders/$T; Q=$P/qc/$T; mkdir -p "$Q"
for ((a=F0; a<F1; a+=150)); do b=$((a+150 < F1 ? a+150 : F1)); [ -s "$(printf "%s/c_%05d_%05d.mp4" "$R" $a $b)" ] || { echo "missing chunk $a"; exit 3; }; done
"$HERE/render.sh" "$T" "$F0" "$F1"
ffmpeg -y -v error -i "$R/${T}_video.mp4" -i "$P/audio/${T}_mix.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -ar 48000 -movflags +faststart "$R/${T}_final.mp4"
ffprobe -v error -show_entries format=duration:stream=codec_name,width,height,r_frame_rate,nb_frames,sample_rate -of compact "$R/${T}_final.mp4" > "$Q/probe.txt"
python3 "$HERE/qc.py" "$T" "$R/${T}_final.mp4" --strips "$Q/strips" --mobile "$Q/mobile" > "$Q/motion.json"
cd /home/user/OpenMontage/epoch-ledger && python -m kit.pacing film "episodes/american-housing-affordability/phase7/anim/data/pacing/${T}_map.json" "$R/${T}_final.mp4" --out "$Q/film" > "$Q/film.txt" 2>&1 || true
ffmpeg -hide_banner -nostats -i "$R/${T}_final.mp4" -map 0:a -af ebur128=peak=true -f null - 2>&1 | sed -n '/Summary/,$p' > "$Q/loudness.txt"
echo "finished $T"
