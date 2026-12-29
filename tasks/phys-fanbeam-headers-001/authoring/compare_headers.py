"""Compare submitted coordinates to their measured rectangles after scoring."""

from pathlib import Path
import sys, json, hashlib
from scipy.io import loadmat
from PIL import Image
import numpy as np

root = Path(__file__).resolve().parents[1]
src = Path(sys.argv[1])
assert hashlib.md5(src.read_bytes()).hexdigest() == "b1743cd69d3027c50ad5501373ead2b0"
dense = loadmat(src)["sinogram1200"]
gt = json.loads((root / "tests/gt.json").read_bytes())
ans = json.loads((root / "authoring/astra-xhigh/failure/answer.json").read_bytes())
for k, (x, y) in gt.items():
    u, v = ans[k]
    if (x, y) == (u, v):
        continue
    target = np.asarray(Image.open(root / "environment/assets" / (k + ".png")), float).T
    assert np.array_equal(target, dense[x : x + 88, y : y + 24])
    alt = dense[u : u + 88, v : v + 24].astype(float)
    diff = target - alt
    print(
        k,
        "channel shift",
        u - x,
        "exposure shift",
        v - y,
        "shared detector samples",
        max(88 - abs(u - x), 0) * max(24 - abs(v - y), 0),
        "of",
        target.size,
        "count RMSE",
        round(np.sqrt(np.mean(diff**2)), 2),
    )
