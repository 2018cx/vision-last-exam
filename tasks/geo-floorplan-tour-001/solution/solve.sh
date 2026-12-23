#!/usr/bin/env bash
set -euo pipefail
mkdir -p "${VLE_WORKSPACE_DIR:-/workspace}"

cat <<'EOF' > ${VLE_WORKSPACE_DIR:-/workspace}/answer.json
{
  "matches": {
    "walk_01.mp4": "plan_08.png",
    "walk_02.mp4": "plan_05.png",
    "walk_03.mp4": "plan_10.png",
    "walk_04.mp4": "plan_04.png",
    "walk_05.mp4": "plan_11.png",
    "walk_06.mp4": "plan_12.png",
    "walk_07.mp4": "plan_06.png",
    "walk_08.mp4": "plan_07.png"
  }
}
EOF
