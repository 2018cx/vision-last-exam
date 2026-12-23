#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat <<'EOF' > "$workspace/answer.json"
{
  "notes": [
    "E4", "G#4", "A4",
    "B4", "E4",
    "C5", "B4", "A4",
    "B4", "E4",
    "D5", "C5", "B4",
    "C5", "B4",
    "E4", "G#4",
    "A4",
    "E5", "D5", "C5",
    "D5", "C5", "B4",
    "C5", "B4", "A4"
  ]
}
EOF
