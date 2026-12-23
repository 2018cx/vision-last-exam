#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat <<'EOF' > "$workspace/answer.json"
{
  "ascending_order": [
    3,
    6,
    1,
    4,
    7,
    2,
    5
  ]
}
EOF
