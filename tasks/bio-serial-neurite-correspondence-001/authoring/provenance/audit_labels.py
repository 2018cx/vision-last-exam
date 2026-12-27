from pathlib import Path
import json,hashlib,sys
from PIL import Image
import numpy as np
from scipy.ndimage import distance_transform_edt as edt
d=Path(__file__).resolve().parents[2]
data=json.loads((d/'authoring/provenance/selection_ledger.json').read_bytes())
gt=json.loads((d/'tests/gt.json').read_bytes())
p=Path(sys.argv[1])
assert hashlib.sha256(p.read_bytes()).hexdigest()==data['source_train_labels_sha256']
im=Image.open(p)
for g in data['groups']:
 (z0,z1),(y0,y1),(x0,x1)=g['source_crop_zyx']
 stack=[]
 for z in range(z0,z1):
  im.seek(z)
  stack.append(np.asarray(im.copy())[y0:y1,x0:x1])
 for marker,side in [(0,'start'),(-1,'end')]:
  ref=stack[marker]
  labels=np.asarray(Image.open(d/'environment/assets'/g['id']/(side+'-labels.png')))
  out=np.zeros_like(labels)
  for x,y in g[side+'_label_remap'].items():
   out[ref==int(x)]=y
  assert np.array_equal(labels,out)
 for k,q in data['queries'].items():
  if q['field']!=g['id']:continue
  z,y,x=q['source_zyx']
  key=stack[z-z0][y-y0,x-x0]
  assert key==q['source_label']
  assert gt['queries'][k]=={'start_id':g['start_label_remap'][str(key)],'end_id':g['end_label_remap'][str(key)]}
 for u,v in gt['bridges'][g['id']].items():
  x=next(k for k,y in g['start_label_remap'].items() if y==int(u))
  assert g['end_label_remap'][x]==v
 if g['id']=='field-3':
  print('section, areas of instances 103 and 196, minimum distance, and centers in y,x order')
  for i,x in enumerate(stack):
   a=x==103;b=x==196
   print(i,a.sum(),b.sum(),round(edt(~b)[a].min(),2) if b.any() else '-', np.argwhere(a).mean(0).round(1),np.argwhere(b).mean(0).round(1) if b.any() else '-')
print('Verified all six maps, 60 landmarks and 18 bridges.')
