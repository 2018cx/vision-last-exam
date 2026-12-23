#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat > "$workspace/answer.json" <<'EOF'
{
  "transcript": "And we backed new steps, including a law I just signed, to fight robot scalpers that artificially drive up ticket prices, and a rule that requires airlines to reimburse your baggage fees if your bags don't make it to your destination when you do."
}
EOF
