#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat > "$workspace/answer.json" <<'EOF'
{
  "heading_changes_deg": {
    "8": 58,
    "11": 114,
    "15": 196,
    "18": 158,
    "26": 133
  }
}
EOF
