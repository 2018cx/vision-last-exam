#!/usr/bin/env bash
set -euo pipefail
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat > "$workspace/answer.json" <<'JSON'
{
  "A": ["那一", "记走", "坐着", "成阵", "半来", "来恐", "至池", "荡荡"],
  "B": [
    ["Alice", "forest"],
    ["looking", "were"],
    ["tall", "hardly"],
    ["reach", "strangely"],
    ["quiet", "some"],
    ["time", "she"],
    ["was", "going"]
  ],
  "C": ["83", "17", "581", "83", "1411"],
  "D": ["sin(x)-x", "x^3"]
}
JSON
