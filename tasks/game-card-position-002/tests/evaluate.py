"""Score either one-based direction in the face-down stack."""
import argparse
import json
from pathlib import Path
import stat


def unique_keys(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("duplicate JSON key")
    return obj


def read_answer(path):
    if not stat.S_ISREG(path.lstat().st_mode):
        raise ValueError("expected a regular file")
    with path.open("rb") as stream:
        data = stream.read(8193)
    if len(data) > 8192:
        raise ValueError("answer exceeds 8 KiB")
    return json.loads(data.decode("utf-8-sig"), object_pairs_hook=unique_keys)


def score(pred, gt):
    if not isinstance(pred, dict) or set(pred) != {"from", "position"}:
        raise ValueError("expected from and position")
    direction = pred["from"]
    index = pred["position"]
    if not isinstance(direction, str) or direction.strip().casefold() not in ("front", "back"):
        raise ValueError("from must be front or back")
    if type(index) is not int or not 1 <= index <= gt["deck_size"]:
        raise ValueError("position must be a one-based integer within the deck")
    front = index if direction.strip().casefold() == "front" else gt["deck_size"] + 1 - index
    error = abs(front - gt["front_position"])
    return {"reward": int(error == 0), "position_from_front": front,
            "absolute_position_error": error, "continuous_score": 1 / (1 + error)}


def main():
    parser = argparse.ArgumentParser()
    for key in ("gt", "pred", "report", "reward"):
        parser.add_argument("--" + key, type=Path, required=True)
    args = parser.parse_args()
    gt = json.loads(args.gt.read_text(encoding="utf-8"))
    try:
        report = score(read_answer(args.pred), gt)
    except (ValueError, OSError, RecursionError) as exc:
        report = {"reward": 0, "continuous_score": 0.0, "error": str(exc)[:160]}
    args.report.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    args.reward.write_text(str(report["reward"]) + "\n", encoding="ascii")
    print(json.dumps(report))


if __name__ == "__main__":
    main()
