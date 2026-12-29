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
    pages = {v[:4] for v in gt.values()}
    valid = {f"{page}-{i:02}" for page in pages for i in range(1, 31)}
    if not all(type(v) is str and v in valid for v in out.values()) or len(
        set(out.values())
    ) != len(gt):
        raise ValueError("invalid or repeated physical row")
    errors = sorted(k for k in gt if gt[k] != out[k])
    return {"reward": int(not errors), "incorrect_cards": errors}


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
