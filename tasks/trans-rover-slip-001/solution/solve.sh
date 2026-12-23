#!/usr/bin/env bash
set -euo pipefail
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat > "$workspace/answer.json" <<'EOF'
{"records": [8, 13, 25, 23, 26, 18, 10, 20, 22, 28, 9, 7, 14, 12, 4, 29, 16, 27, 2, 6, 21, 19, 3, 17, 5, 1, 11, 24, 30, 15]}
EOF
