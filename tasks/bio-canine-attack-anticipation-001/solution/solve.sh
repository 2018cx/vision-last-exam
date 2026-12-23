#!/usr/bin/env bash
set -euo pipefail
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat <<'EOF' > "$workspace/answer.json"
{
  "predictions": {
    "clip_01": "attack_snap",
    "clip_02": "no_attack",
    "clip_03": "attack_snap",
    "clip_04": "no_attack",
    "clip_05": "no_attack",
    "clip_06": "attack_snap",
    "clip_07": "attack_snap",
    "clip_08": "no_attack"
  }
}
EOF
