#!/usr/bin/env python3
"""Deterministic verifier for ind-pcb-defect-001."""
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
    gt_boards = gt_d["boards"]
    pad = float(gt_d["pad_px"])
    min_f1 = float(gt_d["min_f1"])
    ans_p = Path(args.pred)
    if not ans_p.exists():
        Path(args.reward).write_text("0\n", encoding="utf-8")
        Path(args.report).write_text(json.dumps({"reward": 0, "error": "missing answer.json"}, indent=2) + "\n", encoding="utf-8")
        return
    try:
        data = json.loads(ans_p.read_text(encoding="utf-8"))["boards"]
        cls_ok = 0
        tp = fp = fn = 0
        per_board = {}
        for bid, g in gt_boards.items():
            p = data[bid]
            p_cls = str(p["defect_type"]).strip().lower()
            is_cls = (p_cls == g["defect_type"])
            if is_cls: cls_ok += 1
            pts = [[float(xy[0]), float(xy[1])] for xy in p["centers_xy"]]
            boxes = g["bboxes_xywh"]
            matched_b = set()
            b_tp = 0
            for px, py in pts:
                best_j = None
                best_dist = 1e18
                for j, (bx, by, bw, bh) in enumerate(boxes):
                    if j in matched_b: continue
                    if (bx - pad) <= px <= (bx + bw + pad) and (by - pad) <= py <= (by + bh + pad):
                        dist = (px - (bx + bw/2))**2 + (py - (by + bh/2))**2
                        if dist < best_dist:
                            best_dist = dist; best_j = j
                if best_j is not None:
                    matched_b.add(best_j)
                    b_tp += 1
            b_fp = len(pts) - b_tp
            b_fn = len(boxes) - b_tp
            tp += b_tp; fp += b_fp; fn += b_fn
            per_board[bid] = {"cls_ok": is_cls, "pred_cls": p_cls, "gt_cls": g["defect_type"], "tp": b_tp, "fp": b_fp, "fn": b_fn}
    except Exception as e:
        Path(args.reward).write_text("0\n", encoding="utf-8")
        Path(args.report).write_text(json.dumps({"reward": 0, "error": f"parse error: {e}"}, indent=2) + "\n", encoding="utf-8")
        return
    prec = tp / max(tp + fp, 1)
    rec = tp / max(tp + fn, 1)
    f1 = 2 * prec * rec / max(prec + rec, 1e-9)
    rew = 1 if (cls_ok == len(gt_boards) and f1 >= min_f1) else 0
    Path(args.reward).write_text(f"{rew}\n", encoding="utf-8")
    Path(args.report).write_text(json.dumps({
        "reward": rew, "continuous_score": round(0.5 * (cls_ok / len(gt_boards)) + 0.5 * f1, 4),
        "cls_correct": cls_ok, "loc_f1": round(f1, 4), "tp": tp, "fp": fp, "fn": fn, "per_board": per_board
    }, indent=2) + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
