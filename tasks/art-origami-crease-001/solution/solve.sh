#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat <<'EOF' > "$workspace/answer.json"
{
  "matches": {
    "1": "G",
    "2": "A",
    "3": "E",
    "4": "H",
    "5": "F",
    "6": "C",
    "7": "D",
    "8": "B"
  }
}
EOF
