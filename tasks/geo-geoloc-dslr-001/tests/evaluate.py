#!/usr/bin/env python3
"""Deterministic verifier for geo-geoloc-dslr-001."""
import argparse, json, math
from pathlib import Path

def haversine_km(lat1, lon1, lat2, lon2):
    R = 6371.0088
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp / 2)**2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2)**2
    return 2 * R * math.asin(min(1.0, math.sqrt(a)))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gt", required=True)
    ap.add_argument("--pred", required=True)
    ap.add_argument("--reward", required=True)
    ap.add_argument("--report", required=True)
    args = ap.parse_args()
    gt_d = json.loads(Path(args.gt).read_text(encoding="utf-8"))
    gt = gt_d["locations"]
    max_km = float(gt_d["max_km"])
    ans_p = Path(args.pred)
    if not ans_p.exists():
        Path(args.reward).write_text("0\n", encoding="utf-8")
        Path(args.report).write_text(json.dumps({"reward": 0, "error": "missing answer.json"}, indent=2) + "\n", encoding="utf-8")
        return
    try:
        data = json.loads(ans_p.read_text(encoding="utf-8"))["locations"]
        dists = {}
        for k, g in gt.items():
            dists[k] = round(haversine_km(float(data[k]["lat"]), float(data[k]["lon"]), float(g["lat"]), float(g["lon"])), 2)
    except Exception as e:
        Path(args.reward).write_text("0\n", encoding="utf-8")
        Path(args.report).write_text(json.dumps({"reward": 0, "error": f"parse error: {e}"}, indent=2) + "\n", encoding="utf-8")
        return
    passed = sum(1 for d in dists.values() if d <= max_km)
    rew = 1 if passed == len(gt) else 0
    Path(args.reward).write_text(f"{rew}\n", encoding="utf-8")
    Path(args.report).write_text(json.dumps({
        "reward": rew, "continuous_score": round(passed / len(gt), 4),
        "distances_km": dists, "max_km": max_km, "pred": data, "gt": gt
    }, indent=2) + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
