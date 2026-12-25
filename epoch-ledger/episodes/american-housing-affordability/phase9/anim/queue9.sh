#!/usr/bin/env bash
# Act 2 (Phase 9) detached chunk queue: phase8/anim/queue.sh (locked, unchanged) with rec9.mjs and the phase9 render
# folder. N workers share the modules' 150-frame chunks; a worker claims a chunk with an atomic mkdir lock; finished
# chunks are skipped, so it is resumable. RDIR overrides the render folder (the low-resolution check uses SCALE=0.5 and
# its own folder).
#   setsid nohup ./queue9.sh WORKER_ID > log 2>&1 &        (JOBS="MODULE f0 f1" lines; default: all of Act 2)
set -uo pipefail
W=$1; HERE=$(cd "$(dirname "$0")" && pwd)
R=${RDIR:-/home/user/OpenMontage/projects/american-housing-affordability/phase9/renders}
JOBS=${JOBS:-"REL 6617 8239
MONTH 8239 9863
REC 9863 10212
WALK 10212 14148
FIELD 14148 16512"}
while read -r T F0 F1; do [ -z "$T" ] && continue; OUT=$R/$T; mkdir -p "$OUT/.lock"
  for ((a=F0; a<F1; a+=150)); do b=$((a+150 < F1 ? a+150 : F1)); c=$(printf "%s/c_%05d_%05d.mp4" "$OUT" $a $b)
    [ -s "$c" ] && continue
    mkdir "$OUT/.lock/$a" 2>/dev/null || continue
    echo "w$W $(date +%T) start $T $a-$b"
    if node "$HERE/rec9.mjs" "$T" $a $b "$c.part.mp4" > "$c.log" 2>&1; then mv "$c.part.mp4" "$c"; echo "w$W $(date +%T) done $T $a-$b"
    else echo "w$W $(date +%T) FAIL $T $a-$b"; rmdir "$OUT/.lock/$a"; fi
  done; done <<< "$JOBS"
echo "w$W $(date +%T) idle"
