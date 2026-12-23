#!/usr/bin/env python3
"""Deterministic verifier for bio-cell-tracking-001."""
import argparse, json
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import binary_dilation

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gt", required=True)
    ap.add_argument("--pred", required=True)
    ap.add_argument("--reward", required=True)
    ap.add_argument("--report", required=True)
    args = ap.parse_args()
    gt_path = Path(args.gt)
    gt = json.loads(gt_path.read_text(encoding="utf-8"))
    meta = gt["meta"]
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

    dil = int(meta.get("dilate_px", 10))
    yy, xx = np.ogrid[-dil:dil+1, -dil:dil+1]
    disk = (xx*xx + yy*yy) <= dil*dil
    correct = 0; total = 0; details = {}
    for fname, mask_fn in [("frame_057", "inst_057.png"), ("frame_114", "inst_114.png")]:
        inst = np.array(Image.open(gt_path.parent / mask_fn))
        h, w = inst.shape
        p_fr = pred.get(fname, {}) if isinstance(pred.get(fname), dict) else {}
        for cname, cid in meta["cell_id_map"].items():
            total += 1
            key = f"{fname}:{cname}"
            pt = p_fr.get(cname)
            if not (isinstance(pt, list) and len(pt) == 2):
                details[key] = "missing"; continue
            try:
                px, py = int(round(float(pt[0]))), int(round(float(pt[1])))
            except Exception:
                details[key] = "bad_point"; continue
            if not (0 <= px < w and 0 <= py < h):
                details[key] = f"oob ({px},{py})"; continue
            if bool(binary_dilation(inst == cid, structure=disk)[py, px]):
                correct += 1; details[key] = f"OK ({px},{py})"
            else:
                details[key] = f"miss ({px},{py})"
    min_c = int(meta.get("min_correct", total))
    reward = 1 if correct >= min_c else 0
    rep = {"correct": correct, "total": total, "min_correct": min_c, "reward": reward, "details": details}
    Path(args.reward).write_text(f"{reward}\n", encoding="utf-8")
    Path(args.report).write_text(json.dumps(rep, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(rep, indent=2))

if __name__ == "__main__":
    main()
