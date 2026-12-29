from xml.etree import ElementTree
import json, re, sys, unicodedata, zipfile
from collections import Counter
from pathlib import Path
from io import BytesIO
from PIL import Image

root = Path(__file__).resolve().parents[1]
a = root / "environment/assets"
pages = json.loads((root / "authoring/pages.json").read_bytes())
gt = json.loads((root / "tests/gt.json").read_bytes())
pool = json.loads((a / "register.json").read_bytes())


def token(s):
    return "".join(c for c in unicodedata.normalize("NFD", s.casefold()) if c.isalnum())


def verify(read):
    data = json.loads(read("data/Generic/lines/labels.json"))["ground_truth"]["test"]
    assert {k[:-7] + ".tif" for k in data} == set(pages.values())
    assert len(data) == 480 and len(pages) == 16
    found = {}
    for key, page in pages.items():
        src = Image.open(BytesIO(read("data/Generic/pages/images/" + page)))
        crop = src.crop((int(0.78 * src.width), 0, src.width, src.height))
        query = Image.open(a / (key + ".png"))
        assert (
            crop.size == query.size
            and crop.mode == query.mode == "RGB"
            and crop.tobytes() == query.tobytes()
        )
        rows = []
        for j in range(30):
            cells = data[page[:-4] + "_" + str(j).zfill(2) + ".tif"]["text"].split("/")
            if len(cells) != 10:
                continue
            word = cells[-2].strip()
            digits = cells[-1].replace(" ", "")
            if word == "¤" or re.fullmatch("[0-9]{5}", digits) is None:
                continue
            found[f"{key}{j + 1:02d}"] = [token(word), digits]
            rows.append(j + 1)
        assert rows == pool[key]["rows"]
        for i, field in enumerate(["occupations", "codes"]):
            assert Counter(found[f"{key}{j:02d}"][i] for j in rows) == pool[key][field]
    boxes = json.loads((root / "authoring/row_intervals.json").read_bytes())
    expected = {
        k
        for k, (job, code) in found.items()
        if any(
            other[0] == k[0] and job == j and code != c
            for other, (j, c) in found.items()
        )
    }
    assert set(boxes) == expected
    for page in sorted({k[0] for k in boxes}):
        name = pages[page][:-4]
        doc = ElementTree.fromstring(
            read("data/Generic/pages/xml/" + name + ".alto.xml")
        )
        lines = doc.findall(".//{*}TextLine")
        for k, (top, bottom) in boxes.items():
            if k[0] != page:
                continue
            line = lines[int(k[1:]) - 1]
            assert (
                int(line.get("VPOS")) == top and int(line.get("HEIGHT")) == bottom - top
            )
            text = "".join(x.get("CONTENT", "") for x in line.findall(".//{*}String"))
            assert [
                token(text.split("/")[-2]),
                text.split("/")[-1].replace(" ", ""),
            ] == found[k]
    assert found == gt and len(found) == 192
    print(
        "Verified 16 page crops, 480 source lines, 192 row associations and all inventories."
    )


if __name__ == "__main__":
    with zipfile.ZipFile(sys.argv[1]) as z:
        verify(z.read)
