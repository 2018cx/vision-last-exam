"""Offline, binary VLE verifier. No free-form code execution or remote calls."""
import argparse
import json
import stat
import unicodedata
from pathlib import Path


def unique_keys(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("duplicate key")
    return obj


def invalid_number(_):
    raise ValueError("non-finite number")


def parse(path):
    if not stat.S_ISREG(path.lstat().st_mode):
        raise ValueError("expected a regular file")
    with path.open("rb") as stream:
        data = stream.read(8193)
    if len(data) > 8192:
        raise ValueError("answer exceeds 8 KiB")
    return json.loads(data.decode("utf-8-sig"), object_pairs_hook=unique_keys,
                      parse_constant=invalid_number)


def require_keys(obj, keys):
    if not isinstance(obj, dict) or set(obj) != set(keys):
        raise ValueError(f"expected exactly {sorted(keys)}")


def normalize(text):
    if not isinstance(text, str):
        raise ValueError("expected a string")
    text = unicodedata.normalize("NFC", text)
    text = "".join(c for c in text if not c.isspace() and
                   not unicodedata.category(c).startswith("P"))
    if not text:
        raise ValueError("empty transcription")
    return text


def transcriptions(obj, key):
    require_keys(obj, {key})
    if key == "text":
        return [normalize(obj[key])]
    values = obj[key]
    if not isinstance(values, list) or not values:
        raise ValueError("expected a nonempty array of strings")
    return [normalize(value) for value in values]


def score(pred, gt):
    key = next(iter(gt))
    truth = transcriptions(gt, key)
    actual = transcriptions(pred, key)
    n = max(len(actual), len(truth))
    hits = [x == y for x, y in zip(truth, actual)]
    hits.extend([False] * (n - len(hits)))
    return {"reward": int(truth == actual), "continuous_score": sum(hits) / n,
            "ordered_entry_matches": hits, "submitted_entries": len(actual),
            "submitted_characters": sum(map(len, actual))}


def main():
    parser = argparse.ArgumentParser()
    for name in ("gt", "pred", "report", "reward"):
        parser.add_argument("--" + name, type=Path, required=True)
    args = parser.parse_args()
    gt = json.loads(args.gt.read_text(encoding="utf-8"))
    try:
        report = score(parse(args.pred), gt)
    except (OSError, ValueError, RecursionError) as exc:
        report = {"reward": 0, "continuous_score": 0.0, "error": str(exc)[:150]}
    args.report.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    args.reward.write_text(str(report["reward"]) + "\n", encoding="ascii")
    print(json.dumps(report))


if __name__ == "__main__":
    main()
