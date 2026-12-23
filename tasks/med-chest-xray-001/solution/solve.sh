#!/usr/bin/env bash
set -euo pipefail
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat <<'EOF' > "$workspace/answer.json"
{
  "diagnoses": {
    "cxr_01": "viral_pneumonia",
    "cxr_02": "bacterial_pneumonia",
    "cxr_03": "normal",
    "cxr_04": "viral_pneumonia",
    "cxr_05": "bacterial_pneumonia",
    "cxr_06": "normal",
    "cxr_07": "viral_pneumonia",
    "cxr_08": "bacterial_pneumonia",
    "cxr_09": "normal",
    "cxr_10": "bacterial_pneumonia",
    "cxr_11": "viral_pneumonia",
    "cxr_12": "normal"
  }
}
EOF
