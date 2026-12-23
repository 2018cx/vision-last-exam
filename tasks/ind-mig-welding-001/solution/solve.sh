#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat <<'EOF' > "$workspace/answer.json"
{
  "welds": [
    {
      "weld_id": 1,
      "regime": "too_low_voltage"
    },
    {
      "weld_id": 2,
      "regime": "too_high_voltage"
    },
    {
      "weld_id": 3,
      "regime": "optimal_voltage"
    },
    {
      "weld_id": 4,
      "regime": "too_low_voltage"
    },
    {
      "weld_id": 5,
      "regime": "too_high_voltage"
    },
    {
      "weld_id": 6,
      "regime": "optimal_voltage"
    },
    {
      "weld_id": 7,
      "regime": "too_high_voltage"
    },
    {
      "weld_id": 8,
      "regime": "too_low_voltage"
    }
  ]
}
EOF
