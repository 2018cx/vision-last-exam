#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat > "$workspace/answer.json" <<'EOF'
{
  "speeds_kmh": {
    "4": 170,
    "9": 129,
    "16": 182,
    "21": 198,
    "24": 152
  }
}
EOF
