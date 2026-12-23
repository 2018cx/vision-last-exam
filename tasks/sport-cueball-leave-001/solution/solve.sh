#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat <<'EOF' > "$workspace/answer.json"
{
  "shots": {
    "1": [0.2268, 0.3830],
    "2": [0.8105, 0.1896],
    "3": [0.8719, 0.7708],
    "4": [0.5275, 0.2081],
    "5": [0.7070, 0.6860],
    "6": [0.4230, 0.4621],
    "7": [0.2825, 0.5855],
    "8": [0.8592, 0.9003]
  }
}
EOF
