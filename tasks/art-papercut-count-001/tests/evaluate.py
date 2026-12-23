"""Strict structured scoring for a folded-paper video. Points are diagnostic only."""
import argparse
import json
import unicodedata
from pathlib import Path


def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("Duplicate JSON key")
    return obj


def normalize(text):
    return " ".join(unicodedata.normalize("NFKC", text).casefold()
                    .replace("_", " ").replace("-", " ").split())


def read_answer(path, expected):
    if path.is_symlink() or not path.is_file() or path.stat().st_size > 16384:
        raise ValueError("Missing, invalid or oversized answer")
    obj = json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique)
    if type(obj) is not dict or obj.keys() != expected.keys():
        raise ValueError("Use the exact set of required fields")
    for key, target in expected.items():
        value = obj[key]
        if type(value) is not type(target):
            raise ValueError(f"Wrong type for {key}")
        if isinstance(value, int) and value < 0:
            raise ValueError(f"Negative count for {key}")
        if isinstance(value, str) and not normalize(value):
            raise ValueError(f"Empty label for {key}")
    return obj


def main():
    parser = argparse.ArgumentParser()
    for key in ("gt", "pred", "report", "reward"):
        parser.add_argument("--" + key, type=Path, required=True)
    args = parser.parse_args()
    gt = json.loads(args.gt.read_text(encoding="utf-8"))
    expected = gt["answer"]
    report = dict(task=gt["task"], reward=0, continuous_score=0.0, points=0)
    try:
        answer = read_answer(args.pred, expected)
    except (ValueError, OSError, RecursionError) as exc:
        report["error"] = str(exc)[:160]
    else:
        fields = {}
        for key, target in expected.items():
            if isinstance(target, str):
                labels = [target, *gt["aliases"].get(key, [])]
                fields[key] = normalize(answer[key]) in {normalize(s) for s in labels}
            else:
                fields[key] = answer[key] == target
        marks = []
        for rule in gt["rubric"]:
            ok = all(fields[key] for key in rule["fields"])
            if "sum_of" in rule:
                ok = ok and answer["total"] == sum(answer[k] for k in rule["sum_of"])
            marks.append({"criterion": rule["criterion"], "possible": rule["points"],
                          "earned": rule["points"] if ok else 0})
        points = sum(mark["earned"] for mark in marks)
        report.update(fields=fields, rubric=marks, points=points,
                      continuous_score=points / 100,
                      reward=int(all(fields.values()) and points == 100))
    args.report.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    args.reward.write_text(str(report["reward"]) + "\n", encoding="ascii")
    print(json.dumps(report))


if __name__ == "__main__":
    main()
