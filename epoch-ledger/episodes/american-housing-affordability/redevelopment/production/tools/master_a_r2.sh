#!/bin/bash
# Section A r2, the captioned 1440p master, after the review copy was built straight from the chunks
# (assemble_a.py review-direct and review-audio). Checks every chunk against its verified backup, records memory and
# storage, assembles the master with the r2 mix (sound_r2b), verifies master and review copy, runs the motion audit and
# loudness of the master, backs the master up in parts (vault.py put-big) and downloads it back in full to check it
# (tools/restore_check.py). Logs to /dev/shm/w/master_a_r2.log; stops on any failure.
#
# It refuses to start while a master is on disk: the 13.35 GiB memory limit (which counts /dev/shm) cannot hold the
# first r2 master, assembled before the final check of Dec 20, and its replacement at once. The first one is removed
# only with the user's approval.
#
#     nohup setsid bash tools/master_a_r2.sh > /dev/shm/w/master_a_r2.out 2>&1 < /dev/null &
set -euo pipefail
HERE=$(cd "$(dirname "$0")/.." && pwd)
cd "$HERE"
export LD_LIBRARY_PATH=/home/user/el_lab/showcase_lib/eglshim PYTHONPATH=/home/user/el_lab/showcase_lib TMPDIR=/dev/shm/w/tmp
export SECTION_A_REV=r2
LOG=/dev/shm/w/master_a_r2.log
OUT=$(python3 -c "import section_a; print(section_a.OUT)")
MASTER="$OUT/EP006_sectionA_r2_1440p_master.mkv"
REL=ep006-housing/redevelopment/finalA/1440p_r2/EP006_sectionA_r2_1440p_master.mkv
Q=$HERE/qc
mkdir -p /dev/shm/w/qc_a_r2
say() { echo "$(date -u +%H:%M:%S)  $*" | tee -a "$LOG"; }

if [ -e "$MASTER" ]; then
  say "a master is already on disk ($MASTER): stopped, nothing changed"
  exit 1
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

say "captioned 1440p r2 master (sound_r2b mix); assemble_a.py stops before starting if the headroom is short"
python3 assemble_a.py captioned 2>&1 | tee -a "$LOG"
say "resources after the master:"; resources | tee -a "$LOG" | tee "$Q/resources_after_master_r2.txt"

say "verify master and review copy"
python3 assemble_a.py verify 2>&1 | tee -a "$LOG"

say "motion audit and loudness of the r2 master"
python3 ../pilot/qc.py "$MASTER" /dev/shm/w/qc_a_r2 --sheet-every 4 > /dev/shm/w/qc_a_r2/master_qc.out 2>&1
tail -60 /dev/shm/w/qc_a_r2/master_qc.out >> "$LOG"
cp /dev/shm/w/qc_a_r2/EP006_sectionA_r2_1440p_master_qc.json "$Q/"

say "back up the master in parts"
python3 tools/vault.py put-big "$MASTER" "$REL" -m "EP006 Section A r2: captioned 1440p master (native 2560x1440, 30 fps, sound_r2b mix)" \
  --meta '{"note": "r2 master after the final check: chunks 25 and 39 rendered again (1440p_r2/chunks_fix), mix sound_r2b"}' 2>&1 | tail -5 | tee -a "$LOG"

say "restore check (download every part, SHA-256 against the manifest and the local master)"
nice -n 10 python3 tools/restore_check.py "$REL" "$MASTER" 2>&1 | tee "$Q/master_restore_check_r2.txt" | tail -2 | tee -a "$LOG"
say "FINISHED"
