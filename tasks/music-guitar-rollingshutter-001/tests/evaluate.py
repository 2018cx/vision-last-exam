#!/usr/bin/env python3
"""Deterministic verifier for music-guitar-rollingshutter-001."""
import argparse
import json
import re
import sys
from pathlib import Path

NOTE_RE = re.compile(r"^([A-Ga-g])([#b]?)(-?[0-9])$")
BASE_SEMITONE = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}


def note_to_midi(raw) -> int | None:
    if not isinstance(raw, str):
        return None
    m = NOTE_RE.match(raw.strip())
    if not m:
        return None
    letter = m.group(1).upper()
    acc = m.group(2)
    octave = int(m.group(3))
    semi = BASE_SEMITONE[letter] + (1 if acc == "#" else (-1 if acc == "b" else 0))
    midi = (octave + 1) * 12 + semi
    if midi < 0 or midi > 127:
        return None
    return midi


def parse_events(raw_events) -> list[frozenset[int]] | None:
    if not isinstance(raw_events, list) or len(raw_events) == 0:
        return None
    if len(raw_events) > 500:
        return None
    parsed: list[frozenset[int]] = []
    for ev in raw_events:
        if isinstance(ev, str):
            # Reject bare string; schema requires list of notes per event
            return None
        if not isinstance(ev, list) or len(ev) == 0 or len(ev) > 6:
            return None
        midis = set()
        for note in ev:
            m = note_to_midi(note)
            if m is None:
                return None
            midis.add(m)
        parsed.append(frozenset(midis))
    return parsed


def event_sim(a: frozenset[int], b: frozenset[int]) -> float:
    inter = len(a & b)
    if inter == 0:
        return 0.0
    return inter / len(a | b)


def align_score(pred: list[frozenset[int]], gt: list[frozenset[int]]) -> tuple[float, int]:
    """Needleman-Wunsch global sequence alignment with Jaccard event similarity and 0 gap score."""
    n, m = len(pred), len(gt)
    dp = [[0.0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        p_ev = pred[i - 1]
        row = dp[i]
        prev = dp[i - 1]
        for j in range(1, m + 1):
            sim = event_sim(p_ev, gt[j - 1])
            best = prev[j - 1] + sim
            if prev[j] > best:
                best = prev[j]
            if row[j - 1] > best:
                best = row[j - 1]
            row[j] = best
    # Count exact positional matches if same length
    exact_pos = sum(1 for p, g in zip(pred, gt) if p == g) if n == m else 0
    return dp[n][m], exact_pos


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--gt", required=True, type=Path)
    parser.add_argument("--pred", required=True, type=Path)
    parser.add_argument("--reward", required=True, type=Path)
    parser.add_argument("--report", required=True, type=Path)
    args = parser.parse_args()

    gt_data = json.loads(args.gt.read_text(encoding="utf-8"))
    gt_events = parse_events(gt_data["events"])
    assert gt_events is not None, "invalid gt.json"

    report = {
        "task": "vle/music-guitar-rollingshutter-001",
        "gt_num_events": len(gt_events),
        "pred_num_events": None,
        "valid_format": False,
        "alignment_raw_score": 0.0,
        "exact_positional_matches": 0,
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

        if isinstance(pred_data, dict) and "events" in pred_data:
            pred_events = parse_events(pred_data["events"])
            if pred_events is not None:
                report["valid_format"] = True
                report["pred_num_events"] = len(pred_events)
                raw_score, exact_pos = align_score(pred_events, gt_events)
                denom = max(len(gt_events), len(pred_events))
                reward = round(raw_score / denom, 6)
                report["alignment_raw_score"] = round(raw_score, 6)
                report["exact_positional_matches"] = exact_pos
                report["exact_match"] = (pred_events == gt_events)
                report["reward"] = reward
            else:
                report["error"] = (
                    "field 'events' must be a non-empty list (<=500) of non-empty note lists "
                    "(1-6 valid scientific pitch strings such as 'Bb3', 'A#3', 'F4')"
                )
        elif report["error"] is None:
            report["error"] = "JSON must be an object containing an 'events' list"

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
