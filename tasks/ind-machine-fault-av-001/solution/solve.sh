#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat <<'EOF' > "$workspace/answer.json"
{
  "diagnoses": {
    "1": "belt_tensioner",
    "2": "normal",
    "3": "rod_knock",
    "4": "idler_pulley_bearing",
    "5": "ignition_misfire",
    "6": "valvetrain_rocker_lifter",
    "7": "normal",
    "8": "timing_vtc_rattle",
    "9": "ac_compressor_clutch",
    "10": "normal"
  }
}
EOF
