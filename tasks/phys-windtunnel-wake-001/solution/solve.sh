#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat <<'EOF' > "$workspace/answer.json"
{
  "cases": {
    "1": "high_lift_flap",
    "2": "stalled_plain",
    "3": "zero_lift_flap",
    "4": "attached_lift_plain",
    "5": "stalled_plain",
    "6": "zero_lift_plain"
  }
}
EOF
