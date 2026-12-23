#!/usr/bin/env python3
"""Score estimates against the manually transcribed display readings."""
import argparse
import json
from decimal import Decimal, InvalidOperation
from pathlib import Path


def unique_object(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError("duplicate key: " + key)
        obj[key] = value
    return obj


def evaluate(gt, pred_file):
    target = gt["bpm"]
    report = {"task": "vle/med-rppg-recovery-001", "valid_format": False,
              "reward": 0, "error": None, "per_window": {}, "mae_bpm": None}
    try:
        if pred_file.stat().st_size > 65536:
            raise ValueError("answer too large")
        data = json.loads(pred_file.read_text(encoding="utf-8"), parse_float=Decimal,
                          parse_int=Decimal, object_pairs_hook=unique_object)
        if not isinstance(data, dict) or set(data) != {"bpm"}:
            raise ValueError("expected exactly one bpm object")
        values = data["bpm"]
        if not isinstance(values, dict) or set(values) != set(target):
            raise ValueError("expected exactly keys A through F")
        for key, value in values.items():
            if not isinstance(value, Decimal) or not value.is_finite() or value < 0:
                raise ValueError("invalid numeric estimate for " + key)
        report["valid_format"] = True
        errors = []
        for key, bpm in target.items():
            value = values[key]
            if value > Decimal("1e100"):
                report["error"] = "estimate exceeds reference tolerance"
                return report
            error = abs(value - Decimal(str(bpm)))
            errors.append(error)
            report["per_window"][key] = {
                "reference_bpm": bpm, "prediction_bpm": float(value),
                "abs_error_bpm": float(error), "within_tolerance": error <= gt["max_abs_error_bpm"]}
        report["mae_bpm"] = float(sum(errors) / len(errors))
        report["max_abs_error_bpm"] = float(max(errors))
        report["reward"] = int(max(errors) <= gt["max_abs_error_bpm"] and
                               sum(errors) <= len(errors) * gt["max_mae_bpm"])
    except (OSError, ValueError, InvalidOperation, RecursionError) as exc:
        report["error"] = str(exc)
    return report


def main():
    parser = argparse.ArgumentParser()
    for name in ("gt", "pred", "reward", "report"):
        parser.add_argument("--" + name, type=Path, required=True)
    args = parser.parse_args()
    gt = json.loads(args.gt.read_text(encoding="utf-8"))
    result = evaluate(gt, args.pred)
    args.report.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    args.reward.write_text(str(result["reward"]) + "\n", encoding="utf-8")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
