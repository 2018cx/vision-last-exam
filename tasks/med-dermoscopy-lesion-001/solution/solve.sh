#!/usr/bin/env bash
set -euo pipefail
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat <<'EOF' > "$workspace/answer.json"
{
  "diagnoses": {
    "lesion_01": "melanoma",
    "lesion_02": "dermatofibroma",
    "lesion_03": "basal_cell_carcinoma",
    "lesion_04": "melanocytic_nevus",
    "lesion_05": "actinic_keratosis",
    "lesion_06": "benign_keratosis",
    "lesion_07": "melanocytic_nevus",
    "lesion_08": "melanoma",
    "lesion_09": "actinic_keratosis",
    "lesion_10": "dermatofibroma",
    "lesion_11": "benign_keratosis",
    "lesion_12": "basal_cell_carcinoma"
  }
}
EOF
