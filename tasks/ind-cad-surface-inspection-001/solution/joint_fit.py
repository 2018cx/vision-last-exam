"""Find coarse camera poses independently using the four silhouettes."""

import json
import sys
from pathlib import Path

import cv2
import numpy as np
from geometry import mesh_sample, ply, rotgrid
from PIL import Image
from scipy.optimize import minimize
from scipy.spatial.transform import Rotation


def view(folder, K):
    samples = np.array(Image.open(folder / "mask.png"))
    from scipy.ndimage import distance_transform_edt

    _, nearest = distance_transform_edt(samples == 127, return_indices=True)
    mask = samples[tuple(nearest)] == 255
    y, x = np.where(mask)
    lo = np.array([x.min(), y.min()])
    hi = np.array([x.max(), y.max()])
    center = (lo + hi) / 2
    extent = hi - lo + 1
    h, w = mask.shape
    kernel = np.ones((3, 3), np.uint8)
    f, c = np.diag(K)[:2], K[:2, 2]

    def init(vertices):
        low, high = vertices.min(axis=0), vertices.max(axis=0)
        z = np.mean(f * (high - low)[:2] / extent)
        t = np.r_[(center - c) * z / f, z] - (low + high) / 2
        for _ in range(2):
            xy = vertices + t
            uv = xy[:, :2] * f / xy[:, 2:] + c
            a, b = uv.min(axis=0), uv.max(axis=0)
            t[:2] += (center - (a + b) / 2) * t[2] / f
            t[2] *= np.mean((b - a) / extent)
        return t

    def cost(vertices, t):
        q = vertices + t
        u = np.rint(f[0] * q[:, 0] / q[:, 2] + c[0]).astype(int)
        v = np.rint(f[1] * q[:, 1] / q[:, 2] + c[1]).astype(int)
        ok = (u >= 0) & (u < w) & (v >= 0) & (v < h)
        silhouette = np.zeros((h, w), np.uint8)
        silhouette[v[ok], u[ok]] = 1
        cover = cv2.morphologyEx(silhouette, cv2.MORPH_CLOSE, kernel).astype(bool)
        return (3 * (mask & ~cover).sum() + (cover & ~mask).sum()) / mask.sum() + 2 * (
            1 - ok.mean()
        )

    return init, cost


def solve(folder, K):
    vertices, faces = ply(folder / "model.ply")
    samples = mesh_sample(vertices, faces, 60000)
    coarse = samples[::5]
    init, loss = view(folder, K)
    candidates = []
    for R in rotgrid(320, 20):
        P = coarse @ R.T
        t = init(P[::3])
        candidates.append((loss(P, t), R, t))
    unique = []
    for _, R, t in sorted(candidates, key=lambda x: x[0]):
        if any(np.linalg.norm(R - Q) < 0.40 for Q, _ in unique):
            continue
        unique.append((R, t))
        if len(unique) == 32:
            break
    best = np.inf
    for R, t in unique:

        def unpack(x):
            return Rotation.from_rotvec(x[:3] * 0.12).as_matrix() @ R, t + x[3:6] * [
                8,
                8,
                35,
            ]

        def cost(x):
            S, u = unpack(x)
            return loss(samples @ S.T, u)

        result = minimize(
            cost,
            np.zeros(6),
            method="Powell",
            bounds=[(-2.6, 2.6)] * 6,
            options={"maxiter": 10, "xtol": 0.01, "ftol": 0.001},
        )
        if result.fun < best:
            best = result.fun
            S, u = unpack(result.x)
            pose = {"R": S.ravel().tolist(), "t": u.tolist()}
    print(folder.name, "coarse error", best, flush=True)
    return pose


if __name__ == "__main__":
    from optics import matrix

    cv2.setNumThreads(1)
    root = Path(sys.argv[1])
    cal = json.loads((root / "calibration.json").read_text())
    focal = np.mean(cal["P01"]["fx_range_px"])
    poses = {}
    for k, c in cal.items():
        poses[k] = solve(root / k, matrix(c, focal))
        Path(sys.argv[2]).write_bytes((json.dumps(poses, indent=2) + "\n").encode())
