"""Offline title and song-time verifier for a single silent water-ripple clip."""
import argparse
from decimal import Decimal, DecimalException
import json
import math
from pathlib import Path
import stat
import unicodedata


def unique_keys(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("duplicate JSON key")
    return obj


def read_answer(path):
    if not stat.S_ISREG(path.lstat().st_mode):
        raise ValueError("expected a regular file")
    with path.open("rb") as stream:
        buf = stream.read(8193)
    if len(buf) > 8192:
        raise ValueError("answer exceeds 8 KiB")
    data = json.loads(buf.decode("utf-8-sig"), object_pairs_hook=unique_keys,
                      parse_int=Decimal, parse_float=Decimal, parse_constant=Decimal)
    if not isinstance(data, dict) or set(data) != {"title", "start_s", "end_s"}:
        raise ValueError("expected title, start_s and end_s only")
    if not isinstance(data["title"], str) or not 1 <= len(data["title"]) <= 256:
        raise ValueError("expected a song title")
    for key in ("start_s", "end_s"):
        v = data[key]
        if not isinstance(v, Decimal) or not v.is_finite() or not math.isfinite(float(v)):
            raise ValueError("times must be finite JSON numbers")
    if not 0 <= data["start_s"] < data["end_s"]:
        raise ValueError("expected 0 <= start_s < end_s")
    return data


def normalize(title):
    text = unicodedata.normalize("NFKC", title).casefold()
    return "".join(c for c in text if not c.isspace() and c not in "《》〈〉「」『』【】()[]“”‘’'\"-·.")


def score(pred, gt):
    accepted = {normalize(s) for s in [gt["title"], *gt["aliases"]]}
    checks = {"title": normalize(pred["title"]) in accepted}
    errors = {}
    tolerance = Decimal(str(gt["tolerance_s"]))
    for key in ("start_s", "end_s"):
        target = Decimal(str(gt[key]))
        actual = pred[key]
        # Compare the unrounded prediction directly against both inclusive bounds.
        checks[key] = target - tolerance <= actual <= target + tolerance
        errors[key] = float(abs(actual - target))
    return {"reward": int(all(checks.values())), "checks": checks,
            "absolute_error_s": errors, "continuous_score": sum(checks.values()) / 3}


def main():
    parser = argparse.ArgumentParser()
    for key in ("gt", "pred", "report", "reward"):
        parser.add_argument("--" + key, type=Path, required=True)
    args = parser.parse_args()
    gt = json.loads(args.gt.read_text(encoding="utf-8"))
    try:
        report = score(read_answer(args.pred), gt)
    except (ValueError, OSError, RecursionError, DecimalException) as exc:
        report = {"reward": 0, "continuous_score": 0.0, "error": str(exc)[:160]}
    args.reward.write_text(str(report["reward"]) + "\n", encoding="ascii")
    args.report.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(json.dumps(report, allow_nan=False))


if __name__ == "__main__":
    main()
