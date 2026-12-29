"""Conditional localization audit with known site associations and activity, estimating optics from pixels."""

import itertools
import json
import runpy
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi
from scipy.sparse import bmat, csr_matrix
from scipy.sparse.linalg import cg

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
X = np.c_[REF, np.ones(7)]
INV = np.linalg.pinv(X)
PERMS = np.array(list(itertools.permutations(range(7))))


def calibrate(img):
    labels, n = ndi.label(img > 0, np.ones((3, 3)))
    if n != 7:
        return None
    uv = np.array(ndi.center_of_mass(img, labels, np.arange(1, 8)))[:, ::-1][PERMS]
    P = INV @ uv
    errs = abs(X @ P - uv).max((1, 2))
    if sum(errs < 0.025) != 1:
        return None
    return P[errs.argmin()].T


def positions(P, xyz):
    return xyz @ P[:, :3].T + P[:, 3]


def basis(P, img, xyz, on):
    uv = positions(P, xyz)
    yy, xx = np.mgrid[-4:5, -4:5]
    u, v = np.rint(uv).astype(int).T
    idx = (v[:, None] + yy.ravel()) * 600 + u[:, None] + xx.ravel()
    mu = np.exp(
        -((idx % 600 - uv[:, 0, None]) ** 2 + (idx // 600 - uv[:, 1, None]) ** 2)
        / (2 * 0.95**2)
    )
    design = csr_matrix(
        (
            (mu * on[:, None]).ravel(),
            idx.ravel().copy(),
            np.arange(len(xyz) + 1) * idx.shape[1],
        ),
        shape=(len(xyz), img.size),
    )
    design.eliminate_zeros()
    return design, idx, mu, img.ravel().astype(float)


def audit(folder, k, tray, eq, states):
    points = np.array(tray["points"])
    xyz = points[:, :3]
    frames = []
    g0 = g1 = g2 = 0
    r0 = r1 = 0
    for f, on in zip(sorted(folder.glob(k + "_*.png")), states, strict=True):
        img = np.array(Image.open(f))
        P = calibrate(img[320:])
        if P is None:
            continue
        angle = (int(f.stem.split("_")[1]) - 1) % 6
        c = np.cos(angle * np.pi / 3)
        D, idx, mu, data = basis(P, img[:320], xyz, on)
        # Fit a constant term and modulation coefficient at every site.
        # Ignore clipped pixel values in this linear fit.
        A = D.multiply((data < 255).astype(float)).tocsr()
        gram = A @ A.T
        rhs = A @ data
        g0 += gram
        g1 += gram * c
        g2 += gram * c * c
        r0 += rhs
        r1 += rhs * c
        frames.append((P, c, on, f))
    mat = bmat([[g0, g1], [g1, g2]], format="csr")
    params, info = cg(mat, np.r_[r0, r1], rtol=1e-8)
    assert not info
    level, slope = np.split(params, 2)
    inferred = np.where(slope > 0, 4, 1)
    truth = points[:, 3]
    # Conditional coordinate refit from nominal positions and binned heights.
    initial = np.round((xyz - [0, 0.2, 0]) / [0.8, 0.4, 0.5]) * [0.8, 0.4, 0.5] + [
        0,
        0.2,
        0,
    ]
    reports = []
    for P, cosine, on, f in frames:
        D, idx, mu, data = basis(P, np.array(Image.open(f))[:320], xyz, on)
        flux = on * np.maximum(0, level + slope * cosine)
        model = D.T @ flux
        # Subtract only other centers' light, then localize from the residual.
        obs = (data - model)[idx] + mu * flux[:, None]
        sample = np.stack((idx % 600, idx // 600), axis=2)
        reports.append((P, sample, obs, flux))
    M, samples, b, active = [np.stack(t) for t in zip(*reports)]
    r = M[:, :, :3]
    pos = initial.copy()
    for width in [2.2, 1.6, 1.4, 1.1, 1.0, 0.95, 0.95, 0.95]:
        uv = np.einsum("fij,tj->fti", r, pos) + M[:, None, :, 3]
        offset = samples - uv[:, :, None, :]
        w = np.exp(-np.sum(offset**2, 3) / (2 * width**2))
        flux = w * b
        mass = flux.sum(2)
        shift = (flux[:, :, :, None] * offset).sum(2) / np.maximum(25, mass[:, :, None])
        weights = active * (mass > 25) / (1.0 + np.sum(shift**2, 2) / width**2)
        lhs = np.einsum("ft,fij,fik->tjk", weights, r, r)
        v = np.einsum("ft,fij,fti->tj", weights, r, shift)
        pos += (1 + 0.95**2 / width**2) * (np.linalg.pinv(lhs) @ v[:, :, None])[:, :, 0]

    def predict(t):
        return np.array([eq(t, pad) for pad in tray["pads"]])

    predicted = predict({"points": np.c_[pos, inferred].tolist()})
    diff = predicted - predict(tray)
    out = np.c_[np.linalg.norm(diff[:, :2], axis=1), abs(diff[:, 2:])]
    print(
        k,
        "views",
        len(frames),
        "class errors",
        np.sum(inferred != truth),
        "max",
        out.max(0).round(4),
        flush=True,
    )
    return out


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    gt = json.loads(Path(sys.argv[2]).read_bytes())
    eq = runpy.run_path(str(Path(__file__).resolve().parents[1] / "tests/evaluate.py"))[
        "equilibrium"
    ]
    # The conditional study takes site identities and visibility from the simulator.
    # Camera poses, gain and modulation must still be estimated from the PNGs.
    from collections import defaultdict

    states = defaultdict(list)

    def keep(k, P, pts, on):
        states[k].append(on.copy())

    with tempfile.TemporaryDirectory() as d:
        out = Path(d)
        rebuilt = runpy.run_path(str(Path(__file__).with_name("build.py")))["render"](
            Path(sys.argv[3]), out, keep
        )
        assert rebuilt == gt
        for f in folder.glob("*.png"):
            assert Image.open(out / f.name).tobytes() == Image.open(f).tobytes()
    result = np.vstack(
        [audit(folder, k, tray, eq, states[k]) for k, tray in gt.items()]
    )
    print("pressure center, height and share, median / p95 / max")
    print(np.percentile(result, [50, 95, 100], axis=0))
