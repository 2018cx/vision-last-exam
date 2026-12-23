#!/usr/bin/env python3
"""Verify cross-pass camera revisits against held-out motion capture."""
import argparse
import json
import math
from pathlib import Path
import stat


def distinct(pairs):
    out = {}
    for key, value in pairs:
        if key in out:
            raise ValueError("duplicate key")
        out[key] = value
    return out


def invalid_constant(token):
    raise ValueError("numbers must be finite")


def parse(path, anchors):
    info = path.lstat()
    if not stat.S_ISREG(info.st_mode) or info.st_size > 65536:
        raise ValueError("expected a regular JSON file up to 64 KiB")
    obj = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=distinct,
                     parse_constant=invalid_constant)
    if not isinstance(obj, dict) or set(obj) != {"visits"}:
        raise ValueError("expected only visits")
    rows = obj["visits"]
    if not isinstance(rows, dict) or set(rows) != set(anchors):
        raise ValueError("use each listed anchor as a key exactly once")
    for key, row in rows.items():
        if not isinstance(row, dict) or set(row) != {"frame", "covered", "offset_cm"}:
            raise ValueError("invalid fields for anchor " + key)
        frame = row["frame"]
        lo, hi = (101, 180) if int(key) <= 100 else (1, 100)
        if type(frame) is not int or not lo <= frame <= hi:
            raise ValueError("frame must be an integer in the opposite pass")
        if type(row["covered"]) is not bool:
            raise ValueError("covered must be a boolean")
        xyz = row["offset_cm"]
        if not isinstance(xyz, list) or len(xyz) != 3:
            raise ValueError("expected three coordinates")
        if any(type(x) not in (int, float) or not math.isfinite(x) or abs(x) > 1000 for x in xyz):
            raise ValueError("offset components must be finite numbers from -1000 to 1000")
    return rows


def judge(path, gt):
    truth, scoring = gt["anchors"], gt["scoring"]
    report = {
        "task": "vle/art-camera-revisit-001",
        "valid_format": False,
        "reward": 0,
        "passed": False,
        "pass_thresholds": scoring,
        "continuous_score": 0.0,
        "correct_coverage": 0,
        "correct_frames": 0,
        "correct_offsets": 0,
        "per_query": {},
        "error": None,
    }
    try:
        predictions = parse(path, truth)
    except (OSError, ValueError, RecursionError, OverflowError) as error:
        report["error"] = str(error)[:200]
        return report
    report["valid_format"] = True
    for key, anchor in truth.items():
        row = predictions[key]
        hit_ok = row["covered"] == anchor["covered"]
        target = anchor["accepted_offsets_cm"].get(str(row["frame"]))
        frame_ok = target is not None
        error = math.dist(row["offset_cm"], target) if frame_ok else None
        offset_ok = frame_ok and error <= scoring["offset_tolerance_cm"] + 1e-9
        report["correct_coverage"] += hit_ok
        report["correct_frames"] += frame_ok
        report["correct_offsets"] += offset_ok
        report["per_query"][key] = {
            "prediction": row,
            "covered": anchor["covered"],
            "nearest_frame": anchor["nearest_frame"],
            "nearest_cm": anchor["nearest_cm"],
            "coverage_correct": hit_ok,
            "frame_correct": frame_ok,
            "offset_error_cm": error,
            "passed": hit_ok and frame_ok and offset_ok,
        }
    total = sum(report[k] for k in ("correct_coverage", "correct_frames", "correct_offsets"))
    report["continuous_score"] = total / (3 * len(truth))
    report["passed"] = total == 3 * len(truth)
    report["reward"] = int(report["passed"])
    return report


def main():
    parser = argparse.ArgumentParser()
    for key in ("gt", "pred", "reward", "report"):
        parser.add_argument("--" + key, type=Path, required=True)
    args = parser.parse_args()
    gt = json.loads(args.gt.read_text(encoding="utf-8"), object_pairs_hook=distinct)
    result = judge(args.pred, gt)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.reward.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    args.reward.write_text(str(result["reward"]) + "\n", encoding="utf-8")
    print(json.dumps({k: result[k] for k in ("reward", "valid_format", "continuous_score", "error")}))


if __name__ == "__main__":
    main()
