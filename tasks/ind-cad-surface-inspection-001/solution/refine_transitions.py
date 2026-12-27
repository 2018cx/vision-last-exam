"""Subpixel alignment of all visible contour transitions on recorded scanlines."""

import json
import sys
from pathlib import Path

import numpy as np
from geometry import ply
from optics import matrix
from PIL import Image
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation


def pairs(xy, F, mask):
    h, w = mask.shape
    t = xy[F]
    lo = np.ceil((t[:, :, 1].min(axis=1) - 0.5) / 4).astype(int).clip(0, (h + 3) // 4)
    hi = np.ceil((t[:, :, 1].max(axis=1) - 0.5) / 4).astype(int).clip(0, (h + 3) // 4)
    count = hi - lo
    i = np.repeat(np.arange(len(F)), count)
    y = 4 * (np.arange(len(i)) + (hi - np.cumsum(count))[i])
    corners = t[i]
    delta = np.roll(corners, -1, axis=1) - corners
    p = (y[:, None] + 0.5 - corners[:, :, 1]) / np.where(
        delta[:, :, 1] != 0, delta[:, :, 1], 1.0
    )
    cut = corners[:, :, 0] + p * delta[:, :, 0]
    ok = (p >= 0) & (p <= 1) & (delta[:, :, 1] != 0)
    left = np.argmin(np.where(ok, cut, np.inf), axis=1)
    right = np.argmax(np.where(ok, cut, -np.inf), axis=1)
    n = np.arange(len(y))
    l, r = cut[n, left], cut[n, right]
    answer = []
    for row in np.unique(y):
        ids = np.flatnonzero((y == row) & (l < r))
        order = ids[np.argsort(l[ids])]
        if not len(order):
            continue
        stop = np.maximum.accumulate(r[order])
        start = np.r_[True, l[order[1:]] > stop[:-1] + 1e-6]
        begin = np.where(start)[0]
        end = np.r_[begin[1:] - 1, len(order) - 1]
        source = order[begin]
        dest = order[np.searchsorted(stop, stop[end])]
        values = mask[row].astype(float)
        jump = np.diff(values)
        for signs, idx, side in [(1, source, left), (-1, dest, right)]:
            for target in np.flatnonzero(signs * jump > 0) + 1:
                j = idx[np.argmin(abs(cut[idx, side[idx]] - target))]
                k = side[j]
                if abs(cut[j, k] - target) < 1.7:
                    answer.append((F[i[j], k], F[i[j], (k + 1) % 3], row + 0.5, target))
    return np.array(answer)


def polish(folder, K, pose):
    V, F = ply(folder / "model.ply")
    sample = np.asarray(Image.open(folder / "mask.png"))
    mask = sample == 255
    R0 = np.asarray(pose["R"]).reshape(3, 3)
    t0 = np.asarray(pose["t"])

    def decode(x):
        R = Rotation.from_rotvec(x[:3], degrees=True).as_matrix() @ R0
        return R, t0 + x[3:]

    def project(X, x):
        R, t = decode(x)
        q = (X @ R.T + t) @ K.T
        return q[:, :2] / q[:, 2:]

    x = np.zeros(6)
    for width, half in (
        (0.25, 0.16),
        (0.15, 0.3),
        (0.08, 0.35),
        (0.05, 0.42),
        (0.03, 0.46),
        (0.02, 0.48),
        (0.01, 0.49),
    ):
        uv = project(V, x)
        u = pairs(uv, F, mask)
        v = pairs(uv[:, ::-1], F, mask.T)
        a, b, y, target = np.vstack((u, v)).T
        A, B = V[a.astype(int)], V[b.astype(int)]

        def residual(z):
            p, q = project(A, z), project(B, z)
            p[len(u) :] = p[len(u) :, ::-1].copy()
            q[len(u) :] = q[len(u) :, ::-1].copy()
            d = q - p
            gap = (p[:, 0] - target) * d[:, 1] + (y - p[:, 1]) * d[:, 0]
            margin = half * abs(d[:, 1])
            return (gap - np.clip(gap, -margin, margin)) / np.maximum(
                1.0e-9, np.linalg.norm(d, axis=1)
            )

        x = least_squares(residual, x, loss="cauchy", f_scale=width, max_nfev=18).x
    R, t = decode(x)
    print(folder.name, x)
    return dict(R=R.ravel().tolist(), t=t.tolist())


if __name__ == "__main__":
    root, source, dest = map(Path, sys.argv[1:])
    ans = json.loads(source.read_bytes())
    for k, cam in json.loads((root / "calibration.json").read_bytes()).items():
        K = matrix(cam, ans["fx"], ans["offset_xy"])
        ans[k] = polish(root / k, K, ans[k])
    dest.write_bytes((json.dumps(ans, indent=2) + "\n").encode())
