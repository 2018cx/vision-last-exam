import json
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d, map_coordinates
from scipy.signal import correlate
from scipy.optimize import minimize_scalar

root = Path(__file__).resolve().parents[1]


def load(k):
    return np.asarray(Image.open(root / "environment/assets" / (k + ".png")), float).T


b = load("reference")


def reference_center():
    u = np.arange(320, 1984)[:, None]
    v = np.arange(60, 120)[None, :]

    def loss(c):
        j = v - 60 - np.arctan((u - c) / 6000) * 120 / np.pi
        i = np.broadcast_to(2 * c - u, j.shape)
        w = np.maximum(1 - abs(j - j.round()) * 10, 0)
        d = np.log(b[u, v]) - np.log(
            map_coordinates(b, [i, j], order=1, mode="grid-wrap")
        )
        return np.average((d - np.average(d, weights=w)) ** 2, weights=w)

    return min((loss(c), c) for c in range(1135, 1161))[1]


from scipy.optimize import linear_sum_assignment

W, H = 88, 24
images = [[load(f"{prefix}{j:02d}") for j in range(1, 49)] for prefix in "AB"]


def half(offset, c, params, s=1.3):
    u, v = np.mgrid[324:1984, 72 + offset : 552 + offset]
    g = (
        params[0]
        + params[1] * np.cos(2 * np.pi * v / 1200)
        + params[2] * np.sin(2 * np.pi * v / 1200)
    )

    def make(opp):
        i, j = (
            (u + g, v / 10)
            if not opp
            else (
                2 * c - u - g,
                (v - 600 - 1200 / np.pi * np.arctan((u - c) / 6000)) / 10,
            )
        )
        w = np.maximum(1 - abs(j - np.round(j)) * 10, 0)
        p = gaussian_filter1d(
            np.log(map_coordinates(b, [i, j], order=1, mode="grid-wrap")), s, axis=0
        )
        return p, w

    out = []
    for opp in [0, 1]:
        z, w = make(opp)

        def sums(a):
            z = np.pad(a.cumsum(0).cumsum(1), ((1, 0), (1, 0)))
            return (z[W:, H:] - z[:-W, H:] - z[W:, :-H] + z[:-W, :-H])[::3, ::2]

        n = sums(w)
        p = sums(z * w)
        q = sums(z * z * w)

        def corr(r, t):
            return correlate(r, t, mode="valid", method="fft")[::3, ::2]

        v1 = []
        for img in images[offset // 600]:
            t = gaussian_filter1d(np.log(img), s, axis=0)
            v1.append(
                (
                    (corr(w, t * t) + q - 2 * corr(z * w, t)) / n
                    - ((corr(w, t) - p) / n) ** 2
                ).astype("f")
            )
        out.append(np.array(v1))
    return np.array(out)


def drift(pos):
    from scipy.optimize import least_squares

    data = []
    for i, (u, v) in enumerate(pos):
        for k, o in [(i % 48, 600 * (i // 48))]:
            r = images[o // 600][k]
            z = np.arange(88)[:, None]
            t = np.arange(v + o, v + o + 24)
            off = t[t % 10 == 0]
            image = gaussian_filter1d(np.log(r[:, off - v - o]), 1, axis=0)

            def fun(shift):
                y0 = np.broadcast_to(off / 10, image.shape)
                x0 = np.broadcast_to(u + z + shift, image.shape)
                q = map_coordinates(b, [x0, y0], order=1)
                d = gaussian_filter1d(np.log(q), 1, axis=0) - image
                return np.var(d, axis=0).mean()

            data.append([off.mean(), min(np.arange(-6, 6, 0.1), key=fun)])
    t, w = np.array(data).T
    f = np.stack(
        [np.ones_like(t), np.cos(2 * np.pi * t / 1200), np.sin(2 * np.pi * t / 1200)], 1
    )

    # Fit the displacement modulo the three-channel sampling pitch. Search the
    # two harmonic coefficients, eliminating the constant by a circular mean.
    scale = 2 * np.pi / 3
    grid = np.arange(-6, 6.01, 0.1)
    a = np.exp(1j * scale * (w[None, :] - grid[:, None] * f[:, 1]))
    harmonics = np.exp(-1j * scale * f[:, 2, None] * grid[None, :])
    r = a @ harmonics
    i, j = np.unravel_index(abs(r).argmax(), r.shape)
    init = [np.angle(r[i, j]) / scale, grid[i], grid[j]]

    def residual(p):
        return np.sin(scale * (f @ p - w) * 0.5)

    return least_squares(residual, init, loss="soft_l1", f_scale=0.3).x


def recover(scores, weight):
    rows = scores[0] + weight * scores[1]
    i, j = np.unravel_index(rows.reshape(48, -1).argmin(1), rows.shape[1:])
    return np.stack([324 + 3 * i, 72 + 2 * j], axis=1)


if __name__ == "__main__":
    c = reference_center()
    params = np.zeros(3)
    records = []
    for _ in range(3):
        print("fit", c, params, flush=True)

        p, q = [half(o, c, params) for o in [0, 600]]
        scores = np.concatenate([p, q], axis=1)
        v = np.vstack([recover(z, 0.5) for z in (p, q)])
        records.append(scores[0] + 0.5 * scores[1])
        params = drift(v)
    gt = json.loads((root / "tests/gt.json").read_bytes())
    for scores in records:
        ranks = []
        for i, z in enumerate(scores):
            key = f"{'AB'[i // 48]}{1 + i % 48:02d}"
            x, y = gt[key]
            rank = 1 + np.count_nonzero(
                z < z[(x - 324) // 3, (y - 72 - 600 * (i // 48)) // 2]
            )
            ranks.append(rank)
        print(
            "top one",
            ranks.count(1),
            "top four",
            sum(r <= 4 for r in ranks),
            "largest rank",
            max(ranks),
        )
