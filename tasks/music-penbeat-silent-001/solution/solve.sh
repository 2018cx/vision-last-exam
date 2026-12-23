#!/usr/bin/env bash
set -euo pipefail

workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"

cat <<'EOF' > "$workspace/answer.json"
{"hits": [[3, "R", "end"], [7, "L", "flat"], [16, "R", "end"], [24, "L", "end"], [33, "R", "end"], [40, "L", "end"], [44, "L", "end"], [48, "R", "end"], [53, "L", "end"], [57, "L", "end"], [63, "R", "end"], [67, "L", "end"], [77, "L", "flat"], [86, "R", "end"], [94, "L", "end"], [103, "R", "end"], [110, "L", "end"], [120, "R", "end"], [128, "L", "end"], [137, "R", "end"], [145, "L", "flat"], [155, "R", "end"], [162, "L", "end"], [171, "R", "end"], [178, "L", "end"], [183, "L", "end"], [187, "R", "end"], [191, "L", "end"], [196, "L", "end"], [201, "R", "end"], [206, "L", "end"], [216, "L", "flat"], [225, "R", "end"], [230, "L", "end"], [234, "L", "end"], [239, "R", "end"], [242, "L", "end"], [249, "R", "end"], [252, "L", "end"], [256, "L", "end"], [260, "R", "end"], [264, "L", "end"], [269, "L", "end"], [273, "R", "end"], [277, "L", "end"], [285, "R", "end"], [288, "L", "flat"], [296, "R", "end"], [305, "L", "flat"], [315, "R", "end"], [324, "R", "flat"], [331, "L", "paired"], [335, "L", "paired"], [347, "L", "paired"], [357, "L", "paired"], [365, "L", "paired"], [375, "L", "paired"], [383, "L", "paired"], [392, "L", "paired"], [401, "L", "paired"], [410, "L", "paired"], [418, "L", "paired"], [426, "L", "paired"], [435, "L", "paired"], [444, "L", "paired"]]}
EOF
