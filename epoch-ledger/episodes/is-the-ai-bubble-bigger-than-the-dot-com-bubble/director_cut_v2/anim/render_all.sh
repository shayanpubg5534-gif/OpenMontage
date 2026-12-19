#!/usr/bin/env bash
# Render every Sequence A shot as ≤150-frame chunks, 4 at a time. Resumable: finished chunks are skipped.
#   bash render_all.sh OUT_DIR [shot …]
set -u
HERE=$(cd "$(dirname "$0")" && pwd); OUT=$(cd "$1" 2>/dev/null && pwd || (mkdir -p "$1" && cd "$1" && pwd)); shift
mkdir -p "$OUT/pages" "$OUT/chunks" "$OUT/logs"
python3 "$HERE/anim.py" pages "$OUT/pages" >/dev/null
python3 -c "
import sys; sys.path.insert(0, '$HERE'); import anim
for s in (sys.argv[1:] or list(anim.SHOT_F)):
    a, b = anim.SHOT_F[s]
    for f in range(a, b, 150): print(s, f, min(b, f + 150))
" "$@" > "$OUT/jobs.txt"
job() { local s=$1 a=$2 b=$3 o="$OUT/chunks/$1_$2_$3.mp4"; [ -s "$o" ] && return 0
  if node "$HERE/rec.mjs" "$OUT/pages/$s.html" "$a" "$b" "$OUT/chunks/tmp_$s_$a.mp4" > "$OUT/logs/${s}_$a.log" 2>&1; then mv "$OUT/chunks/tmp_$s_$a.mp4" "$o"; else echo "FAILED $s $a" >> "$OUT/logs/FAILED"; fi; }
export -f job; export OUT HERE
xargs -P 4 -L 1 bash -c 'job "$@"' _ < "$OUT/jobs.txt"
echo ALL_DONE
