"""Public-input control. Usage: python align.py ASSETS OUTPUT [PHASES]"""

import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d as gf
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.optimize import linear_sum_assignment as assign
from scipy.sparse import coo_matrix

assets = Path(sys.argv[1])
a = json.loads((assets / "register.json").read_text())
keys = list(a["cards"])
pages = sorted(a["counts"])
cards = np.stack([np.asarray(Image.open(assets / (k + ".png"))) for k in keys]).astype(
    "f"
)
out = Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
phases = 12
N = 24
w = 8
h = 3


def axis(size, n):
    """Lanczos weights for the possible subpixel phases along one axis."""
    delta = (np.arange(phases) + 0.5) / phases - 0.5
    loc = (np.arange(n) - (n - 1) / 2)[None, :] + delta[:, None]
    d = loc[:, :, None] - ((np.arange(size) + 0.5) - size / 2) / N
    l = np.sinc(d) * np.sinc(d / 3) * (abs(d) < 3)
    cov = size / (2 * N) - abs(loc)
    # Outer samples have less known context beyond the card.
    conf = np.clip((cov + 0.03) / 0.66, 0.09, 1.0) ** 2
    return (l / l.sum(2, keepdims=True)).astype("f"), conf, delta


X, bx, dx = axis(196, w)
Y, by, dy = axis(64, h)
kernel = (
    Y[None, :, None, :, :]
    @ cards[:, None, None, :, :]
    @ X[None, None, :, :, :].swapaxes(-1, -2)
).reshape(len(keys), phases**2, -1)
wt = (by[:, None, :, None] * bx[None, :, None, :]).astype("f").reshape(1, phases**2, -1)
wt = wt / wt.sum(2, keepdims=True)
kernel -= 200
left = (-2 * kernel * wt).reshape(-1, h * w)
offset = (kernel * kernel * wt).sum(-1)[:, :, None]


