#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat <<'EOF' > "$workspace/answer.json"
{
  "outcomes": [
    "miss",
    "bottom_left",
    "top_right",
    "miss",
    "bottom_right",
    "miss",
    "middle_right",
    "miss"
  ]
}
EOF
