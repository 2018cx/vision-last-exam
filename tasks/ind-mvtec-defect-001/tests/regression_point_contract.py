"""Run against the bundled ground truth/masks: python tests/regression_point_contract.py."""
import argparse
import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image
from scipy.ndimage import distance_transform_edt


def main():
    tests = Path(__file__).resolve().parent
    ap = argparse.ArgumentParser()
    ap.add_argument("--evaluator", type=Path, default=tests / "evaluate.py")
    args = ap.parse_args()
    gt_path = tests / "gt.json"
    gt = json.loads(gt_path.read_text(encoding="utf-8"))
    oracle = {"items": {
        iid: {"status": item["status"], "defect_type": item["defect_type"],
              "point": item.get("oracle_point")}
        for iid, item in gt["items"].items()
    }}

    def with_point(iid, value):
        p = copy.deepcopy(oracle)
        p["items"][iid]["point"] = value
        return p

    missing = copy.deepcopy(oracle)
    del missing["items"]["item_02"]["point"]
    wrong_class = copy.deepcopy(oracle)
    wrong_class["items"]["item_02"]["defect_type"] = "bent_lead"
    mask = np.asarray(Image.open(tests / "masks" / gt["items"]["item_01"]["mask_file"]).convert("L")) > 127
    distance = distance_transform_edt(~mask)
    y16, x16 = np.argwhere(distance == 16)[0]
    y17, x17 = np.argwhere(distance == 17)[0]
    cases = [
        ("oracle", oracle, 1),
        ("nop", None, 0),
        ("good_non_null", with_point("item_02", [27, 42]), 0),
        ("good_missing_point", missing, 0),
        ("second_good_non_null", with_point("item_05", [0, 0]), 0),
        ("good_wrong_class", wrong_class, 0),
        ("defective_null", with_point("item_01", None), 0),
        ("defective_16px", with_point("item_01", [int(x16), int(y16)]), 1),
        ("defective_17px", with_point("item_01", [int(x17), int(y17)]), 0),
    ]
    failures = []
    for name, answer, expected in cases:
        with tempfile.TemporaryDirectory() as temp:
            temp = Path(temp)
            pred, reward, report = temp / "answer.json", temp / "reward.txt", temp / "report.json"
            if answer is not None:
                pred.write_text(json.dumps(answer), encoding="utf-8")
            run = subprocess.run(
                [sys.executable, str(args.evaluator.resolve()), "--gt", str(gt_path),
                 "--pred", str(pred), "--reward", str(reward), "--report", str(report)],
                capture_output=True, text=True,
            )
            actual = reward.read_text(encoding="utf-8").strip() if reward.exists() else "missing"
            reported = json.loads(report.read_text(encoding="utf-8"))["reward"] if report.exists() else "missing"
            print(f"{name}: exit={run.returncode}, reward={actual}, report={reported}, expected={expected}", flush=True)
            if run.returncode != 0 or actual != str(expected) or reported != expected:
                failures.append(name)
    if failures:
        raise AssertionError(f"Regression failure: {failures}")


if __name__ == "__main__":
    main()
