"""Exercise frame conservation and camera symmetry without opening any PNGs."""

import json, runpy, math
from pathlib import Path

t = Path(__file__).resolve().parents[1]
score = runpy.run_path(str(t / "tests/evaluate.py"))["score"]
gt = json.loads((t / "tests/gt.json").read_bytes())


def reward(rows):
    try:
        return score(gt, rows)["reward"]
    except ValueError:
        return 0


assert reward(gt[::-1]) == 1
m = 0
for i, r in enumerate(gt):

    def change(row):
        return gt[:i] + [row] + gt[i + 1 :]

    assert reward(change([*r[:-1], r[-1] + " "])) == 0
    assert reward(change(r + [r[-1]])) == 0
    assert reward(change(gt[(i + 1) % len(gt)])) == 0
    assert reward(change([r[1]] + r[1:])) == 0
    assert reward(change(r[::-1] if len(r) == 2 else [r[0], r[2], r[1]])) == 1
    if len(r) == 3:
        for j in (1, 2):
            a = r[:]
            a[0], a[j] = a[j], a[0]
            assert reward(change(a)) == 0
            m += 1
blind = []
for b in range(1, 9):
    keys = [f"B{b:02d}F{i:02d}" for i in range(1, 97)]
    blind.extend(keys[i : i + 3] for i in range(0, 72, 3))
    blind.extend(keys[i : i + 2] for i in range(72, 96, 2))
if set(sum(blind, [])) != set(sum(gt, [])):
    print(sorted(set(sum(gt, [])) - set(sum(blind, [])))[:4])
    raise ValueError
print(
    "camera swaps rejected",
    m,
    "frame mutations rejected",
    4 * len(gt),
    "symmetries verified",
    len(gt),
)
result = score(gt, blind)
assert result["inventory_valid"] and not result["reward"]
print("ID order control", result["correct_groups"], result["exact_triggers"])
print(
    "distinct legal records per batch",
    math.factorial(96) // (2**36 * math.factorial(24) * math.factorial(12)),
)
