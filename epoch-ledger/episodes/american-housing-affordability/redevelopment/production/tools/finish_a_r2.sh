#!/bin/bash
# Section A r2, after its changed chunks are rendered and backed up (finalA/1440p_r2/chunks) and the unchanged ones are
# restored from r1's backups (finalA/1440p/chunks): check every chunk against its verified backup, record memory and
# storage, assemble the captioned r2 master with the r2 mix, the r2 review copy, verify, run the motion audit and
# loudness checks, the number-sync audit, and make the review images. Nothing of r1 is overwritten: every output has
# r2 in its name (assemble_a.py with SECTION_A_REV=r2). Logs to /dev/shm/w/finish_a_r2.log; stops on any failure.
#
# Used for the first r2 assembly (Dec 20, 06:37 to 07:43 UTC). After the final check the review copy is built with
# assemble_a.py review-direct and review-audio, and the master with tools/master_a_r2.sh.
#
#     nohup setsid bash tools/finish_a_r2.sh [DISPATCHER_PID] > /dev/shm/w/finish_a_r2.out 2>&1 < /dev/null &
set -euo pipefail
HERE=$(cd "$(dirname "$0")/.." && pwd)
cd "$HERE"
export LD_LIBRARY_PATH=/home/user/el_lab/showcase_lib/eglshim PYTHONPATH=/home/user/el_lab/showcase_lib TMPDIR=/dev/shm/w/tmp
export SECTION_A_REV=r2
LOG=/dev/shm/w/finish_a_r2.log
OUT=$(python3 -c "import section_a; print(section_a.OUT)")
Q=$HERE/qc
QO=$OUT/qc_r2
mkdir -p "$QO" /dev/shm/w/qc_a_r2
say() { echo "$(date -u +%H:%M:%S)  $*" | tee -a "$LOG"; }

if [ -n "${1:-}" ]; then
  say "waiting for the render dispatcher (pid $1) to finish"
  while kill -0 "$1" 2>/dev/null; do sleep 30; done
fi
say "every chunk against its verified backup"
python3 tools/chunks_r2.py check 2>&1 | tail -3 | tee -a "$LOG"

resources() {   # memory (cgroup) and storage, reported separately
  CG=/sys/fs/cgroup/memory$(grep memory /proc/self/cgroup | cut -d: -f3)
  python3 - "$CG" <<'PY'
import sys, shutil
cg = sys.argv[1]
G = 1 << 30
lim = int(open(cg + '/memory.limit_in_bytes').read())
st = dict(l.split() for l in open(cg + '/memory.stat'))
rss, shm = int(st['total_rss']), int(st['total_shmem'])
print('memory (cgroup v1): limit %.2f GiB, process RSS %.2f GiB, shmem (files in /dev/shm) %.2f GiB, headroom %.2f GiB' % (lim / G, rss / G, shm / G, (lim - rss - shm) / G))
for p in ('/dev/shm', '/'):
    u = shutil.disk_usage(p)
    print('storage %-8s size %.1f GiB, used %.1f GiB, free %.1f GiB' % (p, u.total / G, u.used / G, u.free / G))
PY
}
say "resources before assembly:"; resources | tee -a "$LOG" | tee "$Q/resources_before_assembly_r2.txt"

say "captioned 1440p r2 master (r2 mix)"
python3 assemble_a.py captioned 2>&1 | tee -a "$LOG"
say "resources after the master:"; resources | tee -a "$LOG" | tee "$Q/resources_after_master_r2.txt"

say "1080p r2 review copy (two-pass, 2850 kbps)"
python3 assemble_a.py review 2850 2>&1 | tee -a "$LOG"

say "verify"
python3 assemble_a.py verify 2>&1 | tee -a "$LOG"

say "motion audit and loudness of the r2 master"
python3 ../pilot/qc.py "$OUT/EP006_sectionA_r2_1440p_master.mkv" /dev/shm/w/qc_a_r2 --sheet-every 4 > /dev/shm/w/qc_a_r2/master_qc.out 2>&1
tail -60 /dev/shm/w/qc_a_r2/master_qc.out >> "$LOG"
say "loudness of the r2 review copy (AAC as exported)"
python3 ../pilot/qc.py "$OUT/EP006_sectionA_r2_review_1080p.mp4" /dev/shm/w/qc_a_r2 --sheet-every 4 > /dev/shm/w/qc_a_r2/review_qc.out 2>&1
tail -60 /dev/shm/w/qc_a_r2/review_qc.out >> "$LOG"
cp /dev/shm/w/qc_a_r2/*_qc.json "$Q/"

say "number-sync audit"
python3 tools/flip_sync_a.py "$Q/flip_sync_a_r2.txt" 2>&1 | tail -5 | tee -a "$LOG"

say "contact sheet, changes sheet and phone strips from the r2 review copy"
python3 tools/strips_a.py "$OUT/EP006_sectionA_r2_review_1080p.mp4" "$QO" r2 2>&1 | tee -a "$LOG"

say "native 1440p frames from the r2 master"
for t in 11.6 15.6 55.4 101.5 108.0 133.4 151.0 158.0 160.0 182.9 214.9; do
  ffmpeg -v error -y -ss $t -i "$OUT/EP006_sectionA_r2_1440p_master.mkv" -frames:v 1 -q:v 2 "$QO/EP006_sectionA_r2_native1440_t${t}.jpg"
done
ls -la "$OUT" "$QO" | tee -a "$LOG"
say "FINISHED"
