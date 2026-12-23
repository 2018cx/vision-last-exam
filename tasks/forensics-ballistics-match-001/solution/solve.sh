#!/usr/bin/env bash
set -euo pipefail
mkdir -p "${VLE_WORKSPACE_DIR:-/workspace}"

cat <<'EOF' > ${VLE_WORKSPACE_DIR:-/workspace}/answer.json
{
  "assignments": {
    "case_01": "firearm_D",
    "case_02": "firearm_A",
    "case_03": "firearm_B",
    "case_04": "firearm_A",
    "case_05": "firearm_D",
    "case_06": "firearm_C",
    "case_07": "firearm_B",
    "case_08": "firearm_A",
    "case_09": "firearm_D",
    "case_10": "firearm_C",
    "case_11": "firearm_C",
    "case_12": "firearm_B"
  }
}
EOF
