#!/bin/sh
set -eu
WORK=${VLE_WORKSPACE_DIR:-/workspace}
ASSETS=${VLE_ASSETS_DIR:-$WORK/assets}
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 "$(dirname "$0")/restore.py" "$ASSETS" "$WORK/restored"
ASSETS="$WORK/restored"
python3 "$(dirname "$0")/joint_fit.py" "$ASSETS" "$WORK/poses.json"
python3 "$(dirname "$0")/polish.py" "$ASSETS" "$WORK/poses.json"
python3 "$(dirname "$0")/fit_lens.py" "$ASSETS" "$WORK/poses.json" "$WORK/calibrated.json"
python3 "$(dirname "$0")/refine_transitions.py" "$ASSETS" "$WORK/calibrated.json" "$WORK/final_poses.json"
python3 "$(dirname "$0")/ray_answer.py" "$ASSETS" "$WORK/final_poses.json" "$WORK/answer.json"
