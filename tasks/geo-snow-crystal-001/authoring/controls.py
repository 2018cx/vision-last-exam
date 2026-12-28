"""Post-hoc controls. The parallax test takes known triplets as input."""

from pathlib import Path
import json
import numpy as np
from PIL import Image
from scipy.spatial.distance import cdist

root = Path(__file__).resolve().parents[1]
assets = root / "environment/assets"
frames = {p.stem: np.asarray(Image.open(p)) for p in sorted(assets.glob("*.png"))}
rows = json.loads((root / "tests/gt.json").read_text())
owner = {key: i for i, row in enumerate(rows) for key in row}


def shortcuts():
    for name in ("index", "height", "dimensions", "histogram"):
        hits = 0
        for batch in sorted({k[:3] for k in frames}):
            keys = [k for k in frames if k.startswith(batch)]
            images = [frames[k] for k in keys]
            sizes = np.log(np.array([im.shape for im in images]))
            features = {
                "index": np.arange(len(keys))[:, None],
                "height": sizes[:, :1],
                "dimensions": sizes,
            }
            if name == "histogram":
                features[name] = [
                    np.sqrt(np.bincount(im.ravel(), minlength=256) / im.size)
                    for im in images
                ]
            distances = cdist(features[name], features[name])
            np.fill_diagonal(distances, np.inf)
            hits += sum(
                owner[k] == owner[keys[j]] for k, j in zip(keys, distances.argmin(1))
            )
        print(name, hits, len(frames))


def profile(image, power, offset):
    h, w = image.shape
    weights = np.minimum(image.astype(float), 100) ** power
    if offset is not None:
        weights[offset::2] = 0
    mass = weights.sum(1)
    y = np.arange(h)
    active = mass > 0
    cdf = (np.cumsum(mass) - mass / 2) / mass.sum()
    pos = np.interp(np.linspace(0.02, 0.98, 33), cdf[active], y[active])
    bands = np.exp(-0.5 * ((y[None, :] - pos[:, None]) / (2 + 0.021 * h)) ** 2)
    x = (bands @ (weights @ np.arange(w))) / (bands @ mass)
    return x - x.mean()


def parallax():
    triples = [r for r in rows if len(r) == 3]
    for power, offset in [
        (0.55, None),
        (0.55, 0),
        (0.55, 1),
        (0.45, None),
        (0.65, None),
    ]:
        margins = []
        for row in triples:
            views = [frames[k] for k in row]
            x = np.array([profile(im, power, offset) for im in views])
            errors = np.abs(x.sum(0) - 2.618 * x).mean(1) / [len(im) for im in views]
            margins.append((min(errors[1:]) - errors[0], row, errors))
        worst = min(margins, key=lambda v: v[0])
        print(power, offset, sum(v[0] > 0 for v in margins), len(triples), worst)


def distractors():
    x = {k: profile(img, 0.55, None) for k, img in frames.items()}
    wins = 0
    total = 0
    for row in rows:
        if len(row) != 3:
            continue
        c, l, r = row
        for fixed, other in ((l, r), (r, l)):
            target = 1.618 * x[c] - x[fixed]
            err = np.abs(target - x[other]).mean()
            alternatives = [
                np.abs(target - x[k]).mean()
                for k in frames
                if k.startswith(c[:3]) and k not in row
            ]
            wins += int(min(alternatives) < err)
            total += 1
    print("lower residual with wrong particle", wins, total)


if __name__ == "__main__":
    shortcuts()
    parallax()
    distractors()
