#!/usr/bin/env bash
# Render the Phase 3D (V4) thumbnails: 2560x1440 PNG masters + 1280x720 JPGs (needs the repo served on :8765).
#   (cd <repo root> && python3 -m http.server 8765 --bind 127.0.0.1 &) ; bash render_v4.sh
set -euo pipefail
cd "$(dirname "$0")/.."
U=http://127.0.0.1:8765/epoch-ledger/episodes/american-housing-affordability/packaging/v4/page.html
mkdir -p previews/v4
for k in "a:thumb_A_out_of_reach" "b:thumb_B_a_luxury_now" "c:thumb_C_how_many_years"; do
  s=${k%%:*}; n=${k#*:}
  node v4/shot.mjs "$U?s=$s" "previews/v4/${n}_2560x1440.png" 1.3333334
  python3 -c "from PIL import Image; Image.open('previews/v4/${n}_2560x1440.png').convert('RGB').resize((1280,720), Image.LANCZOS).save('previews/v4/${n}_1280x720.jpg', quality=92)"
done
