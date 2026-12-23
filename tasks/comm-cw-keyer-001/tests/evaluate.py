#!/usr/bin/env python3
"""Deterministic verifier for comm-cw-keyer-001."""
import argparse
import json
import re
import sys
from pathlib import Path


def normalize_cw(text: str) -> str:
    """Uppercase, normalize <AR>/AR prosign variants to '+', strip whitespace for exact symbol sequence."""
    s = text.strip().upper()
    s = re.sub(r"<\s*AR\s*>", "+", s)
    s = re.sub(r"\[\s*AR\s*\]", "+", s)
    s = re.sub(r"\bAR\b", "+", s)
    s = re.sub(r"[^A-Z0-9+]", "", s)
    return s


def levenshtein(a: str, b: str) -> int:
    n, m = len(a), len(b)
    if n == 0:
        return m
    if m == 0:
        return n
    prev = list(range(m + 1))
    curr = [0] * (m + 1)
    for i in range(1, n + 1):
        curr[0] = i
        ai = a[i - 1]
        for j in range(1, m + 1):
            cost = 0 if ai == b[j - 1] else 1
            curr[j] = min(prev[j] + 1, curr[j - 1] + 1, prev[j - 1] + cost)
        prev, curr = curr, prev
    return prev[m]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--gt", required=True, type=Path)
    parser.add_argument("--pred", required=True, type=Path)
    parser.add_argument("--reward", required=True, type=Path)
    parser.add_argument("--report", required=True, type=Path)
    args = parser.parse_args()

    gt_data = json.loads(args.gt.read_text(encoding="utf-8"))
    gt_raw = gt_data["text"]
    gt_norm = normalize_cw(gt_raw)

    report = {
        "task": "vle/comm-cw-keyer-001",
        "gt_text": gt_raw,
        "gt_normalized": gt_norm,
        "gt_symbol_count": len(gt_norm),
        "pred_text": None,
        "pred_normalized": None,
        "valid_format": False,
        "edit_distance": len(gt_norm),
        "cer": 1.0,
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

        if isinstance(pred_data, dict) and isinstance(pred_data.get("text"), str):
            pred_raw = pred_data["text"]
            pred_norm = normalize_cw(pred_raw)
            report["pred_text"] = pred_raw
            report["pred_normalized"] = pred_norm
            report["valid_format"] = True

            dist = levenshtein(pred_norm, gt_norm)
            cer = dist / len(gt_norm) if len(gt_norm) > 0 else (0.0 if len(pred_norm) == 0 else 1.0)
            report["edit_distance"] = dist
            report["cer"] = round(cer, 6)
            report["exact_match"] = (pred_norm == gt_norm)
            report["continuous_score"] = round(max(0.0, 1.0 - cer), 6)
            report["passed"] = report["exact_match"]
            report["reward"] = 1 if report["passed"] else 0
        elif report["error"] is None:
            report["error"] = "JSON must be an object containing a string 'text' field"

    args.reward.parent.mkdir(parents=True, exist_ok=True)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.reward.write_text(f"{report['reward']}\n", encoding="utf-8")
    args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
