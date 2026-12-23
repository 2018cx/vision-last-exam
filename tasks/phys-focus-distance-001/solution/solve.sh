#!/usr/bin/env bash
set -euo pipefail
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat > "$workspace/answer.json" <<'JSON'
{
  "sky_blue_cm": 8.2,
  "dark_blue_cm": 14,
  "purple_cm": 20.2
}
JSON
