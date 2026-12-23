#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat > "$workspace/answer.json" <<'EOF'
{
  "speeds_kmh": {
    "12": 71,
    "17": 26,
    "22": 107,
    "27": 62,
    "32": 54
  }
}
EOF
