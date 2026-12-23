#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat <<'EOF' > "$workspace/answer.json"
{
  "grid": [
    ["R", "W", "Y"],
    ["W", "G", "R"],
    ["W", "W", "R"]
  ]
}
EOF
