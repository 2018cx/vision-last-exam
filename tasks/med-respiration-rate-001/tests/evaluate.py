#!/usr/bin/env python3
"""Exact agreement with the provisional visual annotation for the one-minute input."""
import argparse
import json
from pathlib import Path


def unique(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError("Duplicate key")
        obj[key] = value
    return obj


def score(pred, target):
    result = dict(task="vle/med-respiration-rate-001", reference=target, reward=0,
                  continuous_score=0.0, valid_format=False, error=None)
    try:
        if pred.stat().st_size > 65536:
            raise ValueError("Answer too large")
        answer = json.loads(pred.read_text(encoding="utf-8"), object_pairs_hook=unique)
        if type(answer) is not dict or set(answer) != {"breaths"}:
            raise ValueError("Expected exactly one key: breaths")
        value = answer["breaths"]
        if type(value) is not int or value < 0:
            raise ValueError("Expected a nonnegative integer")
        delta = abs(value - target)
        result.update(prediction=value, abs_error=delta, valid_format=True,
                      reward=int(delta == 0),
                      continuous_score={0: 1.0, 1: 0.75, 2: 0.5}.get(delta, 0.0))
    except (ValueError, OSError, RecursionError) as exc:
        result["error"] = str(exc)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    for name in ("gt", "pred", "reward", "report"):
        parser.add_argument("--" + name, type=Path, required=True)
    args = parser.parse_args()
    target = json.loads(args.gt.read_text(encoding="utf-8"))["breaths"]
    report = score(args.pred, target)
    args.report.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    args.reward.write_text(str(report["reward"]) + "\n", encoding="utf-8")
    print(json.dumps(report))
