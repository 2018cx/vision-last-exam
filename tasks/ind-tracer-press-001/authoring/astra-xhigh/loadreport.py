"""Recheck the submitted pad values by force bisection and measure the effect of individual contacts."""

from collections import Counter
import json
from pathlib import Path
import runpy
import numpy as np

t = Path(__file__).resolve().parents[2]
profile = runpy.run_path(str(t / "authoring/mechanics.py"))["profile"]
g = json.loads((t / "tests/gt.json").read_bytes())
path = t / "authoring/astra-xhigh/failure"
pred = json.loads((path / "answer.json").read_bytes())
report = json.loads((path / "report.json").read_bytes())


def errors(u, v):
    d = np.array(u) - v
    return np.array([np.linalg.norm(d[:2]), abs(d[2]), abs(d[3])])


limits = np.array([0.24, 0.12, 0.08])
fields = ["center", "height", "share"]
miss = []
for k, tr in g.items():
    for i, (pad, answer) in enumerate(zip(tr["pads"], pred[k], strict=True), 1):
        a, b, sx, sy = pad
        p = np.asarray(tr["points"])
        p = p[(abs(p[:, 0] - 7.2 * a) < 3.6) & (abs(p[:, 1] - 7.2 * b) < 3.6)]
        ref, force, h, stiff = profile(p, pad)
        err = errors(answer, ref)
        failures = [
            name for name, d, lim in zip(fields, err, limits) if d > lim + 1e-10
        ]
        if not failures:
            continue
        miss.append([k, i, failures])
        print(
            k,
            i,
            "reference",
            np.round(ref, 8),
            "submitted",
            np.round(answer, 8),
            "errors",
            err.round(8),
        )
        print(
            "force by class (soft, stiff) in N",
            force[stiff == 1].sum(),
            force[stiff == 4].sum(),
        )
        # These are forward perturbations of the known specimen, not estimates of the submitted geometry.
        for j in np.argsort(-force):
            if force[j] <= 0:
                break
            absent = profile(np.delete(p, j, axis=0), pad)[0]
            alt = p.copy()
            alt[j, 3] = 5 - p[j, 3]
            changed = profile(alt, pad)[0]
            print(
                "point",
                p[j],
                "load",
                round(force[j], 6),
                "if absent",
                np.round(absent, 6),
                "if type changed",
                np.round(changed, 6),
            )
assert sorted(miss) == sorted(report["incorrect_pads"])
print("Pads failing any criterion", len(miss))
print(
    "Field counts, including overlaps",
    Counter(v for k, i, fields in miss for v in fields),
)
