import hashlib, json, sys
from pathlib import Path
import numpy as np
from scipy.io import loadmat
from PIL import Image

root = Path(__file__).resolve().parents[1]
assets = root / "environment/assets"
src = Path(sys.argv[1])
assert hashlib.md5(src.read_bytes()).hexdigest() == "b1743cd69d3027c50ad5501373ead2b0"
data = loadmat(src)
dense = data["sinogram1200"]
assert dense.shape == (2296, 1200)


def check(k, r):
    assert np.array_equal(np.array(Image.open(assets / (k + ".png"))), r.T)


check("reference", data["sinogram120"])
used = np.zeros_like(dense, bool)
rng = np.random.default_rng(1254206)
order = np.random.default_rng(36401)
points = {}
for prefix, o in [("A", 0), ("B", 600)]:
    pts = [
        (
            324 + 207 * i + 3 * int(rng.integers(40)),
            72 + 80 * j + 2 * int(rng.integers(28)),
        )
        for j in range(6)
        for i in range(8)
    ]
    for i, j in enumerate(order.permutation(len(pts))):
        x, y = pts[j]
        assert 324 <= x <= 1896 and 72 <= y <= 528 and x % 3 == y % 2 == 0
        points[f"{prefix}{i + 1:02d}"] = [x, y + o]

assert points == json.loads((root / "tests/gt.json").read_bytes())
for k, (x, y) in points.items():
    assert not used[x : x + 88, y : y + 24].any()
    used[x : x + 88, y : y + 24] = True
    check(k, dense[x : x + 88, y : y + 24])
print("Verified all 97 arrays, sampling, disjointness and coordinates.")
