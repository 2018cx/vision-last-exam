#!/usr/bin/env bash
set -euo pipefail
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat <<'EOF' > "$workspace/answer.json"
{
  "offsets_ms": {
    "clip_1": -220,
    "clip_2": 160,
    "clip_3": 0,
    "clip_4": -110,
    "clip_5": 260,
    "clip_6": -170
  }
}
EOF
