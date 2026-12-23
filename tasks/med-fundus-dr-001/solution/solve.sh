#!/usr/bin/env bash
set -euo pipefail
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat <<'EOF' > "$workspace/answer.json"
{
  "grades": {
    "case_01": 2,
    "case_02": 0,
    "case_03": 4,
    "case_04": 1,
    "case_05": 3,
    "case_06": 0,
    "case_07": 3,
    "case_08": 1,
    "case_09": 4,
    "case_10": 2
  }
}
EOF
