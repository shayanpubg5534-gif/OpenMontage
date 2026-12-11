#!/usr/bin/env bash
# Phase 7B detached chunk queue (same contract as phase7/anim/queue.sh): N workers share the hybrid tests' 150-frame
# chunks; a worker claims a chunk with an atomic mkdir lock; finished chunks are skipped, so it is resumable.
#   setsid nohup ./queue.sh WORKER_ID > log 2>&1 &      then ./finish.sh TEST F0 F1
set -uo pipefail
W=$1; HERE=$(cd "$(dirname "$0")" && pwd); R=/home/user/OpenMontage/projects/american-housing-affordability/phase7b/renders
JOBS="T1 0 1428
T7 5100 6092
T4 19725 20514"
while read -r T F0 F1; do OUT=$R/$T; mkdir -p "$OUT/.lock"
  for ((a=F0; a<F1; a+=150)); do b=$((a+150 < F1 ? a+150 : F1)); c=$(printf "%s/c_%05d_%05d.mp4" "$OUT" $a $b)
    [ -s "$c" ] && continue
    mkdir "$OUT/.lock/$a" 2>/dev/null || continue
    echo "w$W $(date +%T) start $T $a-$b"
    if node "$HERE/rec.mjs" "$T" $a $b "$c.part.mp4" > "$c.log" 2>&1; then mv "$c.part.mp4" "$c"; echo "w$W $(date +%T) done $T $a-$b"
    else echo "w$W $(date +%T) FAIL $T $a-$b"; rmdir "$OUT/.lock/$a"; fi
  done; done <<< "$JOBS"
echo "w$W $(date +%T) idle"
