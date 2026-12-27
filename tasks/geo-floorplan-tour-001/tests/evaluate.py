#!/usr/bin/env python3
"""Verifier for geo-floorplan-tour-001 (Harbor 1.4 strict binary reward)."""

import argparse
import json
from pathlib import Path


def unique_object(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError("duplicate JSON key")
        obj[key] = value
    return obj


def fail_result(reason: str, reward_path: Path, report_path: Path) -> None:
    report = {
        "task": "geo-floorplan-tour-001",
        "reward": 0,
        "continuous_score": 0.0,
        "error": reason,
    }
    reward_path.write_text("0\n", encoding="utf-8")
    report_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"FAIL: {reason}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--gt", required=True)
    parser.add_argument("--pred", required=True)
    parser.add_argument("--reward", required=True)
    parser.add_argument("--report", required=True)
    args = parser.parse_args()

    gt_path = Path(args.gt)
    pred_path = Path(args.pred)
    reward_path = Path(args.reward)
    report_path = Path(args.report)

    gt = json.loads(gt_path.read_text(encoding="utf-8"))
    gt_matches = gt["matches"]
    min_correct = int(gt["thresholds"]["min_correct"])
    expected_walks = set(gt_matches.keys())
    all_plans = set(gt.get("plan_rotations_deg", {}).keys()) or set(gt_matches.values())

    if not pred_path.is_file():
        fail_result(f"Prediction file not found: {pred_path}", reward_path, report_path)
        return 0

    try:
        pred = json.loads(pred_path.read_text(encoding="utf-8"), object_pairs_hook=unique_object)
    except Exception as exc:
        fail_result(f"Malformed JSON in {pred_path}: {exc}", reward_path, report_path)
        return 0

    if not isinstance(pred, dict) or set(pred) != {"matches"} or not isinstance(pred["matches"], dict):
        fail_result("Top-level JSON must contain exactly one 'matches' object.", reward_path, report_path)
        return 0

    pred_matches = pred["matches"]
    if set(pred_matches.keys()) != expected_walks:
        missing = sorted(expected_walks - set(pred_matches.keys()))
        extra = sorted(set(pred_matches.keys()) - expected_walks)
        fail_result(f"Video key mismatch (missing={missing[:5]}, extra={extra[:5]}).", reward_path, report_path)
        return 0

    vals = []
    for k in sorted(expected_walks):
        v = pred_matches[k]
        if not isinstance(v, str) or v not in all_plans:
            fail_result(f"Invalid floorplan {v!r} for {k}.", reward_path, report_path)
            return 0
        vals.append(v)

    if len(set(vals)) != len(expected_walks):
        fail_result("Predictions must assign 8 distinct floorplans (duplicate floorplans found).", reward_path, report_path)
        return 0

    per_video = {}
    correct = 0
    for wk in sorted(expected_walks):
        ok = (pred_matches[wk] == gt_matches[wk])
        if ok:
            correct += 1
        per_video[wk] = {"pred": pred_matches[wk], "correct": ok}

    total = len(expected_walks)
    continuous_score = correct / total
    reward = 1 if correct >= min_correct else 0

    report = {
        "task": "geo-floorplan-tour-001",
        "reward": reward,
        "continuous_score": round(continuous_score, 4),
        "correct": correct,
        "total": total,
        "thresholds": gt["thresholds"],
        "per_video": per_video,
    }
    reward_path.write_text(f"{reward}\n", encoding="utf-8")
    report_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"correct={correct}/{total} continuous_score={continuous_score:.4f} -> reward={reward}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
