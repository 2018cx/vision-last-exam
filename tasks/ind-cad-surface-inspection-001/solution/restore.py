"""Recover the row and column readout tables using RGB seams."""

import sys
from pathlib import Path
from shutil import copytree

import numpy as np
from PIL import Image
from scipy.optimize import linear_sum_assignment


def restore_axis(image):
    # The other axis is still shuffled. Its permutation preserves both
    # the set of observed samples and the sum of absolute color differences.
    n = len(image)
    order = np.arange(n)
    blocks = order[8 : 8 + 4 * ((n - 16) // 4)].reshape(-1, 4)
    pixels = image[blocks, ::4].astype(float)
    delta = pixels[:-1, -1, None] - pixels[None, 1:, 0]
    cost = np.abs(delta).sum(axis=(2, 3))
    np.fill_diagonal(cost[1:], np.inf)
    rows, cols = linear_sum_assignment(cost)
    successor = dict(zip(rows, cols + 1))
    path = [0]
    while path[-1] in successor:
        path.append(successor[path[-1]])
    assert len(set(path)) == len(blocks)
    blocks[:] = blocks[path]
    return order


src, dst = map(Path, sys.argv[1:])
copytree(src, dst, dirs_exist_ok=True)
for folder in sorted(dst.glob("P*")):
    rgb = np.array(Image.open(folder / "rgb.png"))
    rows = restore_axis(rgb)
    cols = restore_axis(rgb.transpose(1, 0, 2))
    for name in ("rgb.png", "mask.png"):
        path = folder / name
        pixels = np.array(Image.open(path))
        Image.fromarray(pixels[rows[:, None], cols]).save(path)
