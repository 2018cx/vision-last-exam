#!/usr/bin/env bash
set -euo pipefail
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat <<'EOF' > "$workspace/answer.json"
{
  "scenes": {
    "scene_01": [
      792,
      191
    ],
    "scene_02": [
      421,
      287
    ],
    "scene_03": [
      939,
      81
    ],
    "scene_04": [
      644,
      210
    ],
    "scene_05": [
      822,
      411
    ],
    "scene_06": [
      70,
      738
    ],
    "scene_07": [
      425,
      456
    ],
    "scene_08": [
      917,
      526
    ],
    "scene_09": [
      763,
      246
    ]
  }
}
EOF
