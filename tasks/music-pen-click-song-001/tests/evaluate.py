"""Offline exact-title verifier for music-pen-click-song-001."""
import argparse
import json
import unicodedata
from pathlib import Path


def unique_keys(items):
    data = dict(items)
    if len(data) != len(items):
        raise ValueError("duplicate JSON key")
    return data


def read_prediction(path):
    if path.is_symlink() or not path.is_file():
        raise ValueError("missing or invalid answer file")
    with path.open("rb") as stream:
        buf = stream.read(65537)
    if len(buf) > 65536:
        raise ValueError("answer exceeds 64 KiB")
    obj = json.loads(buf.decode("utf-8-sig"), object_pairs_hook=unique_keys)
    if not isinstance(obj, dict) or set(obj) != {"title"}:
        raise ValueError("expected exactly one key named title")
    title = obj["title"]
    if not isinstance(title, str) or not title.strip() or len(title) > 256:
        raise ValueError("expected a nonempty title of up to 256 characters")
    return title


def normalize(title, ignored):
    # Keep words and numbers intact. Never search for substrings or split guesses.
    text = unicodedata.normalize("NFKC", title).lower()
    return "".join(ch for ch in text if not ch.isspace() and ch not in ignored)


def judge(title, gt):
    ignored = set(gt["ignored_punctuation"])
    key = normalize(title, ignored)
    names = [gt["reference"], *gt["aliases"]]
    if key:
        for i, name in enumerate(names):
            if key == normalize(name, ignored):
                return {"reward": 1, "reason": "alias" if i else "reference",
                        "matched_title": name}
    return {"reward": 0, "reason": "unrecognized_title"}


def main():
    parser = argparse.ArgumentParser()
    for arg in ("gt", "pred", "reward", "report"):
        parser.add_argument("--" + arg, type=Path, required=True)
    args = parser.parse_args()
    gt = json.loads(args.gt.read_text(encoding="utf-8"))
    try:
        title = read_prediction(args.pred)
    except (OSError, ValueError, RecursionError) as exc:
        result = {"reward": 0, "reason": "invalid_answer", "error": str(exc)[:180]}
    else:
        result = judge(title, gt)
    args.report.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    args.reward.write_text(str(result["reward"]) + "\n", encoding="utf-8")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
