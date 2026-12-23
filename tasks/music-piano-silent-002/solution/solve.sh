#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat <<'EOF' > "$workspace/answer.json"
{"notes": [["E2", "E3", "E4", "B4", "E5"], ["E3"], ["B3"], ["E4", "G4", "B4", "G5"], ["E3", "A4", "A5"], ["B2"], ["E2", "B4", "B5"], ["D2", "D3", "D5", "G5", "D6"], ["D3"], ["C5", "C6"], ["B3", "B4", "B5"], ["D4", "G4", "B4", "B5"], ["D3", "A4", "A5"], ["B2"], ["D2", "G4", "G5"], ["C2", "C3", "A4", "E5", "A5"], ["G3"], ["C4"], ["E4"], ["B1", "B2", "B4", "E5", "F#5", "B5"], ["F#3"], ["B3"], ["E4"], ["F#4"], ["B4"], ["B2", "F#3", "B3", "D#4"]]}
EOF
