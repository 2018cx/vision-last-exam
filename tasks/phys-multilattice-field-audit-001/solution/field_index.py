import numpy as np
import json
from scipy.ndimage import maximum_filter,median_filter,gaussian_filter
from scipy.spatial.transform import Rotation
from pathlib import Path
from PIL import Image
def detect(im):
 a=im.astype(float)
 # 5x5 local maximum, 12 sigma peak and 30 sigma aperture with an annular background.
 cand=(a==maximum_filter(a,size=5))&(a>150)&(a<65535)
 cand[:6]=False;cand[-6:]=False;cand[:,:6]=False;cand[:,-6:]=False
 pts=np.argwhere(cand)
 out=[]
 for yy,xx in pts:
  t=a[yy-5:yy+6,xx-5:xx+6];g=np.mgrid[-5:6,-5:6];rad=np.maximum(abs(g[0]),abs(g[1]))
  if t.min()<0:continue
  bg=np.median(t[rad>=4]); foreground=t[3:8,3:8]
  peak=a[yy,xx]-bg; snr=(foreground.sum()-25*bg)/np.sqrt(max(25*bg,1))
  if peak<12*np.sqrt(max(bg,1)) or snr<30:continue
  w=np.maximum(foreground-bg,0);sx=np.arange(-2,3)
  out.append((xx+.5+np.sum(w*sx[None,:])/w.sum(),yy+.5+np.sum(w*sx[:,None])/w.sum(),float(snr),float(peak/np.sqrt(max(bg,1))),xx,yy))
 return out
def make_index(geom):
 A=np.array(geom['A_at_scan_points']);s0=-np.array(geom['beam_direction'])/geom['wavelength_A'];o=np.array(geom['origin_mm']);f=np.array(geom['fast_axis']);s=np.array(geom['slow_axis']);mat=[];rot=[]
 for frame in range(25):
  z=np.linspace(frame,frame+1,101);t=np.minimum(np.floor(z).astype(int),24);b=z-t
  M=(1-b)[None,:,None,None]*A[:,t]+b[None,:,None,None]*A[:,t+1]
  mat.append(np.linalg.inv(M))
  rot.append(Rotation.from_rotvec(-z[:,None]*geom['oscillation_deg']*np.pi/180*np.array(geom['rotation_axis'])).as_matrix())
 def index(x,y,frame):
  d=o+geom['pixel_size_mm'][0]*x*f+geom['pixel_size_mm'][1]*y*s
  q=d/np.linalg.norm(d)/geom['wavelength_A']-s0
  q=rot[frame]@q
  h=np.einsum('lsij,sj->lsi',mat[frame],q)
  rounded=np.rint(h);dist=np.linalg.norm(h-rounded,axis=-1)
  l,j=np.unravel_index(dist.argmin(),dist.shape);hh=rounded[l,j].astype(int)
  other=dist.copy();other[l,np.all(rounded[l]==hh,axis=1)]=999
  mid=dist[:,50];ml=mid.argmin()
  return [int(l),*map(int,hh)],float(other.min()-dist[l,j]),float(dist[l,j]),[int(ml),*map(int,rounded[ml,50])]
 return index
def matrices(cal):
    # Evaluate eleven angles per exposure for coarse registration.
    a = np.array(cal['A_at_scan_points'])
    t = np.linspace(0, 1, 11)
    m = a[:, :-1, None] * (1-t[:, None, None]) + a[:, 1:, None] * t[:, None, None]
    angles = np.radians((np.arange(25)[:, None] + t) * cal['oscillation_deg'])
    inv = Rotation.from_rotvec(-angles.reshape(-1, 1)*cal['rotation_axis']).as_matrix()
    return np.linalg.inv(m) @ inv.reshape(25, len(t), 3, 3)


def register(peaks, origins, cal, transforms):
    # Score every detector window and all possible four-frame scan intervals.
    residuals = np.zeros((len(origins), 22))
    axes = np.array([cal['fast_axis'], cal['slow_axis']])
    for offset, x, y in peaks:
        ray = cal['origin_mm'] + ((origins + [x, y]) * cal['pixel_size_mm']) @ axes
        ray /= np.linalg.norm(ray, axis=1, keepdims=True)
        q = (ray + cal['beam_direction']) / cal['wavelength_A']
        m = transforms[:, offset:offset + 22]
        h = (q @ m.reshape(-1, 3, 3).transpose(0, 2, 1)).reshape(6, 22, 11, len(origins), 3)
        d = h - np.rint(h)
        residuals += np.einsum('...i,...i->...', d, d).min(axis=(0, 2)).T
    best = np.unravel_index(residuals.argmin(), residuals.shape)
    return best, np.sort(np.sqrt(residuals.ravel() / len(peaks)))[:2]


def run(folder):
    cal = json.loads((folder / 'calibration.json').read_text())
    index = make_index(cal)
    transforms = matrices(cal)
    manifest = json.loads((folder / 'fields.json').read_text())
    origins = np.array(manifest['detector_origins_xy'])
    result = {}
    used = set()
    for field in manifest['fields']:
        peaks = []
        for offset, name in enumerate(field['files']):
            with Image.open(folder / name) as image:
                for x, y, *_ in detect(np.asarray(image)):
                    peaks.append((offset, x, y))
        (window, start), scores = register(peaks, origins, cal, transforms)
        if window in used or scores[1] <= scores[0]:
            raise ValueError('Ambiguous detector registration')
        used.add(window)
        ox, oy = origins[window]
        rows = []
        for offset, x, y in peaks:
            frame = int(start + offset)
            label, *_ = index(ox + x, oy + y, frame)
            rows.append([frame, *label])
        result[field['id']] = sorted(rows)
    return result


if __name__=='__main__':
 import sys
 p=Path(sys.argv[1] if len(sys.argv)>1 else '/workspace')
 (p/'answer.json').write_text(json.dumps({'fields':run(p)}))
