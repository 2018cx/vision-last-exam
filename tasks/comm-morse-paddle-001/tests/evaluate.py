#!/usr/bin/env python3
"""Evaluator for comm-morse-paddle-001."""

from __future__ import annotations

import argparse
import json
import re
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
    gt_clips: dict[str, str] = gt_data["clips"]
    min_correct = int(gt_data.get("min_correct", len(gt_clips)))
    reward_path = Path(args.reward)
    report_path = Path(args.report)
    pred_path = Path(args.pred)

    if not pred_path.exists():
        report = {"status": "missing_prediction", "correct": 0, "total": len(gt_clips), "reward": 0}
        write_outputs(reward_path, report_path, 0, report)
        print(json.dumps(report))
        return 0

    try:
        pred_data = json.loads(pred_path.read_text(encoding="utf-8"))
    except Exception as exc:
        report = {"status": "invalid_json", "error": str(exc), "correct": 0, "total": len(gt_clips), "reward": 0}
        write_outputs(reward_path, report_path, 0, report)
        print(json.dumps(report))
        return 0

    if not isinstance(pred_data, dict) or not isinstance(pred_data.get("clips"), dict):
        report = {"status": "invalid_schema", "correct": 0, "total": len(gt_clips), "reward": 0}
        write_outputs(reward_path, report_path, 0, report)
        print(json.dumps(report))
        return 0

    pred_clips = pred_data["clips"]
    per_clip: dict[str, dict] = {}
    correct = 0
    invalid_keys: list[str] = []

    for cid, gt_char in sorted(gt_clips.items()):
        raw = pred_clips.get(cid)
        if not isinstance(raw, str):
            invalid_keys.append(cid)
            per_clip[cid] = {"gt": gt_char, "pred": raw, "match": False}
            continue
        norm = raw.strip().upper()
        if not re.fullmatch(r"[A-Z]", norm):
            invalid_keys.append(cid)
            per_clip[cid] = {"gt": gt_char, "pred": norm, "match": False}
            continue
        is_match = norm == gt_char
        if is_match:
            correct += 1
        per_clip[cid] = {"gt": gt_char, "pred": norm, "match": is_match}

    reward = 1 if (not invalid_keys and correct >= min_correct) else 0
    report = {
        "status": "ok" if not invalid_keys else "invalid_values",
        "correct": correct,
        "total": len(gt_clips),
        "min_correct": min_correct,
        "invalid_keys": invalid_keys,
        "reward": reward,
        "per_clip": per_clip,
    }
    write_outputs(reward_path, report_path, reward, report)
    print(f"correct={correct}/{len(gt_clips)} min_correct={min_correct} invalid={len(invalid_keys)} reward={reward}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
