from collections import defaultdict, Counter
import json, math, random
from pathlib import Path

root = Path(__file__).resolve().parents[1]
gt = json.loads((root / "tests/gt.json").read_bytes())
data = json.loads((root / "environment/assets/register.json").read_bytes())
rng = random.Random(1926)


def trial(shuffle):
    total = jobs = codes = 0
    for k, page in data.items():
        values = []
        for field in ["occupations", "codes"]:
            seq = sorted(x for x, c in page[field].items() for _ in range(c))
            if shuffle:
                rng.shuffle(seq)
            values.append(seq)
        for i, job, code in zip(page["rows"], *values, strict=True):
            left, right = gt[f"{k}{i:02d}"]
            jobs += job == left
            codes += code == right
            total += job == left and code == right
    return total, jobs, codes


n = 1
for page in data.values():
    for field in ["occupations", "codes"]:
        n *= math.factorial(len(page["rows"])) // math.prod(
            math.factorial(c) for c in page[field].values()
        )
print("Log10 of inventory-consistent registers", math.log10(n))
print("Sorted inventory (both, jobs, codes)", trial(False))
samples = [trial(True) for _ in range(1000)]
print("Most rows correct in 1000 independent shuffles", max(samples)[0])


for source in (0, 1):
    mapping = defaultdict(Counter)
    for k, v in gt.items():
        mapping[(k[0], v[source])][v[1 - source]] += 1
    print(
        "Best page-specific lookup from field",
        source,
        sum(max(r.values()) for r in mapping.values()),
    )
