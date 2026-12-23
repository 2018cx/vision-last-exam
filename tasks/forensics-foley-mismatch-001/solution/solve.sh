#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat <<'EOF' > "$workspace/answer.json"
{
  "clips": {
    "1": "authentic",
    "2": "foley_swapped",
    "3": "foley_swapped",
    "4": "foley_swapped",
    "5": "authentic",
    "6": "authentic",
    "7": "authentic",
    "8": "foley_swapped",
    "9": "foley_swapped",
    "10": "authentic"
  }
}
EOF
