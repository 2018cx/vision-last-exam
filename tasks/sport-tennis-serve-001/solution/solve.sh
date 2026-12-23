#!/usr/bin/env bash
set -euo pipefail
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat <<'EOF' > "$workspace/answer.json"
{
  "serves": {
    "serve_1": [
      1317,
      442
    ],
    "serve_2": [
      805,
      478
    ],
    "serve_3": [
      1019,
      430
    ],
    "serve_4": [
      959,
      407
    ],
    "serve_5": [
      918,
      457
    ],
    "serve_6": [
      1276,
      418
    ],
    "serve_7": [
      718,
      459
    ],
    "serve_8": [
      1150,
      455
    ]
  }
}
EOF
