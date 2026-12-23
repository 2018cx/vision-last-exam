#!/usr/bin/env bash
set -euo pipefail
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat <<'EOF' > "$workspace/answer.json"
{
  "boards": {
    "board_1": {
      "defect_type": "spur",
      "centers_xy": [
        [
          496.0,
          2367.5
        ],
        [
          2426.5,
          1080.5
        ],
        [
          2473.0,
          1787.0
        ]
      ]
    },
    "board_2": {
      "defect_type": "missing_hole",
      "centers_xy": [
        [
          1644.5,
          1004.5
        ],
        [
          2142.5,
          1695.0
        ],
        [
          2458.5,
          1348.5
        ],
        [
          278.0,
          1706.5
        ],
        [
          1184.0,
          1842.5
        ]
      ]
    },
    "board_3": {
      "defect_type": "short",
      "centers_xy": [
        [
          2048.5,
          1586.0
        ],
        [
          1440.0,
          1143.5
        ],
        [
          2537.0,
          942.5
        ]
      ]
    },
    "board_4": {
      "defect_type": "spurious_copper",
      "centers_xy": [
        [
          1653.5,
          958.0
        ],
        [
          713.0,
          1247.5
        ],
        [
          316.0,
          1857.5
        ],
        [
          2421.5,
          1354.0
        ],
        [
          2010.5,
          1466.5
        ]
      ]
    },
    "board_5": {
      "defect_type": "mouse_bite",
      "centers_xy": [
        [
          1049.0,
          529.0
        ],
        [
          1282.5,
          1083.5
        ],
        [
          1703.0,
          657.5
        ]
      ]
    },
    "board_6": {
      "defect_type": "open_circuit",
      "centers_xy": [
        [
          1439.0,
          403.5
        ],
        [
          557.5,
          942.5
        ],
        [
          2244.5,
          711.0
        ],
        [
          707.5,
          1639.0
        ],
        [
          2313.5,
          1118.0
        ]
      ]
    }
  }
}
EOF
