#!/usr/bin/env python3
"""Deterministic verifier for music-piano-silent-001."""
import argparse
import json
import re
import sys
from pathlib import Path

BASE_SEMITONE = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
SHARP_NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
NOTE_RE = re.compile(r"^\s*([A-Ga-g])\s*([#♯b♭]?)\s*(-?\d)\s*$")


def parse_note_to_midi(token: str):
    """Parse scientific pitch notation (e.g., G#4, Ab4, C4) into MIDI int [21..108], or None if invalid."""
    if not isinstance(token, str):
        return None
    m = NOTE_RE.match(token)
    if not m:
        return None
    letter = m.group(1).upper()
    acc = m.group(2)
    octave = int(m.group(3))
    semi = BASE_SEMITONE[letter]
    if acc in ("#", "♯"):
        semi += 1
    elif acc in ("b", "♭"):
        semi -= 1
    midi = (octave + 1) * 12 + semi
    if midi < 21 or midi > 108:
        return None
    return midi


def midi_to_canonical(midi: int) -> str:
    return f"{SHARP_NAMES[midi % 12]}{midi // 12 - 1}"


def levenshtein(a, b) -> int:
    n, m = len(a), len(b)
    if n == 0:
        return m
    if m == 0:
        return n
    prev = list(range(m + 1))
    curr = [0] * (m + 1)
    for i in range(1, n + 1):
        curr[0] = i
        ai = a[i - 1]
        for j in range(1, m + 1):
            cost = 0 if ai == b[j - 1] else 1
            curr[j] = min(prev[j] + 1, curr[j - 1] + 1, prev[j - 1] + cost)
        prev, curr = curr, prev
    return prev[m]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--gt", required=True, type=Path)
    parser.add_argument("--pred", required=True, type=Path)
    parser.add_argument("--reward", required=True, type=Path)
    parser.add_argument("--report", required=True, type=Path)
    args = parser.parse_args()

    gt_data = json.loads(args.gt.read_text(encoding="utf-8"))
    gt_raw = gt_data["notes"]
    gt_midi = [parse_note_to_midi(n) for n in gt_raw]
    if any(m is None for m in gt_midi):
        raise ValueError("Invalid GT note in gt.json")
    gt_canon = [midi_to_canonical(m) for m in gt_midi]
    gt_pc = [m % 12 for m in gt_midi]

    report = {
        "task": "vle/music-piano-silent-001",
        "gt_notes": gt_canon,
        "gt_note_count": len(gt_midi),
        "pred_notes_raw": None,
        "pred_notes_canonical": None,
        "pred_note_count": 0,
        "invalid_tokens": [],
        "valid_format": False,
        "edit_distance": len(gt_midi),
        "ner": 1.0,
        "pitch_class_accuracy": 0.0,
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

        if isinstance(pred_data, dict) and isinstance(pred_data.get("notes"), list):
            raw_list = pred_data["notes"]
            report["pred_notes_raw"] = raw_list
            pred_midi = []
            invalid = []
            for idx, tok in enumerate(raw_list):
                m = parse_note_to_midi(tok)
                if m is None:
                    invalid.append({"index": idx, "value": tok})
                else:
                    pred_midi.append(m)
            report["invalid_tokens"] = invalid
            if invalid:
                report["error"] = f"found {len(invalid)} invalid note tokens (expected standard 88-key scientific pitch A0..C8)"
            else:
                pred_canon = [midi_to_canonical(m) for m in pred_midi]
                pred_pc = [m % 12 for m in pred_midi]
                report["pred_notes_canonical"] = pred_canon
                report["pred_note_count"] = len(pred_midi)
                report["valid_format"] = True

                dist = levenshtein(pred_midi, gt_midi)
                ner = dist / len(gt_midi) if len(gt_midi) > 0 else (0.0 if len(pred_midi) == 0 else 1.0)
                pc_dist = levenshtein(pred_pc, gt_pc)
                pc_acc = max(0.0, 1.0 - (pc_dist / len(gt_pc))) if len(gt_pc) > 0 else 0.0
                reward = round(max(0.0, 1.0 - ner), 6)

                report["edit_distance"] = dist
                report["ner"] = round(ner, 6)
                report["pitch_class_accuracy"] = round(pc_acc, 6)
                report["exact_match"] = (pred_midi == gt_midi)
                report["reward"] = reward
        elif report["error"] is None:
            report["error"] = "JSON must be an object containing a list 'notes' field"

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
