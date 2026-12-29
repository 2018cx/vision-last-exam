"""Build the fluorescent replica experiment from all metallic TIP3D-V2 stacks."""

import json
import sys
import zipfile
from io import BytesIO
from pathlib import Path

import numpy as np
from PIL import Image

SAMPLES = [9, 16, 17, 18, 19, 20, 26, 27, 28, 29, 35]
REF = np.array(
    [
        [-26, -16, 2],
        [27, -15, 4],
        [-15, 23, 6],
        [17, 20, 18],
        [-25, 2, 25],
        [14, -24, 23],
        [8, 4, 11],
    ]
)


def grid(folder, i):
    import pandas as pd

    with zipfile.ZipFile(next(folder.glob(f"M-*-{i}.zip"))) as z:
        data = z.read(
            next(n for n in z.namelist() if n.endswith("/stacked/ground_truth.ply"))
        )
    a = pd.read_csv(
        BytesIO(data.split(b"end_header\n", 1)[1]),
        sep=" ",
        header=None,
        usecols=[0, 1, 2],
        dtype="float64",
    ).to_numpy()
    x, y, z = a.T
    x -= 80
    y += 80
    keep = x * x + y * y > 62**2
    for _ in range(3):
        A, B, C = np.linalg.lstsq(
            np.c_[x[keep], y[keep], np.ones(keep.sum())], z[keep], rcond=None
        )[0]
        h = z - (A * x + B * y + C)
        keep &= abs(h) < 0.35
    j = np.rint((80 - y) / (159.95 / 397)).astype(int)
    u = np.rint(x / 0.8).astype(int)
    k = h > 0.85
    keys, inv, counts = np.unique(
        np.c_[u[k], 198 - j[k]], axis=0, return_inverse=True, return_counts=True
    )
    order = inv.ravel().argsort()
    vals = h[k][order]
    return np.array(
        [
            [a, b, round(float(np.median(v)), 6)]
            for (a, b), v in zip(keys, np.split(vals, np.cumsum(counts)[:-1]))
            if len(v) >= 6
        ]
    )


def project(p, P, amp, sigma, sensor=None):
    uv = np.c_[p, np.ones(len(p))] @ P.T
    off = np.arange(-5, 6)
    ix = np.rint(uv[:, 0]).astype(int)[:, None] + off
    iy = np.rint(uv[:, 1]).astype(int)[:, None] + off
    assert ix.min() >= 0 and ix.max() < 600 and iy.min() >= 0 and iy.max() < 320
    weight = np.exp(
        -(
            (ix - uv[:, 0, None])[:, None, :] ** 2
            + (iy - uv[:, 1, None])[:, :, None] ** 2
        )
        / (2 * sigma**2)
    ) * np.array(amp).reshape(-1, 1, 1)
    im = np.bincount(
        (ix[:, None, :] + 600 * iy[:, :, None]).flatten(),
        weight.flatten(),
        minlength=600 * 320,
    )
    if sensor is not None:
        im = sensor.poisson(im)
    return np.clip(np.rint(im), 0, 255).astype("uint8").reshape(320, 600)


def render(folder, out, measure=None):
    deposition = np.random.default_rng(329445)
    classes = np.random.default_rng(383281)
    coating = np.random.default_rng(16713)
    sensor = np.random.default_rng(528045)
    rng = np.random.default_rng(740119)
    allgt = {}
    spec = {}
    out.mkdir(exist_ok=True, parents=True)
    for j, i in enumerate(rng.permutation(SAMPLES)):
        k = f"T{j + 1:02}"
        pts = grid(folder, i)
        p = pts * [0.8, 0.4, 1] + [0, 0.2, 0]
        p[:, :2] = np.round(
            p[:, :2] + deposition.uniform([-0.24, -0.12], [0.24, 0.12], (len(p), 2)), 6
        )
        assert p[:, 2].max() <= 28 and np.linalg.norm(p[:, :2], axis=1).max() < 55
        cells = np.floor_divide(pts[:, :2].astype(int) + [4, 9], [9, 18])
        keys, count = np.unique(cells, axis=0, return_counts=True)
        queries = []
        for a, b in keys[count >= 12]:
            ang = rng.uniform(0, 2 * np.pi)
            queries.append(
                [
                    int(a),
                    int(b),
                    round(0.36 * np.cos(ang), 4),
                    round(0.36 * np.sin(ang), 4),
                ]
            )
        spec[k] = queries
        spring = classes.choice([1, 4], len(p))
        gain = coating.uniform(0.5, 1.5, len(p))
        allgt[k] = {"points": np.c_[p, spring].tolist(), "pads": queries}
        print(k, i, len(p), len(queries), flush=True)
        phase = rng.uniform(0, 2 * np.pi)
        for f, index in enumerate(
            np.r_[rng.permutation(24), sensor.permutation(24) + 0.5]
        ):
            t = phase + index * np.pi / 12
            pose = rng if f < 24 else sensor
            d = pose.uniform(-0.21, 0.21)
            r = pose.uniform(-0.065, 0.065)
            M = (
                5
                * np.array([[np.cos(r), -np.sin(r)], [np.sin(r), np.cos(r)]])
                @ np.array(
                    [
                        [np.cos(t), np.sin(t), 0],
                        [-np.sin(t) * np.sin(d), np.cos(t) * np.sin(d), -np.cos(d)],
                    ]
                )
            )
            P = np.c_[M, [300, 160] + pose.uniform(-6, 6, 2) - M[:, 2] * 12]
            on = sensor.random(len(p)) < 0.68
            peak = gain * (
                36.5 + np.where(spring == 4, 19.5, -19.5) * np.cos((f % 6) * np.pi / 3)
            )
            if measure is not None:
                measure(k, P, p, on)
            rad = project(p[on], P, peak[on], 0.95, sensor)
            ref = project(REF, P, 175, 1.45)
            Image.fromarray(np.vstack([rad, ref])).save(out / f"{k}_{f + 1:02}.png")
    (out / "pads.json").write_text(json.dumps(spec, indent=2) + "\n", newline="\n")
    return allgt


if __name__ == "__main__":
    result = render(Path(sys.argv[1]), Path(sys.argv[2]))
    Path(sys.argv[3]).write_text(json.dumps(result, indent=2) + "\n")
