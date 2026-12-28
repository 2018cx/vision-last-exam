"""No-image control using only names, anchors and the setting multiset."""

from pathlib import Path
import json
import numpy as np

t = Path(__file__).resolve().parents[1]
a = t / "environment/assets"
anchors = json.loads((a / "anchors.json").read_text())
wave = json.loads((a / "settings.json").read_text())
ids = sorted(p.stem for p in a.glob("B*.png") if p.stem not in anchors)
rng = np.random.default_rng(10103)
keys = sorted(anchors)
plans = []
for _ in range(100):
    while True:
        w = rng.permutation(wave).reshape(len(keys), 3)
        if all(len(set([anchors[k], *row])) == 4 for k, row in zip(keys, w)):
            break
    values = [[k, int(v)] for k, row in zip(keys, w) for v in row]
    plans.append(dict(zip(ids, [values[i] for i in rng.permutation(len(ids))])))
gt = json.loads((t / "tests/gt.json").read_text())
hits = [sum(plan[k] == gt[k] for k in ids) for plan in plans]
print(len(hits), np.mean(hits), max(hits))
