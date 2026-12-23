#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat <<'JSON' > "$workspace/answer.json"
{
  "predictions": {
    "1": {"t1": "C#4", "t2": "D4"},
    "2": {"t1": "REST", "t2": "F4"},
    "3": {"t1": "B4", "t2": "E5"},
    "4": {"t1": "G4", "t2": "E4"},
    "5": {"t1": "F#4", "t2": "B3"},
    "6": {"t1": "REST", "t2": "E5"},
    "7": {"t1": "C#5", "t2": "B4"},
    "8": {"t1": "D4", "t2": "E3"},
    "9": {"t1": "E5", "t2": "B3"},
    "10": {"t1": "G3", "t2": "G4"}
  }
}
JSON
