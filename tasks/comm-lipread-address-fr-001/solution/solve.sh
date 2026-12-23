#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat > "$workspace/answer.json" <<'EOF'
{
  "transcript": "Il nous faut enfin redoubler de vigilance pour prévenir et répondre aux violences faites aux femmes et aux enfants durant cette période de confinement."
}
EOF
