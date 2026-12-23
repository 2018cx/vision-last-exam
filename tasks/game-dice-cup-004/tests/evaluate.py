"""Offline, exact comparison of upper faces after the last shake."""
import argparse
import json
from pathlib import Path
import stat


def unique_keys(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("duplicate JSON key")
    return obj


def read_answer(path):
    if not stat.S_ISREG(path.lstat().st_mode):
        raise ValueError("expected a regular file")
    with path.open("rb") as stream:
        data = stream.read(8193)
    if len(data) > 8192:
        raise ValueError("answer exceeds 8 KiB")
    return json.loads(data.decode("utf-8-sig"), object_pairs_hook=unique_keys)


def face(n):
    if type(n) is not int or not 1 <= n <= 6:
        raise ValueError("each upper face must be an integer from 1 to 6")
    return n


def faces(values):
    if not isinstance(values, list) or not values:
        raise ValueError("expected a nonempty array of faces")
    return sorted(face(n) for n in values)


def score(pred, gt):
    if not isinstance(pred, dict) or set(pred) != set(gt):
        raise ValueError("incorrect answer fields")
    if "face" in gt:
        checks = {"face": face(pred["face"]) == gt["face"]}
    else:
        # Sort within a type only. Repeated values must retain their multiplicity.
        checks = {k: faces(pred[k]) == faces(gt[k]) for k in gt}
    return {"reward": int(all(checks.values())), "checks": checks,
            "continuous_score": sum(checks.values()) / len(checks)}


def main():
    parser = argparse.ArgumentParser()
    for key in ("gt", "pred", "report", "reward"):
        parser.add_argument("--" + key, type=Path, required=True)
    args = parser.parse_args()
    gt = json.loads(args.gt.read_text(encoding="utf-8"))
    try:
        report = score(read_answer(args.pred), gt)
    except (ValueError, OSError, RecursionError) as exc:
        report = {"reward": 0, "continuous_score": 0.0, "error": str(exc)[:160]}
    args.report.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    args.reward.write_text(str(report["reward"]) + "\n", encoding="ascii")
    print(json.dumps(report))


if __name__ == "__main__":
    main()
