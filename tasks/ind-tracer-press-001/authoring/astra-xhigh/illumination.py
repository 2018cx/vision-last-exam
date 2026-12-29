"""Measure optical confusion at force-bearing tips across every scored pad."""

from pathlib import Path
import runpy, sys, json, tempfile
import numpy as np
from PIL import Image
from scipy.spatial import cKDTree

t = Path(__file__).resolve().parents[2]
g = json.loads((t / "tests/gt.json").read_bytes())
eq = runpy.run_path(str(t / "tests/evaluate.py"))["equilibrium"]
stats = {k: np.zeros((len(tr["points"]), 3), int) for k, tr in g.items()}


def measure(k, P, p, on):
    uv = p[on] @ P[:, :3].T + P[:, 3]
    d = cKDTree(uv).query(uv, k=2)[0][:, 1]
    stats[k][on] += np.column_stack(
        [np.ones(len(d)), d < 1, d < 2 * np.sqrt(2 * np.log(2)) * 0.95]
    ).astype(int)


with tempfile.TemporaryDirectory() as tmp:
    folder = Path(tmp)
    assert (
        runpy.run_path(str(t / "authoring/build.py"))["render"](
            Path(sys.argv[1]), folder, measure
        )
        == g
    )
    for f in (t / "environment/assets").glob("*.png"):
        assert Image.open(folder / f.name).tobytes() == Image.open(f).tobytes()
for k, tr in g.items():
    p = np.asarray(tr["points"])
    x, y, z, kind = p.T
    for n, pad in enumerate(tr["pads"], 1):
        a, b, sx, sy = pad
        u = x - 7.2 * a
        v = y - 7.2 * b
        h = eq(tr, pad)[2]
        forces = np.maximum(0, z - h - u * sx - v * sy) * kind
        ids = np.flatnonzero((abs(u) < 3.6) & (abs(v) < 3.6) & (forces > 1e-10))
        assert abs(forces[ids].sum() - 5) < 1e-8
        for j in ids:
            print(k, n, *p[j], forces[j], *stats[k][j])
