"""Deterministic offline verifier."""

import argparse
import json
from pathlib import Path


def distinct(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("duplicate key")
    return obj


def invalid(_):
    raise ValueError("nonfinite value")


def score(gt, out):
    if type(out) is not list or len(out) != len(gt):
        raise ValueError("row count")
    for row in out:
        if (
            type(row) is not list
            or len(row) not in (2, 3)
            or not all(type(x) is str for x in row)
        ):
            raise ValueError("row shape")
    frames = [v for row in out for v in row]
    expected = {v for row in gt for v in row}
    valid = len(frames) == len(expected) and set(frames) == expected
    rows = [tuple(sorted(r)) if len(r) <= 2 else (r[0], *sorted(r[1:])) for r in out]
    target = set(map(tuple, gt))
    members = {tuple(sorted(row)) for row in gt}
    grouped = sum(tuple(sorted(row)) in members for row in rows)
    match = target.intersection(rows)
    return dict(
        reward=int(valid and len(match) == len(gt)),
        exact_triggers=len(match),
        correct_groups=grouped,
        total=len(gt),
        inventory_valid=valid,
        incorrect_rows_1_based=[i + 1 for i, r in enumerate(rows) if r not in target],
    )


def main():
    parser = argparse.ArgumentParser()
    for name in ("gt", "pred", "reward", "report"):
        parser.add_argument("--" + name, required=True, type=Path)
    args = parser.parse_args()
    truth = json.loads(args.gt.read_text(encoding="utf-8"))
    try:
        answer = json.loads(
            args.pred.read_text(encoding="utf-8"),
            object_pairs_hook=distinct,
            parse_constant=invalid,
        )
        result = score(truth, answer)
    except (OSError, ValueError, RecursionError, OverflowError, TypeError):
        result = {"reward": 0, "error": "Invalid or missing submission"}
    args.report.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    args.reward.write_text(str(result["reward"]) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
