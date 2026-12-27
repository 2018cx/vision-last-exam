import json,sys,pathlib,math
import numpy as np
def strict(pairs):
    d={}
    for k,v in pairs:
        if k in d:raise ValueError("duplicate field")
        d[k]=v
    return d
def load(p):
    with open(p,encoding='utf-8') as f:return json.load(f,object_pairs_hook=strict,parse_constant=lambda s: (_ for _ in ()).throw(ValueError("non-finite value")))
def verts(p):
    b=p.read_bytes();e=b.index(b'end_header\n')+11
    h=b[:e].decode().splitlines();n=int(next(x.split()[-1] for x in h if x.startswith('element vertex')))
    return np.frombuffer(b,dtype='<f4',offset=e,count=3*n).reshape(-1,3).astype('f8')
def mssd(V,R,t,GT,sym):
    Rg=np.array(GT['R']).reshape(3,3);tg=np.array(GT['t']);P=V@R.T+t;ee=[]
    for S in [np.eye(4)]+[np.array(s).reshape(4,4) for s in sym]:
        Rs=S[:3,:3];ts=S[:3,3]
        Q=V@(Rg@Rs).T+tg+Rg@ts
        ee.append(np.linalg.norm(P-Q,axis=1).max())
    return float(min(ee))
def arr(x,n):
    if type(x)!=list or len(x)!=n or any(type(v) not in (float,int) for v in x):raise ValueError("numeric list required")
    v=np.array(x,dtype='f8')
    if not np.isfinite(v).all():raise ValueError("nonfinite value")
    return v
def pose(x):
    if type(x)!=dict or set(x)!={'R','t'}:raise ValueError("case must contain R and t")
    R=arr(x['R'],9).reshape(3,3);t=arr(x['t'],3)
    if np.max(np.abs(R@R.T-np.eye(3)))>1e-3 or abs(np.linalg.det(R)-1)>1e-3:raise ValueError("R is not a proper rotation")
    return R,t
def evaluate(pred,gt,assets):
    G=load(gt);C=load(assets/'calibration.json');Q=load(assets/'queries.json')
    if pred.stat().st_size>200000:raise ValueError("oversize answer")
    P=load(pred)
    if type(P)!=dict or set(P)!={'fx','offset_xy','poses','rays'}:raise ValueError("expected fx, offset_xy, poses and rays")
    fx=arr([P['fx']],1)[0]
    lo,hi=C['P01']['fx_range_px']
    if not lo<=fx<=hi:raise ValueError("focal length out of range")
    offset=arr(P['offset_xy'],2)
    if np.max(abs(offset))>20:raise ValueError('principal point offset out of range')
    def matrix(cam):
        cx,cy=cam['nominal_center_xy']+offset
        return np.array([[fx,0,cx],[0,fx*cam['aspect_fy_over_fx'],cy],[0,0,1.]])
    if set(P['poses'])!=set(G['poses']) or set(P['rays'])!=set(G['rays']):raise ValueError("wrong IDs")
    rep={};correct=0
    for k in sorted(G['poses']):
        R,t=pose(P['poses'][k])
        if t[2]<=0:raise ValueError("object pose lies behind optical center")
        V=verts(assets/k/'model.ply');e=mssd(V,R,t,G['poses'][k],C[k]['symmetries_discrete'])
        threshold=.10*C[k]['diameter_mm'];good=e<=threshold;correct+=int(good)
        rep[k]={'mssd_mm':e,'threshold_mm':threshold,'pass':bool(good)}
    for q in Q:
        k=q['id'];u=q['source'];v=q['target'];a=P['rays'][k];b=G['rays'][k]
        if type(a)!=dict or set(a)!={'object_xyz','depth_mm','target_uv','visibility'}:raise ValueError("wrong ray fields")
        X=arr(a['object_xyz'],3);uv=arr(a['target_uv'],2);z=arr([a['depth_mm']],1)[0]
        if z<=0 or a['visibility'] not in ('visible','occluded'):raise ValueError("bad ray attributes")
        e=float(np.linalg.norm(X-b['object_xyz']));d=abs(float(z-b['depth_mm']));r=float(np.linalg.norm(uv-b['target_uv']))
        K1=matrix(C[u]);K2=matrix(C[v]);ray=np.linalg.solve(K1,np.array([*q['source_uv'],1.]));ray=ray/ray[2]
        B=pose(P['poses'][v])[0]@pose(P['poses'][u])[0].T
        proposed=pose(P['poses'][v])[1]-B@pose(P['poses'][u])[1]
        def project(depth,t,rotation):
            Y=rotation@(ray*depth)+t;w=K2@Y
            if w[2]<=0:raise ValueError("projection behind camera")
            return w[:2]/w[2]
        pixel_tol=0.5
        implied=float(np.linalg.norm(uv-project(z,proposed,B)))
        R1,t1=pose(P['poses'][u]);obj_cons=float(np.linalg.norm(R1@X+t1-ray*z))
        good=e<=1. and d<=1. and r<=pixel_tol and implied<=pixel_tol and obj_cons<=1. and a['visibility']==b['visibility']
        correct+=int(good)
        rep[k]={'object_error_mm':e,'depth_error_mm':d,'target_error_px':r,'target_tolerance_px':float(pixel_tol),'projection_consistency_px':implied,'object_consistency_mm':obj_cons,'visibility_correct':a['visibility']==b['visibility'],'pass':bool(good)}
    total=len(G['poses'])+len(Q)
    return {'format_valid':True,'correct':correct,'total':total,'cases':rep,'reward':int(correct==total)}
if __name__=='__main__':
    pred,gt,assets,log=map(pathlib.Path,sys.argv[1:]);log.mkdir(parents=True,exist_ok=True)
    try:r=evaluate(pred,gt,assets)
    except (ValueError,OSError,TypeError,OverflowError,UnicodeError) as e:r={'format_valid':False,'error':str(e),'reward':0}
    (log/'reward.txt').write_text(str(r['reward'])+'\n')
    (log/'report.json').write_text(json.dumps(r,indent=2)+'\n')
    print(json.dumps(r))
