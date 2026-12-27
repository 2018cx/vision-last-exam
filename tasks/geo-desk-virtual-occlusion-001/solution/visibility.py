import numpy as np,cv2,json,sys
from pathlib import Path
from rgb_sfm import norm,proj
from bundle import refine
def geometry(folder,local):
 folder=Path(folder);cal=json.load(open(folder/'intrinsics.json'));K=np.array(cal['K']) if 'K' in cal else np.array([[520.,0.,320.],[0.,520.,240.],[0.,0.,1.]]);D=np.zeros(5)
 images={n:cv2.cvtColor(cv2.imread(str(folder/(n+'.png'))),cv2.COLOR_BGR2RGB) for n in cal['views']}
 for iteration in range(2):
  cv2.setRNGSeed(502)
  T,tracks,info=refine(images,K,D,estimate=True,local=local)
 keys=np.asarray(list(tracks));X={}
 for l,p in cal['anchors'].items():
  k=tuple(keys[np.argmin(np.linalg.norm(keys-np.array(p),axis=1))]);assert np.linalg.norm(np.asarray(k)-p)<.4,(l,k,p);X[l]=tracks[k]['xyz']
  if local:X[l]=np.r_[norm([p],K,D)[0],1.]*X[l][2]
 scale=float(X['O'][2]);X={l:p/scale for l,p in X.items()};T={n:(R,-R.T@t/scale) for n,(R,t) in T.items()};return K,D,images,X,T
def convert(T,n,m):
 R,C=T[n];S,B=T[m];return S@R.T,S@(C-B)
def marker(row,X,T,K,D):
 Xp=sum(w*X[l] for l,w in row['weights'].items());R,C=T[row['view']];p=R@(Xp-C);return p,proj([p],K,D)[0]
def sample(image,coords):
 x=np.ascontiguousarray(coords[...,0],dtype=np.float32);y=np.ascontiguousarray(coords[...,1],dtype=np.float32)
 return cv2.remap(image,x,y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
def trace_depth(row,K,D,images,X,T):
 n=row['view'];P,uv=marker(row,X,T,K,D);u,v=uv
 if not(10<u<630 and 10<v<470) or P[2]<=0:return None
 off=np.stack(np.meshgrid(np.arange(-5,6),np.arange(-5,6)),axis=-1).reshape(-1,2);pix=uv+off;ray=np.c_[norm(pix,K,D),np.ones(len(pix))]
 gray={i:cv2.cvtColor(im,cv2.COLOR_RGB2GRAY).astype(np.float32) for i,im in images.items()}
 src=sample(gray[n],pix[None,:,:])[0];m0=src.mean();src=src-m0;sn=np.linalg.norm(src)
 if sn<1e-6:return None
 Z=np.arange(.30,1.81,.0075);xyz=Z[:,None,None]*ray[None,:,:];scores=[]
 for m,im in gray.items():
  if m==n:continue
  R,t=convert(T,n,m);Y=xyz@R.T+t;xy=proj(Y.reshape(-1,3),K,D).reshape(len(Z),len(off),2)
  valid=(np.min(xy[:,:,0],axis=1)>1)&(np.max(xy[:,:,0],axis=1)<638)&(np.min(xy[:,:,1],axis=1)>1)&(np.max(xy[:,:,1],axis=1)<478)&(np.min(Y[:,:,2],axis=1)>0)
  vals=sample(im,xy);mm=vals.mean(axis=1);vals-=mm[:,None];den=np.linalg.norm(vals,axis=1)*sn
  ncc=np.sum(vals*src[None,:],axis=1)/(den+1e-7)-.0015*np.abs(mm-m0);ncc[~valid]=-1.5;scores.append(ncc)
 ss=np.array(scores);order=np.sort(ss,axis=0);agg=.6*order[-1]+.4*order[-2];idx=int(np.argmax(agg));z=float(Z[idx]);score=float(agg[idx]);runner=float(np.max(agg[abs(Z-z)>.085]));supporters=sum(float(np.max(s[abs(Z-z)<.03]))>.45 for s in ss)
 return {'surface':z,'marker':float(P[2]),'clearance':z-float(P[2]),'score':score,'peak_gap':score-runner,'supporters':supporters,'uv':uv.tolist()}
def predict(folder,local):
 K,D,images,X,T=geometry(folder,local);rows=json.load(open(Path(folder)/'queries.json'));ans={}
 for q in rows:
  a=trace_depth(q,K,D,images,X,T)
  if a is None:raise RuntimeError(q['id'])
  R,C=T[q['view']];uv=np.asarray(a['uv']);ray=np.r_[norm([uv],K,D)[0],1.];H=C+R.T@(ray*a['surface'])
  ans[q['id']]={'status':'front' if a['clearance']>0 else 'occluded','pixel':uv.tolist(),'surface_depth':float(a['surface']),'clearance':float(a['clearance']),'surface_point':H.tolist()}
 return ans

def solve(folder,out):
 # Compare descriptor correspondences with subpixel optical flow refinement.
 first,second=predict(folder,False),predict(folder,True)
 ans={}
 for k,p in first.items():
  q=second[k]
  if p['status']!=q['status']:
   raise RuntimeError('Inconsistent visibility at '+k)
  ans[k]={name:np.mean([p[name],q[name]],axis=0).tolist() for name in p if name!='status'}
  ans[k]['status']=p['status']
 Path(out).write_bytes((json.dumps(ans,indent=2)+'\n').encode())
if __name__=='__main__':solve(sys.argv[1],sys.argv[2])
