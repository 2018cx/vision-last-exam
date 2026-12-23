#!/usr/bin/env bash
set -euo pipefail
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat <<'EOF_ANSWER' > "$workspace/answer.json"
{
  "inner_motif": "flower",
  "outer_motif": "butterfly",
  "inner_lobes": 6,
  "outer_count": 6,
  "alignment": "between",
  "join": "wings",
  "pieces": 1,
  "wide_end": "wings",
  "inner_arc": "petals"
}
EOF_ANSWER
