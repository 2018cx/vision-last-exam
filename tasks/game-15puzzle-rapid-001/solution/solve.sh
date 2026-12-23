#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat > "$workspace/answer.json" <<'EOF'
{
  "grid": [
    [
      1,
      8,
      2,
      4
    ],
    [
      5,
      12,
      0,
      10
    ],
    [
      9,
      6,
      3,
      11
    ],
    [
      13,
      14,
      15,
      7
    ]
  ]
}
EOF