def scan(panel):
    """Minimize weighted squared error over 2D offsets at every position."""
    im = np.asarray(Image.open(assets / (panel + ".png"))).astype("f") - 200
    H = im.shape[0]
    top = int(0.12 * H)
    patches = np.lib.stride_tricks.sliding_window_view(im, (h, w))[top : int(0.92 * H)]
    ph, pw = patches.shape[:2]
    B = patches.reshape(-1, h * w).T.copy()
    add = wt[0] @ (B**2)
    S = (left @ B).reshape(len(keys), phases**2, -1)
    S += offset
    S += add
    j = S.argmin(axis=1)
    best = S.min(axis=1)
    y, x = np.divmod(np.arange(ph * pw), pw)
    return np.stack(
        [best, x + w / 2 - dx[j % phases], top + y + h / 2 - dy[j // phases]], axis=2
    ).astype("f")


def profile(p):
    im = np.array(Image.open(assets / (p + ".png"))).astype(float)

    med = np.median(im, 0)
    col = im[:, med > np.median(med) - 35]
    delta = gf(col, 2, axis=0) - col
    return np.mean(np.clip(delta, -20, 24), 1)


def params(p):
    d = profile(p)
    H = len(d)
    pitches = np.arange(0.021 * H, 0.028 * H, 0.00002 * H)
    y = np.arange(H) + 0.5
    weight = (y > 0.22 * H) & (y < 0.855 * H)
    z = (
        (d * weight)[None, :] * np.exp(2j * np.pi * y[None, :] / pitches[:, None])
    ).sum(1)
    j = np.argmax(abs(z))
    m = pitches[j]
    phase = np.angle(z[j]) / (2 * np.pi)
    return m, phase


def grid(p):
    """Locate the lower border among competing peaks in the ruling pattern."""
    d = profile(p)
    H = len(d)
    m, phase = params(p)
    ends = (np.arange(25, 49) + phase) * m
    ends = ends[(ends > 0.854 * H) & (ends < 0.975 * H)]
    y = np.arange(H) + 0.5

    def read(x):
        return np.exp(-1.3 * (x[:, None] - y[None, :]) ** 2) @ d

    s = (
        read(ends)
        + 0.5 * np.minimum(0, read(ends - m))
        - 0.6 * np.abs(ends - 0.908 * H)
    )
    return m, ends, s


def joint(co, C, a, pages):
    """Require one assignment per card, at most one per physical row and exact reading counts."""
    mat = co.reshape(len(C), -1)
    choices = np.argsort(mat, axis=1)[:, :40]
    ii = np.repeat(np.arange(len(C)), choices.shape[1])
    jj = choices.ravel()
    q = [(i, c) for i, p in enumerate(pages) for c in sorted(a["counts"][p])]
    lookup = {v: i for i, v in enumerate(q)}
    tt = np.array([lookup[int(j) // 30, C[i]] for i, j in zip(ii, jj)])
    K = len(ii)
    A = coo_matrix(
        (
            np.ones(K * 3),
            (
                np.concatenate((ii, len(C) + jj, len(C) + 1920 + tt)),
                np.tile(np.arange(K), 3),
            ),
        ),
        shape=(len(C) + 1920 + len(q), K),
    ).tocsc()
    b = np.concatenate(
        [np.ones(len(C) + 1920), [a["counts"][pages[i]][c] for i, c in q]]
    )
    low = b.copy()
    low[len(C) : len(C) + 1920] = 0
    sol = milp(
        mat[ii, jj],
        constraints=LinearConstraint(A, low, b),
        integrality=1,
        bounds=Bounds(0, 1),
    )
    assert sol.success
    return jj[sol.x > 0.5]


def emit(name, indices):
    links = {
        k: f"{pages[j // 30]}-{j % 30 + 1:02}"
        for k, j in zip(keys, indices, strict=True)
    }
    (out / (name + ".json")).write_text(json.dumps(links, indent=2) + "\n")


def grids():
    """Fit facing pages together, allowing for skew across the gutter."""
    b = []
    for p, q in zip(pages[::2], pages[1::2]):
        m, e, s = grid(p)
        n, f, t = grid(q)
        D = s[:, None] + t[None, :] - 2 * np.abs(e[:, None] - f[None, :])
        i, j = np.unravel_index(D.argmax(), D.shape)
        b.extend((e[i] - m * np.arange(30, 0, -1), f[j] - n * np.arange(30, 0, -1)))
    return np.stack(b)


rows = grids() - 0.15
G = np.arange(len(keys))
C = np.array([a["cards"][k] for k in keys])
B = []
quota_pages = []
for i, p in enumerate(pages):
    for c, n in a["counts"][p].items():
        B.extend([c] * n)
        quota_pages.extend([i] * n)
quota_pages = np.array(quota_pages)


def matches(p):
    v = scan(p)
    return v[G[:, None], np.argpartition(v[:, :, 0], 64, axis=1)[:, :64]]


V = [matches(p) for p in pages]


def allocate(cost):
    minima = cost.min(2)[:, quota_pages]
    perm = assign(np.where(np.array(B) == C[:, None], minima, 1e7))[1]
    return quota_pages[perm] * 30 + cost[G, quota_pages[perm]].argmin(1)


def coarse():
    """Fit a common column slope and intercept from neighboring cards."""
    z = np.stack([v[G, v[:, :, 0].argmin(axis=1)] for v in V], axis=1)
    cost = np.log(1 + z[:, :, 0])
    (out / "independent.json").write_text(
        json.dumps(
            {k: pages[i] for k, i in zip(keys, cost.argmin(1), strict=True)}, indent=2
        )
        + "\n"
    )
    page = quota_pages[
        assign(np.where(np.array(B) == C[:, None], cost[:, quota_pages], 1e7))[1]
    ]
    xy = z[G, page, 1:]
    co = np.empty((len(keys), 64, 30), dtype="f")
    loc = np.zeros((len(keys), 64, 30, 2), "f")
    for it in range(4):
        for i, p in enumerate(pages):
            v = V[i]
            x, y = xy[page == i].T
            slope = 0
            if it > 0 and len(x) > 1:
                dx = np.subtract.outer(x, x)
                dy = np.subtract.outer(y, y)
                if (abs(dy) > 3).any():
                    slope = np.clip(
                        np.median((dx / (dy + 1.0e-6))[abs(dy) > 3]), -0.04, 0.04
                    )
            origin = np.median(x - slope * y)
            for j, row in enumerate(rows[i]):
                dist = (v[:, :, 1] - origin - slope * row) ** 2 + (
                    v[:, :, 2] - row
                ) ** 2
                val = np.log1p(v[:, :, 0]) + (0.42 if it == 0 else 0.9) * np.log1p(
                    dist / (0.55 if it == 0 else 0.18)
                )
                m = val.argmin(1)
                co[:, i, j] = val[G, m]
                loc[:, i, j] = v[G, m, 1:]
        k = allocate(co)

        page = k // 30
        xy = loc[G, page, k % 30]
    emit("coarse", joint(co, C, a, pages))
    return co.reshape(len(keys), -1), loc.reshape(len(keys), -1, 2)


co, loc = coarse()
rows = rows.ravel()
images = [np.asarray(Image.open(assets / (p + ".png"))).astype("f") for p in pages]
top = 128
jj = np.argsort(co, axis=1)[:, :top].ravel()
ii = np.repeat(np.arange(len(keys)), top)
centers = loc[ii, jj]
x, y = centers.T
ww = 9
hh = 5
P = int(sys.argv[3]) if len(sys.argv) > 3 else 16


def kernels(n, size):
    grid = (np.arange(P) + 0.5) / P - 0.5
    grid += 0.5 if n % 2 else 0
    d = (
        (np.arange(n) - n // 2)[None, :, None]
        + grid[:, None, None]
        - (np.arange(size) - (size - 1) / 2)[None, None, :] / N
    )
    K = np.sinc(d) * np.sinc(d / 3) * (np.abs(d) < 3) / N
    d = np.arange(n)[:, None] - np.arange(-4 * N, (n + 3) * N)[None, :] / N
    full = np.sinc(d) * np.sinc(d / 3) * (np.abs(d) < 3) / N
    return K.astype("f"), (full @ full.T) * N


X, Fx = kernels(ww, 196)
Y, Fy = kernels(hh, 64)
F = np.kron(Fy, Fx)
vals = cards - 202.0
pred = (
    Y[None, :, None, :, :]
    @ vals[:, None, None, :, :]
    @ X[None, None, :, :, :].swapaxes(-1, -2)
).reshape(len(keys), P * P, -1)


def sample(L):
    pix = np.round((L - 0.5) * P + 0.5).astype(int)
    r = np.arange(-3, 4)
    high = pix[:, None] + r
    return -((-high) // P), (-high) % P, high / P - 0.5 / P + 0.5


def match():
    """Predict the in-crop contribution using the surrounding preview samples.

    F models the full Lanczos support and R the part inside the card.
    The residual covariance downweights boundaries with missing context.
    """
    u, px, _ = sample(x)
    v, py, yy = sample(y)
    H, W = np.max([z.shape for z in images], axis=0)
    stack = np.full((len(images), H + 10, W + 10), 202, dtype="f")
    for i, im in enumerate(images):
        stack[i, 5 : 5 + len(im), 5 : 5 + im.shape[1]] = im
    blocks = np.lib.stride_tricks.sliding_window_view(
        stack - 202, (hh, ww), axis=(1, 2)
    )
    e = np.full(len(ii), np.inf)
    for k in range(P * P):
        l, r = divmod(k, P)
        i, j = np.where(px == r)
        z, b = np.where(py[i] == l)
        i = i[z]
        j = j[z]
        B = blocks[jj[i] // 30, v[i, b] + 5 - hh // 2, u[i, j] + 5 - ww // 2].reshape(
            len(i), -1
        )
        R = np.kron(Y[l] @ Y[l].T, X[r] @ X[r].T) * N * N
        proj = R @ np.linalg.inv(F)
        cov = R - proj @ R + 0.005 * np.eye(ww * hh)
        D = B @ proj.T.astype("f") - pred[ii[i], k]
        score = ((D @ np.linalg.inv(cov).astype("f")) * D).sum(1)
        err = np.log1p(score / 500) + 0.4 * np.log1p(
            (yy[i, b] - rows[jj[i]]) ** 2 / 0.08
        )
        np.minimum.at(e, i, err)
    return e


fine = np.full(co.shape, 100.0)
fine[ii, jj] = match()
cost = fine + 0.25 * co
emit("aligned", joint(cost, C, a, pages))
np.save(out / "costs.npy", cost)
