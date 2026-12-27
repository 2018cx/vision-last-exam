"""Independent close-alternative control. See PROVENANCE.md for source files."""
from pathlib import Path
import sys
import json

import numpy as np
from scipy.optimize import linear_sum_assignment
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation

task = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(task / "solution"))
from field_index import detect, make_index

src = Path(sys.argv[1])
assets = task/"environment/assets"
cal = json.loads((assets/"calibration.json").read_bytes())
origins = json.loads((assets/"fields.json").read_bytes())["detector_origins_xy"]
frames = [np.load(src/f"sum_{i:02}.npy", mmap_mode="r") for i in range(1,9)]
index = make_index(cal)


def annotations():
    import msgpack
    data = msgpack.unpackb((src/"refined.refl").read_bytes(), raw=False, strict_map_key=False)[2]["data"]
    def array(key, dtype, d):
        return np.frombuffer(data[key][1][1], dtype).reshape(-1,d)
    return (array("id","<i4",1).ravel(),array("miller_index","<i4",3),
            array("xyzobs.px.value","<f8",3),array("bbox","<i4",6))


ids,hkl,xyz,bb = annotations()
rows = [np.where((ids>=0)&(bb[:,4]<=i)&(bb[:,5]>i))[0] for i in range(8)]
trees = [cKDTree(xyz[r,:2]) for r in rows]


def field(u,v,start):
    peaks = []
    for frame in range(start,start+4):
        tile = frames[frame][v:v+72,u:u+72]
        if tile.min()<0 or tile.max()>65534:
            return
        found = set()
        for x,y,snr,sigma,*_ in detect(tile):
            if snr < 31 or sigma < 12.35:
                return
            near = trees[frame].query_ball_point([u+x,v+y],3.)
            if len(near)!=1:
                return
            row = rows[frame][near[0]]
            label = (int(ids[row]),*map(int,hkl[row]))
            if label in found:
                return
            found.add(label)
            peaks.append((frame-start,x,y,label,int(row)))
    if len(peaks)<8 or len({p[3][0] for p in peaks})<3:
        return
    gaps = [index(u+x,v+y,start+t)[1] for t,x,y,_,_ in peaks]
    if min(gaps)<.025:
        return peaks, min(gaps)


rng = np.random.default_rng(5569344)
chosen = []
occupied = list(origins)
for _ in range(30000):
    u,v = map(int,rng.integers(120,2300,2))
    start = int(rng.integers(0,5))
    if any(abs(u-x)<72 and abs(v-y)<72 for x,y in occupied):
        continue
    result = field(u,v,start)
    if result:
        occupied.append((u,v))
        chosen.append((u,v,start,*result))
        if len(chosen)==24:
            break
print("Fields, observations",len(chosen),sum(len(x[3]) for x in chosen),flush=True)
assert chosen


def evaluate(grid):
    a = np.array(cal["A_at_scan_points"])
    t = grid[:,None,None]
    m = a[:,:-1,None]*(1-t)+a[:,1:,None]*t
    angle = np.radians((np.arange(25)[:,None]+grid)*cal["oscillation_deg"])
    rot = Rotation.from_rotvec(-angle.reshape(-1,1)*cal["rotation_axis"]).as_matrix()
    transform = np.linalg.inv(m) @ rot.reshape(25,len(t),3,3)
    candidates = np.array(sorted((u,v) for u,v,*_ in chosen))
    axes = np.array([cal["fast_axis"],cal["slow_axis"]])
    def miller(window,x,y,offset,starts):
        ray = cal["origin_mm"]+((window+[x,y])*cal["pixel_size_mm"])@axes
        ray /= np.linalg.norm(ray,axis=1,keepdims=True)
        q = (ray+cal["beam_direction"])/cal["wavelength_A"]
        return np.einsum("lsmij,nj->nlsmi",transform[:,starts+offset],q)
    costs = []
    for u,v,start,peaks,gap in chosen:
        cost = np.zeros((len(chosen),22))
        for offset,x,y,*_ in peaks:
            h = miller(candidates,x,y,offset,np.arange(22))
            d = h-np.rint(h)
            cost += np.einsum("...i,...i->...",d,d).min(axis=(1,3))
        costs.append(cost)
    costs = np.array(costs)
    _,match = linear_sum_assignment(costs.min(axis=2))
    exact = correct = registered = 0
    for i,(u,v,start,peaks,gap) in enumerate(chosen):
        origin = candidates[match[i]]
        f = costs[i,match[i]].argmin()
        registered += int(np.array_equal(origin,[u,v]) and f==start)
        truth,output = set(),set()
        for offset,x,y,label,row in peaks:
            h = miller(origin[None,:],x,y,offset,np.array([f]))[0,:,0]
            d = np.linalg.norm(h-np.rint(h),axis=-1)
            l,j = np.unravel_index(d.argmin(),d.shape)
            pred = (int(l),*map(int,np.rint(h[l,j])))
            truth.add((int(start+offset),*label))
            output.add((int(f+offset),*pred))
            if pred!=label or f!=start:
                local = index(u+x,v+y,start+offset)
                print("Mismatch",u,v,start+offset,row,label,pred,round(local[1],6))
        correct += len(truth & output)
        exact += int(truth==output and len(output)==len(peaks))
    print("Samples, registered, correct, exact",len(grid),registered,correct,exact,flush=True)


for grid in (np.array([0.,.5,1.]),np.array([1/6,.5,5/6]),np.linspace(0,1,101)):
    evaluate(grid)


# Calibrate the implementations against the submitted fields.
from PIL import Image
manifest = json.loads((assets/"fields.json").read_bytes())
matches = json.loads((task/"authoring/source_matches.json").read_bytes())
chosen = []
for record in manifest["fields"]:
    points = []
    refs = matches[record["id"]]
    for t,filename in enumerate(record["files"]):
        with Image.open(assets/filename) as image:
            for x,y,*_ in detect(np.asarray(image)):
                ref = refs[len(points)]
                u,v = np.rint(np.array(ref["centroid_xy"])-[x,y]).astype(int)
                start = ref["label"][0]-t
                if points:
                    assert (u,v,start)==header
                header = (u,v,start)
                points.append((t,x,y,tuple(ref["label"][1:]),ref["source_row"]))
    assert len(points)==len(refs)
    chosen.append((*header,points,None))
print("Original fields")
for grid in (np.array([0.,.5,1.]),np.array([1/6,.5,5/6])):
    evaluate(grid)
