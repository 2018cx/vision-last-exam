#!/usr/bin/env bash
set -euo pipefail
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat <<'EOF' > "$workspace/answer.json"
{
  "mapping": {
    "video_01": "audio_C",
    "video_02": "audio_E",
    "video_03": "audio_A",
    "video_04": "audio_D",
    "video_05": "audio_B"
  }
}
EOF
