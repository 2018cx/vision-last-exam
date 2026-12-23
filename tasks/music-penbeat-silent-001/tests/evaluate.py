"""Judge ordered pen contacts. Timing and label errors are not interchangeable."""
import argparse
import json
from pathlib import Path


def unique_object(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("duplicate JSON key")
    return obj


def load_answer(path):
    if not path.is_file() or path.is_symlink():
        raise ValueError("answer.json must be a regular file")
    with path.open("rb") as stream:
        data = stream.read(65537)
    if len(data) > 65536:
        raise ValueError("answer.json exceeds 64 KiB")
    obj = json.loads(data.decode("utf-8"), object_pairs_hook=unique_object)
    if type(obj) is not dict or set(obj) != {"hits"} or type(obj["hits"]) is not list:
        raise ValueError("expected an object with one hits array")
    previous = -1
    for index, hit in enumerate(obj["hits"], 1):
        if type(hit) is not list or len(hit) != 3:
            raise ValueError(f"hit {index} must be a triplet")
        frame, side, kind = hit
        if type(frame) is not int or not previous < frame < 450:
            raise ValueError(f"hit {index} has invalid frame or order")
        if side not in ("L", "R") or kind not in ("end", "flat", "paired"):
            raise ValueError(f"invalid label at hit {index}")
        previous = frame
    return obj["hits"]


def judge(gt, hits):
    target = gt["hits"]
    report = {"expected_count": len(target), "submitted_count": len(hits)}
    if len(hits) != len(target):
        return dict(report, reward=0, error="event count mismatch")
    errors = {"timing": [], "side": [], "type": []}
    for i, ((f, side, kind), (p, hand, label)) in enumerate(zip(target, hits), 1):
        if abs(p - f) > gt["tolerance_frames"]:
            errors["timing"].append(i)
        if side != hand:
            errors["side"].append(i)
        if label not in gt["accepted_types_by_frame"].get(str(f), [kind]):
            errors["type"].append(i)
    return dict(report, reward=int(not any(errors.values())), error_indices_1based=errors)


def main():
    parser = argparse.ArgumentParser()
    for arg in ("gt", "pred", "reward", "report"):
        parser.add_argument("--" + arg, type=Path, required=True)
    args = parser.parse_args()
    gt = json.loads(args.gt.read_text(encoding="utf-8"))
    try:
        pred = load_answer(args.pred)
    except (OSError, ValueError, RecursionError) as exc:
        report = {"reward": 0, "error": str(exc)[:200]}
    else:
        report = judge(gt, pred)
    args.report.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    args.reward.write_text(str(report["reward"]) + "\n", encoding="utf-8")
    print(json.dumps(report))


if __name__ == "__main__":
    main()
