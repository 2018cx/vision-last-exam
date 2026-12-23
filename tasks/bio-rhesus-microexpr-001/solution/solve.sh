#!/usr/bin/env bash
set -euo pipefail
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat <<'EOF' > "$workspace/answer.json"
{
  "predictions": {
    "clip_01": "aggressive_threat",
    "clip_02": "affiliative_lipsmack",
    "clip_03": "affiliative_lipsmack",
    "clip_04": "neutral_non_social",
    "clip_05": "affiliative_lipsmack",
    "clip_06": "submissive_grimace",
    "clip_07": "submissive_grimace",
    "clip_08": "neutral_non_social",
    "clip_09": "submissive_grimace",
    "clip_10": "aggressive_threat",
    "clip_11": "neutral_non_social",
    "clip_12": "aggressive_threat"
  }
}
EOF
