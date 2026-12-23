#!/usr/bin/env bash
set -euo pipefail
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat > "$workspace/answer.json" <<'JSON'
{
  "text": "今天太阳很好，早上起来吃了点东西。就出去走了走。"
}
JSON
