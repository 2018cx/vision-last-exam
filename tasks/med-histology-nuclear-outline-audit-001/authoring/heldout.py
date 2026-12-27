"""Author-side control. Run with the task dependencies and the original dataset ZIP."""
import hashlib
import io
import json
from pathlib import Path
import sys
import zipfile

import cv2
import numpy as np
from PIL import Image
from scipy.ndimage import binary_dilation, binary_erosion, gaussian_filter

task = Path(__file__).resolve().parents[1]
archive = Path(sys.argv[1])
if hashlib.sha256(archive.read_bytes()).hexdigest() != "834836444fe749cc48daa7557458ba578bc00306a59286896e3d29666e98777a":
    raise ValueError("Unexpected CytoNuke archive")
z = zipfile.ZipFile(archive)
meta = json.loads(z.read("coco.json"))
images = {row["id"]: row["file_name"] for row in meta["images"]}
ann = {row["id"]: row for row in meta["annotations"]}
used = json.loads((task / "authoring/source_annotations_and_evidence.json").read_bytes())
excluded = {ann[k]["image_id"] for row in used for k in row["candidate_annotation_ids"]}
holdout = sorted(images.keys() - excluded)
assert not excluded.intersection(holdout)
masks, centers = {}, {}
for k, row in sorted(ann.items()):
    if row["image_id"] not in holdout or row["category_id"] != 0 or row["iscrowd"]:
        continue
    contours = [np.rint(2*np.array(poly).reshape(-1, 2)).astype("int32") for poly in row["segmentation"]]
    m = cv2.fillPoly(np.zeros((256,256), "uint8"), contours, 1, shift=1)
    y,x = np.nonzero(m)
    if len(x) == 0:
        continue
    u,v = round(x.mean()), round(y.mean())
    if not (40 <= u <= 216 and 40 <= v <= 216 and max(abs(x-u)) < 39 and max(abs(y-v)) < 39):
        continue
    centers[k] = (u,v)
    masks[k] = m[v-40:v+40,u-40:u+40].astype(bool)

# Freeze every assignment before decoding any color pixels.
rng = np.random.default_rng(15310323)
cases = {}
for k,m in masks.items():
    sources = {ann[k]["image_id"]}
    ids = [k]
    for j in rng.permutation(sorted(masks)).tolist():
        src = ann[j]["image_id"]
        if src in sources or not .83 <= masks[j].sum()/m.sum() <= 1.20:
            continue
        if .52 <= (m & masks[j]).sum()/(m | masks[j]).sum() <= .78:
            ids.append(j)
            sources.add(src)
        if len(ids) == 4:
            rng.shuffle(ids)
            cases[k] = ids
            break
print("Held-out images", holdout, "eligible centers", len(masks), "matched sets",len(cases))
print("Assignment SHA256", hashlib.sha256(json.dumps(cases, sort_keys=True).encode()).hexdigest())


def measure(rgb, candidates):
    od = -np.log((rgb.astype(np.float32)+1)/256)
    stain = np.array([[.65,.07],[.70,.99],[.29,.11]])
    h = gaussian_filter((od @ np.linalg.pinv(stain).T)[:,:,0],.8)
    gy,gx = np.gradient(h)
    ly,lx = np.gradient(gaussian_filter(1 - rgb.mean(axis=2)/255, .8))
    rows = []
    for m in candidates:
        inner = binary_erosion(m, iterations=2)
        outer = binary_dilation(m, iterations=2) & ~m
        assert min(inner.sum(),outer.sum()) >= 10
        contrast = np.quantile(h[inner],.30) - np.quantile(h[outer],.70)
        edge = binary_dilation(m) & ~binary_erosion(m)
        my,mx = np.gradient(gaussian_filter(m.astype(float),1.2))
        normal = ((gy*my+gx*mx)/(np.sqrt(my*my+mx*mx)+1e-8))[edge]
        simple = ((ly*my+lx*mx)/(np.sqrt(my*my+mx*mx)+1e-8))[edge]
        rows.append([simple.mean(),contrast,np.clip(normal,-.12,.20).mean()])
    v = np.asarray(rows)
    return np.column_stack([v,v[:,1]+v[:,2]]).argmax(axis=0)


def results(rows):
    values = np.stack(rows)
    print("N, normal, contrast, clipped, combined, both individually correct:",
          len(values), *values.sum(axis=0), (values[:,1]&values[:,2]).sum())


assets = task / "environment/assets"
original = []
for row in used:
    folder = assets / row["query"]
    rgb = np.array(Image.open(folder/"image.png").convert("RGB"))
    opts = [np.array(Image.open(folder/(label+".png")))>0 for label in "ABCD"]
    original.append(measure(rgb,opts) == row["candidate_annotation_ids"].index(row["annotation_id"]))
results(original)
held = []
for k,ids in cases.items():
    data = z.read("images/" + images[ann[k]["image_id"]])
    rgb = np.array(Image.open(io.BytesIO(data)).convert("RGB"))
    u,v = centers[k]
    picks = measure(rgb[v-40:v+40,u-40:u+40], [masks[j] for j in ids])
    held.append(picks == ids.index(k))
    if not held[-1].all():
        print("Target and predicted annotation IDs", k, *[ids[i] for i in picks])
results(held)
