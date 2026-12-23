#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat <<'EOF' > "$workspace/answer.json"
{
  "events": [
    ["Bb3"],
    ["F3"],
    ["Bb3"],
    ["F3"],
    ["Bb3"],
    ["D4"],
    ["F4"],
    ["C4", "F4"],
    ["F3"],
    ["Bb3"],
    ["F3"],
    ["G3"],
    ["Bb3"],
    ["A3"],
    ["F3", "Bb3"],
    ["Bb3"],
    ["F4"],
    ["C4", "F4"],
    ["Eb3"],
    ["C4", "F4"],
    ["Bb3"],
    ["G3"],
    ["Bb3"],
    ["F4"],
    ["C4", "F4"],
    ["F3"],
    ["C4", "F4"],
    ["Bb3", "F4"],
    ["Bb2"]
  ]
}
EOF
