"""Offline binary verifier. Diagnostics are not partial reward."""
import argparse
import json
from pathlib import Path

def distinct(items):
    obj = dict(items)
    if len(obj) != len(items):
        raise ValueError("duplicate JSON key")
    return obj

def placements(path):
    if path.stat().st_size > 65536:
        raise ValueError("answer exceeds 64 KiB")
    doc = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=distinct)
    if type(doc) is not dict or set(doc) != {"pieces"}:
        raise ValueError("expected one pieces array")
    rows = doc["pieces"]
    if type(rows) is not list or len(rows) != 30:
        raise ValueError("expected 30 objects")
    cells = set()
    result = {}
    for p in rows:
        if type(p) is not dict or set(p) != {"id", "row", "col", "rotation"}:
            raise ValueError("wrong fields")
        if any(type(v) is not int for v in p.values()):
            raise ValueError("expected integers")
        k,r,c,a = (p[t] for t in ("id","row","col","rotation"))
        if not (1 <= k <= 30 and 1 <= r <= 25 and 1 <= c <= 20 and a in (0,90,180,270)):
            raise ValueError("value out of range")
        if k in result or (r,c) in cells:
            raise ValueError("repeated ID or cell")
        cells.add((r,c))
        result[k] = (r,c,a)
    return result

def main():
    parser = argparse.ArgumentParser()
    for field in ("gt","pred","reward","report"):
        parser.add_argument("--" + field, type=Path, required=True)
    args = parser.parse_args()
    gt = placements(args.gt)
    report = {"total":len(gt),"reward":0}
    try:
        pred = placements(args.pred)
    except (OSError, ValueError, RecursionError) as exc:
        report.update(valid=False, error=str(exc)[:200])
    else:
        report.update(valid=True, reward=int(pred == gt),
                      correct_cells=sum(pred[k][:2] == gt[k][:2] for k in gt),
                      correct_rotations=sum(pred[k][2] == gt[k][2] for k in gt),
                      exact_pieces=sum(pred[k] == gt[k] for k in gt))
    args.report.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    args.reward.write_text(str(report["reward"])+"\n",encoding="ascii")
    print(json.dumps(report))

if __name__ == "__main__":
    main()
