#!/usr/bin/env python3
"""Deterministic verifier for game-mahjong-shuffle-001."""
import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

VALID_TILE_RE = re.compile(r"^([0-9][mps]|[1-7]z)$")


def normalize_tile(raw) -> str:
    if not isinstance(raw, str):
        return ""
    return raw.strip().lower()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--gt", required=True, type=Path)
    parser.add_argument("--pred", required=True, type=Path)
    parser.add_argument("--reward", required=True, type=Path)
    parser.add_argument("--report", required=True, type=Path)
    args = parser.parse_args()

    gt_data = json.loads(args.gt.read_text(encoding="utf-8"))
    gt_tiles = [normalize_tile(t) for t in gt_data["tiles"]]

    report = {
        "task": "vle/game-mahjong-shuffle-001",
        "gt_tiles": gt_tiles,
        "pred_tiles": None,
        "valid_format": False,
        "positional_matches": 0,
        "multiset_matches": 0,
        "exact_match": False,
        "continuous_score": 0.0,
        "passed": False,
        "reward": 0,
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

        if isinstance(pred_data, dict) and isinstance(pred_data.get("tiles"), list):
            pred_tiles = [normalize_tile(t) for t in pred_data["tiles"]]
            report["pred_tiles"] = pred_tiles
            if len(pred_tiles) == len(gt_tiles) and all(VALID_TILE_RE.match(t) for t in pred_tiles):
                report["valid_format"] = True
                pos_matches = sum(1 for p, g in zip(pred_tiles, gt_tiles) if p == g)
                multiset_matches = sum((Counter(pred_tiles) & Counter(gt_tiles)).values())
                continuous = round(pos_matches / len(gt_tiles), 6)
                report["positional_matches"] = pos_matches
                report["multiset_matches"] = multiset_matches
                report["exact_match"] = (pos_matches == len(gt_tiles))
                report["continuous_score"] = continuous
            else:
                report["error"] = (
                    f"expected list of {len(gt_tiles)} valid MPSZ tile codes matching "
                    f"([0-9][mps]|[1-7]z), got: {pred_tiles}"
                )
        elif report["error"] is None:
            report["error"] = "JSON must be an object containing a 'tiles' list"

    # VLE_BINARY_PASS_GATE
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
