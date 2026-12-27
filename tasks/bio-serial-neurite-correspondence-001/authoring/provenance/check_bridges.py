from pathlib import Path
import sys,json
r=Path(__file__).parent
src=r.parents[1]
sys.path.insert(0,str(src/'solution'))
from propagate import flows
from PIL import Image
import numpy as np
from bridge4 import candidates, match
a=json.loads((src/'authoring/provenance/selection_ledger.json').read_text())
assets=src/'environment/assets'
m=json.loads((assets/'manifest.json').read_text())
eligible={}
for f,g in zip(a['groups'],m['groups']):
 s=f['start_label_remap']; e=f['end_label_remap']
 u={str(x['source_label']) for x in a['queries'].values() if x['field']==f['id']}
 raw=np.stack([np.asarray(Image.open(assets/v).convert('L')) for v in g['sections']])
 anchors=[(0,np.asarray(Image.open(assets/g['start_anchor']))),(18,np.asarray(Image.open(assets/g['end_anchor'])))]
 votes=candidates(flows(raw),anchors)
 links={}
 for k in sorted((set(s)&set(e))-u):
  label,val,gap=match(votes,s[k])
  print(g['id'],k,label==e[k],round(val,2),round(gap,2))
  if label==e[k] and val>=.18 and gap>=.08:
   links[str(s[k])]=e[k]
 eligible[g['id']]=links
print('available',sum(map(len,eligible.values())))
assert eligible==json.loads((src/'tests/gt.json').read_text())['bridges']
for group in m['groups']:
 assert group['bridge_starts']==sorted(map(int,eligible[group['id']]))
