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


def equilibrium(tray, pad):
    a, b, sx, sy = pad
    sites = sorted(
        (
            (z - sx * (x - 7.2 * a) - sy * (y - 7.2 * b), x, y, k)
            for x, y, z, k in tray["points"]
            if abs(x - 7.2 * a) < 3.6 and abs(y - 7.2 * b) < 3.6
        ),
        reverse=True,
    )
    c = 0
    moment = -5
    for h, x, y, k in sites:
        if c and h <= moment / c:
            break
        c += k
        moment += h * k
    H = moment / c
    load = [(k * max(0, h - H), x, y, k) for h, x, y, k in sites]
    return (
        sum(f * x for f, x, y, k in load) / 5,
        sum(f * y for f, x, y, k in load) / 5,
        H,
        min(1, sum(f for f, x, y, k in load if k == 4) / 5),
    )


def score(gt, out):
    import math

    if type(out) is not dict or gt.keys() != out.keys():
        raise ValueError("wrong trays")
    errors = []
    for k, tray in gt.items():
        if type(out[k]) is not list or len(out[k]) != len(tray["pads"]):
            raise ValueError("invalid pad count")
        for i, (pad, row) in enumerate(zip(tray["pads"], out[k]), 1):
            if (
                type(row) is not list
                or len(row) != 4
                or any(type(x) not in (int, float) or not math.isfinite(x) for x in row)
                or not 0 <= row[3] <= 1
            ):
                raise ValueError("invalid quantities")
            x, y, h, s = equilibrium(tray, pad)
            bad = []
            if math.hypot(row[0] - x, row[1] - y) > 0.24 + 1e-10:
                bad.append("center")
            if abs(row[2] - h) > 0.12 + 1e-10:
                bad.append("height")
            if abs(row[3] - s) > 0.08 + 1e-10:
                bad.append("share")
            if bad:
                errors.append([k, i, bad])
    return {
        "reward": int(not errors),
        "pads": sum(len(v["pads"]) for v in gt.values()),
        "incorrect_pads": errors,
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
