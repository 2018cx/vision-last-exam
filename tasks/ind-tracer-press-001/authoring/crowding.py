"""Replay the optical readout and measure crowding of the force-bearing signals."""

import json
import runpy
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image
from scipy.spatial import cKDTree

t = Path(__file__).resolve().parents[1]
eq = runpy.run_path(str(t / "tests/evaluate.py"))["equilibrium"]
g = json.loads((t / "tests/gt.json").read_bytes())
active = {}
for key, tray in g.items():
    p = np.array(tray["points"])
    x, y, z = p[:, :3].T
    mask = np.zeros(len(x), bool)
    for pad in tray["pads"]:
        a, b, sx, sy = pad
        H = eq(tray, pad)[2]
        u = x - 7.2 * a
        v = y - 7.2 * b
        mask |= (
            (np.abs(u) < 3.6) & (np.abs(v) < 3.6) & (z - u * sx - v * sy > H + 1.0e-10)
        )
    active[key] = mask
samples = {k: np.zeros((len(m), 3), int) for k, m in active.items()}


phase = {k: np.zeros((len(m), 2), int) for k, m in active.items()}
view = {k: 0 for k in active}


def measure(k, P, p, on):
    uv = p[on] @ P[:, :3].T + P[:, 3]
    d = cKDTree(uv).query(uv, k=2)[0][:, 1]
    j = view[k] % 6
    view[k] += 1
    if j in (0, 3):
        phase[k][on, j // 3] += d >= 2 * np.sqrt(2 * np.log(2)) * 0.95
    samples[k][on] += np.column_stack(
        [np.ones(len(d)), d < 1, d < 2 * np.sqrt(2 * np.log(2)) * 0.95]
    ).astype(int)


with tempfile.TemporaryDirectory() as folder:
    output = Path(folder)
    rebuilt = runpy.run_path(str(t / "authoring/build.py"))["render"](
        Path(sys.argv[1]), output, measure
    )
    assert rebuilt == g
    for file in (t / "environment/assets").glob("*.png"):
        assert Image.open(output / file.name).tobytes() == Image.open(file).tobytes()
values = np.vstack([samples[k][active[k]] for k in g])
print(
    "Load-bearing tips",
    len(values),
    "active projections, subpixel overlaps, closer than FWHM",
    values.sum(0),
)
print("Tips with an overlap closer than one pixel", sum(values[:, 1] > 0))
print(
    "Tips crowded within FWHM on a majority of active views",
    sum(2 * values[:, 2] > values[:, 0]),
)
print("Tips with at most two isolated views", sum(values[:, 0] - values[:, 2] <= 2))

separated = np.vstack([phase[k][active[k]] for k in g])
print(
    "Loaded tips with no isolated signal at either modulation extreme",
    int((separated.sum(1) == 0).sum()),
)
print(
    "Loaded tips with isolated signals at both extremes",
    int((separated.min(1) > 0).sum()),
)
