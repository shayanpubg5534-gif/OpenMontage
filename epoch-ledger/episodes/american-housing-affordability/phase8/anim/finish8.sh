#!/usr/bin/env bash
# Phase 8: join an act's segments in order (each module's 150-frame chunks, plus the trimmed T7 kept from Phase 7B) by
# stream copy, check the frame count, mux the act mix (AAC 48 kHz), run motion and mobile QC (qc8.py) and loudness.
#   ./finish8.sh ACT1
set -euo pipefail
A=$1; HERE=$(cd "$(dirname "$0")" && pwd); P=/home/user/OpenMontage/projects/american-housing-affordability/phase8
R=$P/renders; Q=$P/qc/$A; mkdir -p "$Q" "$R/$A"; L=$R/$A/list.txt; : > "$L"
SEGS=$(python3 -c "import importlib.util as u;s=u.spec_from_file_location('s','$HERE/sfx8.py');m=u.module_from_spec(s);s.loader.exec_module(m);[print(*x) for x in m.ACTS['$A']]")
N=0
while read -r T F0 F1; do
  if [ "$T" = T7 ]; then c=$(printf "%s/T7/T7_%05d_%05d.mp4" "$R" $F0 $F1); [ -s "$c" ] || { echo "missing $c"; exit 3; }; echo "file '$c'" >> "$L"; continue; fi
  for ((a=F0; a<F1; a+=150)); do b=$((a+150 < F1 ? a+150 : F1)); c=$(printf "%s/%s/c_%05d_%05d.mp4" "$R" $T $a $b)
    [ -s "$c" ] || { echo "missing chunk $T $a"; N=1; continue; }; echo "file '$c'" >> "$L"; done
done <<< "$SEGS"
[ $N = 0 ] || exit 3
ffmpeg -y -loglevel error -f concat -safe 0 -i "$L" -c copy -movflags +faststart "$R/$A/${A}_video.mp4"
NF=$(ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 "$R/$A/${A}_video.mp4"); echo "frames $NF"
ffmpeg -y -v error -i "$R/$A/${A}_video.mp4" -i "$P/audio/${A}_mix.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -ar 48000 -shortest -movflags +faststart "$R/$A/${A}_review.mp4"
ffprobe -v error -show_entries format=duration:stream=codec_name,width,height,r_frame_rate,nb_frames,sample_rate -of compact "$R/$A/${A}_review.mp4" > "$Q/probe.txt"; echo "frames_counted=$NF" >> "$Q/probe.txt"
python3 "$HERE/qc8.py" "$A" "$R/$A/${A}_review.mp4" --strips "$Q/strips" --mobile "$Q/mobile" > "$Q/motion.json"
ffmpeg -hide_banner -nostats -i "$R/$A/${A}_review.mp4" -map 0:a -af ebur128=peak=true -f null - 2>&1 | sed -n '/Summary/,$p' > "$Q/loudness.txt"
echo "finished $A"
