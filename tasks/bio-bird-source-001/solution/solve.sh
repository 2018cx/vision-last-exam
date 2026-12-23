#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat <<'EOF' > "$workspace/answer.json"
{
  "calls": [
    {
      "call_id": 1,
      "caller": "right"
    },
    {
      "call_id": 2,
      "caller": "right"
    },
    {
      "call_id": 3,
      "caller": "right"
    },
    {
      "call_id": 4,
      "caller": "right"
    },
    {
      "call_id": 5,
      "caller": "left"
    },
    {
      "call_id": 6,
      "caller": "right"
    },
    {
      "call_id": 7,
      "caller": "left"
    },
    {
      "call_id": 8,
      "caller": "left"
    },
    {
      "call_id": 9,
      "caller": "left"
    },
    {
      "call_id": 10,
      "caller": "left"
    },
    {
      "call_id": 11,
      "caller": "left"
    },
    {
      "call_id": 12,
      "caller": "right"
    }
  ]
}
EOF
