"""Source audit using neighboring exposures withheld from the task."""

from pathlib import Path
from io import BytesIO
import json
import sys
import zipfile
from PIL import Image
import numpy as np

t = Path(__file__).resolve().parents[1]
gt = json.loads((t / "tests/gt.json").read_text())
src = json.loads((t / "authoring/source.json").read_text())
keys = sorted({k for k, w in gt.values()})


def member(k, w):
    suffix = src[k].split("_SLM")[-1]
    return f"dataset/test_data/test_WAV{w}_SLM{suffix}"


with zipfile.ZipFile(sys.argv[1]) as z:

    def read(k, w):
        f = member(k, w)
        assert f not in src.values()
        return np.array(Image.open(BytesIO(z.read(f))), float)[68:188, 98:218]

    def score(n, k, w):
        # All candidate midpoints use the same two neighboring exposures.
        if member(k, w - 1) in src.values() or member(k, w + 1) in src.values():
            return -2
        avg = read(k, w - 1) + read(k, w + 1)
        im = np.array(Image.open(t / "environment/assets" / (n + ".png")), float)
        return np.corrcoef(im.ravel(), avg.ravel())[0, 1]

    values = []
    for n, (k, w) in gt.items():
        center = score(n, k, w)
        alt = max(score(n, q, w) for q in keys if q != k)
        shifted = max(score(n, k, w + d) for d in (-2, 2))
        assert center > -2
        values.append([center, alt, shifted])
    a, b, c = np.array(values).T
    print("pattern comparison", sum(a > b), len(a), np.median(a), np.median(b))
    print(
        "shift comparison", sum((a > c) & (c > -2)), sum(c > -2), np.median(c[c > -2])
    )
