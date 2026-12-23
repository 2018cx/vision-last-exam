#!/usr/bin/env python3
"""Deterministic verifier for med-cardiac-mri-001."""
import argparse, json
from pathlib import Path

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gt", required=True)
    ap.add_argument("--pred", required=True)
    ap.add_argument("--reward", required=True)
    ap.add_argument("--report", required=True)
    args = ap.parse_args()
    gt = json.loads(Path(args.gt).read_text(encoding="utf-8"))["diagnoses"]
    ans_p = Path(args.pred)
    if not ans_p.exists():
        Path(args.reward).write_text("0\n", encoding="utf-8")
        Path(args.report).write_text(json.dumps({"reward": 0, "error": "missing answer.json"}, indent=2) + "\n", encoding="utf-8")
        return
    try:
        data = json.loads(ans_p.read_text(encoding="utf-8"))
        pred = {k: str(data["diagnoses"][k]).strip().upper() for k in gt}
    except Exception as e:
        Path(args.reward).write_text("0\n", encoding="utf-8")
        Path(args.report).write_text(json.dumps({"reward": 0, "error": f"parse error: {e}"}, indent=2) + "\n", encoding="utf-8")
        return
    correct = sum(1 for k in gt if pred[k] == gt[k])
    rew = 1 if correct == len(gt) else 0
    Path(args.reward).write_text(f"{rew}\n", encoding="utf-8")
    Path(args.report).write_text(json.dumps({
        "reward": rew, "continuous_score": round(correct / len(gt), 4),
        "correct": correct, "total": len(gt), "pred": pred, "gt": gt
    }, indent=2) + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
