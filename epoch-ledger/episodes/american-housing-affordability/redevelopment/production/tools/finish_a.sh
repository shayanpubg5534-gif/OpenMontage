#!/bin/bash
# Section A, after the 1440p render: wait for the dispatcher to finish, confirm all 56 chunks are verified in the vault,
# record memory and storage separately, then assemble the captioned 1440p master, the 1080p review copy, verify the
# master's native resolution, and run the motion audit, loudness checks and review images. Each step logs to
# /dev/shm/w/finish_a.log and stops the script on failure. Backups of the outputs are made afterwards with vault.py.
#
#     nohup setsid bash tools/finish_a.sh [DISPATCHER_PID] > /dev/shm/w/finish_a.out 2>&1 < /dev/null &
set -euo pipefail
HERE=$(cd "$(dirname "$0")/.." && pwd)
cd "$HERE"
export LD_LIBRARY_PATH=/home/user/el_lab/showcase_lib/eglshim PYTHONPATH=/home/user/el_lab/showcase_lib TMPDIR=/dev/shm/w/tmp
LOG=/dev/shm/w/finish_a.log
OUT=$(python3 -c "import section_a; print(section_a.OUT)")
Q=$HERE/qc
say() { echo "$(date -u +%H:%M:%S)  $*" | tee -a "$LOG"; }

if [ -n "${1:-}" ]; then
  say "waiting for the render dispatcher (pid $1) to finish"
  while kill -0 "$1" 2>/dev/null; do sleep 30; done
fi
n=$(python3 tools/vault.py status ep006-housing/redevelopment/finalA/1440p/chunks/ | awk '$4 != "None"' | wc -l)
say "chunks verified in the vault: $n of 56"
[ "$n" -eq 56 ] || { say "STOP: not every chunk is verified"; exit 1; }

resources() {   # memory (cgroup) and storage, reported separately
  CG=/sys/fs/cgroup/memory$(grep memory /proc/self/cgroup | cut -d: -f3)
  python3 - "$CG" <<'EOF'
import sys, os, shutil
cg = sys.argv[1]
G = 1 << 30
lim = int(open(cg + '/memory.limit_in_bytes').read())
st = dict(l.split() for l in open(cg + '/memory.stat'))
rss, shm = int(st['total_rss']), int(st['total_shmem'])
print('memory (cgroup v1): limit %.2f GiB, process RSS %.2f GiB, shmem (files in /dev/shm) %.2f GiB, headroom %.2f GiB' % (lim / G, rss / G, shm / G, (lim - rss - shm) / G))
for p in ('/dev/shm', '/'):
    u = shutil.disk_usage(p)
    print('storage %-8s size %.1f GiB, used %.1f GiB, free %.1f GiB' % (p, u.total / G, u.used / G, u.free / G))
EOF
}
say "resources before assembly:"; resources | tee -a "$LOG" | tee "$Q/resources_before_assembly.txt"

say "captioned 1440p master"
python3 assemble_a.py captioned 2>&1 | tee -a "$LOG"
say "resources after the master:"; resources | tee -a "$LOG" | tee "$Q/resources_after_master.txt"

say "1080p review copy (two-pass, 2850 kbps)"
python3 assemble_a.py review 2850 2>&1 | tee -a "$LOG"

say "verify"
python3 assemble_a.py verify 2>&1 | tee -a "$LOG"

say "motion audit and loudness of the master"
mkdir -p /dev/shm/w/qc_a
python3 ../pilot/qc.py "$OUT/EP006_sectionA_1440p_master.mkv" /dev/shm/w/qc_a --sheet-every 4 > /dev/shm/w/qc_a/master_qc.out 2>&1
tail -60 /dev/shm/w/qc_a/master_qc.out >> "$LOG"
say "loudness of the review copy (AAC as exported)"
python3 ../pilot/qc.py "$OUT/EP006_sectionA_review_1080p.mp4" /dev/shm/w/qc_a --sheet-every 4 > /dev/shm/w/qc_a/review_qc.out 2>&1
tail -60 /dev/shm/w/qc_a/review_qc.out >> "$LOG"
cp /dev/shm/w/qc_a/*_qc.json "$Q/"

say "contact sheet and phone strips from the review copy"
python3 tools/strips_a.py "$OUT/EP006_sectionA_review_1080p.mp4" "$OUT/qc" 2>&1 | tee -a "$LOG"

say "native 1440p frames from the master"
for t in 15.0 98.6 129.0 191.5; do
  ffmpeg -v error -y -ss $t -i "$OUT/EP006_sectionA_1440p_master.mkv" -frames:v 1 -q:v 2 "$OUT/qc/EP006_sectionA_native1440_t${t}.jpg"
done
ls -la "$OUT" "$OUT/qc" | tee -a "$LOG"
say "FINISHED"
