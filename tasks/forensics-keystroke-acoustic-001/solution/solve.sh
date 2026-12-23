#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat <<'EOF' > "$workspace/answer.json"
{
  "words": [
    "the",
    "with",
    "face",
    "turn",
    "small",
    "for",
    "life",
    "now",
    "leave",
    "other",
    "old",
    "same",
    "change",
    "to",
    "back"
  ]
}
EOF
