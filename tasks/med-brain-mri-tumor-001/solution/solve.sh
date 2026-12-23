#!/usr/bin/env bash
set -euo pipefail
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat <<'EOF' > "$workspace/answer.json"
{
  "diagnoses": {
    "mri_01": "pituitary_tumor",
    "mri_02": "glioma_tumor",
    "mri_03": "no_tumor",
    "mri_04": "meningioma_tumor",
    "mri_05": "pituitary_tumor",
    "mri_06": "glioma_tumor",
    "mri_07": "no_tumor",
    "mri_08": "meningioma_tumor",
    "mri_09": "pituitary_tumor",
    "mri_10": "glioma_tumor",
    "mri_11": "no_tumor",
    "mri_12": "meningioma_tumor"
  }
}
EOF
