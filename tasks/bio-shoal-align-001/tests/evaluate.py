#!/usr/bin/env python3
"""Deterministic, strict JSON verifier. No third-party dependencies."""
import argparse
from pathlib import Path
import stat
import json

TASK = "vle/bio-shoal-align-001"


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
    if type(obj) is not dict or set(obj) != {"matches"}:
        raise ValueError("expected only matches")
    matches = obj["matches"]
    if type(matches) is not dict or set(matches) != {f"T{i}" for i in range(1, 9)}:
        raise ValueError("expected clips T1 through T8")
    fronts = []
    for rec in matches.values():
        if type(rec) is not dict or set(rec) != {"front", "start"}:
            raise ValueError("expected front and start")
        if type(rec["front"]) is not str:
            raise ValueError("expected string clip ID")
        fronts.append(rec["front"])
        if type(rec["start"]) is not int or not 1 <= rec["start"] <= 13:
            raise ValueError("expected an integer start from 1 to 13")
    if set(fronts) != {f"F{i}" for i in range(1, 9)}:
        raise ValueError("each front clip must appear once")


def measure(truth, answer):
    hits = synced = 0
    detail = {}
    for key, target in truth["matches"].items():
        prediction = answer["matches"][key]
        same = target["front"] == prediction["front"]
        error = abs(target["start"] - prediction["start"]) if same else None
        hits += int(same)
        synced += int(error == 0)
        detail[key] = dict(correct_clip=same, frame_error=error)
    return dict(per_clip=detail, pairs=hits, exact_pairs=synced,
                continuous_score=synced / 8, passed=synced == 8)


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
