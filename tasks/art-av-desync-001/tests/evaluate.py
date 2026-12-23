#!/usr/bin/env python3
"""Deterministic verifier for art-av-desync-001."""
import argparse, json
from pathlib import Path

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gt", required=True)
    ap.add_argument("--pred", required=True)
    ap.add_argument("--reward", required=True)
    ap.add_argument("--report", required=True)
    args = ap.parse_args()
    gt_d = json.loads(Path(args.gt).read_text(encoding="utf-8"))
    gt = gt_d["offsets_ms"]
    tol = float(gt_d["abs_tol_ms"])
    ans_p = Path(args.pred)
    if not ans_p.exists():
        Path(args.reward).write_text("0\n", encoding="utf-8")
        Path(args.report).write_text(json.dumps({"reward": 0, "error": "missing answer.json"}, indent=2) + "\n", encoding="utf-8")
        return
    try:
        data = json.loads(ans_p.read_text(encoding="utf-8"))
        pred = data["offsets_ms"]
        errs = {k: abs(float(pred[k]) - float(gt[k])) for k in gt}
    except Exception as e:
        Path(args.reward).write_text("0\n", encoding="utf-8")
        Path(args.report).write_text(json.dumps({"reward": 0, "error": f"parse error: {e}"}, indent=2) + "\n", encoding="utf-8")
        return
    passed = sum(1 for e in errs.values() if e <= tol)
    mae = sum(errs.values()) / len(errs)
    rew = 1 if passed == len(gt) else 0
    Path(args.reward).write_text(f"{rew}\n", encoding="utf-8")
    Path(args.report).write_text(json.dumps({
        "reward": rew, "continuous_score": round(passed / len(gt), 4),
        "mae_ms": round(mae, 2), "abs_errors_ms": {k: round(v, 2) for k, v in errs.items()},
        "pred": pred, "gt": gt
    }, indent=2) + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
