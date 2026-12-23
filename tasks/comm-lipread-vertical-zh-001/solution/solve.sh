#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat > "$workspace/answer.json" <<'EOF'
{
  "transcript": "而随着免签朋友圈的持续扩大，一定要带空箱子去中国，这样的实用小贴士最近在海外社交平台引发热议。端午期间入境游订单持续增长，境外游客在感受中国传统文化的同时，也对物美价优的科技产品很感兴趣。"
}
EOF
