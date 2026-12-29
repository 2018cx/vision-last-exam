"""Inspect the connectivity of the ink on both sides of disputed links."""

import json
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import label

t = Path(__file__).resolve().parents[2]
d = t / "authoring/astra-xhigh/failure"
truth = json.loads((t / "tests/gt.json").read_bytes())
out = json.loads((d / "answer.json").read_bytes())
consistent = __import__("runpy").run_path(str(t / "authoring/order.py"))["consistent"]
assert consistent(out)


def card(k):
    y, x = divmod(int(k[4:]) - 1, 8)
    with Image.open(t / "environment/assets" / (k[:3] + ".png")) as im:
        return np.asarray(im.crop((192 * x, 144 * y, 192 * (x + 1), 144 * (y + 1))))


def components(im, cut):
    a, _ = label(im < cut, np.ones((3, 3)))
    return sorted((int(n) for n in np.bincount(a.ravel())[1:] if n >= 10), reverse=True)


for k, row in truth.items():
    for i, (u, v) in enumerate(zip(row, out[k]), 1):
        if u == v:
            continue
        for name in (f"{k}-{i:03}", u, v):
            print(name, [components(card(name), cut) for cut in (96, 128, 160)])
