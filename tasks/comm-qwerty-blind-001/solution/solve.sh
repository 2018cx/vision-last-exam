#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat <<'EOF' > "$workspace/answer.json"
{
  "text": "without what write nation old into increase even must before tell each public number not than tell where turn long how call early how between"
}
EOF
