#!/usr/bin/env python3
"""Stdlib-only verifier for music-polyphonic-av-001."""
import argparse
import json
import re
from pathlib import Path

BASE_SEMITONE = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
ACC_OFFSET = {"": 0, "#": 1, "♯": 1, "B": -1, "♭": -1, "##": 2, "BB": -2}


def norm_label(val):
    if not isinstance(val, str):
        return None
    s = val.strip().upper().replace(" ", "")
    if s in ("REST", "SILENCE", "SILENT", "NONE", "-", "R"):
        return "REST"
    m = re.fullmatch(r"([A-G])(#{1,2}|B{1,2}|♯|♭)?(-?\d)", s)
    if not m:
        return None
    letter, acc, octv = m.group(1), (m.group(2) or ""), int(m.group(3))
    if acc not in ACC_OFFSET:
        return None
    midi = (octv + 1) * 12 + BASE_SEMITONE[letter] + ACC_OFFSET[acc]
    return f"MIDI:{midi}"


def write_out(reward_path: Path, report_path: Path, reward: int, report: dict):
    reward_path.write_text(f"{reward}\n", encoding="utf-8")
    report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gt", required=True)
    ap.add_argument("--pred", required=True)
    ap.add_argument("--reward", required=True)
    ap.add_argument("--report", required=True)
    args = ap.parse_args()

    gt = json.loads(Path(args.gt).read_text(encoding="utf-8"))
    gt_preds = gt["predictions"]
    min_correct = int(gt.get("min_correct", 20))
    reward_path = Path(args.reward)
    report_path = Path(args.report)

    pred_file = Path(args.pred)
    if not pred_file.exists():
        write_out(reward_path, report_path, 0, {"pass": False, "error": "missing answer.json"})
        return

    try:
        pred_data = json.loads(pred_file.read_text(encoding="utf-8"))
    except Exception as e:
        write_out(reward_path, report_path, 0, {"pass": False, "error": f"malformed json: {e}"})
        return

    if not isinstance(pred_data, dict):
        write_out(reward_path, report_path, 0, {"pass": False, "error": "root must be JSON object"})
        return

    preds = pred_data.get("predictions", pred_data)
    if not isinstance(preds, dict):
        write_out(reward_path, report_path, 0, {"pass": False, "error": "predictions must be object"})
        return

    correct = 0
    total = 0
    rest_ok = rest_tot = 0
    sound_ok = sound_tot = 0
    per_query = {}

    for cid, gt_pair in gt_preds.items():
        cand = preds.get(cid) or preds.get(f"Clip {cid}") or preds.get(f"clip_{cid}") or {}
        if not isinstance(cand, dict):
            cand = {}
        for tk in ("t1", "t2"):
            total += 1
            g_raw = gt_pair[tk]
            p_raw = cand.get(tk)
            g_norm = norm_label(g_raw)
            p_norm = norm_label(p_raw)
            ok = (p_norm is not None and p_norm == g_norm)
            if ok:
                correct += 1
            if g_norm == "REST":
                rest_tot += 1
                if ok:
                    rest_ok += 1
            else:
                sound_tot += 1
                if ok:
                    sound_ok += 1
            per_query[f"{cid}_{tk}"] = {"pred": p_raw, "gt": g_raw, "correct": ok}

    passed = correct >= min_correct
    write_out(reward_path, report_path, 1 if passed else 0, {
        "pass": passed,
        "correct": correct,
        "total": total,
        "min_correct": min_correct,
        "accuracy": round(correct / total, 4) if total else 0.0,
        "rest_accuracy": round(rest_ok / rest_tot, 4) if rest_tot else 0.0,
        "sounding_accuracy": round(sound_ok / sound_tot, 4) if sound_tot else 0.0,
        "per_query": per_query,
    })


if __name__ == "__main__":
    main()
