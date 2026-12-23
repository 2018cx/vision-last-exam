#!/usr/bin/env bash
set -euo pipefail
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat <<'EOF' > "$workspace/answer.json"
{
  "frame_057": {
    "C1": [
      126,
      125
    ],
    "C2": [
      223,
      72
    ],
    "C3": [
      255,
      166
    ],
    "C4": [
      433,
      384
    ],
    "C5": [
      146,
      292
    ],
    "C6": [
      622,
      342
    ]
  },
  "frame_114": {
    "C1": [
      161,
      170
    ],
    "C2": [
      227,
      43
    ],
    "C3": [
      230,
      130
    ],
    "C4": [
      280,
      421
    ],
    "C5": [
      61,
      212
    ],
    "C6": [
      560,
      307
    ]
  }
}
EOF
