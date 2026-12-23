#!/usr/bin/env bash
set -euo pipefail
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat <<'EOF' > "$workspace/answer.json"
{
  "diagnoses": {
    "case_01": "DCM",
    "case_02": "NOR",
    "case_03": "RV",
    "case_04": "MINF",
    "case_05": "HCM",
    "case_06": "NOR",
    "case_07": "RV",
    "case_08": "DCM",
    "case_09": "MINF",
    "case_10": "HCM"
  }
}
EOF
