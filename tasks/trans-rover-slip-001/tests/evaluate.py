#!/usr/bin/env python3
"""Match camera clips to string-potentiometer and wheel-rotation records."""
import argparse
import json
import stat
from pathlib import Path


def unique(pairs):
    data = {}
    for key, value in pairs:
        if key in data:
            raise ValueError("Duplicate JSON key")
        data[key] = value
    return data


def validate(data):
    if not isinstance(data, dict) or set(data) != {"records"}:
        raise ValueError("Expected an object with only the records field")
    values = data["records"]
    if not isinstance(values, list) or len(values) != 30:
        raise ValueError("Expected exactly 30 record numbers")
    if any(type(v) is not int for v in values) or sorted(values) != list(range(1, 31)):
        raise ValueError("Use each integer from 1 through 30 exactly once")
    return values


def judge(gt, path):
    truth = validate(gt)
    report = {
        "task": "vle/trans-rover-slip-001", "passed": False, "reward": 0,
        "valid_format": False, "error": None, "continuous_score": 0.0
    }
    try:
        info = path.lstat()
        if not stat.S_ISREG(info.st_mode) or info.st_size > 16384:
            raise ValueError("Expected a regular file up to 16 KiB")
        submitted = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)
        pred = validate(submitted)
    except (OSError, ValueError, RecursionError, OverflowError) as exc:
        report["error"] = str(exc)[:200]
        return report
    hits = sum(a == b for a, b in zip(truth, pred))
    match = hits == 30
    report.update(reward=int(match), passed=match, valid_format=True,
                  matches=hits, continuous_score=hits / 30)
    return report


def main():
    parser = argparse.ArgumentParser()
    for key in ("gt", "pred", "reward", "report"):
        parser.add_argument("--" + key, type=Path, required=True)
    args = parser.parse_args()
    report = judge(json.loads(args.gt.read_text(encoding="utf-8")), args.pred)
    args.reward.parent.mkdir(parents=True, exist_ok=True)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
    args.reward.write_text(str(report["reward"]) + "\n")
    print(json.dumps(report, allow_nan=False))


if __name__ == "__main__":
    main()
