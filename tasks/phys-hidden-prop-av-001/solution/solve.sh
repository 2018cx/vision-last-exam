#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat <<'JSON' > "$workspace/answer.json"
{
  "ascending_fill_fraction_order": [
    "Clip 2",
    "Clip 6",
    "Clip 4",
    "Clip 1",
    "Clip 7",
    "Clip 3",
    "Clip 5"
  ]
}
JSON
