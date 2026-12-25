#!/usr/bin/env bash
# r.sh <frame> [scale] [outdir]: render one key frame (needs the repo root served on :8765)
U=http://127.0.0.1:8765/epoch-ledger/episodes/american-housing-affordability/phase6b/keyframes/page.html
node "$(dirname "$0")/shot.mjs" "$U?s=$1" "${3:-/tmp/claude-0/-home-user-OpenMontage/92250858-2334-5f2c-a5f5-e0f89b5b6510/scratchpad/kf6b}/$1.png" "${2:-0.5}"
