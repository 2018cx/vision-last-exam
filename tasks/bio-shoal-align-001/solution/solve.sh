#!/usr/bin/env bash
set -euo pipefail
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat > "$workspace/answer.json" <<'ANSWER'
{
 "matches": {
  "T1": {
   "front": "F5",
   "start": 12
  },
  "T2": {
   "front": "F3",
   "start": 6
  },
  "T3": {
   "front": "F1",
   "start": 9
  },
  "T4": {
   "front": "F7",
   "start": 4
  },
  "T5": {
   "front": "F4",
   "start": 2
  },
  "T6": {
   "front": "F8",
   "start": 1
  },
  "T7": {
   "front": "F2",
   "start": 7
  },
  "T8": {
   "front": "F6",
   "start": 10
  }
 }
}
ANSWER
