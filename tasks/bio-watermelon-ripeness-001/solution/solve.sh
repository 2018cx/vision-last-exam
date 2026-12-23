#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat <<'EOF' > "$workspace/answer.json"
{
  "melons": {
    "melon_1": "ripe",
    "melon_2": "unripe",
    "melon_3": "ripe",
    "melon_4": "unripe",
    "melon_5": "ripe",
    "melon_6": "ripe"
  }
}
EOF
