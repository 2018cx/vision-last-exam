"""Validate the joint order, construct metadata controls and enumerate local rivals."""

import json
import random
import runpy
from collections import Counter, defaultdict
from graphlib import CycleError, TopologicalSorter
from math import lgamma, log
from pathlib import Path

t = Path(__file__).resolve().parents[1]
inv = json.loads((t / "environment/assets/inventory.json").read_bytes())
c = {k: v for k, v in inv.items() if k.startswith("L")}
early = {k: v for k, v in inv.items() if k.startswith("E")}
g = json.loads((t / "tests/gt.json").read_bytes())
score = runpy.run_path(str(t / "tests/evaluate.py"))["score"]


def consistent(a):
    byfile = defaultdict(list)
    graph = TopologicalSorter()
    if set(a) != set(c):
        return False
    seen = set()
    for k, row in a.items():
        if len(row) != c[k]:
            return False
        for u in row:
            if u in seen:
                return False
            byfile[u[:3]].append(u)
            seen.add(u)
        for u, v in zip(row, row[1:]):
            graph.add(v, u)
    if Counter(u[:3] for u in seen) != Counter(early):
        return False
    for key, row in byfile.items():
        clean = [f"{key}-{i + 1:03}" for i in range(len(row))]
        if sorted(row) != clean:
            return False
        for u, v in zip(clean, clean[1:]):
            graph.add(v, u)
    try:
        list(graph.static_order())
    except CycleError:
        return False
    return True


if __name__ == "__main__":
    assert consistent(g)
    cells = [f"{k}-{i + 1:03}" for k, v in early.items() for i in range(v)]
    print(
        "log10 lower bound",
        (lgamma(1 + len(cells)) - sum(lgamma(1 + cnt) for cnt in c.values())) / log(10),
    )
    # Interleave the later files arbitrarily, with the early files concatenated.
    dest = [k for k, v in c.items() for _ in range(v)]
    for trial in [None, 0, 42]:
        if trial is not None:
            random.Random(trial).shuffle(dest)
        out = {k: [] for k in c}
        for k, u in zip(dest, cells):
            out[k].append(u)
        assert consistent(out) and score(g, out)["reward"] == 0
    # Swap consecutive assignments by transposing the side on distinct sheets.
    graph = TopologicalSorter()
    addresses = {}
    for k, row in g.items():
        for i, u in enumerate(row):
            graph.add(u)
            addresses[u] = (k, i)
            if i:
                graph.add(u, row[i - 1])
    for u, v in zip(sorted(addresses), sorted(addresses)[1:]):
        if u[:3] == v[:3]:
            graph.add(v, u)
    graph.prepare()
    queue = set(graph.get_ready())
    seq = []
    while queue:

        def priority(u):
            preferred = bool(
                seq
                and len(seq) % 2
                and (
                    (seq[-1][:3] != u[:3]) or (addresses[seq[-1]][0] != addresses[u][0])
                )
            )
            return (not preferred, u)

        u = min(queue, key=priority)
        seq.append(u)
        queue.remove(u)
        graph.done(u)
        queue.update(graph.get_ready())
    assert len(seq) == len(addresses)
    alt = {k: v.copy() for k, v in g.items()}
    pairs = 0
    checks = []
    for u, v in zip(seq[::2], seq[1::2]):
        k, i = addresses[u]
        j, h = addresses[v]
        if k != j or u[:3] != v[:3]:
            alt[k][i], alt[j][h] = v, u
            pairs += 1
            checks.append((u, v))
    assert consistent(alt)
    assert score(g, alt)["mismatches"] == 2 * pairs
    print("Disjoint binary exchanges with a common order for every subset", pairs)
    # Give the visual control the correct two-way partition for free.
    from controls import problem

    _, ids, _, cost, size = problem(t / "environment/assets")
    col = {u: i for i, u in enumerate(ids)}
    row = {u: i for i, u in enumerate(u for a in g.values() for u in a)}
    for weight in (0, 0.2, 0.6):
        d = cost + weight * size
        errors = sum(
            d[row[u], col[u]] + d[row[v], col[v]]
            > d[row[u], col[v]] + d[row[v], col[u]]
            for u, v in checks
        )
        print("wrong within-pair assignments", weight, errors)
    if len(__import__("sys").argv) > 1:
        pred = json.loads(Path(__import__("sys").argv[1]).read_bytes())
        print("Counts and global order", consistent(pred))
        print("Mismatches", score(g, pred)["mismatches"])
