"""Measurement controls for the staggered calibration scan."""

from pathlib import Path
import json
import numpy as np
from PIL import Image
from scipy.optimize import linear_sum_assignment


def read(path):
    return json.loads(path.read_bytes())


def run(t):
    a = t / "environment/assets"
    anchors = read(a / "anchors.json")
    settings = read(a / "settings.json")
    keys = sorted(anchors)
    probes = sorted(p.stem for p in a.glob("B*.png") if p.stem not in anchors)
    refs = sorted(a.glob("R*.png"), key=lambda p: (p.stem[-2:], p.stem))
    names = probes + keys + [p.stem for p in refs]
    raw = np.stack([np.asarray(Image.open(a / (k + ".png")), float) for k in names])

    def match(similarity, labels):
        i, j = linear_sum_assignment(-similarity)
        assert np.array_equal(i, np.arange(len(probes)))
        return np.asarray(labels)[j]

    hypotheses = {}
    for part, x in [
        ("all", raw),
        ("even rows", raw[:, ::2]),
        ("odd rows", raw[:, 1::2]),
    ]:
        for mode in ["raw", "background", "scramble"]:
            z = x.reshape(len(x), -1).copy()
            if mode != "raw":
                z -= z[120:].mean(0)
            if mode == "scramble":
                rng = np.random.default_rng(1703)
                for image in z[:90]:
                    rng.shuffle(image)
            z -= z.mean(1, keepdims=True)
            z /= np.linalg.norm(z, axis=1, keepdims=True)
            anchor = z[:90] @ z[90:120].T
            response = (z[:90] @ z[120:].T).reshape(90, 50, 7)
            pattern = match(np.repeat(anchor, 3, axis=1), np.repeat(keys, 3))
            wave = match(response.mean(2)[:, np.array(settings) - 1], settings)
            peak = match(response.max(2)[:, np.array(settings) - 1], settings)
            hypotheses[part, mode] = pattern, wave, peak
    gt = read(t / "tests/gt.json")
    patterns = np.array([gt[k][0] for k in probes])
    waves = np.array([gt[k][1] for k in probes])
    for k, (p, w, h) in hypotheses.items():
        print(
            *k,
            "pattern",
            sum(p == patterns),
            "mean",
            sum(w == waves),
            "peak",
            sum(h == waves),
            "both",
            sum((p == patterns) & (w == waves)),
        )
    for mode in ["raw", "background"]:
        z = raw.reshape(len(raw), -1).copy()
        if mode == "background":
            z -= z[120:].mean(0)
        C = np.corrcoef(z[120:])
        i, j = np.triu_indices(350, 1)
        grid = np.repeat(np.arange(50), 7)
        slm = np.array([int(p.stem[1:3]) for p in refs])
        for label, valid in [
            ("same setting", grid[i] == grid[j]),
            ("two steps", (slm[i] == slm[j]) & (abs(grid[i] - grid[j]) == 2)),
            ("four steps", (slm[i] == slm[j]) & (abs(grid[i] - grid[j]) == 4)),
        ]:
            v = C[i[valid], j[valid]]
            print(mode, label, len(v), round(v.mean(), 5), round(np.median(v), 5))


if __name__ == "__main__":
    run(Path(__file__).resolve().parents[1])
