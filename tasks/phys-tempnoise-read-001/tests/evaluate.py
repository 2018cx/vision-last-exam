#!/usr/bin/env python3
"""Deterministic verifier for phys-tempnoise-read-001."""
import argparse
import json
import re
import sys
from pathlib import Path


def norm(s: str) -> str:
    return re.sub(r"[^A-Z0-9]", "", str(s).strip().upper())


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--gt", required=True, type=Path)
    parser.add_argument("--pred", required=True, type=Path)
    parser.add_argument("--reward", required=True, type=Path)
    parser.add_argument("--report", required=True, type=Path)
    args = parser.parse_args()

    gt_code = norm(json.loads(args.gt.read_text(encoding="utf-8"))["code"])
    report = {
        "task": "vle/phys-tempnoise-read-001",
        "gt_code": gt_code,
        "pred_code": None,
        "valid_format": False,
        "matched_chars": 0,
        "total_chars": len(gt_code),
        "exact_match": False,
        "continuous_score": 0.0,
        "passed": False,
        "reward": 0,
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
        if isinstance(pred_data, dict) and isinstance(pred_data.get("code"), str):
            pc = norm(pred_data["code"])
            report["pred_code"] = pc
            report["valid_format"] = True
            matched = sum(1 for a, b in zip(gt_code, pc) if a == b)
            report["matched_chars"] = matched
            report["continuous_score"] = round(matched / max(1, len(gt_code)), 6)
            report["exact_match"] = (pc == gt_code)
            report["passed"] = report["exact_match"]
            report["reward"] = 1 if report["passed"] else 0
        elif report["error"] is None:
            report["error"] = "JSON must be an object with string field 'code'"

    args.reward.parent.mkdir(parents=True, exist_ok=True)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.reward.write_text(f"{report['reward']}\n", encoding="utf-8")
    args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
