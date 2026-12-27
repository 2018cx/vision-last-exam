"""Re-register motion capture to each photograph using non-anchor depth correspondences."""
import io
import sys
import tarfile
import hashlib
import json
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

root = Path(sys.argv[1])
archive = Path(sys.argv[2])
assert hashlib.sha256(archive.read_bytes()).hexdigest() == 'e983d6830916e66dc4a46a71368046b149b283de87769690e7aa4e0b9483530c'
ev = json.loads((root/'tests/evidence.json').read_bytes())
cal = np.array([[517.3,0,318.6],[0,516.5,255.3],[0,0,1.]])
lens = np.array([.2624,-.9531,-.0054,.0026,1.1633])
scale = ev['normalizing_depth_m']
raw = {}
with tarfile.open(archive) as tar:
    for member in tar:
        for n,v in ev['frames'].items():
            if member.name.endswith('/depth/'+v['depth']):
                raw[n] = np.array(Image.open(io.BytesIO(tar.extractfile(member).read())))/5000.
assert len(raw)==7
cv2.setNumThreads(1)
def features(name):
    im = cv2.imread(str(root/'environment/assets'/(name+'.png')),0)
    return cv2.ORB_create(nfeatures=8000,fastThreshold=8).detectAndCompute(im,None)


def project(points):
    return cv2.projectPoints(np.array(points,float).reshape(-1,3),np.zeros(3),np.zeros(3),cal,lens)[0].reshape(-1,2)


def ray(u):
    return np.r_[cv2.undistortPoints(np.array(u,float).reshape(1,1,2),cal,lens).ravel(),1.]


a,desc=features('reference')
anchors=np.array([x['xy'] for x in ev['points'].values()])
def register(name,R,t):
    if name=='reference':
        return np.eye(3),{}
    b,other=features(name)
    matcher=cv2.BFMatcher(cv2.NORM_HAMMING)
    fwd=matcher.knnMatch(desc,other,k=2)
    back={x.queryIdx:x.trainIdx for x,y in matcher.knnMatch(other,desc,k=2) if x.distance<.8*y.distance}
    offsets=[]
    for x,y in fwd:
        if x.distance>=.8*y.distance or back.get(x.trainIdx)!=x.queryIdx:
            continue
        p=np.array(a[x.queryIdx].pt)
        if np.linalg.norm(anchors-p,axis=1).min()<12:
            continue
        u,v=np.rint(p).astype(int)
        patch=raw['reference'][v-3:v+4,u-3:u+4]
        if patch.min()<=0 or np.ptp(patch)>.03:
            continue
        X=R@(ray(p)*np.median(patch))+t
        measured=np.array(b[x.trainIdx].pt)
        j,i=np.rint(measured).astype(int)
        local=raw[name][i-3:i+4,j-3:j+4]
        if local.min()<=0 or np.ptp(local)>.03 or abs(np.median(local)-X[2])>.05:
            continue
        if np.linalg.norm(project(X)[0]-measured)>15:
            continue
        d=X/np.linalg.norm(X)
        q=ray(measured)
        q/=np.linalg.norm(q)
        offsets.append((d,q))
    assert len(offsets)>=12,(name,len(offsets))
    d,q=np.array(offsets).transpose(1,0,2)
    def fit(indices):
        u,_,v=np.linalg.svd(q[indices].T@d[indices])
        return u @ np.diag([1.,1.,np.linalg.det(u@v)]) @ v
    err0=np.linalg.norm(project(d)-project(q),axis=1)
    keep=np.ones(len(d),bool)
    for _ in range(4):
        rot=fit(keep)
        err=np.linalg.norm(project(d@rot.T)-project(q),axis=1)
        keep=err<=max(2.5,2.5*np.median(err))
    print(name,len(d),keep.sum(),round(np.median(err0),2),round(np.median(err),2))
    return rot,dict(matches=len(d),inliers=int(keep.sum()),rotation=rot.tolist(),
                    median_before_px=float(np.median(err0)),median_after_px=float(np.median(err)))


poses={}
audit={}
for n in json.loads((root/'environment/assets/intrinsics.json').read_bytes())['views']:
    R,t=ev['poses_gt'][n]
    rot,audit[n]=register(n,np.array(R),np.array(t))
    poses[n]=(rot@R,rot@t/scale)
points={k:np.array(p['xyz_gt'])/p['depth']*np.median(ev['fused_depths'][k])/scale for k,p in ev['points'].items()}
gt=dict(answers={},tolerance=dict(pixel=5.,surface_depth=.065,clearance=.080,surface_point=.080))
ev['selected_queries']=json.loads((root/'environment/assets/queries.json').read_bytes())
for r in ev['selected_queries']:
    n=r['view']
    R,t=poses[n]
    P=R@sum(points[k]*v for k,v in r['weights'].items())+t
    uv=project(P)[0]
    u,v=np.rint(uv).astype(int)
    patch=raw[n][v-7:v+8,u-7:u+8]/scale
    half=7
    while half>2 and (np.ptp(patch)>(.03 if int(r['id'][1:])>=73 else .07) or patch.min()<=0):
        half-=1
        patch=raw[n][v-half:v+half+1,u-half:u+half+1]/scale
    z=float(np.median(patch))
    hit=R.T@(ray(uv)*z-t)
    c=float(z-P[2])
    gt['answers'][r['id']]=dict(status='front' if c>0 else 'occluded',pixel=uv.tolist(),surface_depth=z,clearance=c,surface_point=hit.tolist())
    r['patch_width']=2*half+1
    assert half>=4 and abs(c)>.030 and np.ptp(patch)<abs(c) and patch.min()>0
    r.update(uv_gt=uv.tolist(),surface_gt=z,marker_gt=float(P[2]),clearance_gt=c,sensor_patch_spread=float(np.ptp(patch)),status=gt['answers'][r['id']]['status'],surface_point_gt=hit.tolist())
ev['candidate_summary']={'selected':len(gt['answers']),'selected_front':sum(q['status']=='front' for q in gt['answers'].values())}
ev['registration']=audit
ev['tolerances']=gt['tolerance']
for filename,data in [('gt.json',gt),('evidence.json',ev)]:
    (root/'tests'/filename).write_bytes((json.dumps(data,indent=2)+'\n').encode())
