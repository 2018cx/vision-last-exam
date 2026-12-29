"""Report exact errors by source occurrence. Run after align.py."""

import json
import subprocess
import sys
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

root = Path(__file__).resolve().parents[1]


def read(file):
    return json.loads(file.read_bytes())


def score(answer):
    with TemporaryDirectory() as folder:
        p = Path(folder)
        (p / "answer.json").write_text(json.dumps(answer))
        subprocess.run(
            [
                sys.executable,
                str(root / "tests/evaluate.py"),
                "--pred",
                str(p / "answer.json"),
                "--gt",
                str(root / "tests/gt.json"),
                "--reward",
                str(p / "reward.txt"),
                "--report",
                str(p / "report.json"),
            ],
            check=True,
        )
        return int((p / "reward.txt").read_text())


# Without the register, even the target inventory is unknown.
prompt = {
    f"C{i:03}": f"P{(i - 1) // 30 + 1:02}L-{(i - 1) % 30 + 1:02}" for i in range(1, 373)
}
reg = read(root / "environment/assets/register.json")
cards = reg["cards"]

slots = [f"{p}-{r:02}" for p in sorted(reg["counts"]) for r in range(1, 31)]
blind = {}
pool = {
    c: iter(sorted(k for k, v in cards.items() if v == c)) for c in set(cards.values())
}
for p, counts in sorted(reg["counts"].items()):
    i = 0
    for c, n in sorted(counts.items()):
        for _ in range(n):
            i += 1
            blind[next(pool[c])] = f"{p}-{i:02}"
print("Prompt only", score(prompt), "Register only", score(blind))
gt = read(root / "tests/gt.json")
counts = Counter((s[:4], cards[k]) for k, s in gt.items())
repeated = {k for k, s in gt.items() if counts[s[:4], cards[k]] > 1}
print(
    "Repeated cards",
    len(repeated),
    "repeated blocks",
    sum(c > 1 for c in counts.values()),
)


def report(tag, answer, page_only=False):
    assert set(answer) == set(gt)
    if not page_only:
        assert len(set(answer.values())) == len(gt) and set(answer.values()) <= set(
            slots
        )
    bad = {k for k, v in gt.items() if answer[k] != (v[:4] if page_only else v)}
    print(
        tag,
        "wrong in repeated blocks",
        len(bad & repeated),
        "wrong in singleton blocks",
        len(bad - repeated),
    )


for name in ["independent", "coarse", "aligned"]:
    answer = read(Path(sys.argv[1]) / (name + ".json"))
    report(name, answer, name == "independent")
    if name == "aligned":
        print("Alignment reward", score(answer))
costs = np.load(Path(sys.argv[1]) / "costs.npy")
owner = {s: k for k, s in gt.items()}
card_ids = list(cards)
for i, k in enumerate(cards):
    best = slots[costs[i].argmin()]
    if best != gt[k] and best in owner:
        other = owner[best]
        pair = costs[
            np.ix_([i, card_ids.index(other)], [slots.index(gt[k]), slots.index(best)])
        ]
        print(
            "Competing cards", k, other, "columns", gt[k], best, "costs", pair.round(3)
        )
if len(sys.argv) > 2:
    submission = read(Path(sys.argv[2]))
    report("Submission", submission)
    print("Wrong page", sum(v[:4] != gt[k][:4] for k, v in submission.items()))
