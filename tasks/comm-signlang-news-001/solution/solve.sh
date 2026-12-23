#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat <<'EOF' > "$workspace/answer.json"
{
  "text": "最近，为了减少恶劣天气对市民出行的影响，石家庄公交地铁不仅推出免费乘车的活动，还及时启动应急预案，从运营、服务、安全等方面入手，护航市民安全顺畅出行。"
}
EOF
