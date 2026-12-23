#!/usr/bin/env bash
set -euo pipefail
mkdir -p "${VLE_WORKSPACE_DIR:-/workspace}"

cat <<'EOF' > ${VLE_WORKSPACE_DIR:-/workspace}/answer.json
{
  "mapping": {
    "photo_01": "P4",
    "photo_02": "P6",
    "photo_03": "P3",
    "photo_04": "P2",
    "photo_05": "P5",
    "photo_06": "P1"
  }
}
EOF
