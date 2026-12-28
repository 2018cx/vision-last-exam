from pathlib import Path
import sys
import json
from PIL import Image
import numpy as np

root = Path(__file__).resolve().parents[1]
src = json.loads((root / "authoring/source.json").read_text())
gt = json.loads((root / "tests/gt.json").read_text())
assets = root / "environment/assets"
archive = Path(sys.argv[1])

import zipfile
import numcodecs

# Supply the original ZIP or a directory with the unzipped data chunks.
rows = {}
for name, spec in src.items():
    block, row, cam = map(int, spec.split("-"))
    assert name[3] == "F"
    entry = rows.setdefault(block, {}).setdefault(row, {})
    assert cam not in entry
    entry[cam] = name
triples = []
for block, entries in rows.items():
    member = f"MASCdb.zarr/data/{block}.0.0.0"
    if archive.is_dir():
        raw = (archive / member).read_bytes()
    else:
        with zipfile.ZipFile(archive) as z:
            raw = z.read(member)
    a = np.frombuffer(numcodecs.blosc.decompress(raw), dtype="uint8").reshape(
        256, 1024, 1024, 3
    )
    for row, views in entries.items():
        for cam, name in views.items():
            im = Image.fromarray(a[row, :, :, cam])
            assert np.array_equal(
                np.asarray(im.crop(im.getbbox())),
                np.asarray(Image.open(assets / (name + ".png"))),
            )

        assert len(views) in (2, 3)
        triples.append(
            sorted(views.values())
            if len(views) <= 2
            else [views[1], *sorted([views[0], views[2]])]
        )
assert sorted(triples) == gt
print("Verified all original pixels and every trigger record.")
