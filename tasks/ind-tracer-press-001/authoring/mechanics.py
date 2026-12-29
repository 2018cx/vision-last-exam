"""Independent bisection, individual force accounting and physical controls."""

import json
import runpy
from pathlib import Path

import numpy as np

root = Path(__file__).resolve().parents[1]
gt = json.loads((root / "tests/gt.json").read_bytes())
grade = runpy.run_path(str(root / "tests/evaluate.py"))


def profile(points, pad):
    a, b, sx, sy = pad
    x, y, z, k = np.array(points).T
    keep = (abs(x - 7.2 * a) < 3.6) & (abs(y - 7.2 * b) < 3.6)
    x, y, z, k = x[keep], y[keep], z[keep], k[keep]
    h = z - (x - a * 7.2) * sx - (y - b * 7.2) * sy
    lo = h.max() - 6
    hi = h.max()
    for _ in range(60):
        mid = (lo + hi) / 2
        f = k * np.maximum(0, h - mid)
        if f.sum() > 5:
            lo = mid
        else:
            hi = mid
    assert abs(f.sum() - 5) < 1e-9
    return (
        [
            float(x @ f / 5),
            float(y @ f / 5),
            float(mid),
            min(1, float(f[k == 4].sum() / 5)),
        ],
        f,
        h,
        k,
    )


if __name__ == "__main__":
    out = {name: {} for name in ["nominal", "soft", "stiff", "leading", "metadata"]}
    total = several = both = off = 0
    for key, v in gt.items():
        for control in out.values():
            control[key] = []
        for pad in v["pads"]:
            target, f, h, k = profile(v["points"], pad)
            ref = grade["equilibrium"](v, pad)
            assert max(abs(a - b) for a, b in zip(ref, target)) < 1e-9
            total += int((f > 0).sum())
            several += int((f > 0).sum() > 1)
            both += int(0 < sum(f[k == 4]) and sum(f[k == 1]) > 0)
            off += int(h.argmax() != f.argmax())
            for name in ["soft", "stiff", "nominal"]:
                p = np.array(v["points"])
                if name == "nominal":
                    p[:, :2] = np.round((p[:, :2] - [0, 0.2]) / [0.8, 0.4]) * [
                        0.8,
                        0.4,
                    ] + [0, 0.2]
                else:
                    p[:, 3] = 1 if name == "soft" else 4
                out[name][key].append(profile(p, pad)[0])
            a, b, sx, sy = pad
            x, y, z, c = max(
                (
                    pt
                    for pt in v["points"]
                    if abs(pt[0] - 7.2 * a) < 3.6 and abs(pt[1] - 7.2 * b) < 3.6
                ),
                key=lambda p: p[2] - sx * p[0] - sy * p[1],
            )
            out["leading"][key].append([x, y, float(h.max() - 5 / c), int(c == 4)])
            out["metadata"][key].append([7.2 * a, 7.2 * b, 5, 0.5])
            for index, eps in [(0, 0.24), (1, 0.24), (2, 0.12), (3, 0.08)]:
                direction = 1 if index != 3 or ref[3] < 0.5 else -1
                for delta in [0, 1.0e-5]:
                    row = list(ref)
                    row[index] += direction * (eps + delta)
                    test = grade["score"](
                        {key: {"pads": [pad], "points": v["points"]}}, {key: [row]}
                    )
                    assert test["reward"] == int(delta == 0)
    print(
        "loaded tips, multiple springs, mixed types, highest tip not most loaded",
        total,
        several,
        both,
        off,
    )
    for name, val in out.items():
        result = grade["score"](gt, val)
        assert not result["reward"]
        print(name, len(result["incorrect_pads"]))
