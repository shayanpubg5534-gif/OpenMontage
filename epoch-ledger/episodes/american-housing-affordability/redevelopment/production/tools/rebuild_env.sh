#!/bin/bash
# rebuild_env.sh: the working environment after a restart, all in /dev/shm (the root disk is full).
#   1. clone the code:  git clone --filter=blob:none --no-checkout --single-branch -b BRANCH URL /dev/shm/w/code
#      git config gc.auto 0; git sparse-checkout set epoch-ledger skills/creative; git checkout BRANCH
#   2. bash tools/rebuild_env.sh            (about 2 minutes; prints SETUP DONE)
#   3. source /dev/shm/w/tmp/env.sh         (drawing; unset LD_LIBRARY_PATH before ffmpeg)
#      sound tools: PYTHONPATH=/dev/shm/pylib, LD_LIBRARY_PATH unset
# Drawing needs /home/user/el_lab/showcase_lib (skia); if that is gone: pip install --target there skia-python pillow numpy.
set -u
mkdir -p /dev/shm/w/{tmp,insp,film,r2/out,r2/pic,snd2,x} /dev/shm/apt/{lists/partial,cache/archives/partial,debs,root}
PROD=$(cd "$(dirname "$0")/.." && pwd)
cat > /dev/shm/w/tmp/env.sh <<X
export LD_LIBRARY_PATH=/home/user/el_lab/showcase_lib/eglshim PYTHONPATH=/home/user/el_lab/showcase_lib TMPDIR=/dev/shm/w/tmp VAULT_TMP=/dev/shm/w/tmp OMP_NUM_THREADS=1
cd $PROD
X
export TMPDIR=/dev/shm/w/tmp
pip install -q --no-cache-dir --target /dev/shm/pylib mido pyloudnorm scipy soundfile numpy pillow 2>&1 | tail -2
O="-o Dir::State::Lists=/dev/shm/apt/lists -o Dir::Cache=/dev/shm/apt/cache -o Debug::NoLocking=1"
if [ "${1:-}" = "score" ]; then     # only when the score has to be played again
  apt-get $O update 2>&1 | tail -2
  cd /dev/shm/apt/debs && apt-get $O download fluidsynth libfluidsynth3 libinstpatch-1.0-2 libpipewire-0.3-0t64 libspa-0.2-modules musescore-general-soundfont-lossless 2>&1 | tail -2
  for d in *.deb; do dpkg -x "$d" /dev/shm/apt/root; done
fi
ls -d /home/user/el_lab/showcase_lib /home/user/OpenMontage/projects/american-housing-affordability/phase7/hyperframes_r52/narration.wav
echo SETUP DONE
