#!/usr/bin/env python3
"""Deterministic verifier for med-dermoscopy-lesion-001."""
import argparse, json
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
        pd = pred["diagnoses"]
        if not isinstance(pd, dict): raise ValueError("diagnoses must be dict")
    except Exception as e:
        Path(args.reward).write_text("0\n", encoding="utf-8")
        Path(args.report).write_text(json.dumps({"reward": 0, "error": f"parse error: {e}"}, indent=2) + "\n", encoding="utf-8")
        return

    correct = 0; details = {}
    for cid, g in gt["diagnoses"].items():
        pv = str(pd.get(cid, "")).strip().lower()
        if pv == g:
            correct += 1; details[cid] = f"OK ({g})"
        else:
            details[cid] = f"MISS pred={pv} gt={g}"
    min_c = int(gt.get("min_correct", len(gt["diagnoses"])))
    reward = 1 if correct >= min_c else 0
    rep = {"correct": correct, "total": len(gt["diagnoses"]), "min_correct": min_c, "reward": reward, "details": details}
    Path(args.reward).write_text(f"{reward}\n", encoding="utf-8")
    Path(args.report).write_text(json.dumps(rep, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(rep, indent=2))

if __name__ == "__main__":
    main()
