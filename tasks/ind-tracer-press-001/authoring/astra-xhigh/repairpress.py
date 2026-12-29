"""Reproduce the two failed predictions and isolate one contact parameter per pad."""

from pathlib import Path
import json, runpy
import numpy as np

folder = Path(__file__).resolve().parent
t = folder.parents[1]
gt = json.loads((t / "tests/gt.json").read_bytes())
fit = json.loads((folder / "contacts.json").read_bytes())
answer = json.loads((folder / "failure/answer.json").read_bytes())
profile = runpy.run_path(str(t / "authoring/mechanics.py"))["profile"]


def index(p, i, j):
    site = np.rint((p[:, :2] - [0, 0.2]) / [0.8, 0.4])
    (loc,) = np.flatnonzero((site == [i, j]).all(1))
    return loc


for k, i, j, field in [("T03", 14, 12, 3), ("T11", 6, -10, 2)]:
    n = fit[k]["pad"] - 1
    a = answer[k][n]
    tray = gt[k]
    pad = tray["pads"][n]
    p = np.asarray(tray["points"])
    p = p[(abs(p[:, 0] - 7.2 * pad[0]) < 3.6) & (abs(p[:, 1] - 7.2 * pad[1]) < 3.6)]
    q = np.array(fit[k]["points"])
    u, v = index(p, i, j), index(q, i, j)
    ref, f, *_ = profile(p, pad)
    raw, h, *_ = profile(q, pad)
    if k == "T03":
        assert np.max(abs(np.array(raw) - a)) < 1e-8
    else:
        assert np.max(abs(np.mean(fit[k]["samples"], axis=0) - a)) < 1e-8
    print(k, "site", i, j, "source", p[u], "fitted", q[v])
    print("Force in N, source and fitted", f[u], h[v])
    q[v, field] = p[u, field]
    repair = profile(q, pad)[0]
    for tag, row in [
        ("reference", ref),
        ("fit", raw),
        ("submitted", a),
        ("one parameter restored", repair),
    ]:
        print(
            tag,
            np.round(row, 8),
            "center error",
            np.linalg.norm(np.subtract(row[:2], ref[:2])),
            "share error",
            abs(row[3] - ref[3]),
        )
