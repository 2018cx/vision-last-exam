"""Render a local contact sheet for visual adjudication of one correspondence per row."""

import base64
import html
import json
import sys
from io import BytesIO
from pathlib import Path

from PIL import Image


def card(im, n):
    y, x = divmod(n - 1, 8)
    buff = BytesIO()
    im.crop((192 * x, 144 * y, 192 * (x + 1), 144 * (y + 1))).save(buff, format="PNG")
    return (
        '<img alt="outline" src="data:image/png;base64,'
        + base64.b64encode(buff.getvalue()).decode()
        + '">'
    )


def render(task, output, alt):
    gt = json.loads((task / "tests/gt.json").read_bytes())
    folder = task / "environment/assets"
    idx = {f.stem: Image.open(f) for f in folder.glob("E*.png")}

    def early(k):
        return card(idx[k[:3]], int(k[4:]))

    s = [
        '<!doctype html><meta charset="utf-8"><title>Gregg concordance</title><style>body{font:16px system-ui;margin:2rem}table{border-collapse:collapse}th{position:sticky;top:0;background:#fff}td,th{padding:.6rem;border:1px solid #ddd;text-align:center}img{width:260px}tr:target{background:#c9edf9}</style><h1>Cross-edition concordance</h1>'
    ]
    if alt:
        s.append(
            "<p>Rows with different links in the comparison file. Cell and index numbers start at 1.</p>"
        )
    s.append(
        "<table><tr><th>File / cell</th><th>1916 source</th><th>1930</th>"
        + ("<th>Proposed 1916</th>" if alt else "")
        + "</tr>"
    )
    for key, v in gt.items():
        page = Image.open(folder / (key + ".png"))
        for pos, n in enumerate(v, 1):
            if alt and alt[key][pos - 1] == n:
                continue
            s.append(
                f'<tr id="{key}-{pos}"><td>{html.escape(key)} / {pos}</td><td>{early(n)}<br>{n}</td><td>{card(page, pos)}</td>'
            )
            if alt:
                u = alt[key][pos - 1]
                s.append(f"<td>{early(u)}<br>{html.escape(u)}</td>")
            s.append("</tr>")
    s.append("</table>")
    output.write_text("".join(s), encoding="utf8")


if __name__ == "__main__":
    render(
        Path(__file__).resolve().parents[1],
        Path(sys.argv[1]),
        json.loads(Path(sys.argv[2]).read_bytes()) if len(sys.argv) > 2 else {},
    )
