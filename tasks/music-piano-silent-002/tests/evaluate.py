#!/usr/bin/env python3
"""Deterministic verifier for music-piano-silent-002."""
import argparse
import json
import re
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


def event(sequence):
    if not isinstance(sequence, list) or not 1 <= len(sequence) <= 88:
        raise ValueError("Each onset must contain pitches")
    notes = [parse_note_to_midi(p) for p in sequence]
    if None in notes or len(set(notes)) != len(notes):
        raise ValueError("Invalid or duplicate pitch in a single onset")
    return tuple(sorted(notes))


def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("Duplicate JSON key")
    return obj


def main():
    parser = argparse.ArgumentParser()
    for key in ("gt", "pred", "reward", "report"):
        parser.add_argument("--" + key, required=True, type=Path)
    args = parser.parse_args()
    target = json.loads(args.gt.read_text(encoding="utf-8"))
    gold = [event(group) for group in target["notes"]]
    report = dict(task=target["task"], valid_format=False, passed=False,
                  reward=0, continuous_score=0, reference_onsets=len(gold),
                  reference_pitches=sum(map(len, gold)), error=None)
    try:
        with args.pred.open("rb") as stream:
            raw = stream.read(65537)
        if len(raw) > 65536:
            raise ValueError("Answer exceeds 64 KiB")
        ans = json.loads(raw.decode("utf-8-sig"), object_pairs_hook=unique)
        if not isinstance(ans, dict) or set(ans) != {"notes"}:
            raise ValueError("Expected exactly the notes field")
        if not isinstance(ans["notes"], list) or not 1 <= len(ans["notes"]) <= 4096:
            raise ValueError("Expected a nonempty list with at most 4096 onsets")
        pred = [event(group) for group in ans["notes"]]
        distance = levenshtein(pred, gold)
        report.update(valid_format=True, predicted_onsets=len(pred), edit_distance=distance,
                      onset_error_rate=round(distance / len(gold), 6), passed=pred == gold,
                      continuous_score=round(max(0, 1-distance/len(gold)), 6), reward=int(pred == gold))
    except (OSError, ValueError, RecursionError) as exc:
        report["error"] = str(exc)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.reward.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    args.reward.write_text(str(report["reward"])+"\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False))


if __name__ == "__main__":
    main()
