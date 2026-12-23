#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat <<'EOF' > "$workspace/answer.json"
{
  "notes": [
    "E4", "F4", "G#4", "A4", "B4",
    "C5", "D5", "E5", "F5", "G#5", "A5", "B5",
    "C6", "D6", "E6", "F6", "G#6", "A6",
    "G#6", "F6", "E6", "D6", "C6",
    "B5", "A5", "G#5", "F5", "E5", "D5", "C5",
    "B4", "A4", "G#4", "F4", "E4"
  ]
}
EOF
