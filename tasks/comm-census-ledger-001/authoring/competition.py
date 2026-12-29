"""Evaluate same-page collisions and an image-free frequency baseline."""

from pathlib import Path
from collections import Counter, defaultdict
import json, math
import numpy as np
from scipy.optimize import linear_sum_assignment

root = Path(__file__).resolve().parents[1]
data = json.loads((root / "environment/assets/register.json").read_bytes())


def expand(hist):
    return [key for key, n in hist.items() for _ in range(n)]


def metadata():
    # Learn which terms and codes co-occur on OTHER pages only.
    answers = {}
    for page, fields in data.items():
        words = expand(fields["occupations"])
        codes = expand(fields["codes"])
        other = [v for k, v in data.items() if k != page]

        def sim(a, b):
            x = np.array([v["occupations"].get(a, 0) for v in other])
            y = np.array([v["codes"].get(b, 0) for v in other])
            affinity = x @ y / max(1, np.linalg.norm(x) * np.linalg.norm(y))
            return affinity - abs(
                math.log(fields["occupations"][a] / fields["codes"][b])
            )

        i, j = linear_sum_assignment(
            [[sim(a, b) for b in codes] for a in words], maximize=True
        )
        for r, h, l in zip(fields["rows"], i, j):
            answers[f"{page}{r:02d}"] = [words[h], codes[l]]
    return answers


baseline = metadata()
truth = json.loads((root / "tests/gt.json").read_bytes())
pred = json.loads((root / "authoring/astra-xhigh/failure/answer.json").read_bytes())


def strata():
    d = defaultdict(list)
    for k, (word, _) in truth.items():
        d[k[0], word].append(k)
    competing = []
    near = []
    for keys in d.values():
        values = {truth[k][1] for k in keys}
        if len(values) < 2:
            continue
        competing.append(keys)
        if len(values) == 2:
            a, b = values
            if sum(x != y for x, y in zip(a, b)) == 1:
                near.append(keys)
    return competing, near


def counts(y, sets):
    return (
        sum(y[k] == truth[k] for keys in sets for k in keys),
        sum(all(y[k] == truth[k] for k in keys) for keys in sets),
    )


if __name__ == "__main__":
    competing, near = strata()
    for y in [baseline, pred]:
        print("exact rows", sum(y[k] == truth[k] for k in truth))
        for sets in [competing, near]:
            print(
                "rows, sets", counts(y, sets), "out of", sum(map(len, sets)), len(sets)
            )
    for page, fields in data.items():
        for i, key in enumerate(["occupations", "codes"]):
            assert Counter(v[i] for k, v in pred.items() if k[0] == page) == fields[key]
    for ks in near:
        print(ks, counts(pred, [ks]))

    # Give the entire occupation column AND all paired records to this control.
    # Within an occupation, exchanging distinct codes leaves both inputs intact.
    ways = 1
    for keys in competing:
        counts = Counter(truth[k][1] for k in keys)
        ways *= math.factorial(len(keys)) // math.prod(
            math.factorial(v) for v in counts.values()
        )
        for i, k in enumerate(keys):
            for h in keys[:i]:
                if truth[k][1] == truth[h][1]:
                    continue
                swapped = {k: (truth[k][0], truth[h][1]), h: (truth[h][0], truth[k][1])}
                assert Counter(swapped.values()) == Counter(
                    tuple(truth[t]) for t in swapped
                )
                assert all(swapped[t][1] != truth[t][1] for t in swapped)
    print("Code placements with fixed occupations and paired records", ways)
