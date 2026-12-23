#!/usr/bin/env bash
set -euo pipefail
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat > "$workspace/answer.json" <<'EOF'
{
  "bpm": {
    "A": 83.9,
    "B": 74,
    "C": 83.7
  }
}
EOF
