#!/usr/bin/env bash
set -euo pipefail
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat <<'EOF_ANSWER' > "$workspace/answer.json"
{
  "layers": 16,
  "layers_per_shape": 2,
  "first_round": 8,
  "products_per_shape": 2,
  "solid": 8,
  "frames": 8,
  "total": 16
}
EOF_ANSWER
