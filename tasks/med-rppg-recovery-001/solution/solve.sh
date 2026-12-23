#!/usr/bin/env bash
set -euo pipefail
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat > "$workspace/answer.json" <<'EOF'
{
  "bpm": {
    "A": 144.4,
    "B": 159.7,
    "C": 141.7,
    "D": 137.3,
    "E": 155,
    "F": 143.8
  }
}
EOF
