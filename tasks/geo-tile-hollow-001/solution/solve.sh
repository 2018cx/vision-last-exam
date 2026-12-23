#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat <<'EOF' > "$workspace/answer.json"
{
  "clips": [
    {
      "clip_id": 1,
      "condition": "hollow"
    },
    {
      "clip_id": 2,
      "condition": "solid"
    },
    {
      "clip_id": 3,
      "condition": "solid"
    },
    {
      "clip_id": 4,
      "condition": "solid"
    },
    {
      "clip_id": 5,
      "condition": "hollow"
    },
    {
      "clip_id": 6,
      "condition": "hollow"
    },
    {
      "clip_id": 7,
      "condition": "solid"
    },
    {
      "clip_id": 8,
      "condition": "hollow"
    },
    {
      "clip_id": 9,
      "condition": "hollow"
    },
    {
      "clip_id": 10,
      "condition": "solid"
    }
  ]
}
EOF
