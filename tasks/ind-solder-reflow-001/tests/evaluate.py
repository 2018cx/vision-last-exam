#!/usr/bin/env python3
"""Evaluator for ind-solder-reflow-001."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def write_outputs(reward_path: Path, report_path: Path, reward: int, report: dict) -> None:
    reward_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.parent.mkdir(parents=True, exist_ok=True)
    reward_path.write_text(f"{reward}\n", encoding="utf-8")
    report_path.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--gt", required=True)
    parser.add_argument("--pred", required=True)
    parser.add_argument("--reward", required=True)
    parser.add_argument("--report", required=True)
    args = parser.parse_args()

    gt_data = json.loads(Path(args.gt).read_text(encoding="utf-8"))
    gt_joints: dict[str, dict] = gt_data["joints"]
    valid_components = set(gt_data["valid_components"])
    valid_defects = set(gt_data["valid_defects"])
    min_correct = int(gt_data.get("min_correct", len(gt_joints)))
    reward_path = Path(args.reward)
    report_path = Path(args.report)
    pred_path = Path(args.pred)

    if not pred_path.exists():
        report = {"status": "missing_prediction", "correct": 0, "total": len(gt_joints), "reward": 0}
        write_outputs(reward_path, report_path, 0, report)
        print(json.dumps(report))
        return 0

    try:
        pred_data = json.loads(pred_path.read_text(encoding="utf-8"))
    except Exception as exc:
        report = {"status": "invalid_json", "error": str(exc), "correct": 0, "total": len(gt_joints), "reward": 0}
        write_outputs(reward_path, report_path, 0, report)
        print(json.dumps(report))
        return 0

    if not isinstance(pred_data, dict) or not isinstance(pred_data.get("joints"), dict):
        report = {"status": "invalid_schema", "correct": 0, "total": len(gt_joints), "reward": 0}
        write_outputs(reward_path, report_path, 0, report)
        print(json.dumps(report))
        return 0

    pred_joints = pred_data["joints"]
    per_joint: dict[str, dict] = {}
    invalid_keys: list[str] = []
    correct = 0

    for jid, g in sorted(gt_joints.items()):
        p = pred_joints.get(jid)
        if not isinstance(p, dict) or not isinstance(p.get("component"), str) or not isinstance(p.get("defect"), str):
            invalid_keys.append(jid)
            per_joint[jid] = {"gt": g, "pred": p, "match": False}
            continue
        pc = p["component"].strip().lower()
        pd = p["defect"].strip().lower()
        if pc not in valid_components or pd not in valid_defects:
            invalid_keys.append(jid)
            per_joint[jid] = {"gt": g, "pred": {"component": pc, "defect": pd}, "match": False}
            continue
        is_match = (pc == g["component"]) and (pd == g["defect"])
        if is_match:
            correct += 1
        per_joint[jid] = {"gt": g, "pred": {"component": pc, "defect": pd}, "match": is_match}

    reward = 1 if (not invalid_keys and correct >= min_correct) else 0
    report = {
        "status": "ok" if not invalid_keys else "invalid_values",
        "correct": correct,
        "total": len(gt_joints),
        "min_correct": min_correct,
        "invalid_keys": invalid_keys,
        "reward": reward,
        "per_joint": per_joint,
    }
    write_outputs(reward_path, report_path, reward, report)
    print(f"correct={correct}/{len(gt_joints)} min_correct={min_correct} invalid={len(invalid_keys)} reward={reward}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
