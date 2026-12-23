#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat <<'EOF' > "$workspace/answer.json"
{
  "pours_g": {
    "1": 105.1,
    "2": 33.4,
    "3": 77.5,
    "4": 38.9,
    "5": 82.2,
    "6": 34.1
  }
}
EOF
