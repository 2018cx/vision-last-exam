#!/usr/bin/env bash
set -euo pipefail
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat > "$workspace/answer.json" <<'JSON'
{
  "count": 16,
  "groups": [
    {
      "where": "hand",
      "count": 1
    },
    {
      "where": "lid",
      "count": 15
    }
  ]
}
JSON
