#!/bin/bash
# Rebuild the light-table production tools in a fresh cloud session.
# Safe to run more than once: it skips anything already present. Installs only free packages (PyPI, apt).
#
#   bash setup_fresh_session.sh            Skia (paper theater, table shots), numpy/Pillow/soundfile, caption font
#   bash setup_fresh_session.sh --blender  also Blender bpy 4.2 for path-traced paper (about 330 MB; not needed
#                                          for the opening)
#
# Recorded from the original install (December 2026). If a step fails, fix it here and commit the fix.
set -e
HERE=$(cd "$(dirname "$0")" && pwd)
LIB=/home/user/el_lab/showcase_lib
mkdir -p "$LIB/eglshim"

python3 -c "import numpy, PIL, soundfile" 2>/dev/null || python3 -m pip install -q numpy pillow soundfile

# skia-python 144.1 into its own folder; its runtime needs numpy only (pybind11 is a build dependency)
[ -d "$LIB/skia_python-144.1.dist-info" ] || python3 -m pip install -q --no-deps --target "$LIB" skia-python==144.1

# Skia's wheel links libEGL; this container has no GPU stack, so a three-function stub satisfies the loader
[ -f "$LIB/eglshim/libEGL.so.1" ] || gcc -shared -fPIC -o "$LIB/eglshim/libEGL.so.1" "$HERE/egl_stub.c"
LD_LIBRARY_PATH=$LIB/eglshim PYTHONPATH=$LIB python3 -c "import skia; print('skia-python', skia.__version__)"

# caption font (SIL OFL 1.1)
if [ ! -f /usr/share/fonts/opentype/inter/Inter-Bold.otf ]; then
  apt-get update -q && apt-get install -y -q fonts-inter
fi

if [ "$1" = "--blender" ]; then
  VENV=/home/user/el_lab/venv
  [ -x "$VENV/bin/python" ] || uv venv --python 3.11 "$VENV"
  "$VENV/bin/python" -c "import bpy" 2>/dev/null || uv pip install --python "$VENV/bin/python" bpy==4.2.23
  "$VENV/bin/python" -c "import bpy; print('bpy', bpy.app.version_string)"
fi
echo "tools ready"
