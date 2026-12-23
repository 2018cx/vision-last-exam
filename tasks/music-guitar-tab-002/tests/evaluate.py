#!/usr/bin/env python3
"""Binary exact match. Group edit distance is reported for inspection only."""
import argparse
import json
from pathlib import Path


def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("duplicate JSON key")
    return obj


def parse(path):
    if path.is_symlink() or not path.is_file() or path.stat().st_size > 65536:
        raise ValueError("missing or invalid answer file")
    doc = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)
    if type(doc) is not dict or set(doc) != {"events"} or type(doc["events"]) is not list:
        raise ValueError("expected a single events array")
    result = []
    for group in doc["events"]:
        if type(group) is not list or not 1 <= len(group) <= 6:
            raise ValueError("invalid group size")
        notes = {}
        for pair in group:
            if type(pair) is not list or len(pair) != 2 or any(type(n) is not int for n in pair):
                raise ValueError("each pair requires two integers")
            string, fret = pair
            if not 1 <= string <= 6 or not 0 <= fret <= 19 or string in notes:
                raise ValueError("invalid string/fret or repeated string")
            notes[string] = fret
        result.append(tuple(sorted(notes.items())))
    return result


def distance(ref, pred):
    prev = list(range(len(ref) + 1))
    for i, a in enumerate(pred, 1):
        row = [i]
        for j, b in enumerate(ref, 1):
            row.append(min(row[-1]+1, prev[j]+1, prev[j-1]+(a != b)))
        prev = row
    return prev[-1]


def main():
    parser = argparse.ArgumentParser()
    for key in ("gt", "pred", "reward", "report"):
        parser.add_argument("--" + key, required=True, type=Path)
    args = parser.parse_args()
    ref = parse(args.gt)
    report = {"reward": 0, "reference_events": len(ref)}
    try:
        pred = parse(args.pred)
    except (ValueError, OSError, RecursionError) as exc:
        report["invalid_answer"] = str(exc)[:180]
    else:
        report.update(reward=int(pred == ref), predicted_events=len(pred),
                      group_edit_distance=distance(ref, pred))
    args.report.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    args.reward.write_text(str(report["reward"]) + "\n", encoding="ascii")
    print(json.dumps(report))


if __name__ == "__main__":
    main()
