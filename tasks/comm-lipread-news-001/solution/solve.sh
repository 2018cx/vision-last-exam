#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat <<'EOF' > "$workspace/answer.json"
{
  "transcript": "条例旨在深入排查治理生产安全事故隐患，提升排查治理质量和效果，推动安全生产治理模式向事前预防转型，防止和减少生产安全事故，保障人民群众生命和财产安全。"
}
EOF
