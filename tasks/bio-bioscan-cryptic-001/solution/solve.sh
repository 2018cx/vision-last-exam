#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat <<'EOF' > "$workspace/answer.json"
{
  "predictions": {
    "q_01": "C",
    "q_02": "A",
    "q_03": "B",
    "q_04": "A",
    "q_05": "C",
    "q_06": "B",
    "q_07": "B",
    "q_08": "C",
    "q_09": "A"
  }
}
EOF
