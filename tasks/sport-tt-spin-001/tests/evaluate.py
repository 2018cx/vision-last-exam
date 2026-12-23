#!/usr/bin/env python3
"""Deterministic verifier for sport-tt-spin-001."""
import argparse
import json
import sys
from pathlib import Path


def normalize_key(raw) -> str:
    s = str(raw).strip().lower()
    if s.startswith("serve"):
        s = s[5:].strip()
    return s


def normalize_label(raw) -> str:
    if not isinstance(raw, str):
        return ""
    s = raw.strip().lower().replace("-", "_").replace(" ", "_")
    if s in ("top_spin", "side_topspin", "sidespin_topspin"):
        return "topspin"
    if s in ("back_spin", "underspin", "under_spin", "side_backspin", "sidespin_backspin"):
        return "backspin"
    return s


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--gt", required=True, type=Path)
    parser.add_argument("--pred", required=True, type=Path)
    parser.add_argument("--reward", required=True, type=Path)
    parser.add_argument("--report", required=True, type=Path)
    args = parser.parse_args()

    gt_data = json.loads(args.gt.read_text(encoding="utf-8"))
    gt_serves = {normalize_key(k): normalize_label(v) for k, v in gt_data["serves"].items()}
    valid_labels = {normalize_label(x) for x in gt_data["valid_labels"]}
    expected_keys = sorted(gt_serves.keys(), key=lambda x: int(x))
    n_total = len(expected_keys)
    chance_k = int(gt_data.get("scoring", {}).get("chance_baseline_correct", n_total // 2))

    report = {
        "task": "vle/sport-tt-spin-001",
        "gt_serves": gt_serves,
        "pred_serves": None,
        "valid_format": False,
        "matched_serves": 0,
        "total_serves": n_total,
        "raw_accuracy": 0.0,
        "per_serve_correct": {},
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

        if isinstance(pred_data, dict) and isinstance(pred_data.get("serves"), dict):
            raw_serves = pred_data["serves"]
            pred_serves = {normalize_key(k): normalize_label(v) for k, v in raw_serves.items()}
            report["pred_serves"] = pred_serves

            missing = [k for k in expected_keys if k not in pred_serves]
            invalid = {
                k: pred_serves[k]
                for k in expected_keys
                if k in pred_serves and pred_serves[k] not in valid_labels
            }
            if missing:
                report["error"] = f"missing serve keys: {missing}"
            elif invalid:
                report["error"] = f"invalid labels: {invalid}; valid labels are {sorted(valid_labels)}"
            else:
                report["valid_format"] = True
                per_serve = {k: (pred_serves[k] == gt_serves[k]) for k in expected_keys}
                matched = sum(1 for ok in per_serve.values() if ok)
                denom = max(1, n_total - chance_k)
                reward = max(0.0, (matched - chance_k) / float(denom))
                report["per_serve_correct"] = per_serve
                report["matched_serves"] = matched
                report["raw_accuracy"] = round(matched / float(n_total), 6)
                report["exact_match"] = (matched == n_total)
                report["reward"] = round(reward, 6)
        elif report["error"] is None:
            report["error"] = "JSON must be an object containing a 'serves' mapping for keys '1'..'8'"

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
