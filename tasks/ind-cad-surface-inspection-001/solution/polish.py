"""Refine each pose against exact triangle scanline coverage."""

import json
import sys
from pathlib import Path

import numpy as np
from geometry import ply
from PIL import Image
from scipy.optimize import minimize


def scanlines(points, faces, shape):
    h, w = shape
    a = points[faces]
    low = np.maximum(0, np.ceil(a[:, :, 1].min(axis=1)).astype(int))
    high = np.minimum(h, np.ceil(a[:, :, 1].max(axis=1)).astype(int))
    lengths = np.maximum(high - low, 0)
    idx = np.repeat(np.arange(len(a)), lengths)
    y = np.arange(len(idx)) + (low + lengths - np.cumsum(lengths))[idx]
    edges = a[idx]
    du = np.roll(edges, -1, axis=1) - edges
    dy = y[:, None] - edges[:, :, 1]
    t = dy / np.where(du[:, :, 1] == 0, 1, du[:, :, 1])
    valid = (du[:, :, 1] != 0) & (t >= 0) & (t <= 1)
    x = edges[:, :, 0] + du[:, :, 0] * t
    left = np.ceil(np.where(valid, x, w).min(axis=1)).clip(0, w).astype(int)
    right = np.ceil(np.where(valid, x, 0).max(axis=1)).clip(0, w).astype(int)
    keep = left < right
    shape = (h, w + 1)
    inc = np.zeros(shape, dtype=np.int32)
    np.add.at(inc, (y[keep], left[keep]), 1)
    np.add.at(inc, (y[keep], right[keep]), -1)
    return np.cumsum(inc[:, :-1], axis=1) > 0


from scipy.spatial.transform import Rotation


def refine(folder, pose, K):
    vertices, faces = ply(folder / "model.ply")
    rotation = np.array(pose["R"]).reshape(3, 3)
    sample = np.array(Image.open(folder / "mask.png"))
    mask = sample == 255
    t = np.array(pose["t"])

    def unpack(x):
        S = Rotation.from_rotvec(x[:3], degrees=True).as_matrix() @ rotation
        d = t * (1 + x[5] / t[2]) + np.r_[x[3:5], 0]
        return S, d

    best = np.inf
    for offset in (0.5,):

        def cost(x):
            S, d = unpack(x)
            q = (vertices @ S.T + d) @ K.T
            cover = scanlines(q[:, :2] / q[:, 2:] - offset, faces, mask.shape)
            return float(3 * (mask & ~cover).sum() + (cover & (sample == 0)).sum())

        x = np.zeros(6)
        for scale in (1.0, 0.35, 0.10):
            radii = np.array([6.0, 6.0, 6.0, 2.5, 2.5, 24.0]) * scale
            opt = minimize(
                cost,
                x,
                method="Powell",
                bounds=list(zip(x - radii, x + radii)),
                options={"xtol": 0.009, "maxiter": 6},
            )
            x = opt.x
            if opt.fun < best:
                best = opt.fun
                S, d = unpack(x)
                pose["R"] = S.ravel().tolist()
                pose["t"] = d.tolist()
    print(folder.name, "weighted silhouette cost", best, flush=True)


if __name__ == "__main__":
    root, path = map(Path, sys.argv[1:])
    poses = json.loads(path.read_text())
    calibration = json.loads((root / "calibration.json").read_text())
    from optics import matrix

    focal = np.mean(calibration["P01"]["fx_range_px"])
    for k, p in poses.items():
        refine(root / k, p, matrix(calibration[k], focal))
        print(k, "refined", flush=True)
    path.write_text(json.dumps(poses, indent=2) + "\n")
