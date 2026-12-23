#!/usr/bin/env bash
set -euo pipefail
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat <<'EOF' > "$workspace/answer.json"
{
  "damage_grades": {
    "bldg_01": "destroyed",
    "bldg_02": "no-damage",
    "bldg_03": "major-damage",
    "bldg_04": "minor-damage",
    "bldg_05": "destroyed",
    "bldg_06": "no-damage",
    "bldg_07": "major-damage",
    "bldg_08": "minor-damage",
    "bldg_09": "destroyed",
    "bldg_10": "no-damage",
    "bldg_11": "major-damage",
    "bldg_12": "minor-damage"
  }
}
EOF
