"""Independent test of visual costs with a joint ordered assignment."""

import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi
from scipy import optimize as opt
from scipy.spatial.distance import cdist


def cards(p, n):
    a = np.array(Image.open(p)).reshape(-1, 144, 8, 192).transpose(0, 2, 1, 3)
    return a.reshape(-1, 144, 192)[:n]


def reprs(cards):
    feats = []
    for a in cards:
        y, x = np.where(a < 128)
        y0, y1, x0, x1 = y.min(), y.max(), x.min(), x.max()
        fg = a[y0 : y1 + 1, x0 : x1 + 1] < 128
        h, w = fg.shape
        row = [np.log([w, h])]
        for scale in [False, True]:
            dst = np.zeros((64, 64), bool)
            r = 56 / max(h, w)
            m = (
                ndi.zoom(
                    fg.astype(float), (r, r) if scale else (50 / h, 50 / w), order=1
                )
                > 0.4
            )
            u, v = (64 - len(m)) // 2, (64 - m.shape[1]) // 2
            dst[u : u + len(m), v : v + m.shape[1]] = m
            d = ndi.distance_transform_edt(~dst)
            row.append(np.exp(-(d[::2, ::2] ** 2) / 12).ravel())
        feats.append(np.hstack(row))
    return np.stack(feats)


def problem(folder):
    inv = json.loads((folder / "inventory.json").read_bytes())
    sizes = {k: n for k, n in inv.items() if k.startswith("L")}
    early = {k: n for k, n in inv.items() if k.startswith("E")}
    ids = [f"{k}-{i + 1:03}" for k, n in early.items() for i in range(n)]
    e = reprs(np.vstack([cards(folder / (k + ".png"), n) for k, n in early.items()]))
    l = reprs(np.vstack([cards(folder / (k + ".png"), n) for k, n in sizes.items()]))
    cost = cdist(l[:, 2:], e[:, 2:], "cosine")
    size = cdist(l[:, :2] - np.median(l[:, :2], 0), e[:, :2] - np.median(e[:, :2], 0))
    return early, ids, sizes, cost, size


def greedy(c, sizes, ids, C):
    es, ls = np.array(list(c.values())), np.array(list(sizes.values()))
    first = np.cumsum(np.r_[0, es[:-1]])
    later = np.cumsum(np.r_[0, ls[:-1]])
    result = np.zeros(len(ids), int)
    for _ in range(len(ids)):
        j, i = np.where((ls[:, None] > 0) & (es[None, :] > 0))
        m = C[later[j], first[i]].argmin()
        u, v = j[m], i[m]
        result[later[u]] = first[v]
        first[v] += 1
        later[u] += 1
        ls[u] -= 1
        es[v] -= 1
    return result


def mapping(sizes, ids, perm):
    out = {}
    idx = 0
    for k, n in sizes.items():
        out[k] = [ids[i] for i in perm[idx : idx + n]]
        idx += n
    return out


if __name__ == "__main__":
    c, ids, sizes, D, S = problem(Path(sys.argv[1]))
    for w in [0, 0.2, 0.6]:
        C = D + w * S
        pairs = {
            "local": C.argmin(1),
            "unique": opt.linear_sum_assignment(C)[1],
            "ordered": greedy(c, sizes, ids, C),
        }
        gt = json.loads(
            (Path(__file__).resolve().parents[1] / "tests/gt.json").read_bytes()
        )
        for tag, ans in pairs.items():
            print(
                w,
                tag,
                sum(
                    ids[idx] != u
                    for idx, u in zip(ans, (u for row in gt.values() for u in row))
                ),
            )
            Path(sys.argv[2] + "-" + tag + "-" + str(w) + ".json").write_bytes(
                (json.dumps(mapping(sizes, ids, ans), indent=2) + "\n").encode()
            )
