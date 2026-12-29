"""Check the internal contrast rule and locate all original readings."""

import json
import runpy
import sys
from collections import Counter, defaultdict
from pathlib import Path

import pandas as pd

t = Path(__file__).resolve().parents[1]
src = Path(sys.argv[1])
build = runpy.run_path(str(t / "authoring/build.py"))
early = pd.read_parquet(src / "gregg.parquet")
late = pd.read_parquet(src / "anny.parquet")
entries = sorted(build["records"](early, late))
gt = json.loads((t / "tests/gt.json").read_bytes())
groups = defaultdict(list)
addr = {}
import random

for pos, prefix, seed in [(0, "E", 25871), (-1, "L", 674219)]:
    count = Counter(row[1].split("-")[pos] for row in entries)
    files = defaultdict(list)
    for n, (_, code, _, _) in enumerate(entries):
        token = code.split("-")[pos]
        files[token if count[token] >= 24 else "other"].append(n)
    keys = sorted(files)
    random.Random(seed).shuffle(keys)
    for j, key in enumerate(keys, 1):
        for i, n in enumerate(files[key], 1):
            addr[n, prefix] = f"{prefix}{j:02}-{i:03}"
for n, (word, code, i, j) in enumerate(entries):
    l = addr[n, "L"]
    assert gt[l[:3]][int(l[4:]) - 1] == addr[n, "E"]
    assert early.longhand[i].casefold() == word == late.longhand[j].casefold()
    assert early.grascii_normalized[i] == code == late.grascii_normalized[j]
    seq = code.split("-")
    for v in range(1, len(seq) - 1):
        groups[tuple(seq[:v] + ["?"] + seq[v + 1 :])].append(n)
pairs = [r for r in groups.values() if len(r) > 1]
assert {k for r in pairs for k in r} == set(range(len(entries)))
print(
    "families and unordered neighbors",
    len(pairs),
    sum(len(r) * (len(r) - 1) // 2 for r in pairs),
)
for n, (word, code, i, j) in enumerate(entries):
    if (
        len(sys.argv) > 2
        and (addr[n, "E"] in sys.argv[2:] or addr[n, "L"] in sys.argv[2:])
    ) or (len(sys.argv) == 2 and n in max(pairs, key=len)):
        print(addr[n, "E"], addr[n, "L"], word, code, i, j)
