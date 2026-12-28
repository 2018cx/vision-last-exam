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
import re
from io import BytesIO

records = {}
with zipfile.ZipFile(archive) as z:
    for name, member in src.items():
        w, s = map(
            int,
            re.fullmatch(
                "dataset/test_data/test_WAV([0-9]+)_SLM([0-9]+)[.]png", member
            ).groups(),
        )
        original = Image.open(BytesIO(z.read(member)))
        assert original.mode == "L" and np.array_equal(
            np.array(original)[68:188, 98:218],
            np.array(Image.open(assets / (name + ".png"))),
        )
        group = records.setdefault(s, {})
        assert w not in group
        group[w] = name

anchors = json.loads((assets / "anchors.json").read_text())
decoded = {}
for group in records.values():
    if len(group) == 25:
        pattern = int(next(iter(group.values()))[1:3])
        grid = range(2 - pattern % 2, 51, 2)
        ids = [group[w] for w in grid]
        assert ids == [ids[0][:4] + f"{w:02}" for w in grid]
    else:
        assert len(group) == 4
        (key,) = [n for n in group.values() if n in anchors]
        assert group.pop(anchors[key]) == key
        for w, n in group.items():
            decoded[n] = [key, w]
assert decoded == gt and set(anchors) == {a for a, w in gt.values()}
assert sorted(w for a, w in gt.values()) == json.loads(
    (assets / "settings.json").read_text()
)
assert set(src) == {p.stem for p in assets.glob("*.png")}
print(len(src), "crops and", len(gt), "probes verified")
