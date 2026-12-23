#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat <<'EOF' > "$workspace/answer.json"
{
  "coins": [
    {
      "coin_id": 1,
      "verdict": "counterfeit"
    },
    {
      "coin_id": 2,
      "verdict": "authentic"
    },
    {
      "coin_id": 3,
      "verdict": "counterfeit"
    },
    {
      "coin_id": 4,
      "verdict": "authentic"
    },
    {
      "coin_id": 5,
      "verdict": "authentic"
    },
    {
      "coin_id": 6,
      "verdict": "counterfeit"
    },
    {
      "coin_id": 7,
      "verdict": "authentic"
    },
    {
      "coin_id": 8,
      "verdict": "counterfeit"
    }
  ]
}
EOF
