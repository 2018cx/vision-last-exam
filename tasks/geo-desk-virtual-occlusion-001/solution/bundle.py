import numpy as np,cv2
from scipy.optimize import least_squares
from scipy.sparse import lil_matrix
from rgb_sfm import reconstruct,proj
def refine(images,K,D,estimate=False,local=False):
 T,tracks,diag=reconstruct(images,K,D);names=list(T);keys=list(tracks);ci0={n:i for i,n in enumerate(names)};pi0={k:i for i,k in enumerate(keys)}
 nc=len(names)-1;np3=len(keys);cam=[]
 for n in names[1:]:
  R,t=T[n];cam.append(np.r_[cv2.Rodrigues(R)[0].ravel(),t])
 X=np.array([tracks[k]['xyz'] for k in keys]);x0=np.r_[np.asarray(cam).ravel(),X.ravel()];obs=[]
 # The historical calibrated build still supplies a fixed camera matrix.
 if estimate:
  x0=np.r_[x0,K[0,0],K[1,1],K[0,2],K[1,2],D]
 for n in (names[1:] if local else []):
  selected=[k for k in keys if n in tracks[k]['obs']]
  a=np.float32(selected)
  b=np.float32([tracks[k]['obs'][n] for k in selected])
  opts=dict(winSize=(11,11),maxLevel=0,flags=cv2.OPTFLOW_USE_INITIAL_FLOW)
  mono=lambda im:cv2.cvtColor(im,cv2.COLOR_RGB2GRAY)
  r,t=mono(images['reference']),mono(images[n])
  mapped,ok,_=cv2.calcOpticalFlowPyrLK(r,t,a,b.copy(),**opts)
  reverse,valid,_=cv2.calcOpticalFlowPyrLK(t,r,mapped,a.copy(),**opts)
  for i,k in enumerate(selected):
   if ok[i,0] and valid[i,0] and np.linalg.norm(mapped[i]-b[i])<1.5 and np.linalg.norm(reverse[i]-a[i])<.35:
    tracks[k]['obs'][n]=mapped[i].astype(float)
 def camera(x):
  if not estimate:
   return K
  fx,fy,cx,cy=x[-9:-5]
  return np.array([[fx,0.,cx],[0.,fy,cy],[0.,0.,1.]])
 for k,q in tracks.items():
  for n,p in q['obs'].items():obs.append((ci0[n],pi0[k],p))
 ci=np.array([o[0] for o in obs]);pi=np.array([o[1] for o in obs]);uv=np.array([o[2] for o in obs]);nn=len(obs);jac=lil_matrix((2*nn+1+9*estimate,len(x0)),dtype=int)
 for i,(c,p,_) in enumerate(obs):
  if c>0:jac[2*i:2*i+2,6*(c-1):6*c]=1
  jac[2*i:2*i+2,6*nc+3*p:6*nc+3*p+3]=1
 jac[2*nn,3:6]=1
 if estimate:jac[:,-9:]=1
 def unpack(x):return x[:6*nc].reshape(nc,6),x[6*nc:6*nc+3*np3].reshape(np3,3)
 def fun(x):
  cams,points=unpack(x);pred=np.zeros_like(uv)
  for c in range(nc+1):
   idx=np.where(ci==c)[0];p=points[pi[idx]]
   if c:
    R=cv2.Rodrigues(cams[c-1,:3])[0];p=p@R.T+cams[c-1,3:]
   pred[idx]=proj(p,camera(x),x[-5:] if estimate else D)
  residual=np.r_[(pred-uv).ravel(),100*(np.linalg.norm(cams[0,3:])-1.)]
  if not estimate:
   return residual
  fx,fy,cx,cy=x[-9:-5]
  if not local:
   return np.r_[residual,(fx-fy)/2.,(fx-520.)/50.,(cx-320.)/15.,(cy-240.)/15.,x[-5:]/[.4,1.,.01,.01,2.]]
  return np.r_[residual,(fx-fy)/1.,(fx-520.)/25.,(cx-320.)/15.,(cy-240.)/15.,x[-5:]/[.22,.45,.004,.004,.7]]
 fit=least_squares(fun,x0,jac_sparsity=jac.tocsr(),loss='soft_l1',f_scale=1.2,max_nfev=150,x_scale='jac',ftol=1e-6)
 if estimate:
  fit=least_squares(fun,fit.x,jac_sparsity=jac.tocsr(),loss='cauchy',f_scale=.65,max_nfev=150,x_scale='jac',ftol=1e-7)
  K[:]=camera(fit.x)
  D[:]=fit.x[-5:]
  print("Estimated lens",D,flush=True)
  print("Estimated calibration",K,flush=True)
 cams,points=unpack(fit.x);TT={'reference':(np.eye(3),np.zeros(3))}
 for n,p in zip(names[1:],cams):TT[n]=(cv2.Rodrigues(p[:3])[0],p[3:])
 XX={k:{**tracks[k],'xyz':p} for k,p in zip(keys,points)}
 return TT,XX,{'initial_rmse':float(np.sqrt(np.mean(fun(x0)[:-1]**2))),'final_rmse':float(np.sqrt(np.mean(fun(fit.x)[:-1]**2))),'nfev':fit.nfev,'tracks':len(keys)}
