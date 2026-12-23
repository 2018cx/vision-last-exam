#!/usr/bin/env bash
set -euo pipefail
mkdir -p "${VLE_WORKSPACE_DIR:-/workspace}"

cat <<'EOF' > ${VLE_WORKSPACE_DIR:-/workspace}/answer.json
{
  "joints": {
    "joint_01": {"component": "qfn", "defect": "insufficient_or_unsoldered"},
    "joint_02": {"component": "gull_wing", "defect": "solder_bridge"},
    "joint_03": {"component": "through_hole", "defect": "excess_solder_blob"},
    "joint_04": {"component": "gull_wing", "defect": "normal_acceptable"},
    "joint_05": {"component": "gull_wing", "defect": "solder_bridge"},
    "joint_06": {"component": "through_hole", "defect": "insufficient_or_unsoldered"},
    "joint_07": {"component": "qfn", "defect": "normal_acceptable"},
    "joint_08": {"component": "qfn", "defect": "lifted_floating_lead"},
    "joint_09": {"component": "qfn", "defect": "lifted_floating_lead"},
    "joint_10": {"component": "gull_wing", "defect": "unreflowed_paste"}
  }
}
EOF
