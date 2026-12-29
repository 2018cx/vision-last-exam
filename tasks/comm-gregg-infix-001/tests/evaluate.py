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
        raise ValueError("wrong files")
    seen = set()
    wrong = {}
    for k, ref in gt.items():
        a = out[k]
        if type(a) is not list or len(a) != len(ref):
            raise ValueError("wrong length")
        for i, n in enumerate(a, 1):
            if type(n) is not str or n in seen:
                raise ValueError("invalid link")
            seen.add(n)
            if n != ref[i - 1]:
                wrong.setdefault(k, []).append(i)
    if seen != {n for v in gt.values() for n in v}:
        raise ValueError("invalid cells")
    total = len(seen)
    bad = sum(len(row) for row in wrong.values())
    return {
        "reward": int(not wrong),
        "entries": total,
        "mismatches": bad,
        "misfiled_positions": wrong,
    }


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
