"""Offline verifier for centimeter measurements."""
import argparse
from decimal import Decimal, DecimalException
import json
import math
from pathlib import Path
import stat


def unique_object(items):
    obj = dict(items)
    if len(obj) != len(items):
        raise ValueError("duplicate JSON key")
    return obj


def parse(path):
    if not stat.S_ISREG(path.lstat().st_mode):
        raise ValueError("expected a regular answer file")
    with path.open("rb") as stream:
        data = stream.read(8193)
    if len(data) > 8192:
        raise ValueError("answer exceeds 8 KiB")
    obj = json.loads(data.decode("utf-8-sig"), object_pairs_hook=unique_object,
                     parse_int=Decimal, parse_float=Decimal, parse_constant=Decimal)
    return obj


def score(pred, gt):
    targets = gt["measurements_cm"]
    if not isinstance(pred, dict) or set(pred) != set(targets):
        raise ValueError("expected exactly the requested measurement fields")
    tolerance = Decimal(str(gt["tolerance_cm"]))
    checks = {}
    errors = {}
    for key, ref in targets.items():
        value = pred[key]
        if not isinstance(value, Decimal) or not value.is_finite() or value < 0:
            raise ValueError("each measurement must be a finite nonnegative JSON number")
        if not math.isfinite(float(value)):
            raise ValueError("measurement out of range")
        target = Decimal(str(ref))
        # Do not round a value onto a passing boundary.
        checks[key] = target - tolerance <= value <= target + tolerance
        errors[key] = float(abs(value - target))
    return {"reward": int(all(checks.values())), "checks": checks,
            "absolute_errors_cm": errors, "max_error_cm": max(errors.values()),
            "continuous_score": sum(checks.values()) / len(checks)}


def main():
    parser = argparse.ArgumentParser()
    for arg in ("gt", "pred", "report", "reward"):
        parser.add_argument("--" + arg, type=Path, required=True)
    args = parser.parse_args()
    gt = json.loads(args.gt.read_text(encoding="utf-8"))
    try:
        report = score(parse(args.pred), gt)
    except (ValueError, OSError, DecimalException, RecursionError) as exc:
        report = {"reward": 0, "continuous_score": 0.0, "valid_format": False,
                  "error": str(exc)[:150]}
    args.report.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    args.reward.write_text(str(report["reward"]) + "\n", encoding="ascii")
    print(json.dumps(report, allow_nan=False))


if __name__ == "__main__":
    main()
