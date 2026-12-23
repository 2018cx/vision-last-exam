#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat <<'EOF' > "$workspace/answer.json"
{
  "transcript": "だったらくれよ。無駄遣いするんだったら俺にくれ。もっともっと作りたいものがあるんだ。俺にくれ！"
}
EOF
