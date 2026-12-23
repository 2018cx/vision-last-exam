#!/usr/bin/env bash
set -euo pipefail
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat > "$workspace/answer.json" <<'JSON'
{"light": [3, 3, 6], "dark": [5]}
JSON
