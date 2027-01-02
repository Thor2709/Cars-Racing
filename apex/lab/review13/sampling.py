"""How sensitive is each reported distance to pixel and trace resolution?

Use exactly the same mesh, marks, projection and material for both grids.
Keep the 0.5 pixel queries fixed before testing 0.125 pixel queries. The
chord test probes loss when skipping a human mark, not camera uncertainty.
All distances are in original (cropped panel) pixels.
"""
from argparse import ArgumentParser
from hashlib import sha256
import json
from pathlib import Path
import cv2
import numpy as np
from scipy.spatial import cKDTree

from trace import HERE, glb, line, raster, select


def gaps(coords):
    p=np.float64(coords).reshape(-1,2)
    span=np.linalg.norm(np.diff(p,axis=0),axis=1)
    if len(span)<2:
        return [len(p),round(span.max(),2),None]
    ab=p[2:]-p[:-2]
    ac=p[1:-1]-p[:-2]
    h=np.clip((ac*ab).sum(1)/np.maximum((ab*ab).sum(1),1e-9),0.,1.)
    sag=np.linalg.norm(ac-ab*h[:,None],axis=1)
    return [len(p),round(span.max(),2),round(np.quantile(sag,.9),2)]


def measure(mesh,spec,ss):
    box=spec['box']
    frame,groups,_=raster(mesh,spec['cam'],box,ss)
    ids=frame[:,:,1].astype('i')
    del frame
    results={}
    for key in sorted(set(t[0] for t in spec['trace'].values())):
        mask=select(groups,key)[ids].astype('uint8')
        edge=mask-cv2.erode(mask,np.ones((3,3),'uint8'))
        if not edge.any():
            raise ValueError('Missing material '+key)
        tree=cKDTree((np.argwhere(edge)[:,::-1]+.5)/ss)
        for name,(material,*points) in spec['trace'].items():
            if material!=key:continue
            pts=line(points)-box[:2]
            dist=tree.query(pts)[0]
            # Nested probe, four sub-intervals for each original step.
            finer=np.linspace(pts[:-1],pts[1:],4,endpoint=False,axis=1).reshape(-1,2)
            dense=tree.query(np.vstack([finer,pts[-1]]))[0]
            results[name]=[dist.mean(),np.quantile(dist,.95),dense.mean()]
    return results


def study(folder,slot,grids=(2,4)):
    path=folder/f'{slot}.glb'
    mesh=list(glb(path))
    views={}
    for view,spec in json.loads((HERE/'panels.json').read_text()).items():
        if spec['id']!=slot:continue
        gridscores=[measure(mesh,spec,ss) for ss in grids]
        views[view]={}
        for name,(_, *coords) in spec['trace'].items():
            vals=np.array([m[name] for m in gridscores])
            delta=abs(vals[1]-vals[0])
            q=abs(vals[-1,2]-vals[-1,0])
            d=dict(grid=vals.round(4).tolist(),gridDelta=delta[:2].round(4).tolist(),
                   traceDelta=round(float(q),4),marks=gaps(coords))
            views[view][name]=d
            if delta[0]>.5 or delta[1]>1:
                print(view,name,d['gridDelta'],flush=True)
    return dict(glb=sha256(path.read_bytes()).hexdigest(),grids=grids,views=views)


if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('models',type=Path)
    p.add_argument('out',type=Path)
    p.add_argument('slots',nargs='+',type=int)
    a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=True)
    cv2.setNumThreads(1)
    for slot in a.slots:
        result=study(a.models,slot)
        (a.out/f'{slot}.json').write_text(json.dumps(result,indent=1)+'\n')
        allparts=[d for m in result['views'].values() for d in m.values()]
        metrics=np.array([[*d['gridDelta'],d['traceDelta']] for d in allparts])
        print(slot,len(metrics),np.quantile(metrics,[.5,.95,1],axis=0).round(3).tolist(),flush=True)
