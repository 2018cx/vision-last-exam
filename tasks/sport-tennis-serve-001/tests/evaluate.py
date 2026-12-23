#!/usr/bin/env python3
"""Deterministic verifier for sport-tennis-serve-001."""
import argparse, json, math
from pathlib import Path

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gt", required=True)
    ap.add_argument("--pred", required=True)
    ap.add_argument("--reward", required=True)
    ap.add_argument("--report", required=True)
    args = ap.parse_args()
    gt = json.loads(Path(args.gt).read_text(encoding="utf-8"))
    ans_p = Path(args.pred)
    if not ans_p.exists():
        Path(args.reward).write_text("0\n", encoding="utf-8")
        Path(args.report).write_text(json.dumps({"reward": 0, "error": "missing answer.json"}, indent=2) + "\n", encoding="utf-8")
        return
    try:
        pred = json.loads(ans_p.read_text(encoding="utf-8"))
        if not isinstance(pred, dict): raise ValueError("root must be object")
    except Exception as e:
        Path(args.reward).write_text("0\n", encoding="utf-8")
        Path(args.report).write_text(json.dumps({"reward": 0, "error": f"parse error: {e}"}, indent=2) + "\n", encoding="utf-8")
        return

    pred_serves = pred.get("serves", {}) if isinstance(pred.get("serves"), dict) else {}
    tol = float(gt.get("tol_px", 40.0))
    min_c = int(gt.get("min_correct", len(gt["serves"])))
    correct = 0; details = {}
    for sid, g in gt["serves"].items():
        pt = pred_serves.get(sid)
        if not (isinstance(pt, list) and len(pt) == 2):
            details[sid] = "missing"; continue
        try:
            px, py = float(pt[0]), float(pt[1])
        except Exception:
            details[sid] = "bad_point"; continue
        gx, gy = g["bounce_xy"]
        err = math.hypot(px - gx, py - gy)
        if err <= tol:
            correct += 1; details[sid] = f"OK err={err:.1f}px"
        else:
            details[sid] = f"MISS err={err:.1f}px"
    reward = 1 if correct >= min_c else 0
    rep = {"correct": correct, "total": len(gt["serves"]), "tol_px": tol, "min_correct": min_c, "reward": reward, "details": details}
    Path(args.reward).write_text(f"{reward}\n", encoding="utf-8")
    Path(args.report).write_text(json.dumps(rep, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(rep, indent=2))

if __name__ == "__main__":
    main()
