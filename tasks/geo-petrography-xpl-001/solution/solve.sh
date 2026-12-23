#!/usr/bin/env bash
set -euo pipefail
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat <<'EOF' > "$workspace/answer.json"
{
  "views": {
    "view_01.png": {
      "slide": "slide_03.png",
      "center_x": 182.0,
      "center_y": 154.0,
      "rotation_deg": 158.8
    },
    "view_02.png": {
      "slide": "slide_02.png",
      "center_x": 685.0,
      "center_y": 260.0,
      "rotation_deg": 290.0
    },
    "view_03.png": {
      "slide": "slide_02.png",
      "center_x": 251.0,
      "center_y": 223.0,
      "rotation_deg": 168.6
    },
    "view_04.png": {
      "slide": "slide_04.png",
      "center_x": 662.0,
      "center_y": 168.0,
      "rotation_deg": 305.1
    },
    "view_05.png": {
      "slide": "slide_04.png",
      "center_x": 543.0,
      "center_y": 287.0,
      "rotation_deg": 103.3
    },
    "view_06.png": {
      "slide": "slide_03.png",
      "center_x": 182.0,
      "center_y": 621.0,
      "rotation_deg": 298.2
    },
    "view_07.png": {
      "slide": "slide_02.png",
      "center_x": 341.0,
      "center_y": 644.0,
      "rotation_deg": 205.3
    },
    "view_08.png": {
      "slide": "slide_03.png",
      "center_x": 652.0,
      "center_y": 185.0,
      "rotation_deg": 263.3
    },
    "view_09.png": {
      "slide": "slide_02.png",
      "center_x": 519.0,
      "center_y": 623.0,
      "rotation_deg": 97.5
    },
    "view_10.png": {
      "slide": "slide_01.png",
      "center_x": 316.0,
      "center_y": 159.0,
      "rotation_deg": 316.4
    },
    "view_11.png": {
      "slide": "slide_04.png",
      "center_x": 1292.0,
      "center_y": 226.0,
      "rotation_deg": 127.6
    },
    "view_12.png": {
      "slide": "slide_01.png",
      "center_x": 889.0,
      "center_y": 269.0,
      "rotation_deg": 23.0
    },
    "view_13.png": {
      "slide": "slide_03.png",
      "center_x": 320.0,
      "center_y": 491.0,
      "rotation_deg": 308.7
    },
    "view_14.png": {
      "slide": "slide_04.png",
      "center_x": 798.0,
      "center_y": 254.0,
      "rotation_deg": 69.6
    },
    "view_15.png": {
      "slide": "slide_01.png",
      "center_x": 610.0,
      "center_y": 373.0,
      "rotation_deg": 181.2
    },
    "view_16.png": {
      "slide": "slide_02.png",
      "center_x": 975.0,
      "center_y": 463.0,
      "rotation_deg": 197.9
    },
    "view_17.png": {
      "slide": "slide_04.png",
      "center_x": 316.0,
      "center_y": 234.0,
      "rotation_deg": 336.6
    },
    "view_18.png": {
      "slide": "slide_03.png",
      "center_x": 519.0,
      "center_y": 621.0,
      "rotation_deg": 78.1
    },
    "view_19.png": {
      "slide": "slide_01.png",
      "center_x": 1083.0,
      "center_y": 264.0,
      "rotation_deg": 167.3
    },
    "view_20.png": {
      "slide": "slide_01.png",
      "center_x": 167.0,
      "center_y": 762.0,
      "rotation_deg": 121.2
    }
  }
}
EOF
