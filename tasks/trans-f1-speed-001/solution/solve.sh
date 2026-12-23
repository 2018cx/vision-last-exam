#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat <<'EOF' > "$workspace/answer.json"
{
  "speeds_kmh": {
    "5": 323,
    "10": 73,
    "15": 259,
    "23": 109,
    "26": 209
  }
}
EOF
