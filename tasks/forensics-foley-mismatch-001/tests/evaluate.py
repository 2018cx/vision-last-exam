#!/usr/bin/env python3
"""Evaluator for forensics-foley-mismatch-001."""
import argparse
import json
from pathlib import Path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gt", required=True)
    ap.add_argument("--pred", required=True)
    ap.add_argument("--reward", required=True)
    ap.add_argument("--report", required=True)
    args = ap.parse_args()

    gt = json.loads(Path(args.gt).read_text())
    gt_clips = gt["clips"]
    min_correct = int(gt.get("min_correct", len(gt_clips)))

    try:
        pred = json.loads(Path(args.pred).read_text())
    except Exception as e:
        Path(args.reward).write_text("0\n")
        Path(args.report).write_text(json.dumps({"passed": False, "error": f"Invalid JSON: {e}"}, indent=2))
        return

    pred_clips = pred.get("clips", {}) if isinstance(pred, dict) else {}
    if not isinstance(pred_clips, dict):
        pred_clips = {}

    correct = 0
    per_clip = {}
    for k, expected in gt_clips.items():
        got = pred_clips.get(str(k), pred_clips.get(int(k) if str(k).isdigit() else k))
        if isinstance(got, str):
            got = got.strip().lower()
        ok = (got == expected)
        if ok:
            correct += 1
        per_clip[str(k)] = {"expected": expected, "predicted": got, "correct": ok}

    passed = correct >= min_correct
    Path(args.reward).write_text("1\n" if passed else "0\n")
    Path(args.report).write_text(json.dumps({
        "passed": passed,
        "correct": correct,
        "total": len(gt_clips),
        "min_correct": min_correct,
        "accuracy": round(correct / len(gt_clips), 4),
        "per_clip": per_clip,
    }, indent=2))


if __name__ == "__main__":
    main()
