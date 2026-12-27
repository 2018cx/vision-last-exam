"""Solve the shared focal length from subpixel projected contour crossings."""

import json
import sys
from pathlib import Path

import numpy as np
from geometry import ply
from optics import matrix
from PIL import Image
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation


def extrema(points, edges, size):
    """Horizontal minima and maxima at pixel-center scanlines."""
    a, b = points[edges[:, 0]], points[edges[:, 1]]
    delta = b - a
    y0, y1 = np.ceil(np.stack((a[:, 1], b[:, 1])) - 0.5).astype(int).clip(0, size)
    low = np.minimum(y0, y1)
    count = np.abs(y1 - y0)
    idx = np.repeat(np.arange(len(count)), count)
    y = np.arange(len(idx)) + (low + count - np.cumsum(count))[idx]
    x = a[idx, 0] + (y + 0.5 - a[idx, 1]) * delta[idx, 0] / delta[idx, 1]
    left, right = np.full(size, np.inf), np.full(size, -np.inf)
    np.minimum.at(left, y, x)
    np.maximum.at(right, y, x)
    return np.r_[left, right]


def crossings(mask):
    valid = mask.any(axis=1)
    x = mask.argmax(axis=1)
    right = mask.shape[1] - mask[:, ::-1].argmax(axis=1)
    return np.r_[x, right], np.r_[valid, valid]


def view(folder, cam, pose, f0):
    mask = np.asarray(Image.open(folder / "mask.png")) == 255
    verts, faces = ply(folder / "model.ply")
    edges = np.concatenate((faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]))
    edges = np.unique(np.sort(edges, axis=1), axis=0)
    rotation = np.array(pose["R"]).reshape(3, 3)
    translation = np.array(pose["t"])
    measured, valid = crossings(mask)
    y, good = crossings(mask.T)
    valid &= np.tile(np.arange(mask.shape[0]) % 4 == 0, 2)
    good &= np.tile(np.arange(mask.shape[1]) % 4 == 0, 2)
    target = np.r_[measured, y]
    include = np.r_[valid, good]

    def unpack(camvar, x):
        f, dx, dy = camvar
        R = Rotation.from_rotvec(x[:3], degrees=True).as_matrix() @ rotation
        t = translation + np.r_[x[3:5], x[5]]
        t[2] *= f / f0
        t[:2] -= t[2] * np.array([dx, dy / cam["aspect_fy_over_fx"]]) / f
        return R, t

    def error(camvar, x):
        R, t = unpack(camvar, x)
        a = (verts @ R.T + t) @ matrix(cam, camvar[0], camvar[1:]).T
        xy = a[:, :2] / a[:, 2:]
        result = np.r_[
            extrema(xy, edges, mask.shape[0]),
            extrema(xy[:, ::-1], edges, mask.shape[1]),
        ]
        return (result - target).clip(-8, 8)[include]

    return unpack, error, int(include.sum())


def calibrate(root, poses):
    calibration = json.loads((root / "calibration.json").read_bytes())
    low, high = calibration["P01"]["fx_range_px"]
    initial = (low + high) / 2
    data = [view(root / k, calibration[k], poses[k], initial) for k in poses]
    baseline = calibration["P04"]["distance_to_P05_mm"]
    from scipy.optimize import brentq

    def resolve(x):
        def gap(f):
            centers = {}
            for k, (unpack, _, _), p in zip(poses, data, x[2:].reshape(-1, 6)):
                R, t = unpack(np.r_[f, x[:2]], p)
                centers[k] = -R.T @ t
            return np.linalg.norm(centers["P04"] - centers["P05"]) - baseline

        if gap(low) >= 0:
            return np.r_[low, x[:2]]
        if gap(high) <= 0:
            return np.r_[high, x[:2]]
        return np.r_[brentq(gap, low, high), x[:2]]

    def residual(x):
        q = resolve(x)
        e = np.concatenate(
            [fn(q, p) for (_, fn, _), p in zip(data, x[2:].reshape(-1, 6))]
        )
        return np.r_[e - np.clip(e, -half, half), x[:2] * 0.25]

    x = np.zeros(2 + 6 * len(data))
    for width, half in ((0.7, 0), (0.25, 0.2), (0.1, 0.35), (0.05, 0.44), (0.02, 0.48)):
        fit = least_squares(
            residual,
            x,
            loss="cauchy",
            f_scale=width,
            x_scale="jac",
            bounds=(
                np.r_[[-20.0] * 2, [-np.inf] * 24],
                np.r_[[20.0] * 2, [np.inf] * 24],
            ),
            max_nfev=25,
            ftol=1e-8,
        )
        x = fit.x
        print("Camera calibration", width, resolve(x), flush=True)
    params = resolve(x)
    x = x[2:]
    result = {"fx": float(params[0]), "offset_xy": params[1:].tolist()}
    for k, (unpack, _, _), p in zip(poses, data, x.reshape(-1, 6)):
        R, t = unpack(params, p)
        result[k] = dict(R=R.ravel().tolist(), t=t.tolist())
    return result


if __name__ == "__main__":
    root, src, dst = map(Path, sys.argv[1:])
    dst.write_bytes(
        (
            json.dumps(calibrate(root, json.loads(src.read_bytes())), indent=2) + "\n"
        ).encode()
    )
