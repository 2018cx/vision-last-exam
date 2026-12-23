#!/usr/bin/env python3
"""Deterministic, strict JSON verifier. No third-party dependencies."""
import argparse
from pathlib import Path
import stat
import json

TASK = "vle/phys-honeycomb-pressure-001"


def unique(items):
    if len(dict(items)) != len(items):
        raise ValueError("duplicate key")
    return dict(items)


def reject(token):
    raise ValueError("invalid numeric type")


def read_answer(p):
    info = p.lstat()
    if not stat.S_ISREG(info.st_mode) or info.st_size > 65536:
        raise ValueError("expected a regular JSON file up to 64 KiB")
    return json.loads(p.read_text(encoding="utf-8"), object_pairs_hook=unique,
                      parse_float=reject, parse_constant=reject)


def validate(obj):
    if type(obj) is not dict or set(obj) != {"readings"}:
        raise ValueError("expected only readings")
    v = obj["readings"]
    if type(v) is not list or len(v) != 23:
        raise ValueError("expected 23 row IDs")
    if any(type(k) is not int for k in v) or set(v) != set(range(1, 24)):
        raise ValueError("expected each integer ID from 1 through 23 once")


def measure(truth, answer):
    hits = sum(a == b for a, b in zip(truth["readings"], answer["readings"]))
    return dict(correct=hits, total=23, continuous_score=hits / 23, passed=hits == 23)


def main():
    parser = argparse.ArgumentParser()
    for name in ("gt", "pred", "reward", "report"):
        parser.add_argument("--" + name, type=Path, required=True)
    args = parser.parse_args()
    truth = json.loads(args.gt.read_text(encoding="utf-8"))
    validate(truth)
    try:
        answer = read_answer(args.pred)
        validate(answer)
    except (ValueError, OSError, OverflowError, RecursionError) as err:
        report = dict(valid_format=False, error=str(err)[:150], continuous_score=0.0,
                      passed=False)
    else:
        report = dict(valid_format=True, **measure(truth, answer))
    report.update(task=TASK, reward=int(report["passed"]))
    args.report.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    args.reward.write_text(str(report["reward"]) + "\n", encoding="ascii")
    print(json.dumps(report))


if __name__ == "__main__":
    main()
