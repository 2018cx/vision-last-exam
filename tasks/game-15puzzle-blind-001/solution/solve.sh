#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat <<'EOF' > "$workspace/answer.json"
{
  "grid": [
    [1, 3, 12, 4],
    [5, 6, 8, 10],
    [9, 0, 2, 14],
    [13, 7, 11, 15]
  ]
}
EOF
