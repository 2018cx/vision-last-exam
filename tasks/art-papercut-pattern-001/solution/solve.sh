#!/usr/bin/env bash
set -euo pipefail
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat <<'EOF_ANSWER' > "$workspace/answer.json"
{
  "motif": "reindeer head",
  "copies": 6,
  "layout": "radial",
  "inward": "nose",
  "outward": "antlers",
  "center": "solid",
  "joined_at_center": true,
  "pieces": 1,
  "round_holes": 12,
  "oval_holes": 6,
  "crescent_holes": 6,
  "punch_feature": "eyes",
  "fold_feature": "nose",
  "branch_feature": "antlers"
}
EOF_ANSWER
