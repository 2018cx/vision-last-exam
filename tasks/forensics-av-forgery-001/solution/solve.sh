#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat <<'EOF' > "$workspace/answer.json"
{
  "clips": {
    "clip_1": "forged",
    "clip_2": "authentic",
    "clip_3": "forged",
    "clip_4": "forged",
    "clip_5": "authentic",
    "clip_6": "authentic",
    "clip_7": "authentic",
    "clip_8": "forged"
  }
}
EOF
