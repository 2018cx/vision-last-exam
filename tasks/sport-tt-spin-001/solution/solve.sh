#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat <<'EOF' > "$workspace/answer.json"
{
  "serves": {
    "1": "topspin",
    "2": "backspin",
    "3": "topspin",
    "4": "backspin",
    "5": "backspin",
    "6": "backspin",
    "7": "topspin",
    "8": "topspin"
  }
}
EOF
