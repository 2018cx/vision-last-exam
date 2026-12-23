#!/usr/bin/env python3
"""Strict evaluator for forensics-keystroke-acoustic-001."""
import argparse
import json
import re
from pathlib import Path


def norm_word(w):
    if not isinstance(w, str):
        return ""
    return re.sub(r"[^a-z]", "", w.lower().strip())


def write_outputs(reward_path: Path, report_path: Path, reward: float, report: dict):
    reward_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.parent.mkdir(parents=True, exist_ok=True)
    reward_path.write_text(f"{int(round(reward))}\n", encoding="utf-8")
    report_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gt", required=True)
    ap.add_argument("--pred", required=True)
    ap.add_argument("--reward", required=True)
    ap.add_argument("--report", required=True)
    args = ap.parse_args()

    gt = json.loads(Path(args.gt).read_text(encoding="utf-8"))
    ref_words = [norm_word(w) for w in gt["words"]]
    min_exact = int(gt.get("min_exact_words", len(ref_words)))
    pred_path = Path(args.pred)

    if not pred_path.exists():
        write_outputs(Path(args.reward), Path(args.report), 0.0, {"reward": 0, "reason": "answer.json missing"})
        return
    try:
        ans = json.loads(pred_path.read_text(encoding="utf-8"))
    except Exception as exc:
        write_outputs(Path(args.reward), Path(args.report), 0.0, {"reward": 0, "reason": f"invalid json: {exc}"})
        return

    if not isinstance(ans, dict) or not isinstance(ans.get("words"), list):
        write_outputs(Path(args.reward), Path(args.report), 0.0, {"reward": 0, "reason": "missing 'words' list"})
        return

    pred_words = [norm_word(w) for w in ans["words"]]
    if len(pred_words) != len(ref_words):
        write_outputs(
            Path(args.reward), Path(args.report), 0.0,
            {"reward": 0, "reason": f"expected {len(ref_words)} words, got {len(pred_words)}"},
        )
        return

    exact = sum(1 for a, b in zip(pred_words, ref_words) if a == b)
    reward = 1.0 if exact >= min_exact else 0.0
    write_outputs(
        Path(args.reward), Path(args.report), reward,
        {
            "reward": int(reward),
            "exact_words": exact,
            "total_words": len(ref_words),
            "word_accuracy": round(exact / len(ref_words), 4),
            "min_exact_words": min_exact,
        },
    )


if __name__ == "__main__":
    main()
