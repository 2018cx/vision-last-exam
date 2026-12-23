#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat > "$workspace/answer.json" <<'EOF'
{
  "rounds": [
    {"left": 3, "right": 5},
    {"left": 5, "right": 4},
    {"left": 2, "right": 4},
    {"left": 4, "right": 3},
    {"left": 4, "right": 4},
    {"left": 1, "right": 3},
    {"left": 4, "right": 3},
    {"left": 3, "right": 4}
  ]
}
EOF
