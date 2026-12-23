"""Exact ordered transcription of air-written Han characters."""
import argparse
import json
import unicodedata
from pathlib import Path


def unique(items):
    obj = dict(items)
    if len(obj) != len(items):
        raise ValueError("duplicate key")
    return obj


def read_text_answer(path):
    if path.is_symlink() or not path.is_file():
        raise ValueError("missing or invalid answer file")
    with path.open("rb") as f:
        data = f.read(8193)
    if len(data) > 8192:
        raise ValueError("answer exceeds 8 KiB")
    obj = json.loads(data.decode("utf-8-sig"), object_pairs_hook=unique)
    if not isinstance(obj, dict) or set(obj) != {"text"} or not isinstance(obj["text"], str):
        raise ValueError("expected only the text string field")
    return "".join(unicodedata.normalize("NFC", obj["text"]).split())


def main():
    parser = argparse.ArgumentParser()
    for key in ("gt", "pred", "report", "reward"):
        parser.add_argument("--" + key, type=Path, required=True)
    args = parser.parse_args()
    gt = json.loads(args.gt.read_text(encoding="utf-8"))
    truth = gt["text"]
    table = {a: b for b, values in gt["variants"].items() for a in values}
    report = {"task": gt["task"], "reward": 0, "expected_length": len(truth)}
    try:
        raw = read_text_answer(args.pred)
    except (ValueError, OSError, RecursionError) as e:
        report["error"] = str(e)[:160]
    else:
        seq = "".join(table.get(ch, ch) for ch in raw)
        matches = [i < len(seq) and seq[i] == ch for i, ch in enumerate(truth)]
        report.update(submitted_length=len(seq), position_matches=matches,
                      matching_positions=sum(matches), reward=int(seq == truth))
    args.reward.write_text(str(report["reward"]) + "\n", encoding="ascii")
    args.report.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report))


if __name__ == "__main__":
    main()
