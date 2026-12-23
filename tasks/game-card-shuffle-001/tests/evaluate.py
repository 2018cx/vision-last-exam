#!/usr/bin/env python3
"""Deterministic verifier for game-card-shuffle-001."""
import argparse
import json
import re
import sys
from pathlib import Path

VALID_CARD_RE = re.compile(r"^(A|[2-9]|10|J|Q|K)[SHDC]$")


def normalize_card(raw) -> str:
    if not isinstance(raw, str):
        return ""
    return raw.strip().upper()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--gt", required=True, type=Path)
    parser.add_argument("--pred", required=True, type=Path)
    parser.add_argument("--reward", required=True, type=Path)
    parser.add_argument("--report", required=True, type=Path)
    args = parser.parse_args()

    gt_data = json.loads(args.gt.read_text(encoding="utf-8"))
    gt_cards = [normalize_card(c) for c in gt_data["cards"]]

    report = {
        "task": "vle/game-card-shuffle-001",
        "gt_cards": gt_cards,
        "pred_cards": None,
        "valid_format": False,
        "positional_matches": 0,
        "set_matches": 0,
        "exact_match": False,
        "reward": 0.0,
        "error": None,
    }

    if not args.pred.exists():
        report["error"] = f"prediction file not found: {args.pred}"
    else:
        try:
            pred_data = json.loads(args.pred.read_text(encoding="utf-8"))
        except Exception as e:
            pred_data = None
            report["error"] = f"invalid JSON: {e}"

        if isinstance(pred_data, dict) and isinstance(pred_data.get("cards"), list):
            pred_cards = [normalize_card(c) for c in pred_data["cards"]]
            report["pred_cards"] = pred_cards
            if len(pred_cards) == len(gt_cards) and all(VALID_CARD_RE.match(c) for c in pred_cards):
                report["valid_format"] = True
                pos_matches = sum(1 for p, g in zip(pred_cards, gt_cards) if p == g)
                set_matches = len(set(pred_cards) & set(gt_cards))
                reward = round(pos_matches / len(gt_cards), 6)
                report["positional_matches"] = pos_matches
                report["set_matches"] = set_matches
                report["exact_match"] = (pos_matches == len(gt_cards))
                report["reward"] = reward
            else:
                report["error"] = (
                    f"expected list of {len(gt_cards)} valid card codes matching "
                    f"(A|2-10|J|Q|K)+(S|H|D|C), got: {pred_cards}"
                )
        elif report["error"] is None:
            report["error"] = "JSON must be an object containing a 'cards' list"

    # VLE_BINARY_PASS_GATE
    report["continuous_score"] = report["reward"]
    report["passed"] = bool(report.get("valid_format") and report.get("exact_match"))
    report["reward"] = 1 if report["passed"] else 0

    args.reward.parent.mkdir(parents=True, exist_ok=True)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.reward.write_text(f"{report['reward']}\n", encoding="utf-8")
    args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
