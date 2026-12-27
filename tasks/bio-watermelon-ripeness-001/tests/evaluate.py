#!/usr/bin/env python3
"""Deterministic verifier for bio-watermelon-ripeness-001."""
import argparse
import json
from pathlib import Path


def unique_object(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError("duplicate JSON key")
        obj[key] = value
    return obj


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--gt", required=True, type=Path)
    ap.add_argument("--pred", required=True, type=Path)
    ap.add_argument("--reward", required=True, type=Path)
    ap.add_argument("--report", required=True, type=Path)
    args = ap.parse_args()

    gt_d = json.loads(args.gt.read_text(encoding="utf-8"))
    gt_m = gt_d["melons"]
    report = {"task": f"vle/{gt_d['task_id']}", "valid_format": False, "correct": 0, "total": len(gt_m), "continuous_score": 0.0, "reward": 0, "details": {}, "error": None}

    if not args.pred.exists():
        report["error"] = f"missing prediction file: {args.pred}"
    else:
        try:
            data = json.loads(args.pred.read_text(encoding="utf-8"), object_pairs_hook=unique_object)
            if not isinstance(data, dict) or set(data) != {"melons"} or not isinstance(data["melons"], dict):
                raise ValueError("expected exactly one 'melons' object")
            pm = data["melons"]
            if set(pm) != set(gt_m):
                raise ValueError("expected exactly the requested melon IDs")
            if any(not isinstance(v, str) or v.strip().lower() not in {"ripe", "unripe"} for v in pm.values()):
                raise ValueError("each melon label must be ripe or unripe")
            report["valid_format"] = True
            ok = 0
            for k, g in gt_m.items():
                v = pm[k].strip().lower()
                hit = v == g
                ok += int(hit)
                report["details"][k] = {"pred": v, "gt": g, "ok": hit}
            report["correct"] = ok
            report["continuous_score"] = round(ok / len(gt_m), 4)
            report["reward"] = 1 if ok == len(gt_m) else 0
        except Exception as exc:
            report["error"] = f"parse error: {exc}"

    args.reward.parent.mkdir(parents=True, exist_ok=True)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.reward.write_text(f"{report['reward']}\n", encoding="utf-8")
    args.report.write_text(json.dumps(report, ensure_ascii=True, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
