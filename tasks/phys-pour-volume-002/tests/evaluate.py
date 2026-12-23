"""Offline verifier for one measured water pour."""
import argparse
from decimal import Decimal, DecimalException, localcontext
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
    if not isinstance(obj, dict) or set(obj) != {"volume_ml"}:
        raise ValueError("expected a single volume_ml field")
    value = obj["volume_ml"]
    if not isinstance(value, Decimal) or not value.is_finite() or value < 0:
        raise ValueError("volume_ml must be a finite nonnegative JSON number")
    if not math.isfinite(float(value)):
        raise ValueError("volume_ml is out of range")
    return value


def score(value, gt):
    target = gt["volume_ml"]
    tolerance = gt["tolerance_ml"]
    # Compare against the inclusive integer bounds before rounding diagnostics.
    passed = target - tolerance <= value <= target + tolerance
    with localcontext() as ctx:
        ctx.prec = max(32, len(value.as_tuple().digits) + 4)
        error = abs(value - target)
        similarity = max(0.0, 1.0 - float(error / target))
    return {
        "reward": int(passed),
        "continuous_score": similarity,
        "valid_format": True,
        "pred_volume_ml": str(value),
        "absolute_error_ml": float(error),
        "absolute_error_ml_exact": str(error),
        "tolerance_ml": tolerance,
    }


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
