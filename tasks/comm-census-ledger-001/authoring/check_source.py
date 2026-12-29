"""Rebuild the paired ledger indexes from the POPP archive and verify the pixels."""

import json
import sys
import zipfile
from collections import Counter, defaultdict
from io import BytesIO
from pathlib import Path

import numpy as np
from PIL import Image

task = Path(__file__).resolve().parents[1]


def select(read):
    labels = json.loads(read("data/Generic/lines/labels.json"))["ground_truth"]
    fields = defaultdict(lambda: defaultdict(list))
    for split, rows in labels.items():
        for name, item in rows.items():
            values = item["text"].split("/")
            if len(values) != 10:
                continue
            code = values[-1].replace(" ", "")
            if code.isascii() and code.isdigit() and len(code) == 5:
                fields[name[:-7]][code].append(
                    "data/Generic/lines/" + split + "/" + name
                )
    openings = sorted({k.rsplit("_", 2)[0] for k in fields})
    counts = Counter()
    for a in openings:
        counts.update(set(fields[a + "_left_page"]) & set(fields[a + "_right_page"]))
    codes = sorted(k for k, v in counts.most_common(2))
    assert codes == ["18377", "22408"]
    groups = {}
    for a in openings:
        sides = {side: fields[a + "_" + side + "_page"] for side in ("left", "right")}
        if all(rows[c] for rows in sides.values() for c in codes):
            groups[a] = {
                side: {k: sorted(rows[k]) for k in codes}
                for side, rows in sides.items()
            }
    return groups


def images(read, groups, order):
    for tag, name in order["pages"].items():
        raw = Image.open(BytesIO(read("data/Generic/double-pages/" + name + ".png")))
        w, h = raw.size
        for suffix, start, end in [("L", 0.395, 0.535), ("R", 0.835, 0.985)]:
            patch = raw.crop((int(start * w), 0, int(end * w), h))
            yield (
                tag + suffix + ".png",
                patch.resize(
                    (round(patch.width / 24), round(h / 24)), Image.Resampling.LANCZOS
                ),
            )
    for tag, name in order["cards"].items():
        raw = Image.open(BytesIO(read(name)))
        assert raw.width >= 196 and raw.height >= 64
        top = (raw.height - 64) // 2
        yield tag + ".png", raw.crop((raw.width - 196, top, raw.width, top + 64))


def records(groups, order):
    assert (
        set(order["pages"].values()) == set(groups)
        and len(order["pages"]) == len(groups) == 32
    )
    lookup = {v: k for k, v in order["cards"].items()}
    assert len(lookup) == len(order["cards"]) == 372
    records = {}
    slots = {}
    cards = {}
    for tag, a in order["pages"].items():
        for side, columns in groups[a].items():
            for code, paths in columns.items():
                for path in paths:
                    label = lookup[path]
                    key = (
                        tag + side[0].upper() + "-" + str(int(path[-6:-4]) + 1).zfill(2)
                    )
                    assert key not in slots and label not in cards
                    records[label] = key
                    slots[key] = code
                    cards[label] = code
    assert len(slots) == len(cards) == 372
    return {
        "cards": dict(sorted(cards.items())),
        "counts": {
            page: dict(Counter(c for s, c in slots.items() if s[:4] == page))
            for page in sorted({s[:4] for s in slots})
        },
    }, dict(sorted(records.items()))


if __name__ == "__main__":
    with zipfile.ZipFile(sys.argv[1]) as f:
        groups = select(f.read)
        order = json.loads((task / "authoring/index.json").read_bytes())
        index, gt = records(groups, order)
        folder = task / "environment/assets"
        assert json.loads((folder / "register.json").read_bytes()) == index
        assert json.loads((task / "tests/gt.json").read_bytes()) == gt
        names = set()
        strips = []
        for name, img in images(f.read, groups, order):
            names.add(name)
            if name.startswith("C"):
                strips.append(img.tobytes())
            with Image.open(folder / name) as test:
                assert test.mode == img.mode == "L" and np.array_equal(
                    np.asarray(test), np.asarray(img)
                )
        assert names == {p.name for p in folder.glob("*.png")}
        for size in range(196, 196 * 64, 196):
            assert {b[:size] for b in strips}.isdisjoint(b[-size:] for b in strips)
        print("Verified every source crop, scan preview, slot and assignment.")
