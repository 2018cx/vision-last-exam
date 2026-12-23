#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat <<'EOF' > "$workspace/answer.json"
{
  "ascending_load_order": [
    4,
    2,
    6,
    8,
    1,
    5,
    7,
    3
  ]
}
EOF
