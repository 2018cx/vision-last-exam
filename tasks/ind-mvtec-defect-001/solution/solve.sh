#!/usr/bin/env bash
set -euo pipefail
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat <<'EOF' > "$workspace/answer.json"
{
  "items": {
    "item_01": {
      "status": "defective",
      "defect_type": "poke_insulation",
      "point": [
        472,
        792
      ]
    },
    "item_02": {
      "status": "good",
      "defect_type": "none",
      "point": null
    },
    "item_03": {
      "status": "defective",
      "defect_type": "bent_wire",
      "point": [
        453,
        630
      ]
    },
    "item_04": {
      "status": "defective",
      "defect_type": "bent_lead",
      "point": [
        722,
        864
      ]
    },
    "item_05": {
      "status": "good",
      "defect_type": "none",
      "point": null
    },
    "item_06": {
      "status": "defective",
      "defect_type": "cut_lead",
      "point": [
        298,
        864
      ]
    },
    "item_07": {
      "status": "defective",
      "defect_type": "cut_inner_insulation",
      "point": [
        640,
        622
      ]
    },
    "item_08": {
      "status": "defective",
      "defect_type": "damaged_case",
      "point": [
        547,
        207
      ]
    },
    "item_09": {
      "status": "defective",
      "defect_type": "cable_swap",
      "point": [
        690,
        632
      ]
    },
    "item_10": {
      "status": "defective",
      "defect_type": "missing_wire",
      "point": [
        347,
        586
      ]
    }
  }
}
EOF
