#!/usr/bin/env bash
set -euo pipefail
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat > "$workspace/answer.json" <<'ANSWER'
{
 "readings": [
  11,
  15,
  12,
  18,
  17,
  9,
  14,
  10,
  22,
  5,
  4,
  21,
  13,
  3,
  2,
  6,
  23,
  19,
  8,
  16,
  20,
  7,
  1
 ]
}
ANSWER
