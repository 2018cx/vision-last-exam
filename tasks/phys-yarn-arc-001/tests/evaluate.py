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
    if type(out) is not dict or out.keys() != gt.keys():
        raise ValueError("wrong key set")
    end, angles = out["end"], out["angles"]
    if (type(end) is not list or len(end) != 46
            or any(type(x) is not int for x in end)
            or sorted(end) != list(range(1, 47))):
        raise ValueError("endpoint permutation")
    if (type(angles) is not list or len(angles) != 1035
            or any(type(x) not in (int, float) for x in angles)):
        raise ValueError("angular lifts")
    links = sum(x == y for x, y in zip(end, gt["end"]))
    lifts = sum(abs(x - y) < 180 for x, y in zip(angles, gt["angles"]))
    return dict(reward=int(links == 46 and lifts == 1035),
                correct_endpoints=links, correct_windings=lifts)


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
