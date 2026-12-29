"""Reproduce the P19L border choice and test its effect on the saved answer."""

import json
from collections import Counter
from pathlib import Path

import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d

case = Path(__file__).resolve().parent
task = case.parents[1]
assets = task / "environment/assets"


def read(p):
    return json.loads(p.read_bytes())


reg = read(assets / "register.json")
answer = read(case / "failure/answer.json")
truth = read(task / "tests/gt.json")
assert list(reg["counts"])[36] == "P19L"
assert set(answer) == set(truth) and len(set(answer.values())) == len(answer)
for page, counts in reg["counts"].items():
    assert (
        Counter(reg["cards"][k] for k, s in answer.items() if s[:4] == page) == counts
    )
image = np.asarray(Image.open(assets / "P19L.png"), dtype=float)


def estimate(edge):
    # Same averaging window and pitch search as the saved trajectory.
    r = int(edge)
    profile = image[:, max(0, r - 15) : r - 1].mean(axis=1)
    h = len(profile)
    bottom = np.arange(h - 15, h - 4)
    b = bottom[profile[bottom].argmin()]
    top = np.arange(max(3, h - 119), max(11, h - 105))
    top = top[profile[top] > 65]
    t = top[profile[top].argmin()]
    y = np.arange(t + 12, b - 1)
    periods = np.arange(2.55, 3.55, 0.001)
    signal = np.clip(gaussian_filter1d(profile, 2)[y] - profile[y], -15, 23)
    resp = np.exp(-2j * np.pi * y[:, None] / periods) * signal[:, None]
    response = resp.sum(axis=0)
    j = abs(response).argmax()
    f = periods[j]
    levels = f * (np.arange(-1, 46) - np.angle(response[j]) / (2 * np.pi))
    anchor = abs(levels - b).argmin()
    print(
        "Right edge",
        edge,
        "border",
        b,
        "pitch",
        round(f, 3),
        "intensities at 106 and 112",
        profile[[106, 112]].round(2),
    )
    return levels[anchor + np.arange(-30, 0)]


chosen = estimate(19.3)
alternative = estimate(14)
changed = {}
for key, value in answer.items():
    if value[:4] != "P19L":
        continue
    y = chosen[int(value[-2:]) - 1]
    row = abs(alternative - y).argmin() + 1
    changed[key] = f"P19L-{row:02}"
    print(key, value, changed[key], reg["cards"][key])
assert set(changed) == set(read(case / "failure/report.json")["incorrect_cards"])
assert {**answer, **changed} == truth
