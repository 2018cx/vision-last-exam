#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat <<'EOF' > "$workspace/answer.json"
{
  "clips": {
    "clip_1": {
      "rhythm": "mobitz_type_1",
      "audio_sync": "aligned"
    },
    "clip_2": {
      "rhythm": "normal_sinus_rhythm",
      "audio_sync": "early"
    },
    "clip_3": {
      "rhythm": "complete_heart_block",
      "audio_sync": "aligned"
    },
    "clip_4": {
      "rhythm": "sinus_bradycardia",
      "audio_sync": "late"
    },
    "clip_5": {
      "rhythm": "premature_ventricular_contraction",
      "audio_sync": "aligned"
    },
    "clip_6": {
      "rhythm": "atrial_fibrillation",
      "audio_sync": "aligned"
    },
    "clip_7": {
      "rhythm": "mobitz_type_2",
      "audio_sync": "early"
    },
    "clip_8": {
      "rhythm": "first_degree_av_block",
      "audio_sync": "aligned"
    }
  }
}
EOF
