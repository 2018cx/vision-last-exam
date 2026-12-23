#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat > "$workspace/answer.json" <<'EOF'
{
  "speeds_kmh": {
    "2": 192,
    "5": 142,
    "7": 98,
    "9": 113,
    "12": 142
  }
}
EOF
