#!/usr/bin/env bash
set -euo pipefail
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat <<'EOF' > "$workspace/answer.json"
{
  "locations": {
    "photo_1": {
      "lat": 64.76622,
      "lon": -18.03114
    },
    "photo_2": {
      "lat": -41.64938,
      "lon": 145.94496
    },
    "photo_3": {
      "lat": -24.73285,
      "lon": 15.28866
    },
    "photo_4": {
      "lat": -44.20613,
      "lon": 170.09815
    },
    "photo_5": {
      "lat": -50.94139,
      "lon": -72.94836
    }
  }
}
EOF
