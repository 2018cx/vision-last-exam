"""Rebuild the two card files from the two pinned Grascii data tables."""

import json
import random
import sys
from collections import Counter, defaultdict
from io import BytesIO
from pathlib import Path

import pandas as pd
from PIL import Image


def index(table):
    counts = Counter(table.grascii_normalized)
    return {k: i for i, k in enumerate(table.grascii_normalized) if counts[k] == 1}


def records(early, late):
    x, y = index(early), index(late)
    shared = {
        k: (i, y[k])
        for k, i in x.items()
        if k in y and early.longhand[i].casefold() == late.longhand[y[k]].casefold()
    }
    families = defaultdict(list)
    for k in shared:
        tokens = k.split("-")
        for j in range(1, len(tokens) - 1):
            family = tuple(tokens[:j] + [None] + tokens[j + 1 :])
            families[family].append(k)
    selected = {k for group in families.values() if len(group) > 1 for k in group}
    for k in sorted(selected):
        i, j = shared[k]
        yield early.longhand[i].casefold(), k, i, j


def sheet(rows, table, path):
    canvas = Image.new("L", (192 * 8, 144 * ((len(rows) + 7) // 8)), 255)
    for n, i in enumerate(rows):
        im = Image.open(BytesIO(table.image[i]["bytes"])).convert("L")
        assert im.width <= 192 and im.height <= 144
        canvas.paste(
            im,
            (
                192 * (n % 8) + (192 - im.width) // 2,
                144 * (n // 8) + (144 - im.height) // 2,
            ),
        )
    canvas.save(path, compress_level=6)


def build(src, out):
    e = pd.read_parquet(src / "gregg.parquet")
    l = pd.read_parquet(src / "anny.parquet")
    entries = sorted(records(e, l))
    assert len(set(r[0] for r in entries)) == len(entries) == 2876
    out.mkdir(parents=True, exist_ok=True)

    def drawers(pos, table, prefix, seed):
        counts = Counter(r[1].split("-")[pos] for r in entries)
        files = defaultdict(list)
        for n, r in enumerate(entries):
            key = r[1].split("-")[pos]
            files[key if counts[key] >= 24 else "other"].append(n)
        keys = sorted(files)
        random.Random(seed).shuffle(keys)
        result = {}
        for h, k in enumerate(keys, 1):
            name = f"{prefix}{h:02}"
            result[name] = files[k]
            sheet(
                [entries[n][2 if pos == 0 else 3] for n in files[k]],
                table,
                out / (name + ".png"),
            )
        return result

    early = drawers(0, e, "E", 25871)
    late = drawers(-1, l, "L", 674219)
    old = {n: (k, i) for k, ns in early.items() for i, n in enumerate(ns, 1)}
    gt = {k: [f"{old[n][0]}-{old[n][1]:03}" for n in ns] for k, ns in late.items()}
    inventory = {key: len(row) for key, row in (early | late).items()}
    (out / "inventory.json").write_bytes(
        (json.dumps(inventory, indent=2) + "\n").encode()
    )
    return gt


if __name__ == "__main__":
    gt = build(Path(sys.argv[1]), Path(sys.argv[2]))
    Path(sys.argv[3]).write_bytes((json.dumps(gt, indent=2) + "\n").encode())
