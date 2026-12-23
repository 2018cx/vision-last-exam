#!/usr/bin/env bash
set -euo pipefail
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
# One representative point in the accepted parking area.
cat > "$workspace/answer.json" <<'JSON'
{"latitude":36.640037,"longitude":-93.260090}
JSON
