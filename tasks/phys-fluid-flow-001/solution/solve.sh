#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat <<'JSON' > "$workspace/answer.json"
{
  "ascending_temperature_order": [
    "Clip 4",
    "Clip 2",
    "Clip 6",
    "Clip 5",
    "Clip 1",
    "Clip 3"
  ]
}
JSON
