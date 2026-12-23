#!/usr/bin/env python3
"""Deterministic verifier for comm-lipread-vertical-zh-001."""
import argparse
import json
import sys
import unicodedata
from pathlib import Path


def normalize_zh(text: str) -> str:
    """Strip all whitespace, punctuation, and symbols; lowercase any ASCII."""
    out = []
    for ch in text:
        if ch.isspace():
            continue
        cat = unicodedata.category(ch)
        if cat[0] in ("P", "S", "C", "Z"):
            continue
        out.append(ch.lower())
    return "".join(out)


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
    gt_raw = gt_data["transcript"]
    gt_norm = normalize_zh(gt_raw)

    report = {
        "task": "vle/comm-lipread-vertical-zh-001",
        "gt_transcript": gt_raw,
        "gt_normalized": gt_norm,
        "gt_char_count": len(gt_norm),
        "pred_transcript": None,
        "pred_normalized": None,
        "pred_char_count": 0,
        "valid_format": False,
        "edit_distance": len(gt_norm),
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

        if isinstance(pred_data, dict) and isinstance(pred_data.get("transcript"), str):
            pred_raw = pred_data["transcript"]
            pred_norm = normalize_zh(pred_raw)
            report["pred_transcript"] = pred_raw
            report["pred_normalized"] = pred_norm
            report["pred_char_count"] = len(pred_norm)
            report["valid_format"] = True

            dist = levenshtein(pred_norm, gt_norm)
            cer = dist / len(gt_norm) if len(gt_norm) > 0 else (0.0 if len(pred_norm) == 0 else 1.0)
            reward = round(max(0.0, 1.0 - cer), 6)
            report["edit_distance"] = dist
            report["cer"] = round(cer, 6)
            report["exact_match"] = (pred_norm == gt_norm)
            report["reward"] = reward
        elif report["error"] is None:
            report["error"] = "JSON must be an object containing a string 'transcript' field"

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
