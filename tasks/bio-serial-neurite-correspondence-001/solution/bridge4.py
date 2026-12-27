"""Vote for full-stack links from each endpoint's labeled interior."""
import numpy as np
from scipy.ndimage import distance_transform_edt
from propagate import METHODS, walk, labels_at


def candidates(flows, anchors):
    votes = {}
    for src,dst in [anchors,anchors[::-1]]:
        z,a = src
        t,b = dst
        for key in np.unique(a):
            if not key:
                continue
            depth = distance_transform_edt(a==key)
            y,x = np.nonzero(depth>=min(4.,depth.max()))
            xy = np.stack([x,y],axis=1)
            weight = depth[y,x]
            sample = np.arange(0,len(x),max(1,len(x)//400))
            xy = xy[sample]
            weight = weight[sample]
            totals = {}
            for method in METHODS:
                prediction = labels_at(b,walk(flows[method],z,t,xy))
                for label in np.unique(prediction):
                    if label:
                        totals[int(label)] = totals.get(int(label),0.) + weight[prediction==label].sum()/weight.sum()/len(METHODS)
            votes[z,int(key)] = totals
    return votes


def match(votes, key, start=0, end=18):
    scores = {}
    for label,forward in votes[start,key].items():
        backward = votes[end,label].get(key,0.)
        scores[label] = np.sqrt(forward*backward)
    order = sorted(scores.items(),key=lambda pair:-pair[1])
    label,value = order[0] if order else (None,0)
    margin = value - (order[1][1] if len(order)>1 else 0)
    return label,float(value),float(margin)
