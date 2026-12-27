"""Recompute the reference-view projection of Q106, omitting one sensor frame at a time."""
from pathlib import Path
import json
import cv2
import numpy as np

root=Path(__file__).resolve().parents[2]
ev=json.loads((root/'tests/evidence.json').read_bytes())
question=next(q for q in ev['selected_queries'] if q['id']=='Q106')
assert question['view']=='reference'
camera=np.array([[517.3,0,318.6],[0,516.5,255.3],[0,0,1.]])
lens=np.array([.2624,-.9531,-.0054,.0026,1.1633])
def project(omit):
    marker=np.zeros(3)
    for name,weight in question['weights'].items():
        rec=ev['points'][name]
        ray=np.asarray(rec['xyz_gt'])/rec['depth']
        readings=dict(zip(rec['measured'],ev['fused_depths'][name],strict=True))
        readings.pop(omit,None)
        marker+=weight*ray*np.median(list(readings.values()))
    return cv2.projectPoints(marker.reshape(1,3),np.zeros(3),np.zeros(3),camera,lens)[0].ravel()

target=project(None)
assert np.allclose(target,question['uv_gt'],rtol=0,atol=1e-8)
for source in [None,*ev['frames']]:
    trial=project(source)
    print(source,trial,'shift',np.linalg.norm(trial-target))
