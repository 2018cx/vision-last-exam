#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat <<'EOF' > "$workspace/answer.json"
{
  "froude_ascending_order": [
    7,
    3,
    5,
    1,
    2,
    6,
    4
  ],
  "estimates": {
    "1": {
      "froude_number": 3.83,
      "conjugate_depth_ratio": 4.939
    },
    "2": {
      "froude_number": 5.1,
      "conjugate_depth_ratio": 6.73
    },
    "3": {
      "froude_number": 3.1,
      "conjugate_depth_ratio": 3.912
    },
    "4": {
      "froude_number": 10.0,
      "conjugate_depth_ratio": 13.651
    },
    "5": {
      "froude_number": 3.34,
      "conjugate_depth_ratio": 4.25
    },
    "6": {
      "froude_number": 8.5,
      "conjugate_depth_ratio": 11.531
    },
    "7": {
      "froude_number": 2.71,
      "conjugate_depth_ratio": 3.365
    }
  }
}
EOF
