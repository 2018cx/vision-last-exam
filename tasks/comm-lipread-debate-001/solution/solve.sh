#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat <<'EOF' > "$workspace/answer.json"
{
  "transcript": "我制止了二辩，我制止了三辩，然后我把三辩，他已经忏悔、痛哭流涕地忏悔了，可是我继续打他，继续复仇，这时候还叫以暴制暴吗？"
}
EOF
