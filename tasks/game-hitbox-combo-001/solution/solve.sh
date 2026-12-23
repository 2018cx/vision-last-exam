#!/usr/bin/env bash
set -euo pipefail
mkdir -p "${VLE_WORKSPACE_DIR:-/workspace}"

cat <<'EOF' > ${VLE_WORKSPACE_DIR:-/workspace}/answer.json
{
  "matches": {
    "combo_01": "R12",
    "combo_02": "R03",
    "combo_03": "R11",
    "combo_04": "R02",
    "combo_05": "R01",
    "combo_06": "R05",
    "combo_07": "R06",
    "combo_08": "R10"
  }
}
EOF
