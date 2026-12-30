"""Rebuild the yarn task from the extracted upstream Geometry directory."""
import argparse
import json
import subprocess
from pathlib import Path

import cv2 as cv
import imageio_ffmpeg
import numpy as np
from numba import njit, prange

DEPTHS = range(32, 3425, 16)


@njit(parallel=True)
def project(x, y, density):
    result = np.zeros((121, 1200), np.float32)
    for k in prange(121):
        theta = (k - 60) * np.pi / 180
        c, s = np.cos(theta), np.sin(theta)
        for j in range(len(density)):
            u = 600 + (x[j] - 459) * c + (y[j] - 365.5) * s
            left = int(u)
            result[k, left] += (left + 1 - u) * density[j]
            result[k, left + 1] += (u - left) * density[j]
    return result


def make_video(source, output):
    planes = []
    for z in DEPTHS:
        path = source / "original_slices" / f"slice{z:05d}.tif"
        raw = cv.imread(str(path), cv.IMREAD_UNCHANGED)
        if raw is None or raw.shape != (732, 919) or raw.dtype != np.uint16:
            raise ValueError(f"Expected 16-bit source plane at {path}")
        smooth = cv.GaussianBlur(raw.astype(np.float32), (9, 9), 1.35)
        density = np.maximum(0, smooth - 12500.) / 40000.
        y, x = np.nonzero(density)
        planes.append(project(x, y, density[y, x]))
    projections = np.stack(planes, axis=1)
    np.save(output / "projections.npy", projections)
    gray = np.uint8(np.rint(250 * np.exp(-projections / 100)))
    frames = np.pad(gray, ((0, 0), (0, 1), (0, 0)), mode="edge")
    subprocess.run([
        imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-loglevel", "error",
        "-f", "rawvideo", "-pix_fmt", "gray", "-s", "1200x214", "-r", "10",
        "-i", "-", "-c:v", "libx264", "-crf", "0", "-threads", "3",
        "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(output / "input.mp4")
    ], input=frames.tobytes(), check=True)


def windings(tracks):
    i, j = np.triu_indices(46, 1)
    delta = tracks[:, j] - tracks[:, i]
    phase = np.unwrap(np.arctan2(delta[:, :, 1], delta[:, :, 0]), axis=0)
    return np.rad2deg(phase[-1] - phase[0])


def markers(points):
    return " ".join(f"{i}=({x:g},{y:g})" for i, (x, y) in enumerate(points, 1))


def make_labels(source, output):
    lines = []
    for path in sorted((source / "raw_center_lines").glob("fiber*.txt")):
        points = np.loadtxt(path, ndmin=2)
        z = points[:, 2].astype(int)
        if z.min() > 32 or z.max() < 3424:
            continue
        count = np.bincount(z)[32:3425]
        if not count.all():
            raise ValueError(f"Missing depth in {path}")
        # Upstream coordinates are (row, column, depth).
        xy = [np.bincount(z, weights=values)[32:3425] / count
              for values in points[:, [1, 0]].T]
        lines.append(np.stack(xy, axis=1))
    if len(lines) != 46:
        raise ValueError(f"Expected 46 spanning lines, got {len(lines)}")
    tracks = np.stack(lines, axis=1)
    rng = np.random.default_rng(10967)
    first, last = rng.permutation(46), rng.permutation(46)
    angles = windings(tracks[:, first])
    np.testing.assert_allclose(angles, windings(tracks[::16, first]), atol=1e-8, rtol=0)
    gt = {"end": (np.argsort(last)[first] + 1).tolist(), "angles": angles.tolist()}
    text = (f"First face, row 0\n\n{markers(tracks[0, first])}\n\n"
            f"Last face, row 212\n\n{markers(tracks[-1, last])}\n")
    (output / "markers.txt").write_text(text, encoding="utf-8")
    (output / "gt.json").write_text(json.dumps(gt) + "\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("geometry", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=False)
    cv.setNumThreads(2)
    make_labels(args.geometry, args.output)
    make_video(args.geometry, args.output)
