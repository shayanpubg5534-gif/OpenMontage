#!/usr/bin/env bash
# Detached chunk queue: N workers share every test's 150-frame chunks (same chunk names as render.sh).
# A worker claims a chunk with an atomic mkdir lock; finished chunks are skipped, so it is resumable.
#   setsid nohup ./queue.sh WORKER_ID > log 2>&1 &      then ./render.sh TEST F0 F1 joins (all chunks exist → join only)
set -uo pipefail
W=$1; HERE=$(cd "$(dirname "$0")" && pwd); R=/home/user/OpenMontage/projects/american-housing-affordability/phase7/renders
JOBS="T1 0 1428
T5 28176 29108
T4 19725 20514
T7 5100 6092
T2 10495 11111
T3 14133 15823"
while read -r T F0 F1; do OUT=$R/$T; mkdir -p "$OUT/.lock"
  for ((a=F0; a<F1; a+=150)); do b=$((a+150 < F1 ? a+150 : F1)); c=$(printf "%s/c_%05d_%05d.mp4" "$OUT" $a $b)
    [ -s "$c" ] && continue
    mkdir "$OUT/.lock/$a" 2>/dev/null || continue
    echo "w$W $(date +%T) start $T $a-$b"
    if node "$HERE/rec.mjs" "$T" $a $b "$c.part.mp4" > "$c.log" 2>&1; then mv "$c.part.mp4" "$c"; echo "w$W $(date +%T) done $T $a-$b"
    else echo "w$W $(date +%T) FAIL $T $a-$b"; rmdir "$OUT/.lock/$a"; fi
  done; done <<< "$JOBS"
echo "w$W $(date +%T) idle"
