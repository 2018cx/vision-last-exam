#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat <<'EOF' > "$workspace/answer.json"
{
  "rotation_direction": "clockwise",
  "clicks_per_revolution": 5,
  "lug_trigger_phase_deg": 6.0,
  "stroke_rpms": {
    "W1": 52.36,
    "W2": 54.79,
    "W3": 40.85,
    "W4": 54.31,
    "W5": 47.43
  }
}
EOF
