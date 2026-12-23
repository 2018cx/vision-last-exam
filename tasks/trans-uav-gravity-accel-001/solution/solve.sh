#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat <<'JSON' > "$workspace/answer.json"
{
  "accelerations_m_s2": {
    "1": 3.539,
    "2": 3.874,
    "3": 2.181,
    "4": 1.217,
    "5": 1.840,
    "6": 1.608,
    "7": 2.844,
    "8": 0.818,
    "9": 4.140,
    "10": 6.107
  }
}
JSON
