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

import tarfile
from io import BytesIO


from scipy.ndimage import label, minimum_filter, gaussian_filter, maximum_filter


def read(z, path):
    return np.asarray(Image.open(BytesIO(z.extractfile(path).read())))


points = json.loads((assets / "points.json").read_text())
assert set(points) == set(src)
result = {}
with tarfile.open(archive, "r:xz") as z:
    for name, filename in src.items():
        assert np.array_equal(
            read(z, "Test/Images/" + filename), np.array(Image.open(assets / name))
        )
        mask = read(z, "Test/Labels/" + filename)
        green = read(z, "Test/Images/" + filename).astype(float)[:, :, 1]
        bg = gaussian_filter(green, 7)
        signal = maximum_filter(
            (bg - gaussian_filter(green, 1.15)) / np.maximum(bg, 28), size=5
        )
        x0, y0 = points[name]["center"]
        assert [x0, y0] == np.rint(np.argwhere(mask == 32).mean(0)).astype(int)[
            ::-1
        ].tolist()
        yy, xx = np.indices(mask.shape)
        outside = (xx - x0) ** 2 + (yy - y0) ** 2 > 110**2
        for cl, kind in [(12, "V"), (24, "A")]:
            x, y = points[name]["examples"][kind]
            assert not outside[y, x] and mask[y, x] == cl
            seeds = points[name]["seeds"]
            tree = ((mask == cl) | (mask == 20)) & outside
            for binary, stencil in [
                (tree, np.ones((3, 3))),
                (tree, None),
                (minimum_filter(tree, size=3), None),
                (minimum_filter(tree, size=3) & (signal > 0.022), None),
            ]:
                components, _ = label(binary, structure=stencil)
                for key, (x, y) in points[name]["queries"].items():
                    if mask[y, x] != cl:
                        continue
                    group = components[y, x]
                    assert group != 0
                    owners = [
                        k for k, (u, v) in seeds.items() if components[v, u] == group
                    ]
                    assert len(owners) == 1
                    u, v = seeds[owners[0]]
                    assert mask[v, u] == cl
                    answer = owners[0] + "-" + kind
                    assert result.setdefault(key, answer) == answer
assert result == gt
print(len(src), "source photos and", len(gt), "component assignments verified")
