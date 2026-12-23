#!/usr/bin/env bash
set -euo pipefail
mkdir -p "${VLE_WORKSPACE_DIR:-/workspace}"

cat <<'EOF' > ${VLE_WORKSPACE_DIR:-/workspace}/answer.json
{
  "clips": {
    "clip_01": "Q",
    "clip_02": "K",
    "clip_03": "Q",
    "clip_04": "Y",
    "clip_05": "K",
    "clip_06": "R",
    "clip_07": "F",
    "clip_08": "L",
    "clip_09": "R",
    "clip_10": "C",
    "clip_11": "Y",
    "clip_12": "C"
  }
}
EOF
