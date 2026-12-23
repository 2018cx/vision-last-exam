#!/usr/bin/env python3
"""Deterministic verifier for trans-superzoom-text-002."""
import argparse
import json
import re
import sys
from pathlib import Path


def normalize_text(raw) -> str:
    if not isinstance(raw, str):
        return ""
    return re.sub(r"\s+", "", raw.strip()).upper()


def levenshtein(a: str, b: str) -> int:
    if len(a) < len(b):
        a, b = b, a
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, start=1):
        curr = [i]
        for j, cb in enumerate(b, start=1):
            cost = 0 if ca == cb else 1
            curr.append(min(curr[j - 1] + 1, prev[j] + 1, prev[j - 1] + cost))
        prev = curr
    return prev[-1]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--gt", required=True, type=Path)
    parser.add_argument("--pred", required=True, type=Path)
    parser.add_argument("--reward", required=True, type=Path)
    parser.add_argument("--report", required=True, type=Path)
    args = parser.parse_args()

    gt_data = json.loads(args.gt.read_text(encoding="utf-8"))
    gt_text = normalize_text(gt_data["text"])

    report = {
        "task": "vle/trans-superzoom-text-002",
        "gt_text": gt_text,
        "pred_text": None,
        "valid_format": False,
        "edit_distance": len(gt_text),
        "cer": 1.0,
        "exact_match": False,
        "reward": 0.0,
        "error": None,
    }

    if not args.pred.exists():
        report["error"] = f"prediction file not found: {args.pred}"
    else:
        try:
            pred_data = json.loads(args.pred.read_text(encoding="utf-8"))
        except Exception as e:
            pred_data = None
            report["error"] = f"invalid JSON: {e}"

        if isinstance(pred_data, dict) and isinstance(pred_data.get("text"), str):
            pred_text = normalize_text(pred_data["text"])
            report["pred_text"] = pred_text
            if len(pred_text) > 0:
                report["valid_format"] = True
                dist = levenshtein(pred_text, gt_text)
                cer = dist / max(len(gt_text), 1)
                reward = round(max(0.0, 1.0 - cer), 6)
                report["edit_distance"] = dist
                report["cer"] = round(cer, 6)
                report["exact_match"] = (pred_text == gt_text)
                report["reward"] = reward
            else:
                report["error"] = "field 'text' must be a non-empty string"
        elif report["error"] is None:
            report["error"] = "JSON must be an object containing a string field 'text'"

    # VLE_BINARY_PASS_GATE
    report["continuous_score"] = report["reward"]
    report["passed"] = bool(report.get("valid_format") and report.get("exact_match"))
    report["reward"] = 1 if report["passed"] else 0

    args.reward.parent.mkdir(parents=True, exist_ok=True)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.reward.write_text(f"{report['reward']}\n", encoding="utf-8")
    args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
