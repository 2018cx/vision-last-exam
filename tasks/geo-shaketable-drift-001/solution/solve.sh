#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat <<'EOF' > "$workspace/answer.json"
{
  "ascending_frequency_order": [
    6,
    2,
    4,
    7,
    1,
    5,
    3
  ],
  "run_frequencies_hz": {
    "1": 6.89,
    "2": 3.87,
    "3": 12.20,
    "4": 4.13,
    "5": 8.60,
    "6": 3.36,
    "7": 6.23
  },
  "resonance_runs": {
    "medium_center": 1,
    "short_left": 3,
    "tall_right": 4
  }
}
EOF
