"""Binary parking-area geolocation verifier. Boundary points count."""
import argparse
import json
from decimal import Decimal, InvalidOperation
from fractions import Fraction
from pathlib import Path


def unique_fields(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("duplicate JSON field")
    return result


def reject_constant(_):
    raise ValueError("non-finite number")


def read_answer(path):
    if path.is_symlink() or not path.is_file():
        raise ValueError("missing or invalid answer file")
    with path.open("rb") as stream:
        raw = stream.read(8193)
    if len(raw) > 8192:
        raise ValueError("answer exceeds 8 KiB")
    obj = json.loads(raw.decode("utf-8-sig"), object_pairs_hook=unique_fields,
                     parse_float=Decimal, parse_int=Decimal,
                     parse_constant=reject_constant)
    if not isinstance(obj, dict) or set(obj) != {"latitude", "longitude"}:
        raise ValueError("expected exactly latitude and longitude")
    for key, limit in (("latitude", 90), ("longitude", 180)):
        v = obj[key]
        if not isinstance(v, Decimal) or not v.is_finite() or not -limit <= v <= limit:
            raise ValueError("invalid " + key)
    return obj["longitude"], obj["latitude"]


def classify(point, ring):
    # GeoJSON positions are (longitude, latitude). Reject distant points
    # before converting decimals to exact rational values.
    for value, axis in zip(point, zip(*ring)):
        if not min(axis) <= value <= max(axis):
            return "outside"
    x, y = map(Fraction, point)
    vertices = [(Fraction(a), Fraction(b)) for a, b in ring]
    inside = False
    for (x1, y1), (x2, y2) in zip(vertices, vertices[1:]):
        cross = (x2 - x1) * (y - y1) - (y2 - y1) * (x - x1)
        if (cross == 0 and min(x1, x2) <= x <= max(x1, x2)
                and min(y1, y2) <= y <= max(y1, y2)):
            return "boundary"
        # Half-open crossings avoid double counting a shared vertex.
        if (y1 > y) != (y2 > y) and (cross > 0) == (y2 > y1):
            inside = not inside
    return "inside" if inside else "outside"


def main():
    parser = argparse.ArgumentParser()
    for key in ("gt", "pred", "reward", "report"):
        parser.add_argument("--" + key, type=Path, required=True)
    args = parser.parse_args()
    gt = json.loads(args.gt.read_text(encoding="utf-8"), parse_float=Decimal)
    ring, = gt["geometry"]["coordinates"]
    if gt["geometry"]["type"] != "Polygon" or len(ring) < 4 or ring[0] != ring[-1]:
        raise ValueError("expected a closed single-ring reference polygon")
    report = {"task": gt["task"], "region_version": gt["region_version"],
              "reward": 0, "relation": "invalid", "valid_answer": False}
    try:
        point = read_answer(args.pred)
    except (ValueError, OSError, RecursionError, InvalidOperation) as err:
        report["error"] = str(err)[:160]
    else:
        relation = classify(point, ring)
        report.update(valid_answer=True, relation=relation,
                      reward=int(relation in {"inside", "boundary"}))
    report["continuous_score"] = float(report["reward"])
    args.report.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    args.reward.write_text(str(report["reward"]) + "\n", encoding="ascii")
    print(json.dumps(report))


if __name__ == "__main__":
    main()
